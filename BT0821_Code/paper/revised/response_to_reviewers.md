# Response to Reviewers — Round 1 Revision (draft_v2.md)

**Scope note.** All 10 required items (R1–R10), 8 suggested items (S1–S8), the two integrity MINOR items (IL-MINOR-1, IL-MINOR-2) and the adjudicated Devil's Advocate CRITICAL (C1) are answered below. No experiment data file was modified and no new experiment was fabricated. Where a required item needs data that does not exist, the claim was narrowed and the gap was recorded in the manuscript's *Acknowledged Limitations and pending work* subsection and in `revision_log.md`.

**Revision mode note.** Strict patch inputs (block manifest, claim-surface manifest, author-adjudication sidecar, artifact hashes) were not supplied. A clearly labelled full-re-emission revision was produced instead of a schema patch; `ars_apply_revision_patch.py` was not run. See `revision_log.md`.

---

## Required revisions

### R1 — Reconcile §6.3 and the abstract with the released demo artifact
- **What changed:** The demo values were checked cell-by-cell against `results_pair/coordination.csv` and are now presented in a dedicated Table F (waiting 34.82 vs 32.92 s; throughput 516 vs 503; spillback 0.00 vs 0.15; offset 8.62 vs 9.80 s). The wording "eliminates spillback" was narrowed to "records no measured spillback", and the demo is explicitly labelled a single-seed existence demonstration. The artifact's SHA-256 and reproduction command are quoted.
- **Where:** §6.3 and Table F; §5.4 (seed/run disclosure); abstract.
- **Status:** **addressed.** The underlying artifact/pipeline defect is the already-resolved C1 below; no numeric correction to the manuscript was needed.

### R2 — Inference: independent unit, primary family, adjusted p, effect sizes, CIs
- **What changed:** Declared the evaluation seed (n=3, seeds 101/102/103) as the unit actually analysed and flagged it as pseudoreplication relative to the training-run unit. Pre-specified a primary family of eight comparisons (proposed vs four baselines at medium and surge), applied Bonferroni adjustment, and added a recomputed Table C with mean reductions, 95% CIs, Cohen's d, raw and adjusted p. All other comparisons (other regimes, ablations, secondary metrics) are labelled exploratory. The headline conclusion is now explicit: **none of the eight primary comparisons remains significant at 0.05** (smallest adjusted p = 0.063). Effect sizes are flagged as unstable at n=3.
- **Where:** §5.3, Table C; §6.1 interpretation; §7 inferential limitations; §8; abstract.
- **Status:** **partially addressed.** The re-analysis is complete to the limit of the released data; a training-seed-level re-analysis requires retraining and is marked unresolved/pending.

### R3 — Contribution framing, A4 direction, coordination claim
- **What changed:** Contributions 1–3 now explicitly describe neighbour state, one-hop uniformly weighted neighbour blending and shared parameters/Double DQN as established components; the blending term is identified as the one-hop restricted case of MA2C's spatially discounted reward. The paper states "integration of established components, not a new learning algorithm". The A4 direction is correct (λ=0 *reduces* waiting time by 1.0% under medium demand). "Coordinated behaviour" claims were bounded to the measured diagnostics (offset error, spillback) and to point-estimate, scenario-specific ablation changes.
- **Where:** §1 contributions; §2.3 research gap; §6.2; §7; §8; abstract.
- **Status:** **addressed.**

### R4 — Table 2 "Best baseline" row and "lowest spillback" wording
- **What changed:** The third row of Table 2 now names the best *comparator* per metric (Max Pressure travel time 155.25 s and throughput 959.00; IDQN queue 5.25 and spillback 0.25; actuated stops 2.63; Webster CO2 297.10 and offset 8.89), with a caption noting it is not a claim about the proposed controller. The text states that IDQN, not the proposed controller, has the lowest spillback among the listed controllers.
- **Where:** §6.1, Table 2 and its caption/prose.
- **Status:** **addressed.**

### R5 — Surge-aware Webster arm or qualified 18% headline
- **What changed:** No surge-aware Webster run exists, so none was invented. The 18.0% surge advantage is retained only as a qualified, non-significant comparison (p=0.29) against a plan that is nominal-demand by design; the abstract, §6.1, §7 deviation table and §8 all carry that qualification. A surge-aware fixed-time comparator is listed as pending work.
- **Where:** abstract; §6.1; §5.4 Table D; §7 Acknowledged Limitations; §8 Future Work.
- **Status:** **partially addressed — new-run sub-item unresolved (pending).**

### R6 — Self-contained manuscript and deviation table
- **What changed:** Algorithm 1 is present in §4.2 with a caption and full pseudocode. The observation convention is defined in §3.2 (including dimension arithmetic 2+1+16+8+4×5=47 and Table A), demand recalibration is inline in §5.1, and the full protocol is inline in §5.4. Added Table D mapping eight protocol deviations to their inferential consequences.
- **Where:** §3.2, §4.2, §5.1, §5.4 Table D.
- **Status:** **addressed.**

### R7 — Full reward specification
- **What changed:** Added an explicit formula and [0,1] range for S_i (moving-to-halted transitions normalised by incoming-lane storage capacity); stated the [0,1]/[0,0.5] ranges of the other terms; gave a weight-scale rationale and disclosed that no weight-sensitivity sweep was run; defined F_i as a lane-level detector proxy for approach-level equity and stated that a movement-level fairness measure was not evaluated; reconciled θ=0.6 (training penalty) with 0.9 (severe-spillback diagnostic) as different quantities by design; stated that neighbour penalties are available to the trainer but not at execution.
- **Where:** §3.4 and §3.4 Table A; §5.4 Table D.
- **Status:** **addressed.**

### R8 — Motor-vehicle scope
- **What changed:** §3.1 states that the return is a surrogate for motor-vehicle delay only. §7 names pedestrians, cyclists, transit riders, emergency vehicles and freight as excluded users and describes the mechanisms (crossing phase timing, absent transit/emergency priority) by which phase and offset choices affect them. Abstract and §8 are bounded accordingly.
- **Where:** §3.1; §7 "Stakeholder scope"; abstract; §8.
- **Status:** **addressed.**

### R9 — Literature priority and gap
- **What changed:** Removed any "first" priority claim; the DQN citation now attaches only to the general architecture and the single-intersection clause is carried by Wiering and El-Tantawy (also closes IL-MINOR-1). Added PressLight [@wei2019presslight] and Li et al. [@li2020fairness] to §2.2/§2.3 and to the gap argument. MA2C is described accurately (policy fingerprints, spatially discounted neighbour/global reward with α=0.75, Monaco and 5x5 results). The gap is explicitly bounded to the enumerated set with no absolute-priority language.
- **Where:** §1; §2.1–§2.3; `references_v2.bib` (two added keys; original `references.bib` untouched).
- **Status:** **addressed.**

### R10 — Censoring counts, IDQN documentation, ≥2 ablation seeds
- **What changed:** Added Table B documenting every learned controller's settings and stating that no separate IDQN tuning budget was recorded. §7 states that waiting time is computed from completed trips only, that generated/arrived/unresolved counts were not retained, and that a censoring-robust sensitivity check could not be performed; ablation one-seed status is disclosed in §6.2 and §5.4 Table D. All are listed as pending work.
- **Where:** §4.3 Table B; §5.4 Table D; §6.2; §7 "Protocol and reproducibility" and Acknowledged Limitations; §8 Future Work.
- **Status:** **partially addressed.** Censoring counts and ≥2 ablation seeds require new runs and are marked unresolved/pending.

---

## Suggested revisions

### S1 — Sensing/communication mapping, cadence, latency/loss sensitivity
- **What changed:** Table A maps every field to an assumed source and marks simulator-only quantities; cadence is stated as 5 s; A1 is identified as the local-only fallback. §7 states that no latency/loss study was run.
- **Where:** §3.2 Table A; §7 "Sensing and communication" and Acknowledged Limitations.
- **Status:** **partially addressed** (sensitivity study not run; not fabricated).

### S2 — CO2 per vehicle / per vehicle-km
- **What changed:** Reported medium-demand CO2 per vehicle (proposed ≈0.309 kg/veh; Webster ≈0.318 kg/veh) with the caveat that raw totals scale with throughput. Per-vehicle-kilometre values were not added because trip distances are not recorded.
- **Where:** §7 "Emissions and throughput"; Acknowledged Limitations.
- **Status:** **partially addressed** (per-vehicle-km unavailable).

### S3 — Detector-to-observation mapping, simulation-only labels
- **What changed:** Table A provides the mapping and labels simulated/simulator-state quantities explicitly, including the location of outgoing-lane occupancy measurement.
- **Where:** §3.2 Table A.
- **Status:** **addressed.**

### S4 — "Scaled systematic study" wording; qualify §8 IDQN-at-surge
- **What changed:** Study is described as a scaled systematic study; §8 now reports the medium-demand IDQN result with raw and adjusted p and explicitly says the surge IDQN comparison (p=0.54) is not significant and the medium result is not extended to surge.
- **Where:** §1 contribution 4; §8; abstract.
- **Status:** **addressed.**

### S5 — Per-scenario ablation table
- **What changed:** Added Table E with all four scenarios plus pooled values for every variant, and made the medium-demand percentages checkable from those values.
- **Where:** §6.2 Table E.
- **Status:** **addressed.**

### S6 — Objective direction
- **What changed:** §3.1 now defines J as the discounted return to be maximised and explains that maximising a return of negative penalties is equivalent to minimising the surrogate delay.
- **Where:** §3.1.
- **Status:** **addressed.**

### S7 — Parameter count vs training cost
- **What changed:** §8 states that the parameter count, not training cost, is independent of network size and that per-step inference and rollout computation still scale with N; §1 and §4.1 are consistent.
- **Where:** §1 contribution 3; §4.1; §8.
- **Status:** **addressed.**

### S8 — Demand-dependent hybrid policy
- **What changed:** §7 discusses a hybrid (Max Pressure at low, proposed at medium/surge, λ=0 at high) as a plausible but unevaluated alternative path, with an explicit statement that no improvement is claimed. Added to future work.
- **Where:** §7 "Demand-dependent hybrid policy"; §8.
- **Status:** **addressed** (adopted as discussion, not evaluated).

---

## Integrity MINOR items (round-3 report)

### IL-MINOR-1 — Mnih citation bound to "single intersections"
- **What changed:** The §1 sentence now binds [@mnih2015] to a general RL/DQN-success clause and attributes the traffic-signal clause to [@wiering2000; @eltantawy2013]. No fabricated traffic-signal claim is attributed to Mnih.
- **Where:** §1 paragraph 2; §2.2.
- **Status:** **addressed.**

### IL-MINOR-2 — Varaiya "occupancy" wording
- **What changed:** §2.1 now states that Varaiya defines pressure from queue counts × turn ratios × saturation flow and that occupancy is this paper's detector-level proxy; §5.2 repeats the proxy qualification for the Max Pressure baseline.
- **Where:** §2.1; §5.2.
- **Status:** **addressed.**

---

## Devil's Advocate CRITICAL

### DA-CRITICAL C1 — demo artifact/claim contradiction
- **Finding:** The Round-1 editorial package recorded that §6.3 disagreed with the released artifact on spillback, waiting time, offset and throughput.
- **Root cause and fix (already completed before this revision, described here for the record):** A resume bug in `train.py` re-saved freshly initialised agents on fully resumed calls, so re-running `coordination_demo.py` overwrote trained weights with untrained networks. `train.py` now writes weights only when at least one new episode was trained or no weight file exists; `coordination_demo.py` now transposes the phase-timeline array to `[time, agent]` and saves `results_pair/timeline_*.csv`. The published demo numbers were therefore correct and the artifact/pipeline were corrected instead.
- **Verification:** Rebuilding `results_pair/` and running the demo twice produced byte-identical `coordination.csv` (SHA-256 `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`) with 1,342 learning steps; the round-3 integrity verification independently confirmed all four quantities and the SHA-256. This revision adds Table F and the reproduction statement so the reconciliation is visible in the manuscript itself.
- **Where:** §5.4; §6.3 Table F; `review/revision_response.md` (historical author response).
- **Status:** **addressed / resolved** (no further manuscript numeric change required).

---

## Summary

| Status | Count | Items |
|---|---|---|
| Addressed | 16 | R1, R3, R4, R6, R7, R8, R9, S3, S4, S5, S6, S7, S8, IL-MINOR-1, IL-MINOR-2, DA-CRITICAL C1 |
| Partially addressed | 5 | R2, R5, R10, S1, S2 |
| Declined | 0 | — |
| Unresolved sub-requirements pending new data | 6 | surge-aware Webster arm; training-seed re-analysis; ≥2 ablation seeds; censoring counts; neighbour-message latency/loss study; per-vehicle-km emissions. Integrity U-1 is resolved (fresh main run, byte-identical tables, 3/3 targeted tests; see `paper/pipeline/run_logs/manifest.md`). |

No scientific claim was strengthened beyond the evidence. Non-significance caveats, the "integration, not novel algorithm" framing, the AI-assistance statement and the limitations section are all retained.
