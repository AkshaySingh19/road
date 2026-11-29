"""Resumable experiment pipeline (report Sec. V).

Example (scaled run from README):
    python run_experiments.py --net grid2x2 --episodes 40 --budget 235
Re-run the same command until it prints ALL DONE; each call stops at its time budget.
"""
import argparse
import os
import time

from networks import generate_net
from train import (ALL_MODELS, BASELINES, TRAINABLE, evaluate_model,
                   load_progress, train_model)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--net", default="grid2x2",
                   choices=("grid2x2", "grid3x3", "corridor5", "pair"))
    p.add_argument("--results", default="results")
    p.add_argument("--episodes", type=int, default=40)
    p.add_argument("--episode-len", type=int, default=900)
    p.add_argument("--warmup", type=int, default=90)
    p.add_argument("--budget", type=float, default=None, help="wall-clock seconds per call")
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1])
    p.add_argument("--eval-seeds", type=int, nargs="+", default=[101, 102, 103])
    p.add_argument("--ablation-seeds", type=int, nargs="+", default=None)
    p.add_argument("--scenarios", nargs="+",
                   default=["low", "medium", "high", "surge"])
    p.add_argument("--gradient-steps", type=int, default=2)
    args = p.parse_args()

    t0 = time.monotonic()
    net_file = generate_net(args.net, directory=os.path.join(args.results, "networks"))
    os.makedirs(args.results, exist_ok=True)
    progress_path = os.path.join(args.results, "progress.json")
    done = load_progress(progress_path)
    abl_seeds = args.ablation_seeds or args.seeds[:1]

    def remaining():
        return None if args.budget is None else max(1.0, args.budget - (time.monotonic() - t0))

    incomplete = False
    for model in ALL_MODELS:
        if model in TRAINABLE:
            seeds = abl_seeds if model.startswith("A") else args.seeds
            for seed in seeds:
                keys = [f"train|{model}|{seed}|{ep}" for ep in range(args.episodes)]
                if all(k in done for k in keys):
                    continue
                ok, n = train_model(net_file, model, args.episodes, seed, args.results,
                                    episode_len=args.episode_len, warmup=args.warmup,
                                    budget=remaining(), start_time=t0,
                                    gradient_steps=args.gradient_steps, progress=done)
                print(f"trained {model} seed {seed}: {n}/{args.episodes} episodes"
                      f" ({'done' if ok else 'budget exhausted'})", flush=True)
                if not ok:
                    incomplete = True
                    break
            if incomplete:
                break
        eval_seeds = args.eval_seeds
        keys = [f"eval|{model}|{s}|{seed}" for s in args.scenarios for seed in eval_seeds]
        if all(k in done for k in keys):
            continue
        ok, n = evaluate_model(net_file, model, eval_seeds, args.scenarios, args.results,
                               episode_len=args.episode_len, warmup=args.warmup,
                               budget=remaining(), start_time=t0, progress=done)
        print(f"evaluated {model}: {n}/{len(keys)} runs"
              f" ({'done' if ok else 'budget exhausted'})", flush=True)
        if not ok:
            incomplete = True
            break

    if incomplete:
        print("NOT DONE YET - re-run the same command to resume.", flush=True)
    else:
        print("ALL DONE", flush=True)


if __name__ == "__main__":
    main()
