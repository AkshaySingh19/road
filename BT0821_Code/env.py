"""Multi-intersection SUMO environment with neighbour-aware observations.

Implements Sections III-V of the capstone report:
  * observation  o_i = [phase one-hot, elapsed green / max green, lane halting ratios,
                        lane densities, outgoing-lane occupancy, K=4 neighbour slots]   (Eq. 2)
  * action       choose next green (NS or EW) every delta_t s, min/max green, yellow    (Sec. IV-B)
  * reward       r_i = -(wQ Q + wS S + wF F + wB B), blended with neighbours            (Eq. 3-5)
Metrics are read from SUMO's tripinfo output (waiting time, travel time, stops, CO2).
"""
import os
import tempfile
import xml.etree.ElementTree as ET
from dataclasses import replace

import numpy as np
import libsumo as traci
import sumolib
from sumo import SUMO_HOME

from config import EnvConfig
from networks import corridor_route, write_routes

COMPASS = ["N", "E", "S", "W"]
SUMO_BIN = os.path.join(SUMO_HOME, "bin", "sumo")


def _compass(dx, dy):
    if abs(dy) > abs(dx):
        return "N" if dy > 0 else "S"
    return "E" if dx > 0 else "W"


class Node:
    """Static description of one signalised intersection."""

    def __init__(self, net, tls, tls_ids, cfg):
        self.id = tls.getID()
        node = net.getNode(self.id)
        cx, cy = node.getCoord()
        self.in_lanes = {c: [] for c in COMPASS}
        self.out_lanes = {c: [] for c in COMPASS}
        self.neighbor = {c: None for c in COMPASS}
        for e in node.getIncoming():
            fx, fy = e.getFromNode().getCoord()
            c = _compass(fx - cx, fy - cy)
            self.in_lanes[c] = [l.getID() for l in e.getLanes()]
            fid = e.getFromNode().getID()
            self.neighbor[c] = fid if fid in tls_ids else None
        for e in node.getOutgoing():
            tx, ty = e.getToNode().getCoord()
            c = _compass(tx - cx, ty - cy)
            self.out_lanes[c] = [l.getID() for l in e.getLanes()]
        self.in_ids = [l for c in COMPASS for l in self.in_lanes[c]]
        self.out_ids = [l for c in COMPASS for l in self.out_lanes[c]]
        self.cap_in = np.array([net.getLane(l).getLength() / cfg.veh_space for l in self.in_ids])
        self.cap_out = np.array([net.getLane(l).getLength() / cfg.veh_space for l in self.out_ids])
        # link states: phase 0 = north-south green, phase 1 = east-west green
        n_links = len(tls.getLinks())
        green = [["r"] * n_links, ["r"] * n_links]
        self.phase_links = [[], []]  # (in_lane, out_lane) per phase
        for in_lane, out_lane, idx in tls.getConnections():
            e_in = in_lane.getEdge()
            fx, fy = e_in.getFromNode().getCoord()
            axis = 0 if _compass(fx - cx, fy - cy) in ("N", "S") else 1
            direction = "s"
            for conn in e_in.getConnections(out_lane.getEdge()):
                if conn.getFromLane() == in_lane and conn.getToLane() == out_lane:
                    direction = conn.getDirection()
                    break
            green[axis][idx] = "g" if direction in ("l", "L", "t") else "G"
            self.phase_links[axis].append((in_lane.getID(), out_lane.getID()))
        self.green = ["".join(g) for g in green]
        self.yellow = ["".join("y" if ch in "Gg" else "r" for ch in g) for g in green]
        self.n_in, self.n_out = len(self.in_ids), len(self.out_ids)


class TrafficEnv:
    def __init__(self, net_file, cfg: EnvConfig, work_dir=None, corridor=False):
        self.net_file, self.cfg, self.corridor = net_file, cfg, corridor
        self.net = sumolib.net.readNet(net_file, withInternal=True)
        tls_ids = {t.getID() for t in self.net.getTrafficLights()}
        self.nodes = [Node(self.net, t, tls_ids, cfg) for t in self.net.getTrafficLights()]
        self.nodes.sort(key=lambda n: n.id)
        self.index = {n.id: i for i, n in enumerate(self.nodes)}
        self.n_agents = len(self.nodes)
        self.work = work_dir or tempfile.mkdtemp(prefix="tmarl_")
        os.makedirs(self.work, exist_ok=True)
        self.corr_pair = corridor_route(net_file)
        self.running = False
        self.obs_dim = self._obs_dim()

    # ------------------------------------------------------------------ dims
    def _obs_dim(self):
        n = self.nodes[0]
        d = 2 + 1 + n.n_in * 2
        if not self.cfg.local_only_obs:
            d += n.n_out + self.cfg.n_neighbors * 5
        return d

    # ------------------------------------------------------------------ reset
    def reset(self, seed=0, level=500, ratio=1.0, surge=False, program=None, tag="ep"):
        """program: None (python-controlled), 'fixed:<json>' handled by controllers via set_program."""
        if self.running:
            self.close()
        cfg = self.cfg
        self.seed = seed
        self.tag = f"{tag}_{seed}_{os.getpid()}"
        self.routes = os.path.join(self.work, f"{self.tag}.rou.xml")
        self.tripinfo = os.path.join(self.work, f"{self.tag}.tripinfo.xml")
        write_routes(self.net_file, self.routes, seed, cfg.episode_len, level, ratio, surge, self.corridor)
        self.route_map = {}
        for t in ET.parse(self.routes).getroot().iter("trip"):
            self.route_map[t.get("id")] = (t.get("from"), t.get("to"))
        cmd = [SUMO_BIN, "-n", self.net_file, "-r", self.routes, "--seed", str(seed),
               "--no-step-log", "true", "--no-warnings", "true", "--step-length", "1",
               "--tripinfo-output", self.tripinfo, "--device.emissions.probability", "1",
               "--time-to-teleport", "300", "--duration-log.disable", "true"]
        if program is not None:
            cmd += ["-a", program]
        traci.start(cmd)
        self.running = True
        self.t = 0
        self.native = program is not None
        self.phase = np.zeros(self.n_agents, dtype=int)
        self.elapsed = np.zeros(self.n_agents)
        self.green_starts = [[[], []] for _ in self.nodes]  # per node, per phase: start times
        self.halted_prev = {}
        self.q_acc, self.q_n, self.spill_acc, self.spill_n = 0.0, 0, 0.0, 0
        self.last_state = [None] * self.n_agents
        self.native_phase = [-1] * self.n_agents
        self.timeline = [[] for _ in self.nodes]   # per second: 0 = NS green, 1 = EW green, 2 = yellow/other
        if not self.native:
            for i, n in enumerate(self.nodes):
                self._set_state(i, n.green[0])
                self.green_starts[i][0].append(0)
        else:
            for n in self.nodes:
                traci.trafficlight.setProgram(n.id, program_id(program))
        self.stops = np.zeros(self.n_agents)
        self.prev_rewards = np.zeros(self.n_agents)
        return self._observe()

    def _set_state(self, i, state):
        if self.last_state[i] != state:
            traci.trafficlight.setRedYellowGreenState(self.nodes[i].id, state)
            self.last_state[i] = state

    # ------------------------------------------------------------------ stepping
    def step(self, actions=None):
        """Advance delta_t seconds. actions: list of 0/1 (python-controlled) or None (SUMO program)."""
        cfg = self.cfg
        switching = np.zeros(self.n_agents, dtype=bool)
        target = self.phase.copy()
        if not self.native:
            for i in range(self.n_agents):
                want = int(actions[i])
                if self.elapsed[i] < cfg.min_green:
                    want = self.phase[i]
                elif self.elapsed[i] >= cfg.max_green:
                    want = 1 - self.phase[i]
                if want != self.phase[i]:
                    switching[i], target[i] = True, want
        self.stops[:] = 0
        for sec in range(cfg.delta_t):
            if not self.native:
                for i, n in enumerate(self.nodes):
                    if switching[i] and sec < cfg.yellow:
                        self._set_state(i, n.yellow[self.phase[i]])
                        self.timeline[i].append(2)
                    else:
                        if switching[i] and sec == cfg.yellow:
                            self.phase[i] = target[i]
                            self.elapsed[i] = 0
                            self.green_starts[i][self.phase[i]].append(self.t)
                            switching[i] = False
                        self._set_state(i, n.green[self.phase[i]])
                        self.elapsed[i] += 1
                        self.timeline[i].append(int(self.phase[i]))
            else:
                for i, n in enumerate(self.nodes):
                    st = traci.trafficlight.getRedYellowGreenState(n.id)
                    self.timeline[i].append(0 if st == n.green[0] else 1 if st == n.green[1] else 2)
                    for p in (0, 1):
                        if st == n.green[p] and self.native_phase[i] != p:
                            self.native_phase[i] = p
                            self.green_starts[i][p].append(self.t)
            traci.simulationStep()
            self.t += 1
            self._count_stops()
        obs = self._observe()
        rewards = self._reward()
        done = self.t >= cfg.episode_len
        if self.t >= cfg.warmup:
            self._accumulate_stats()
        return obs, rewards, done

    def _count_stops(self):
        """Count moving->halted transitions of vehicles on each node's incoming lanes."""
        cur = {}
        for i, n in enumerate(self.nodes):
            for lane in n.in_ids:
                for vid in traci.lane.getLastStepVehicleIDs(lane):
                    halted = traci.vehicle.getSpeed(vid) < 0.1
                    cur[vid] = halted
                    if halted and not self.halted_prev.get(vid, False):
                        self.stops[i] += 1
        self.halted_prev = cur

    # ------------------------------------------------------------------ observation
    def _lane_stats(self, n):
        h = np.array([traci.lane.getLastStepHaltingNumber(l) for l in n.in_ids], dtype=float)
        v = np.array([traci.lane.getLastStepVehicleNumber(l) for l in n.in_ids], dtype=float)
        o = np.array([traci.lane.getLastStepVehicleNumber(l) for l in n.out_ids], dtype=float)
        x = np.clip(h / n.cap_in, 0, 1)
        d = np.clip(v / n.cap_in, 0, 1)
        u = np.clip(o / n.cap_out, 0, 1)
        return x, d, u

    def _observe(self):
        cfg = self.cfg
        self._cache = [self._lane_stats(n) for n in self.nodes]
        base = []
        for i, n in enumerate(self.nodes):
            x, d, u = self._cache[i]
            ph = np.zeros(2)
            ph[self.phase[i]] = 1
            g = np.array([min(self.elapsed[i] / cfg.max_green, 1.0)])
            base.append((ph, g, x, d, u))
        obs = []
        for i, n in enumerate(self.nodes):
            ph, g, x, d, u = base[i]
            parts = [ph, g, x, d]
            if not cfg.local_only_obs:
                parts.append(u)
                for c in COMPASS[: cfg.n_neighbors]:
                    nb = n.neighbor[c]
                    if nb is not None and cfg.use_neighbors:
                        j = self.index[nb]
                        phj, gj, xj, _, _ = base[j]
                        parts.append(np.concatenate([[1.0], phj, gj, [xj.mean()]]))
                    else:
                        parts.append(np.zeros(5))
            obs.append(np.concatenate(parts).astype(np.float32))
        return np.stack(obs)

    # ------------------------------------------------------------------ reward (Eq. 3-5)
    def _reward(self):
        cfg = self.cfg
        r = np.zeros(self.n_agents)
        for i, n in enumerate(self.nodes):
            x, d, u = self._cache[i]
            Q = x.mean()
            S = min(self.stops[i] / n.cap_in.sum(), 1.0)
            F = min(x.std(), 1.0)
            B = np.mean(np.maximum(0.0, u - cfg.theta_b) / (1.0 - cfg.theta_b))
            if cfg.queue_only_reward:
                r[i] = -Q
            else:
                r[i] = -(cfg.w_q * Q + cfg.w_s * S + cfg.w_f * F + cfg.w_b * B)
        self.local_r = r.copy()
        if cfg.queue_only_reward or cfg.blend_lambda <= 0:
            return r
        out = np.zeros_like(r)
        for i, n in enumerate(self.nodes):
            nbs = [self.index[n.neighbor[c]] for c in COMPASS if n.neighbor[c] is not None]
            mean_nb = r[nbs].mean() if nbs else r[i]
            out[i] = (1 - cfg.blend_lambda) * r[i] + cfg.blend_lambda * mean_nb
        return out

    def _accumulate_stats(self):
        halting = np.mean([np.mean([traci.lane.getLastStepHaltingNumber(l) for l in n.in_ids]) for n in self.nodes])
        self.q_acc += halting
        self.q_n += 1
        sp = np.mean([float(self._cache[i][2].max() >= 0.9) for i in range(self.n_agents)])
        self.spill_acc += sp
        self.spill_n += 1

    # ------------------------------------------------------------------ pressure (for Max Pressure)
    def pressure(self, i):
        n = self.nodes[i]
        ps = []
        for p in range(2):
            tot = 0.0
            for in_l, out_l in n.phase_links[p]:
                a = traci.lane.getLastStepVehicleNumber(in_l) / (traci.lane.getLength(in_l) / self.cfg.veh_space)
                b = traci.lane.getLastStepVehicleNumber(out_l) / (traci.lane.getLength(out_l) / self.cfg.veh_space)
                tot += a - b
            ps.append(tot)
        return ps

    # ------------------------------------------------------------------ finish
    def close(self):
        if self.running:
            traci.close()
            self.running = False

    def episode_metrics(self):
        """Close SUMO and compute metrics from tripinfo (vehicles departing after warm-up)."""
        self.close()
        cfg = self.cfg
        dur, wait, stops, co2, arrived, corr = [], [], [], [], 0, []
        if os.path.exists(self.tripinfo):
            for ti in ET.parse(self.tripinfo).getroot().iter("tripinfo"):
                if float(ti.get("depart")) < cfg.warmup:
                    continue
                arrived += 1
                dur.append(float(ti.get("duration")))
                wait.append(float(ti.get("waitingTime")))
                stops.append(float(ti.get("waitingCount", 0)))
                em = ti.find("emissions")
                if em is not None:
                    co2.append(float(em.get("CO2_abs", 0)))
                if self.route_map.get(ti.get("id")) == self.corr_pair:
                    corr.append(float(ti.get("duration")))
        m = {
            "avg_wait_s": float(np.mean(wait)) if wait else np.nan,
            "avg_travel_s": float(np.mean(dur)) if dur else np.nan,
            "avg_queue": self.q_acc / max(self.q_n, 1),
            "throughput": arrived,
            "stops_per_veh": float(np.mean(stops)) if stops else np.nan,
            "corridor_travel_s": float(np.mean(corr)) if corr else np.nan,
            "co2_kg": float(np.sum(co2)) / 1e6,
            "spillback_frac": self.spill_acc / max(self.spill_n, 1),
            "offset_error_s": self.offset_error(),
        }
        for f in (self.routes, self.tripinfo):
            try:
                os.remove(f)
            except OSError:
                pass
        return m

    # ------------------------------------------------------------------ coordination metric
    def offset_error(self):
        """Mean |offset - L/v| between a signal's green start and the nearest green start of its
        downstream neighbour (east for the EW phase, north for the NS phase). 0 = perfect green wave."""
        travel = self.cfg.link_length / self.cfg.speed_limit
        errs = []
        for i, n in enumerate(self.nodes):
            for phase, comp in ((1, "E"), (0, "N")):
                nb = n.neighbor[comp]
                if nb is None:
                    continue
                starts_b = [s for s in self.green_starts[self.index[nb]][phase] if s >= self.cfg.warmup]
                for ta in [s for s in self.green_starts[i][phase] if s >= self.cfg.warmup]:
                    if starts_b:
                        errs.append(min(abs(tb - ta - travel) for tb in starts_b))
        return float(np.mean(errs)) if errs else np.nan


def program_id(program_file):
    return "prog"
