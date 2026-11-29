# Work Summary — BT0821 Traffic Signal Research Paper

## 1. Starting point
- Read the MTE progress report (`BT0821_Progess_Report.pdf`) and the existing code in `Project 1` / `BT0821_Code`.
- Only 4 of ~11 described code files existed. Installed SUMO (`eclipse-sumo`, `sumolib`, `libsumo`).
- Goal: finish the code, run experiments, write the paper, review and verify it.

## 2. Code built
- `networks.py` — netgenerate 2x2, 3x3, 1x5 corridor, 2-signal pair; Poisson demand with directional ratio and surge.
- `dqn.py` — shared Double DQN in NumPy (2x128 ReLU, Adam, Huber, hard target update).
- `train.py` / `evaluate.py` — proposed controller, IDQN, ablations A1–A5, Webster / actuated / Max Pressure baselines.
- `run_experiments.py` — resumable, time-budgeted pipeline.
- `analyze.py` — tables, Welch tests, figures.
- `coordination_demo.py` — linked vs unlinked two-signal demo, phase timeline.
- `tests/test_basic.py` (5 checks), `tests/test_method_components.py` (3 targeted checks), `requirements.txt`, `run_all.ps1`.
- Fixed a resume bug in `train.py`: a resumed call used to overwrite trained weights with fresh untrained agents; weights are now saved only when new episodes were trained.

## 3. Experiments
- Full scaled run: 2x2 grid, 900 s episodes, 90 s warm-up, 40 training episodes, 10 models, 4 scenarios, 3 evaluation seeds (`ALL DONE`).
- 5/5 basic checks and 3/3 component checks pass.
- Main results (waiting time, s): proposed 31.83 / 46.78 / 79.16 / 61.57 at low / medium / high / surge.
- Proposed wins at medium and surge; at low demand Max Pressure is better; at high demand Webster, A4 and IDQN are as good or better.
- Significant vs actuated at medium (p=0.0079), high (p=0.0008), surge (p=0.024); vs IDQN at medium (p=0.025). Differences vs Webster/Max Pressure are non-significant.
- Two-signal demo: linked controller 8.62 s offset error vs 9.80 s (12% lower), throughput 516 vs 503, spillback 0.00 vs 0.15, waiting 34.82 vs 32.92 s. Artifact is byte-stable across reruns (SHA-256 `33CA5521…`).

## 4. Paper
- `paper/draft.md` → `paper/draft_filled.md` → `main.tex`, `draft.html`, `draft.pdf` (10 pages).
- `paper/references.bib` — 13 references, all verified against primary sources.
- `paper/deep_research_report.md` — literature landscape, research gap, claim–evidence map, writing roadmap.
- `paper/PAPER_PLAN.md` — roadmap and required deviations.

## 5. Review (Stage 3)
- Five role-separated reviewers ran independently: Journal-Fit, Methodology, Domain, Perspective, Devil's Advocate.
- All four scoring seats recommended **Major Revision**; the Devil's Advocate filed one CRITICAL issue (demo artifact contradiction).
- `paper/review/phase2_editorial_package.md` — decision, consensus analysis, 10 required + 8 suggested revisions.
- `paper/review/author_letter.md` — passed `check_author_letter.py`.
- CRITICAL C1 resolved: root cause was the resume-overwrite bug; artifact and figure fixed, demo made deterministic; `paper/review/revision_response.md` documents it.

## 6. Academic pipeline / integrity (Stage 2.5)
- Pipeline state: `paper/pipeline/state.json` (run id `ars-bt0821-20261130`).
- Integrity round 1: FAIL — 15 issues (3 wrong reference author lists, unsupported "first" claim, direction error, etc.).
- Round 2: FAIL — 3 residual issues (SUMO author list, §7 sample-unit description, Mnih citation binding).
- Round 3: **binary PASS** — 0 serious/medium issues; 13/13 references verified, 18/18 citation contexts checked, all numeric tables and Welch tests reconciled. Two MINOR citation items remain for Stage 4.5.
- U-1 (Mode 1, implementation-bug evidence) resolved with saved logs: fresh main run (`results_repro/`, exit 0, `ALL DONE`), byte-identical `eval.csv` / `means.csv` / `welch_tests.csv`, and 3/3 targeted component tests.
- Evidence index: `paper/pipeline/run_logs/manifest.md`.

## 7. Current state / next step
- Pipeline is stopped at the **Stage 2.5 MANDATORY checkpoint**: U-1 evidence is supplied and awaits explicit user acknowledgement before Stage 4.
- Next: acknowledge the checkpoint, then Stage 4 (full revision mode) addresses the 9 outstanding required roadmap items and the 2 MINOR citation items; then Stage 3' re-review → Stage 4.5 final integrity → Stage 5 finalize → Stage 6 process summary.
- All source, result and paper files were synced to `Project 1`.
