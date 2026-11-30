"""Recompute sensitivity statistics from released artifacts for the Round-2 revision."""
from __future__ import annotations

import math
from pathlib import Path

import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
e = pd.read_csv(ROOT / "results/eval.csv")
w = pd.read_csv(ROOT / "results/tables/welch_tests.csv")

print("=== 16-comparison Bonferroni (all scenarios x 4 baselines) ===")
w16 = w.copy()
w16["adj16"] = (w16.p_value * 16).clip(upper=1.0)
for scen in ["low", "medium", "high", "surge"]:
    for comp in ["webster", "actuated", "max_pressure", "idqn"]:
        r = w16[(w16.scenario == scen) & (w16.comparator == comp)].iloc[0]
        print(f"  {scen:7s} {comp:13s} raw={r.p_value:.4f} adj16={r.adj16:.4f}")

print("\n=== Primary family (8): Welch df, leave-one-out p, ddof=1 CI, Hedges g ===")
rows = []
for scen in ["medium", "surge"]:
    a = e[(e.model == "proposed") & (e.scenario == scen)].avg_wait_s.values
    for comp in ["webster", "actuated", "max_pressure", "idqn"]:
        b = e[(e.model == comp) & (e.scenario == scen)].avg_wait_s.values
        diff = b.mean() - a.mean()
        va0, vb0 = a.var(ddof=0) / 3, b.var(ddof=0) / 3
        df = (va0 + vb0) ** 2 / (va0**2 / 2 + vb0**2 / 2)
        p = stats.ttest_ind(a, b, equal_var=False).pvalue
        # leave-one-evaluation-seed-out: drop seed k from both groups
        loo = []
        for k in range(3):
            aa = [a[i] for i in range(3) if i != k]
            bb = [b[i] for i in range(3) if i != k]
            loo.append(stats.ttest_ind(aa, bb, equal_var=False).pvalue)
        # ddof=1 CI with Welch t critical
        va1, vb1 = a.var(ddof=1) / 3, b.var(ddof=1) / 3
        se1 = math.sqrt(va1 + vb1)
        df1 = (va1 + vb1) ** 2 / (va1**2 / 2 + vb1**2 / 2)
        t1 = stats.t.ppf(0.975, df1)
        ci1 = (diff - t1 * se1, diff + t1 * se1)
        sp = math.sqrt(((2 * a.var(ddof=1)) + (2 * b.var(ddof=1))) / 4)
        g = diff / sp * (1 - 3 / (4 * 6 - 9))  # Hedges small-sample correction
        rows.append((scen, comp, diff, df, p, min(p * 8, 1), min(p * 16, 1),
                     min(loo), max(loo), ci1, g))
        print(f"  {scen:7s} {comp:13s} df={df:5.2f} p={p:.4f} adj8={min(p*8,1):.3f} "
              f"adj16={min(p*16,1):.3f} LOO=[{min(loo):.3f},{max(loo):.3f}] "
              f"CI1=[{ci1[0]:.2f},{ci1[1]:.2f}] g={g:.2f}")

print("\nExact two-sided permutation floor for 3v3:", 2 / math.comb(6, 3))
