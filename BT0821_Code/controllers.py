"""Rule-based baselines: Webster fixed-time, SUMO actuated, Max Pressure (report Sec. V-B)."""
import os
import xml.etree.ElementTree as ET

import numpy as np

SAT_FLOW = 1800.0  # veh/h/lane


def webster_plan(level, ratio, yellow=3, lanes=2, min_green=10, c_min=30, c_max=120):
    """Webster's cycle C0 = (1.5 L + 5) / (1 - Y) and green split proportional to critical flow ratios."""
    f_ns, f_ew = 2 * ratio / (1 + ratio), 2 / (1 + ratio)
    y_ns, y_ew = level * f_ns / lanes / SAT_FLOW, level * f_ew / lanes / SAT_FLOW
    Y = y_ns + y_ew
    L = 2 * yellow
    cycle = c_max if Y >= 0.9 else float(np.clip((1.5 * L + 5) / (1 - Y), c_min, c_max))
    g_total = cycle - L
    g_ns = max(min_green, g_total * y_ns / Y)
    g_ew = max(min_green, g_total * y_ew / Y)
    return int(round(g_ns)), int(round(g_ew)), int(round(cycle))


def write_program(env, kind, path, level=500, ratio=1.0):
    """Write an additional file with one tlLogic per intersection. kind: 'fixed' or 'actuated'."""
    cfg = env.cfg
    root = ET.Element("additional")
    g_ns, g_ew, cycle = webster_plan(level, ratio, cfg.yellow, min_green=cfg.min_green)
    for n in env.nodes:
        tl = ET.SubElement(root, "tlLogic", id=n.id, programID="prog", offset="0",
                           type="static" if kind == "fixed" else "actuated")
        for p, g in enumerate((g_ns, g_ew)):
            attrs = {"duration": str(g), "state": n.green[p]}
            if kind == "actuated":
                attrs.update(minDur=str(cfg.min_green), maxDur=str(cfg.max_green))
            ET.SubElement(tl, "phase", **attrs)
            ET.SubElement(tl, "phase", duration=str(cfg.yellow), state=n.yellow[p])
    ET.indent(root)
    ET.ElementTree(root).write(path)
    return path


def max_pressure_actions(env):
    acts = []
    for i in range(env.n_agents):
        p = env.pressure(i)
        acts.append(int(env.phase[i]) if p[0] == p[1] else int(np.argmax(p)))
    return acts
