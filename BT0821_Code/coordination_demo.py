"""Two-signal coordination demo: linked (lambda=0.3) vs unlinked (lambda=0).

Writes results_pair/coordination.csv and a phase-timeline figure.
"""
import argparse
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from config import DQNConfig, LEVELS
from dqn import DoubleDQN
from env import TrafficEnv
from networks import generate_net
from train import (SCENARIOS, TRAINABLE, env_config, load_progress, rollout,
                   save_progress, train_model)


def timeline_run(net_file, model, results_dir, length=600, warmup=60, seed=201, corridor=False):
    env = TrafficEnv(net_file, env_config(model, length, warmup),
                     work_dir=os.path.join(results_dir, "tmp"), corridor=corridor)
    unique = {}
    for k in range(env.n_agents):
        c = DoubleDQN(env.obs_dim)
        candidates = [f for f in os.listdir(os.path.join(results_dir, "weights"))
                      if f.startswith(f"{model}_") and f.endswith(f"_{k if model == 'idqn' else 0}.npz")]
        if candidates:
            c.load(os.path.join(results_dir, "weights", sorted(candidates)[0]))
        for i in range(env.n_agents):
            unique[i] = c if model != "idqn" else DoubleDQN(env.obs_dim).load(
                os.path.join(results_dir, "weights", sorted(candidates)[i]))
    controllers = [unique[i] for i in range(env.n_agents)]
    metrics, _ = rollout(env, controllers, seed, SCENARIOS["medium"],
                         tag=f"demo_{model}", corridor=True)
    # env.timeline is indexed by agent (one list of per-second phases per signal);
    # transpose to [time, agent] and keep the first 240 s for plotting.
    timeline = np.asarray(env.timeline, dtype=float).T[:240]
    return metrics, timeline


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episodes", type=int, default=6)
    ap.add_argument("--budget", type=float, default=None)
    ap.add_argument("--results", default="results_pair")
    args = ap.parse_args()

    net_file = generate_net("pair", directory=os.path.join(args.results, "networks"))
    os.makedirs(args.results, exist_ok=True)
    # short demo: start learning early so 6 episodes are enough to differ from random
    demo_cfg = DQNConfig(learn_start=100, target_update=50, eps_decay_frac=0.5)
    for model in ("proposed", "A4_lambda0"):
        train_model(net_file, model, args.episodes, 0, args.results,
                    episode_len=600, warmup=60, budget=args.budget, corridor=True,
                    dqn_cfg=demo_cfg)

    rows, series = [], {}
    for model in ("proposed", "A4_lambda0"):
        metrics, tl = timeline_run(net_file, model, args.results, corridor=True)
        rows.append(dict(model=model, **metrics))
        series[model] = tl
        np.savetxt(os.path.join(args.results, f"timeline_{model}.csv"),
                   np.column_stack([np.arange(tl.shape[0]), tl]), delimiter=",",
                   header="t_s," + ",".join(f"signal{i}" for i in range(tl.shape[1])),
                   comments="", fmt="%.0f")

    with open(os.path.join(args.results, "coordination.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    fig, axes = plt.subplots(2, 1, figsize=(10, 5), sharex=True)
    for ax, (model, tl) in zip(axes, series.items()):
        for i in range(tl.shape[1]):
            ax.step(np.arange(len(tl)), tl[:, i] + i * 3, where="post", lw=1.2,
                    label=f"signal {i}" if i == 0 else None)
        ax.set_ylabel(f"{model}\nphase (0=NS,1=EW,2=yellow)")
        ax.set_yticks([i * 3 + p for i in range(tl.shape[1]) for p in (0, 1, 2)])
    axes[0].set_title("Green-phase timelines: linked vs unlinked")
    axes[-1].set_xlabel("time (s)")
    fig.tight_layout()
    fig.savefig(os.path.join(args.results, "phase_timeline.png"), dpi=150)
    print("Wrote coordination.csv and phase_timeline.png to", args.results)


if __name__ == "__main__":
    main()
