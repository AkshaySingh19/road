# Response to Review — CRITICAL C1 (two-signal demo artifact)

**Finding (Round 1):** §6.3 and the abstract reported demo values that did not match the released `results_pair/coordination.csv`: the paper claimed spillback 0.00 vs 0.15, waiting 34.82 s vs 32.92 s, throughput 516 vs 503 and offset 8.62 s vs 9.80 s, while the artifact at review time contained different values.

**Root cause found:** a resume bug in `train.py`. `train_model()` re-saved freshly initialized agents at the end of every call, even when all training episodes had already been completed in an earlier call and were skipped. Each resumed invocation of `coordination_demo.py` therefore overwrote the trained weights with untrained networks (saved step count 0), and the subsequent evaluation produced different numbers. The review panel also re-ran the demo, which triggered the same overwrite.

**Fixes applied:**
1. `train.py`: weights are now written only when the call actually trained at least one new episode, or when no weight file exists. A fully resumed run can no longer destroy a trained policy.
2. `coordination_demo.py`: the phase-timeline array is transposed from `[agent, time]` to `[time, agent]`, so the figure has a real seconds axis (0–240 s) and legible alternating-green traces; per-signal timeline data are saved as `results_pair/timeline_*.csv`.
3. `paper/draft.md`: §5.4 now states the exact demo protocol and seeds (six 600 s episodes, 60 s warm-up, training seed 0, evaluation seed 201, learning start 100, target update 50); §6.3 states that the published values come from the released artifact and are reproducible.

**Verification:** after rebuilding `results_pair/` from scratch, two consecutive runs of `python coordination_demo.py --episodes 6 --results results_pair` produced byte-identical `coordination.csv` files (SHA-256 `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`) and trained weights with 1,342 learning steps. The artifact now matches the manuscript exactly:

| Quantity | Proposed | A4 (λ=0) | Manuscript |
|---|---|---|---|
| Waiting time (s) | 34.8236 | 32.9165 | 34.82 vs 32.92 |
| Throughput (vehicles) | 516 | 503 | 516 vs 503 |
| Spillback fraction | 0.0000 | 0.1468 | 0.00 vs 0.15 |
| Offset error (s) | 8.6234 | 9.8006 | 8.62 vs 9.80 |

**Status:** CRITICAL C1 resolved. The manuscript's demo numbers required no correction; the artifact and pipeline were corrected so the numbers are stable and auditable. The Round 1 editorial package is retained unchanged as the historical record; this note is the author response for re-review.
