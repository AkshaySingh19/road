# Response to Reviewers — Round 1 Revision (v3)

Manuscript: *Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control*

Status key: **Addressed** = fully implemented in v3; **Partially addressed** = claim qualified and analysis reported from released data, but the requested new simulation run remains outstanding and is recorded as pending in the paper.

---

## Response to the Journal-Fit Reviewer

**R1 (roadmap R1) — raw p-values lead the headline surfaces.**
*A:* Agreed. **Response:** Each headline percentage in the abstract and §6.1 now carries its raw and Bonferroni-adjusted p-value in the same sentence, and the text states that no comparison in the eight-comparison family survives correction. **Change:** Abstract; §6.1. **Status: Addressed.**

**R2 (roadmap R2) — an exploratory ablation is called significant.**
*A:* Agreed. **Response:** The abstract, §6.2, §7 and §8 now describe p=0.017 as the smallest *exploratory* ablation p-value and explicitly state that ablations were declared exploratory and use one training seed, so the value is not confirmatory. **Change:** Abstract; §6.2; §7; §8. **Status: Addressed.**

**R3 (roadmap R3) — coordination framing exceeds the evidence.**
*A:* Agreed. **Response:** The paper now asks whether the controller exhibits progression- and spillback-related differences rather than reproducing coordination behaviour, states explicitly in §1 and §8 that no causal coordination mechanism is established, names the observed quantities, and foregrounds the contrary no-blending results. **Change:** Abstract; §1; §6.3; §7; §8. **Status: Addressed.**

**Minor:** abstract structure, Table F caption definition, A4 labelling in §6.1. **Response:** multiplicity/scope statements placed in the abstract's final sentences; Table C caption expanded; A4 called out as an ablation in §6.1. **Status: Addressed.**

**Question 1 (adjusted p-values):** now reported in the same sentences as the reductions.
**Question 2 (which rule governs ablations):** the exploratory rule governs; wording is now consistent.
**Question 3 (what coordination claim survives):** only named offset/spillback observations in a single demonstration; the paper now says so.
**Question 4 (positioning):** §2.3 now compares CoLight-style graph cooperation and fairness-aware multi-agent work; §1 adds a scope sentence.

---

## Response to Reviewer 1 (Methodology)

**R1 (roadmap R4) — evaluation seeds treated as controller replications.**
*A:* Agreed in substance. **Response:** §5.3 now states that the units are repeated evaluations of essentially one trained policy, that training seeds do not enter the tests, and that the tests are descriptive only with no confirmatory controller-comparison claim. We did not retrain with five training seeds because that requires a new experiment budget. **Change:** §5.3; abstract; §6.1; §8. **Status: Partially addressed — retraining pending (listed in §7 and §8).**

**R2 (roadmap R4) — n=3 cannot support the p-values.**
*A:* Agreed. **Response:** Table C now reports Welch degrees of freedom (2.08–3.91), a leave-one-evaluation-seed-out p-value range, the exact 3-versus-3 permutation floor 0.10, and an explicit statement that the p-values are parametric and approximate at n=3. **Change:** §5.3; Table C. **Status: Addressed for reporting; more seeds still required for the inference itself.**

**R3 (roadmap R4) — outcome-selected family.**
*A:* Agreed. **Response:** We now report both the original eight-comparison family (explicitly acknowledged as outcome-selected) and an outcome-independent 16-comparison family across all scenarios and baselines. Under the latter, high demand versus actuated control reaches adjusted p=0.0126; we disclose this and note that it is a regime where the proposed controller is worse than Webster, A4 and IDQN, so it does not establish superiority. **Change:** §5.3; Table C; §6.1; §8. **Status: Addressed.**

**R4 (roadmap R2) — ablation significance inconsistency.** See Journal-Fit R2 above. **Status: Addressed.**

**R5 (roadmap R5) — CIs and d use ddof=0.**
*A:* Agreed. **Response:** Table C now reports ddof=1 confidence intervals with Welch critical values and Hedges' small-sample-corrected g alongside Cohen's d, with a footnote that these effects are unstable at n=3. **Change:** Table C; §5.3. **Status: Addressed.**

**R6 (roadmap R5) — censoring counts unavailable.**
*A:* Agreed. **Response:** §7 now states that a completion-rate explanation of the medium and surge delay gaps cannot be excluded, and §8 repeats the qualification. The counts themselves were not retained in the released artifacts; re-running the evaluation with arrival/departure counters is pending. **Change:** §7 "Protocol and reproducibility"; §8. **Status: Partially addressed — new data pending.**

**R7 (minor) — corridor travel time is nan.** **Response:** This is recorded in the revision response as a pending artifact correction; we did not silently fabricate values. **Status: Pending (artifact fix).**

**Question 1 (family timing):** we cannot supply a dated protocol and therefore report both families and name the selection issue. **Question 2 (p=0.0079 reliability):** df, LOO and the 0.10 floor are now reported. **Question 3 (ablation framing):** exploratory framing retained consistently. **Question 4 (censoring):** qualified in §7 and §8; counts remain pending.

---

## Response to Reviewer 2 (Domain)

**R1 (roadmap R6) — Max Pressure occupancy proxy.**
*A:* Agreed. **Response:** §2.1 and §5.2 now state that the comparator is an occupancy-difference rule without turn-ratio or saturation-flow weighting and without a calibrated occupancy-to-count mapping, and §6.1 refers to the occupancy-difference pressure proxy rather than Max Pressure as a verified algorithm. A queue-count pressure re-run is pending. **Change:** §2.1; §5.2; §6.1; §6.2. **Status: Partially addressed — re-run pending.**

**R2 (roadmap R7) — stops reward has no detector source.**
*A:* Agreed. **Response:** Table A now includes reward terms: the queue/density and fairness/spillback terms are mapped to the same lane-level detector streams, while the moving-to-halted transition count is explicitly labelled simulator state with its physical-detector requirement and unresolved deployment source. **Change:** Table A. **Status: Addressed for disclosure; a field implementation remains unspecified.**

**R3 (roadmap S1) — related work incomplete.**
*A:* Agreed. **Response:** §2.3 now discusses CoLight and fairness-aware multi-agent work, places them in the stated gap categories, and retains the bounded gap claim. **Change:** §2.3; References (two verified entries added). **Status: Addressed.**

**R4 (minor) — upstream detector proxy.** **Response:** Table A now marks that route as asserted but not derived or validated. **Status: Addressed.**

**R5 (roadmap R9) — fairness conflates within- and between-approach dispersion.** **Response:** The term is renamed a lane-balance regulariser throughout; §3.4 and §7 state that it is not a demonstrated equity outcome and that no distributional benefit is claimed. **Status: Addressed.**

**R6 (minor) — thresholds lack storage calibration.** **Response:** §3.4 now gives an order-of-magnitude illustration (~36 and ~54 vehicles per lane at 0.6 and 0.9 under a 5 m effective length assumption) and explicitly labels it unvalidated. **Status: Addressed.**

---

## Response to Reviewer 3 (Perspective)

**R1 (roadmap R8) — no communication robustness.** *A:* Agreed. **Response:** §3.2 and §7 now state that no latency, packet-loss or detector-failure sweep was run, that the value of the neighbour message under impairment is unknown, and that A1's non-significant comparison does not establish its value independently of the ideal-communication premise. The sweep itself is pending. **Change:** §3.2; §7. **Status: Partially addressed — new simulation pending.**

**R2 (roadmap R7) — detector-derived neighbour state.** **Response:** Covered under Reviewer 2 R2 and R4 above; Table A now distinguishes the short-range message path from the unvalidated detector proxy and states the cadence and assumptions. **Status: Addressed for disclosure.**

**R3 (roadmap R9) — stakeholder impacts unmeasured.** **Response:** §7 now states that no equity benefit is claimed, that the fairness term is not a group-level equity measure, and that no non-vehicle metric was recorded. **Status: Addressed for claim scope; measurement pending.**

**R4 (roadmap S5) — emissions per vehicle-kilometre.** **Response:** The paper already disclosed the absence of trip distances; v3 keeps that disclosure and does not add an unsupported emissions claim. **Status: Unresolved — requires new data.**

**R5 (roadmap S6) — hybrid policy unevaluated.** **Response:** Retained as an explicitly untested future path; §7 and §8 do not claim it would improve performance. **Status: Unresolved — requires new experiment.**

**R6 (roadmap R5) — surge waiting time conflicts with throughput and spillback.** **Response:** §7 now states that a completion-rate explanation of the surge gap cannot be excluded; counts remain pending. **Status: Partially addressed.**

---

## Response to the Devil's Advocate

**C1 (validated) — confounded comparator attribution (roadmap R10).** *A:* The concern is accepted. **Response:** §4.3 now states that IDQN differs in observation width, penalty, parameter sharing and tuning budget, that the comparison does not isolate the penalty composition, and that the 9.03 s gap is descriptive with no causal attribution to any single component. A matched-comparator re-run is pending. **Status: Partially addressed — matched re-run pending.**

**C2 (validated) — censoring rival explanation (roadmap R5).** **Response:** See Reviewer 1 R6 and Reviewer 3 R6; the claim is now qualified and the required counts/sensitivity check are pending. **Status: Partially addressed.**

**M1 — raw-p-first framing.** Addressed (R1 above).
**M2 — fairness/scope premise.** Addressed (R9 above).
**M3 — weight sweep (roadmap S2).** **Response:** We did not run a sweep; §3.4 now states explicitly that the composition is one tested configuration, not a validated optimum. **Status: Unresolved — requires new experiment.**
**M4 — faithful max-pressure implementation.** Addressed as disclosure; re-run pending (R6 above).
**M5 — single-seed demo overgeneralisation.** Addressed: §6.3 and §8 now call it a single-seed existence demonstration and deny a delay or mechanism claim.
**M6 — communication robustness.** Partially addressed (R8 above).
**Minor items.** "Algorithm is identical" softened in §5.4 Table D and §7; "scale checks" relabelled as smoke tests in §5.1; CI convention unified in Table C.

---

## Outstanding work explicitly retained in v3

The following could not be completed without new simulation runs and are stated as pending in §7 and §8 rather than silently claimed: two or more training seeds for every ablation and the full five-seed protocol; completion/censoring counts and a censoring-robust waiting-time check; latency, packet-loss and detector-failure sweeps; a matched IDQN comparator; a queue-count max-pressure implementation; a reward-weight sensitivity sweep; per-vehicle-kilometre emissions; and a demand-dependent hybrid controller.

---

## Addendum — v4 fixes after Stage 3′ re-review

The verification review found four residuals. All four have been patched into `paper_v4_source.md` and the regenerated `paper_v4.docx` / `paper_v4.pdf`:

- **R1**: the 18.0% surge-vs-Webster headline in the abstract and §6.1 now carries both raw ($p=0.2862$) and adjusted ($p=1.000$) p-values.
- **R6**: §6.2 now states that the Max Pressure comparator is the occupancy-difference proxy of §2.1 and that the ablations are internal to the proposed controller and unaffected by that proxy.
- **S4**: §5.3 now states that corridor travel time is `nan` in the released rows, is not reported, and supports no claim.
- **Regression (new issue)**: Table C now contains all four high-demand rows, including high demand versus actuated control with adjusted $p=0.0126$; §5.3, §6.1 and §7 now point to those rows, and the eight-comparison column is marked with an em dash for rows outside that family.

No new simulation results were invented; the added high-demand values were recomputed from `results/eval.csv` and `results/tables/welch_tests.csv` with `reanalyze.py`. The remaining unresolved items still require new experiments and are unchanged in v4.
