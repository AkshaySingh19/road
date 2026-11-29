"""Visual demo: watch the trained DRL agent control traffic signals in SUMO GUI.

Usage:
    python visual_demo.py                          # proposed model, medium demand
    python visual_demo.py --model actuated         # compare with actuated baseline
    python visual_demo.py --model webster          # compare with Webster fixed-time
    python visual_demo.py --model max_pressure     # compare with Max Pressure
    python visual_demo.py --model idqn             # compare with independent DQN
    python visual_demo.py --scenario surge         # surge demand
    python visual_demo.py --speed 5                # 5x simulation speed

Press play (▶) in the SUMO GUI window to start the simulation.
Watch the vehicles move, signals change, and queues build/clear in real time.
"""
import argparse
import os
import sys
import tempfile
import xml.etree.ElementTree as ET

import numpy as np
import sumolib

from sumo import SUMO_HOME
from config import EnvConfig, DQNConfig, LEVELS, SURGE
from controllers import write_program, max_pressure_actions, webster_plan
from dqn import DoubleDQN
from networks import generate_net, write_routes

SUMO_GUI = os.path.join(SUMO_HOME, "bin", "sumo-gui.exe" if os.name == "nt" else "sumo-gui")

SCENARIOS = {
    "low":    dict(level=LEVELS["low"], ratio=1.0, surge=False),
    "medium": dict(level=LEVELS["medium"], ratio=1.0, surge=False),
    "high":   dict(level=LEVELS["high"], ratio=1.0, surge=False),
    "surge":  dict(level=SURGE["base"], ratio=SURGE["ratio"], surge=True),
}


def main():
    ap = argparse.ArgumentParser(description="Watch the DRL agent control traffic in SUMO GUI")
    ap.add_argument("--model", default="proposed",
                    choices=["proposed", "idqn", "webster", "actuated", "max_pressure",
                             "A1_no_neighbors", "A2_no_spillback", "A3_no_fairness",
                             "A4_lambda0", "A5_single_demand"],
                    help="Which model/baseline to visualise")
    ap.add_argument("--scenario", default="medium",
                    choices=["low", "medium", "high", "surge"],
                    help="Traffic demand scenario")
    ap.add_argument("--duration", type=int, default=600,
                    help="Simulation duration in seconds (default 600 = 10 min)")
    ap.add_argument("--warmup", type=int, default=60,
                    help="Warm-up period in seconds")
    ap.add_argument("--speed", type=float, default=1.0,
                    help="Simulation speed multiplier (try 2, 5, or 10)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--results", default="results",
                    help="Directory containing trained weights")
    ap.add_argument("--net", default="grid2x2",
                    choices=["grid2x2", "grid3x3", "corridor5", "pair"])
    args = ap.parse_args()

    # --- Generate network and routes ---
    net_file = generate_net(args.net, directory=os.path.join(args.results, "networks"))
    work_dir = tempfile.mkdtemp(prefix="visual_demo_")
    demand = SCENARIOS[args.scenario]
    routes_file = os.path.join(work_dir, "routes.rou.xml")
    n_trips = write_routes(net_file, routes_file, seed=args.seed,
                           duration=args.duration,
                           level=demand["level"], ratio=demand["ratio"],
                           surge=demand["surge"])

    print(f"\n{'='*60}")
    print(f"  VISUAL DEMO: {args.model.upper()}")
    print(f"  Scenario: {args.scenario} ({demand['level']} veh/h)")
    print(f"  Duration: {args.duration}s | Vehicles: ~{n_trips}")
    print(f"  Network:  {args.net}")
    print(f"{'='*60}\n")

    # --- Determine control mode ---
    use_traci = args.model in ("proposed", "idqn",
                                "A1_no_neighbors", "A2_no_spillback",
                                "A3_no_fairness", "A4_lambda0", "A5_single_demand")
    use_max_pressure = (args.model == "max_pressure")

    if use_traci or use_max_pressure:
        # We control signals via TraCI (Python)
        import traci

        # Load trained weights for DRL models
        controllers = []
        cfg = EnvConfig()
        if args.model == "idqn":
            cfg = EnvConfig(use_neighbors=False, local_only_obs=True, queue_only_reward=True)
        elif args.model == "A1_no_neighbors":
            cfg = EnvConfig(use_neighbors=False)
        elif args.model == "A2_no_spillback":
            cfg = EnvConfig(w_b=0.0)
        elif args.model == "A3_no_fairness":
            cfg = EnvConfig(w_f=0.0)
        elif args.model == "A4_lambda0":
            cfg = EnvConfig(blend_lambda=0.0)

        cmd = [SUMO_GUI, "-n", net_file, "-r", routes_file,
               "--seed", str(args.seed),
               "--step-length", "1",
               "--start", "--delay", str(int(1000 / args.speed)),
               "--quit-on-end",
               "--window-size", "1200,800"]
        print("Starting SUMO GUI...")
        print(f"  Command: {' '.join(cmd[:6])}...")
        traci.start(cmd)

        # Setup: get intersection info
        net = sumolib.net.readNet(net_file, withInternal=True)
        tls_ids = sorted([t.getID() for t in net.getTrafficLights()])
        n_agents = len(tls_ids)

        # Build node info for observations
        from env import Node, TrafficEnv, _compass, COMPASS
        nodes = [Node(net, net.getTrafficLights()[i], set(tls_ids), cfg)
                 for i, _ in enumerate(tls_ids)]
        nodes.sort(key=lambda n: n.id)
        index = {n.id: i for i, n in enumerate(nodes)}

        # Compute obs_dim
        n = nodes[0]
        obs_dim = 2 + 1 + n.n_in * 2
        if not cfg.local_only_obs:
            obs_dim += n.n_out + cfg.n_neighbors * 5

        if not use_max_pressure:
            # Load trained DQN weights
            weights_dir = os.path.join(args.results, "weights")
            model_name = args.model
            for k in range(n_agents):
                agent = DoubleDQN(obs_dim)
                suffix = f"_{k}.npz" if model_name == "idqn" else "_0.npz"
                candidates = [f for f in os.listdir(weights_dir)
                              if f.startswith(f"{model_name}_") and f.endswith(suffix)]
                if candidates:
                    path = os.path.join(weights_dir, sorted(candidates)[0])
                    agent.load(path)
                    print(f"  Loaded weights: {sorted(candidates)[0]}")
                else:
                    print(f"  WARNING: No weights found for {model_name}, using random policy")
                controllers.append(agent)

        # Initialise phases
        phase = np.zeros(n_agents, dtype=int)
        elapsed = np.zeros(n_agents)
        for i, nd in enumerate(nodes):
            traci.trafficlight.setRedYellowGreenState(nd.id, nd.green[0])

        print(f"\n  ✅ SUMO GUI is running! Watch the {args.net} network.\n")
        print("  LEGEND:")
        print("    🟢 Green light = vehicles can go")
        print("    🟡 Yellow light = transition")
        print("    🔴 Red light = vehicles must stop")
        print("    The DRL agent decides every 5 seconds which direction gets green.\n")

        step = 0
        delta_t = cfg.delta_t
        while step < args.duration:
            # Build observations (simplified version for demo)
            if not use_max_pressure:
                obs = []
                cache = []
                for i, nd in enumerate(nodes):
                    h = np.array([traci.lane.getLastStepHaltingNumber(l) for l in nd.in_ids], dtype=float)
                    v = np.array([traci.lane.getLastStepVehicleNumber(l) for l in nd.in_ids], dtype=float)
                    o = np.array([traci.lane.getLastStepVehicleNumber(l) for l in nd.out_ids], dtype=float)
                    x = np.clip(h / nd.cap_in, 0, 1)
                    d = np.clip(v / nd.cap_in, 0, 1)
                    u = np.clip(o / nd.cap_out, 0, 1)
                    cache.append((x, d, u))

                base = []
                for i, nd in enumerate(nodes):
                    x, d, u = cache[i]
                    ph = np.zeros(2); ph[phase[i]] = 1
                    g = np.array([min(elapsed[i] / cfg.max_green, 1.0)])
                    base.append((ph, g, x, d, u))

                for i, nd in enumerate(nodes):
                    ph, g, x, d, u = base[i]
                    parts = [ph, g, x, d]
                    if not cfg.local_only_obs:
                        parts.append(u)
                        for c in COMPASS[:cfg.n_neighbors]:
                            nb = nd.neighbor[c]
                            if nb is not None and cfg.use_neighbors:
                                j = index[nb]
                                phj, gj, xj, _, _ = base[j]
                                parts.append(np.concatenate([[1.0], phj, gj, [xj.mean()]]))
                            else:
                                parts.append(np.zeros(5))
                    obs.append(np.concatenate(parts).astype(np.float32))

                actions = [c.act(obs[i], eps=0.0) for i, c in enumerate(controllers)]
            else:
                # Max pressure actions
                actions = []
                for i, nd in enumerate(nodes):
                    ps = []
                    for p in range(2):
                        tot = 0.0
                        for in_l, out_l in nd.phase_links[p]:
                            a = traci.lane.getLastStepVehicleNumber(in_l) / (traci.lane.getLength(in_l) / cfg.veh_space)
                            b = traci.lane.getLastStepVehicleNumber(out_l) / (traci.lane.getLength(out_l) / cfg.veh_space)
                            tot += a - b
                        ps.append(tot)
                    actions.append(int(phase[i]) if ps[0] == ps[1] else int(np.argmax(ps)))

            # Apply actions with min/max green and yellow
            switching = np.zeros(n_agents, dtype=bool)
            target = phase.copy()
            for i in range(n_agents):
                want = int(actions[i])
                if elapsed[i] < cfg.min_green:
                    want = phase[i]
                elif elapsed[i] >= cfg.max_green:
                    want = 1 - phase[i]
                if want != phase[i]:
                    switching[i], target[i] = True, want

            for sec in range(delta_t):
                for i, nd in enumerate(nodes):
                    if switching[i] and sec < cfg.yellow:
                        traci.trafficlight.setRedYellowGreenState(nd.id, nd.yellow[phase[i]])
                    else:
                        if switching[i] and sec == cfg.yellow:
                            phase[i] = target[i]
                            elapsed[i] = 0
                            switching[i] = False
                        traci.trafficlight.setRedYellowGreenState(nd.id, nd.green[phase[i]])
                        elapsed[i] += 1
                try:
                    traci.simulationStep()
                except traci.exceptions.FatalTraCIError:
                    print("\n  SUMO GUI was closed by user.")
                    return
                step += 1

            # Print periodic stats
            if step % 50 == 0:
                total_waiting = sum(
                    traci.lane.getLastStepHaltingNumber(l)
                    for nd in nodes for l in nd.in_ids
                )
                total_vehicles = traci.simulation.getMinExpectedNumber()
                print(f"  t={step:4d}s | Halted vehicles: {total_waiting:3d} | "
                      f"Remaining: {total_vehicles:4d} | "
                      f"Phases: {list(phase)}")

        traci.close()
        print(f"\n  ✅ Simulation complete! ({args.duration}s)")

    else:
        # Webster or Actuated: SUMO handles signals natively
        from env import TrafficEnv
        env = TrafficEnv(net_file, EnvConfig(episode_len=args.duration, warmup=args.warmup),
                         work_dir=work_dir)

        program_file = os.path.join(work_dir, f"program_{args.model}.add.xml")
        kind = "fixed" if args.model == "webster" else "actuated"
        write_program(env, kind, program_file,
                      level=demand["level"], ratio=demand["ratio"])

        cmd = [SUMO_GUI, "-n", net_file, "-r", routes_file,
               "-a", program_file,
               "--seed", str(args.seed),
               "--step-length", "1",
               "--start", "--delay", str(int(1000 / args.speed)),
               "--quit-on-end",
               "--window-size", "1200,800"]

        print(f"Starting SUMO GUI with {args.model} controller...")
        import subprocess
        subprocess.run(cmd)
        print(f"\n  ✅ Simulation complete!")


if __name__ == "__main__":
    main()
