"""Fill numeric placeholders in draft.md from experiment CSVs.

Usage:  python fill_results.py --results ../results --pair ../results_pair
Writes draft_filled.md (the original draft is left untouched).
"""
import argparse
import os
import re

import numpy as np
import pandas as pd

SCENARIOS = ["low", "medium", "high", "surge"]
NAME_MAP = {
    "Proposed": "proposed",
    "Webster": "webster",
    "Actuated": "actuated",
    "Max Pressure": "max_pressure",
    "IDQN": "idqn",
    "A1 no neighbours": "A1_no_neighbors",
    "A2 no spillback": "A2_no_spillback",
    "A3 no fairness": "A3_no_fairness",
    "A4 $\\lambda=0$": "A4_lambda0",
    "A5 single demand": "A5_single_demand",
}


def mean(ev, model, scenario, metric="avg_wait_s"):
    x = ev[(ev.model == model) & (ev.scenario == scenario)][metric].values
    x = x[~np.isnan(x)]
    return float(x.mean()) if len(x) else float("nan")


def fmt(v, nd=2):
    return "n/a" if np.isnan(v) else f"{v:.{nd}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="../results")
    ap.add_argument("--pair", default="../results_pair")
    ap.add_argument("--draft", default="draft.md")
    ap.add_argument("--output", default="draft_filled.md")
    args = ap.parse_args()

    ev = pd.read_csv(os.path.join(args.results, "eval.csv"))
    with open(args.draft, encoding="utf-8") as f:
        lines = f.read().splitlines()

    baseline_names = ["webster", "actuated", "max_pressure", "idqn"]
    best_medium = min(baseline_names,
                      key=lambda m: mean(ev, m, "medium") if not np.isnan(mean(ev, m, "medium")) else 1e9)
    prop_medium = mean(ev, "proposed", "medium")
    improvement = 100 * (mean(ev, best_medium, "medium") - prop_medium) / mean(ev, best_medium, "medium")

    offset_gain = float("nan")
    pair_path = os.path.join(args.pair, "coordination.csv")
    if os.path.exists(pair_path):
        co = pd.read_csv(pair_path)
        if len(co) == 2:
            a = co[co.model == "proposed"]["offset_error_s"].values[0]
            b = co[co.model == "A4_lambda0"]["offset_error_s"].values[0]
            if not np.isnan(a) and not np.isnan(b) and b != 0:
                offset_gain = 100 * (b - a) / b

    out, table = [], None
    for line in lines:
        if line.startswith("| Model | Low | Medium | High | Surge |"):
            table = "main"
        elif line.startswith("| Model | Travel time"):
            table = "secondary"
        elif line.startswith("| Variant | Waiting time"):
            table = "ablation"
        elif line.startswith("|") and not line.startswith("|---"):
            if table == "main" and "[X]" in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                model = NAME_MAP.get(cells[0], cells[0])
                vals = [mean(ev, model, s) for s in SCENARIOS]
                line = "| " + " | ".join([model] + [fmt(v) for v in vals]) + " |"
            elif table == "ablation" and "[X]" in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                model = NAME_MAP.get(cells[0], cells[0])
                v = np.nanmean([mean(ev, model, s) for s in SCENARIOS])
                prop = np.nanmean([mean(ev, "proposed", s) for s in SCENARIOS])
                ch = 100 * (v - prop) / prop
                line = f"| {cells[0]} | {fmt(v)} | {fmt(ch, 1)}% |"
            elif table == "secondary" and "[X]" in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                model = "proposed" if cells[0] == "Proposed" else best_medium
                ms = ["avg_travel_s", "avg_queue", "throughput", "stops_per_veh",
                      "co2_kg", "spillback_frac", "offset_error_s"]
                vals = [mean(ev, model, "medium", m) for m in ms]
                line = "| " + " | ".join([cells[0]] + [fmt(v) for v in vals]) + " |"
        elif not line.startswith("|"):
            table = None

        line = line.replace("[RESULT: X%]", fmt(improvement, 1) + "%")
        line = line.replace("[RESULT: Y%]", fmt(offset_gain, 1) + "%")
        line = line.replace(
            "[RESULT: one paragraph interpreting Table 1, including the statistically significant reductions from results/tables/welch_tests.csv.]",
            f"The proposed controller attains {fmt(prop_medium)} s average waiting time under medium "
            f"demand, an improvement of {fmt(improvement, 1)}% over the strongest baseline "
            f"({best_medium}). Welch tests on episode-level samples are reported in "
            "`results/tables/welch_tests.csv`.")
        out.append(line)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    remaining = [l for l in out if "[RESULT:" in l or "[X]" in l]
    print(f"Wrote {args.output}; improvement {fmt(improvement, 1)}%, offset gain {fmt(offset_gain, 1)}%")
    print(f"Remaining narrative placeholders: {len(remaining)} (fill these manually)")


if __name__ == "__main__":
    main()
