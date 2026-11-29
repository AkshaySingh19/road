# Saved run logs and U-1 evidence

## Stage 2.5 round-3 evidence
- `tests/test_basic.py` — exit code 0, 5/5 PASS (`tests_basic.log`)
- `coordination_demo.py --episodes 6 --results results_pair` — exit code 0, clean (`coordination_demo.log`)
- 3x3 / 1x5 network generation and smoke test — exit code 0, obs_dim 47 for both (`network_smoke.log`)
- `results_pair/coordination.csv` SHA-256 after re-execution: `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`
- Both demo weight files store `steps=1342`

## U-1 evidence (option 1, supplied after round 3)
- `tests/test_method_components.py` — exit code 0, 3/3 PASS (`targeted_components.log`):
  1. composite reward formula and neighbour λ-blending recomputed against `env._reward()`;
  2. Double-DQN target-network separation and periodic hard update;
  3. all 36 Welch comparisons recomputed from `results/eval.csv` and matched to `results/tables/welch_tests.csv`.
- Fresh, non-resumed execution of the main experiment:
  `python run_experiments.py --net grid2x2 --episodes 40 --episode-len 900 --warmup 90 --seeds 0 1 --eval-seeds 101 102 103 --results results_repro`
  — exit code 0, `ALL DONE` (`main_rerun.log`), followed by `python analyze.py --results results_repro` to regenerate derived tables.
- Reproducibility comparison (published `results/` vs fresh `results_repro/`):
  - `eval.csv` — byte-identical, SHA-256 `b7d4fb2fb882…` for both
  - `tables/means.csv` — byte-identical, SHA-256 `33474a8fd0f1…` for both
  - `tables/welch_tests.csv` — byte-identical, SHA-256 `5c79bf3dcb6d…` for both
  - `train.csv` — same 360 rows and same metrics; only floating-point loss/metric text formatting differs (no value changes in the published evaluation tables)

## Limits retained
- No full static code audit; targeted tests cover the four components named in U-1, not every line of the simulation/analysis code.
- Exit codes are recorded both in the log files and here; the main rerun log ends with `EXIT_CODE=0`.
- Mode 4 (shortcut reliance) remains a flag-only SUSPECTED item for Stage 4.5.
