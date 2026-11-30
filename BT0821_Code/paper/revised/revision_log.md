# Revision Log — Round 1 → draft_v2.md

## Mode and authority limitation

| Field | Value |
|---|---|
| Revision mode | Phase 6 revision, round 1 — **full re-emission** |
| Reason for full re-emission | The strict patch inputs were **not supplied** to this run: no anchored block manifest, no claim-surface manifest, no author-adjudication sidecar, no caller-computed raw artifact hashes, and no `author_decision_digest`. A hash-bound `#390` schema patch cannot be emitted or verified without these bindings. |
| Consequence | A complete, clearly labelled revised manuscript (`draft_v2.md`) was produced instead of `revision_patch_round1.json`. `ars_apply_revision_patch.py` was **not** run. Post-apply facts (new block IDs, `change_block_ids`, `word_count_delta`) do not exist for this round. |
| Claim-Strength Ladder (#569) handling | No registered claim surface was supplied, so no registered move exists. All hedges and non-significance caveats were preserved; writing was strengthened (active voice, result-first syntax, explicit bounds) without strengthening claims. No "associated with → causes" upgrade was made. |
| Patch-manifest note | No `<!--ref:slug-->` / `<!--anchor:-->` layers were fabricated: no corpus context or locator bindings were supplied. The manuscript's native pandoc `@key` form is retained. |
| Bibliography | Original `references.bib` unchanged. Proposed sidecar `references_v2.bib` adds exactly two keys required by R9 (`wei2019presslight`, `li2020fairness`); `draft_v2.md` frontmatter points to the sidecar. |
| Data integrity | No experiment data file was modified; no new experiment was fabricated. Derived statistics (Table C) are recomputed from the released per-seed means/SDs and labelled as such. |

## Item tracking table

Disposition values: `addressed` / `partially addressed` / `declined` / `unresolved` (a sub-requirement that needs data not available in this round).

| # | Item | Source | Severity / obligation | Disposition | Exact location in draft_v2.md | Short note |
|---|---|---|---|---|---|---|
| 1 | R1 | EIC/R1/R3/DA | critical / must_fix | addressed | §5.4, §6.3, Table F, abstract | Demo numbers verified against `coordination.csv`; tabulated; single-seed status stated; reproduction SHA-256 quoted. C1 already resolved upstream. |
| 2 | R2 | R1/EIC/DA | major / must_fix | partially addressed | §5.3, Table C, §6.1, §7, §8, abstract | Declared unit, pre-specified 8-comparison family, Bonferroni-adjusted p, effect sizes and 95% CIs added. Pseudoreplication requires retraining → unresolved sub-item U-R2. |
| 3 | R3 | EIC/R2/R1/DA | major / must_fix | addressed | §1, §2.3, §6.2, §7, §8, abstract | Reframed as MA2C-style lightweight integration; A4 direction corrected; coordination bounded to measured diagnostics. |
| 4 | R4 | EIC/R1/R3/DA | major / must_fix | addressed | §6.1, Table 2 | Named per-metric best comparator row; "lowest spillback" claim removed (IDQN 0.25). |
| 5 | R5 | EIC/R1/DA | major / must_fix | partially addressed | abstract, §6.1, §5.4 Table D, §7, §8 | 18% surge gain qualified as non-significant vs nominal-demand Webster. Surge-aware Webster run does not exist → U-R5. |
| 6 | R6 | EIC/R1/R2 | major / must_fix | addressed | §3.2, §4.2, §5.1, §5.4 Table D | Algorithm 1, observation convention, demand calibration and full protocol inline; structured deviation table with inference consequences added. |
| 7 | R7 | R2/R3 | major / must_fix | addressed | §3.4, Table A, §5.4 Table D | S_i formula/range, weight rationale, lane-level fairness proxy, θ=0.6 vs 0.9 reconciliation, training-time neighbour-penalty channel. |
| 8 | R8 | R3/DA | major / must_fix | addressed | §3.1, §7, abstract, §8 | Motor-vehicle-only scope; excluded users and affected mechanisms named. |
| 9 | R9 | R2 | major / must_fix | addressed | §1, §2.2, §2.3, `references_v2.bib` | Priority claim dropped; PressLight and Li et al. added; MA2C described accurately; gap bounded. |
| 10 | R10 | R1 | major / must_fix | partially addressed | §4.3 Table B, §5.4 Table D, §6.2, §7, §8 | IDQN settings documented; censoring disclosure added. Counts and ≥2 ablation seeds need new runs → U-R10a, U-R10b. |
| 11 | S1 | R3 | major / should_fix | partially addressed | §3.2 Table A, §7, Acknowledged Limitations | Source mapping, 5 s cadence, local-only fallback added. Latency/loss study not run → U-S1. |
| 12 | S2 | R3 | minor / should_fix | partially addressed | §7 "Emissions and throughput", Acknowledged Limitations | CO2 per vehicle added; per-vehicle-km not measurable → U-S2. |
| 13 | S3 | R3 | minor / should_fix | addressed | §3.2 Table A | Detector-to-observation mapping and simulation-only labels added. |
| 14 | S4 | EIC | minor / should_fix | addressed | §1, §8, abstract | "Scaled systematic study" wording; IDQN-at-surge claim qualified with p=0.54. |
| 15 | S5 | EIC | minor / should_fix | addressed | §6.2 Table E | Per-scenario ablation table added; medium percentages checkable. |
| 16 | S6 | R2 | minor / should_fix | addressed | §3.1 | Objective direction fixed (maximise return of negative penalties). |
| 17 | S7 | R2/DA | minor / should_fix | addressed | §1, §4.1, §8 | Parameter count vs training cost; per-step compute scales with N. |
| 18 | S8 | DA | minor / consider | addressed | §7 "Demand-dependent hybrid policy", §8 | Adopted as an explicitly unevaluated alternative path, not a new result. |
| 19 | IL-MINOR-1 | integrity round 3 | MINOR / must-fix at 4.5 | addressed | §1 paragraph 2, §2.2 | Mnih rebound to general DQN/RL clause; traffic-signal clause carried by Wiering/El-Tantawy. |
| 20 | IL-MINOR-2 | integrity round 3 | MINOR / must-fix at 4.5 | addressed | §2.1, §5.2 | Varaiya pressure defined by queue counts; occupancy qualified as this paper's detector-level proxy. |
| 21 | DA-CRITICAL C1 | Devil's Advocate | CRITICAL / validated | addressed | §5.4, §6.3 Table F, `review/revision_response.md` | Resume bug fixed upstream; artifact rebuilt and byte-identical on re-run; manuscript numbers confirmed unchanged and tabulated. |

## Unresolved sub-requirements (need data not present in this round)

| ID | Requirement | Why unresolved | Manuscript disposition |
|---|---|---|---|
| U-R2 | Re-analysis with training seed as independent unit | Only two training seeds exist (proposed, IDQN); none for baselines/ablations; requires retraining | Acknowledged Limitations; "pending" in §7 and §8 |
| U-R5 | Surge-aware Webster fixed-time arm | No such run exists; not fabricated | Claim narrowed; Acknowledged Limitations; future work |
| U-R10a | Generated / arrived / unresolved vehicle counts and censoring-robust waiting-time check | Counts were not retained in released artifacts | §7 disclosure; Acknowledged Limitations |
| U-R10b | ≥2 training seeds for ablations | Ablations were run with one seed; new runs required | §6.2 and §5.4 Table D disclosure; Acknowledged Limitations |
| U-S1 | Neighbour-message latency/loss sensitivity | No experiment run | §7 disclosure; Acknowledged Limitations |
| U-S2 | CO2 per vehicle-km | Trip distances not recorded in released artifacts | §7 disclosure; Acknowledged Limitations |
| U-1 (integrity) | Saved execution log with captured exit code for the main 2x2 run; targeted tests for reward/blending/Double-DQN target/Welch pipeline | **Resolved before revision**: fresh main run exit 0 with byte-identical `eval.csv`/`means.csv`/`welch_tests.csv`, and 3/3 targeted component tests passed (exit 0); evidence in `paper/pipeline/run_logs/manifest.md` | Status corrected in draft_v2.md Acknowledged Limitations and in this log; not an unresolved item |

## Totals

- 21 items: **16 addressed**, **5 partially addressed**, **0 declined**.
- 7 unresolved sub-requirements explicitly recorded in the manuscript's Acknowledged Limitations / pending-work subsection.
- No claim was strengthened beyond the evidence; all non-significance caveats, the "integration, not novel algorithm" framing, the AI-assistance disclosure and the limitations section are retained.
