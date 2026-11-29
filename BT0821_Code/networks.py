"""Network generation and demand for the SUMO traffic-signal experiments.

Report Sec. V-A: 2x2 / 3x3 grids, 1x5 corridor and a 2-signal "pair",
300 m links, two lanes, Poisson arrivals with a directional ratio and a surge.
"""
import os
import subprocess
import xml.etree.ElementTree as ET

import numpy as np
import sumolib
from sumo import SUMO_HOME

NETGEN = os.path.join(SUMO_HOME, "bin", "netgenerate.exe" if os.name == "nt" else "netgenerate")

# (x junctions, y junctions)
NETWORK_SHAPES = {
    "grid2x2": (2, 2),
    "grid3x3": (3, 3),
    "corridor5": (5, 1),
    "pair": (2, 1),
}


def generate_net(name="grid2x2", directory="networks", link_length=300.0,
                 speed_limit=13.89, lanes=2, force=False):
    """Generate a netgenerate network and return its .net.xml path."""
    if name not in NETWORK_SHAPES:
        raise ValueError(f"unknown network {name}; choose from {list(NETWORK_SHAPES)}")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, f"{name}.net.xml")
    if os.path.exists(path) and not force:
        return path
    nx, ny = NETWORK_SHAPES[name]
    # keep the fringe (boundary) nodes uncontrolled so they can act as sources/sinks
    interior = ",".join(f"{chr(65 + x)}{y}" for x in range(nx) for y in range(ny))
    cmd = [NETGEN, "--grid", "--grid.x-number", str(nx), "--grid.y-number", str(ny),
           "--grid.x-length", str(link_length), "--grid.y-length", str(link_length),
           "--grid.x-attach-length", str(link_length), "--grid.y-attach-length", str(link_length),
           "--default.lanenumber", str(lanes), "--default.speed", str(speed_limit),
           "--default.junctions.type", "priority", "--tls.set", interior,
           "--no-warnings", "true", "-o", path]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    return path


def _compass(dx, dy):
    if abs(dy) > abs(dx):
        return "N" if dy > 0 else "S"
    return "E" if dx > 0 else "W"


OPPOSITE = {"N": "S", "S": "N", "E": "W", "W": "E"}


def _boundary_edges(net):
    """Return (source edges, sink edges, tls ids) of the generated network."""
    tls = {t.getID() for t in net.getTrafficLights()}
    sources, sinks = [], []
    for e in net.getEdges():
        if e.getID().startswith(":"):
            continue
        frm, to = e.getFromNode().getID(), e.getToNode().getID()
        if frm not in tls and to in tls:
            sources.append(e)
        elif frm in tls and to not in tls:
            sinks.append(e)
    if not sources or not sinks:
        raise RuntimeError("network has no boundary edges; generate with attach lengths")
    return sources, sinks, tls


def corridor_route(net_file):
    """(source edge, sink edge) of the west-to-east corridor through the top row."""
    net = sumolib.net.readNet(net_file)
    sources, sinks, _ = _boundary_edges(net)
    def coord(t):
        return net.getNode(t.getID()).getCoord()

    tls = sorted((t for t in net.getTrafficLights()),
                 key=lambda t: (coord(t)[1], coord(t)[0]))
    # first x-row: junction ids sharing (approximately) the largest y coordinate
    y = coord(tls[0])[1]
    row = [t for t in tls if abs(coord(t)[1] - y) < 1.0]
    left, right = row[0].getID(), row[-1].getID()
    src = next(e for e in sources if e.getToNode().getID() == left and
               _compass(*_delta(e)) == "E")
    dst = next(e for e in sinks if e.getFromNode().getID() == right and
               _compass(*_delta(e)) == "E")
    return src.getID(), dst.getID()


def _delta(edge):
    """Direction of travel along the edge (from node -> to node)."""
    x1, y1 = edge.getFromNode().getCoord()
    x2, y2 = edge.getToNode().getCoord()
    return x2 - x1, y2 - y1


def write_routes(net_file, path, seed=0, duration=900, level=600, ratio=1.0,
                 surge=False, corridor=False, surge_cfg=None):
    """Write a Poisson-demand route file (one vehicle per sampled arrival).

    level: vehicles/hour per entry edge; ratio: NS:EW flow ratio;
    surge: scale the arrival rate by peak/base between the configured fractions.
    """
    cfg = surge_cfg or {}
    start_frac, end_frac = cfg.get("start_frac", 0.35), cfg.get("end_frac", 0.60)
    factor = cfg.get("peak", 1350) / cfg.get("base", 900) if surge else 1.0
    f_ns = 2 * ratio / (1 + ratio)
    f_ew = 2 / (1 + ratio)

    net = sumolib.net.readNet(net_file)
    sources, sinks, _ = _boundary_edges(net)
    rng = np.random.default_rng(seed)

    trips = []
    for src in sources:
        sdir = _compass(*_delta(src))
        rate = level / 3600.0
        candidates = []
        for dst in sinks:
            ddir = _compass(*_delta(dst))
            if ddir == OPPOSITE[sdir]:  # no immediate U-turn
                continue
            w = f_ns if ddir in ("N", "S") else f_ew
            candidates.append((dst, w))
        if not candidates:
            candidates = [(d, 1.0) for d in sinks]
        weights = np.array([w for _, w in candidates], dtype=float)
        weights /= weights.sum()

        t = 0.0
        while True:
            r = factor if (surge and start_frac * duration <= t < end_frac * duration) else 1.0
            t += rng.exponential(1.0 / (rate * r))
            if t >= duration:
                break
            dst = candidates[rng.choice(len(candidates), p=weights)][0]
            found = net.getShortestPath(src, dst)
            if not found or not found[0]:
                continue
            edges = [e.getID() for e in found[0]]
            if len(edges) < 2:
                continue
            trips.append((int(t), " ".join(edges)))

    trips.sort(key=lambda x: x[0])
    root = ET.Element("routes")
    for idx, (depart, edges) in enumerate(trips):
        rid = f"r{idx}"
        ET.SubElement(root, "route", id=rid, edges=edges)
        ET.SubElement(root, "vehicle", id=f"v{idx}", depart=str(depart), route=rid)
    ET.indent(root)
    ET.ElementTree(root).write(path)
    return len(trips)


def make_scenarios(defaults):
    """Scenario name -> keyword arguments for TrafficEnv.reset()."""
    return {
        "low": dict(level=defaults["low"], ratio=1.0, surge=False),
        "medium": dict(level=defaults["medium"], ratio=1.0, surge=False),
        "high": dict(level=defaults["high"], ratio=1.0, surge=False),
        "surge": dict(level=defaults["base"], ratio=defaults.get("ratio", 3.0), surge=True),
    }
