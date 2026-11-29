"""Aggregate experiment results: tables, Welch t-tests and figures."""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

METRICS = ["avg_wait_s", "avg_travel_s", "avg_queue", "throughput",
           "stops_per_veh", "co2_kg", "spillback_frac", "corridor_travel_s",
           "offset_error_s"]
MAIN = "avg_wait_s"
SCENARIOS = ["low", "medium", "high", "surge"]
BASELINES = ["webster", "actuated", "max_pressure", "idqn"]
ABLATIONS = ["A1_no_neighbors", "A2_no_spillback", "A3_no_fairness",
             "A4_lambda0", "A5_single_demand"]


def _safe_mean(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    return float(x.mean()) if len(x) else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    args = ap.parse_args()
    r = args.results
    tables = os.path.join(r, "tables")
    figs = os.path.join(r, "figures")
    os.makedirs(tables, exist_ok=True)
    os.makedirs(figs, exist_ok=True)

    ev = pd.read_csv(os.path.join(r, "eval.csv"))
    tr = pd.read_csv(os.path.join(r, "train.csv")) if os.path.exists(os.path.join(r, "train.csv")) else pd.DataFrame()

    # full mean table: rows = model x scenario, columns = metrics
    mean = ev.groupby(["scenario", "model"])[METRICS].mean().round(3)
    mean.to_csv(os.path.join(tables, "means.csv"))

    # summary of the main metric (mean +/- std) per scenario
    lines = ["# Results summary\n"]
    for scen in SCENARIOS:
        sub = ev[ev.scenario == scen]
        if sub.empty:
            continue
        lines.append(f"\n## Scenario: {scen}\n")
        lines.append("| Model | Waiting time (s) | Travel time (s) | Queue | Throughput | Stops/veh | CO2 (kg) | Spillback | Offset error (s) |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for model, g in sub.groupby("model"):
            vals = [_safe_mean(g[m]) for m in ("avg_wait_s", "avg_travel_s", "avg_queue",
                                                "throughput", "stops_per_veh", "co2_kg",
                                                "spillback_frac", "offset_error_s")]
            std = np.nanstd(g[MAIN].values)
            fmt = lambda v: "n/a" if np.isnan(v) else f"{v:.2f}"
            lines.append("| " + " | ".join([f"{model} ({fmt(vals[0])}±{std:.2f})"] + [fmt(v) for v in vals[1:]]) + " |")

    # improvement of the proposed method over each baseline
    imp_rows = []
    for scen in SCENARIOS:
        sub = ev[ev.scenario == scen]
        prop = sub[sub.model == "proposed"][MAIN].values
        if len(prop) == 0:
            continue
        for base in BASELINES + ABLATIONS:
            other = sub[sub.model == base][MAIN].values
            if len(other) == 0:
                continue
            delta = 100 * (_safe_mean(other) - _safe_mean(prop)) / _safe_mean(other)
            t, p = stats.ttest_ind(prop, other, equal_var=False, nan_policy="omit")
            imp_rows.append(dict(scenario=scen, comparator=base,
                                 baseline_wait=_safe_mean(other),
                                 proposed_wait=_safe_mean(prop),
                                 improvement_pct=float(delta), t_stat=float(t), p_value=float(p)))
    imp = pd.DataFrame(imp_rows)
    if not imp.empty:
        imp.to_csv(os.path.join(tables, "welch_tests.csv"), index=False)
        lines.append("\n## Waiting-time reduction vs. proposed (Welch t-test)\n")
        lines.append("| Scenario | Comparator | Baseline (s) | Proposed (s) | Reduction | p-value |")
        lines.append("|---|---|---|---|---|---|")
        for _, row in imp.iterrows():
            lines.append(f"| {row.scenario} | {row.comparator} | {row.baseline_wait:.2f} | "
                         f"{row.proposed_wait:.2f} | {row.improvement_pct:.1f}% | {row.p_value:.2g} |")
    with open(os.path.join(r, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # figure 1: waiting time by model and scenario
    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(SCENARIOS))
    width = 0.11
    models = [m for m in ["proposed", "webster", "actuated", "max_pressure", "idqn"] + ABLATIONS
              if (ev.model == m).any()]
    for k, m in enumerate(models):
        heights = [_safe_mean(ev[(ev.scenario == s) & (ev.model == m)][MAIN]) for s in SCENARIOS]
        ax.bar(x + (k - len(models) / 2) * width, heights, width, label=m)
    ax.set_xticks(x)
    ax.set_xticklabels(SCENARIOS)
    ax.set_ylabel("Average waiting time (s)")
    ax.set_title("Waiting time by model and demand scenario")
    ax.legend(fontsize=8, ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(figs, "waiting_by_scenario.png"), dpi=150)
    plt.close(fig)

    # figure 2: ablation study (waiting time, all scenarios pooled)
    if any((ev.model == m).any() for m in ABLATIONS):
        fig, ax = plt.subplots(figsize=(8, 4.5))
        names = ["proposed"] + ABLATIONS
        vals = [_safe_mean(ev[ev.model == m][MAIN]) for m in names if (ev.model == m).any()]
        labels = [m for m in names if (ev.model == m).any()]
        ax.bar(labels, vals, color=["#2ca02c"] + ["#1f77b4"] * (len(labels) - 1))
        ax.set_ylabel("Average waiting time (s)")
        ax.set_title("Ablation study")
        ax.tick_params(axis="x", rotation=30)
        fig.tight_layout()
        fig.savefig(os.path.join(figs, "ablations.png"), dpi=150)
        plt.close(fig)

    # figure 3: learning curves
    if not tr.empty and "loss" in tr:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        for model, g in tr.groupby("model"):
            curve = g.groupby("episode")["avg_wait_s"].mean()
            ax.plot(curve.index, curve.values, label=model)
        ax.set_xlabel("Training episode")
        ax.set_ylabel("Evaluation waiting time (s)")
        ax.set_title("Learning curves")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(os.path.join(figs, "learning_curves.png"), dpi=150)
        plt.close(fig)

    print(f"Wrote tables to {tables}, figures to {figs}, summary to {r}/summary.md")


if __name__ == "__main__":
    main()
