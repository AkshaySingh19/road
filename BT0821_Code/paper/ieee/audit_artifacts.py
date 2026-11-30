"""Audit the manuscript's reported numbers against the released CSV artifacts."""
from __future__ import annotations

import math
from pathlib import Path

import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]  # BT0821_Code

means = pd.read_csv(ROOT / "results/tables/means.csv")
eval_ = pd.read_csv(ROOT / "results/eval.csv")
welch = pd.read_csv(ROOT / "results/tables/welch_tests.csv")
coord = pd.read_csv(ROOT / "results_pair/coordination.csv")
train = pd.read_csv(ROOT / "results/train.csv")

print("=== Table 1: mean waiting time by scenario (s/vehicle) ===")
paper_t1 = {
    "proposed": [31.83, 46.78, 79.16, 61.57],
    "webster": [31.30, 47.50, 78.76, 75.09],
    "actuated": [37.08, 65.72, 105.44, 94.39],
    "max_pressure": [28.62, 47.99, 77.03, 71.13],
    "idqn": [35.76, 55.81, 76.88, 67.62],
}
for model, vals in paper_t1.items():
    got = [means[(means.scenario == s) & (means.model == m)].avg_wait_s.iloc[0]
           for s, m in zip(["low", "medium", "high", "surge"], [model] * 4)]
    flag = "OK" if all(abs(a - b) < 0.02 for a, b in zip(got, vals)) else "MISMATCH"
    print(f"  {model:14s} artifact={[round(x,2) for x in got]} paper={vals} -> {flag}")

print("\n=== Table C: recomputed from per-seed eval.csv ===")
paper_c = {
    ("medium", "webster"): (0.72, 0.16, 0.8848, 1.000),
    ("medium", "actuated"): (18.93, 8.03, 0.0079, 0.063),
    ("medium", "max_pressure"): (1.21, 0.45, 0.6925, 1.000),
    ("medium", "idqn"): (9.03, 4.59, 0.0245, 0.196),
    ("surge", "webster"): (13.52, 1.23, 0.2862, 1.000),
    ("surge", "actuated"): (32.82, 3.68, 0.0243, 0.195),
    ("surge", "max_pressure"): (9.56, 1.32, 0.3124, 1.000),
    ("surge", "idqn"): (6.05, 0.67, 0.5430, 1.000),
}
prop = eval_[(eval_.model == "proposed") & (eval_.scenario.isin(["medium", "surge"]))]
for (scen, comp), (pr, pd_, pp, padj) in paper_c.items():
    a = prop[prop.scenario == scen].avg_wait_s.values
    b = eval_[(eval_.model == comp) & (eval_.scenario == scen)].avg_wait_s.values
    diff = b.mean() - a.mean()
    sd0_a, sd0_b = a.std(ddof=0), b.std(ddof=0)
    va, vb = sd0_a**2 / len(a), sd0_b**2 / len(b)
    se = math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    tcrit = stats.t.ppf(0.975, df)
    ci = (diff - tcrit * se, diff + tcrit * se)  # ddof=0 SDs + Welch t critical
    d = diff / math.sqrt((sd0_a**2 + sd0_b**2) / 2)
    p = stats.ttest_ind(a, b, equal_var=False).pvalue
    adj = min(p * 8, 1.0)
    ok = (abs(diff - pr) < 0.02 and abs(d - pd_) < 0.02 and abs(p - pp) < 0.001
          and abs(adj - padj) < 0.002)
    print(f"  {scen:7s} vs {comp:13s} red={diff:6.2f} CI=[{ci[0]:6.2f},{ci[1]:6.2f}] "
          f"d={d:5.2f} p={p:.4f} adj={adj:.3f} -> {'OK' if ok else 'CHECK'}")

print("\n=== Table 3 + E: pooled and per-scenario ablations ===")
pooled = {"proposed": 54.83, "A1_no_neighbors": 67.55, "A2_no_spillback": 59.10,
          "A3_no_fairness": 59.20, "A4_lambda0": 53.55, "A5_single_demand": 53.69}
for m, v in pooled.items():
    got = means[means.model == m].avg_wait_s.mean()
    print(f"  {m:18s} artifact_pooled={got:6.2f} paper={v} -> {'OK' if abs(got-v)<0.02 else 'CHECK'}")

print("\n=== Table F: two-signal demo ===")
for _, row in coord.iterrows():
    print(f"  {row['model']:12s} wait={row.avg_wait_s:.2f} throughput={int(row.throughput)} "
          f"spillback={row.spillback_frac:.2f} offset={row.offset_error_s:.2f}")

print("\n=== Experiment units (per manuscript claims) ===")
print("  eval seeds per model/scenario:", sorted(eval_.seed.unique().tolist()))
print("  training seeds present:", sorted(train.seed.unique().tolist()) if "seed" in train.columns else "no seed column")
print("  train rows per model:", train.model.value_counts().to_dict())
print("\n=== Published Welch table vs paper p-values ===")
for scen in ["low", "medium", "high", "surge"]:
    for comp in ["webster", "actuated", "max_pressure", "idqn"]:
        r = welch[(welch.scenario == scen) & (welch.comparator == comp)]
        if not r.empty:
            print(f"  {scen:7s} {comp:13s} improvement_pct={r.improvement_pct.iloc[0]:7.2f} p={r.p_value.iloc[0]:.4f}")
