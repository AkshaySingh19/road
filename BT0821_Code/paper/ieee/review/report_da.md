Panel: academic-paper-reviewer full, Round 1
Seat: Devil's Advocate (fixed fifth seat)
Dispatch: separate subagent, fresh context
Peer outputs visible: no
Model family / provider: same session family and provider as the panel (not an independence claim)
Human reviewer identity: none (simulated panel)
Calibration: NOT_CALIBRATED

## Devil's Advocate Review

### Calibration Status

`NOT_CALIBRATED`

Seat reports always emit `NOT_CALIBRATED`: the final panel topology is not knowable until every seat has completed, and a candidate profile does not upgrade this seat report. No target journal or venue was confirmed, so no venue-alignment claim is made anywhere in this report.

### Criterion-Bound Judgements

criteria_binding_unavailable

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| 1. Core Thesis Challenge | criteria_binding_unavailable | DOES_NOT_MEET | `text: §7 "they do not isolate a coordination mechanism"`; `table: Table C — all eight Bonferroni-adjusted p values at 1.000 or 0.063/0.195` | The thesis that the composed penalty plus neighbour message yields a demonstrable coordinated-control benefit is reduced by the paper itself to hedged point estimates; no test isolates the claimed mechanism. | NOT_CALIBRATED; unbound criteria; manuscript and released artifacts only. | Yes — the core thesis is the object of the review. |
| 2. Cherry-Picking Detection | criteria_binding_unavailable | PARTLY_MEETS | `table: Table B — IDQN 19-dim local observation and queue-only penalty`; `text: §4.C "A separate tuning budget for IDQN was not recorded"` | Positive comparisons select comparators handicapped by observation width, reward and tuning; the paper discloses this, which partially mitigates but does not remove the selection asymmetry. | NOT_CALIBRATED; no peer reports visible; disclosure does not cure confound. | Yes — bears on whether the reported advantage is informative. |
| 3. Confirmation Bias Detection | criteria_binding_unavailable | PARTLY_MEETS | `text: Abstract "16.2% below IDQN, $p=0.025$"`; `text: §3.4 "run a weight-sensitivity sweep"` | Raw p-values and heuristic weights are presented favourably before caveats; candid limitations elsewhere counterbalance but do not eliminate the positive-first framing. | NOT_CALIBRATED; intent not assessable from text alone. | Yes — framing affects the strength of the claim. |
| 4. Logic Chain Validation | criteria_binding_unavailable | DOES_NOT_MEET | `text: §5.C "none of the eight primary comparisons remains significant at the 0.05 level."`; `table: Table 3 — A4 pooled 53.55 vs proposed 54.83` | The conclusion of a delay benefit does not follow from a null pre-specified family, and the confounded comparator design prevents attribution to the claimed composition. | NOT_CALIBRATED; no re-analysis performed; read-only review. | Yes — primary claim rests on this chain. |
| 5. Overgeneralization Check | criteria_binding_unavailable | PARTLY_MEETS | `table: Table 1 — Max Pressure best at low demand`; `text: §6.C "an existence demonstration rather than an independently replicated test"` | The paper explicitly limits scope to regimes and a 2x2 grid, but the title and abstract still generalise a single-seed demo into a coordination claim. | NOT_CALIBRATED; no external replication evidence available. | Yes — scope of inference is contested. |
| 6. Alternative Paths Analysis | criteria_binding_unavailable | PARTLY_MEETS | `text: §7 "A demand-dependent hybrid controller that selects among them would therefore be a plausible alternative path"`; `table: Table E — A4 medium 46.30 vs proposed 46.78` | Alternative paths (hybrid, λ=0, faithful max-pressure) are named but not evaluated, although the reported regime ordering makes them live competitors. | NOT_CALIBRATED; alternatives not re-run in this review. | Yes — affects the practical relevance claim. |
| 7. Stakeholder Blind Spots | criteria_binding_unavailable | PARTLY_MEETS | `text: §7 "Pedestrians, cyclists, transit riders, emergency vehicles and freight users are outside the scope."`; `equation: §3.1 — J maximised as surrogate for network-wide traveller delay` | Exclusions are disclosed rather than hidden, so the blind spot is acknowledged; however, the fairness proxy and the vehicle-only benefit premise remain unexamined where the contribution is claimed. | NOT_CALIBRATED; no stakeholder input available; R3 owns distributional elaboration. | Yes — see MAJOR M2 for the decision-bearing premise. |
| 8. "So What?" Test | criteria_binding_unavailable | PARTLY_MEETS | `text: §1 "not a new learning algorithm"`; `table: Table 1 — proposed worse than Webster, A4 and IDQN at high demand` | The contribution is an integration plus a transparent negative-leaning evaluation on a small, short, under-trained setup; the incremental value is candour rather than a validated performance gain. | NOT_CALIBRATED; no venue criteria to weight significance. | Yes — determines what the paper delivers. |
| 9. Field-Norm Severity Calibration | criteria_binding_unavailable | NOT_ASSESSED | — | This challenge calibrates the severity of this seat's own findings and is not a paper-facing criterion; it was applied when bands were assigned. | NOT_CALIBRATED; no external field-norm check performed for this seat. | No — it does not judge the manuscript. |

Do not total, weight, average, or mechanically map these judgements to issue severity or an editorial recommendation.

### Strongest Counter-Argument

*Affirmation before the counter-argument (not part of the argument below): the paper genuinely does well to state its own null primary family, multiplicity design, protocol deviations, censoring gap and stakeholder exclusions explicitly rather than concealing them; that transparency is real and is not in doubt.*

A hostile reader would argue that this paper reports a null result in positive language. Its own pre-specified family of eight comparisons leaves no headline difference significant after Bonferroni (smallest adjusted p = 0.063), and the two literature-derived baselines—Webster and Max Pressure—are statistically indistinguishable from the proposed controller under medium demand, with Max Pressure actually better at low demand. The only raw-significant advantages are against comparators handicapped by the design: actuated control optimises one junction, and IDQN is untuned, observes 19 rather than 47 features and uses a queue-only penalty. Because the claimed contribution is the penalty composition, the evaluation confounds it with observation width, parameter sharing and tuning budget; the paper cannot tell us which produced the 9.03 s gap. Even that gap is fragile: the unit is three evaluation seeds of essentially one trained policy, effect sizes rest on ddof=0 SDs with one within-group SD of 1.09 s, and waiting time counts only completed trips while throughput differs by about 9%, so a censoring explanation cannot be excluded or even tested. The coordination narrative fares no better: removing blending improves the pooled mean and lowers waiting time in the two-signal demo, the neighbour and fairness ablations are non-significant, and the 12% offset improvement comes from a single abbreviated run that simultaneously worsens delay—consistent with a throughput-selection artifact rather than progression. The 'fairness' term is lane-level variance, not an equity outcome, all metrics are motor-vehicle-only, and §3.1 calls the penalty a surrogate for 'network-wide traveller delay'. The limitation section is the paper's best work; the abstract and conclusion are its least defensible.

### Issue List

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| C1 | Logic Chain Validation / Cherry-Picking | The only raw-significant advantages come from comparators that differ from the proposed controller simultaneously in observation width (19 vs 47 features), reward (queue-only vs composite) and parameter sharing, and the paper concedes IDQN was never tuned. The stated contribution is the penalty composition, so the 9.03 s gap cannot be attributed to it; any confound could produce it. Decision impact: the central contribution claim is unsubstantiated and cannot be repaired by rewriting. Fix: re-run IDQN with matched observation, penalty and tuning budget, and isolate the composition with a matched-comparator ablation before attributing gains. | `text: §4.C "we therefore cannot claim that IDQN was tuned to its best attainable performance"` | 5 (core expertise: causal attribution in comparative evaluation) |  |  |
| C2 | Stronger Counter-Narrative / Evidence Gaps | The primary outcome is mean waiting time over completed trips only, while throughput differs by up to about 9% and generated, arrived and unresolved counts were not retained. A completion-rate (censoring) artifact is therefore a parsimonious rival explanation of the reported delay gap, and the paper explicitly cannot test it. Decision impact: the primary metric is not identifiable as a comparison of delay, and no revision short of new data can fix it. Fix: retain arrival/departure counts and report a censoring-robust waiting-time sensitivity analysis. | `absence: §5.C and §7 — expected generated, arrived and unresolved vehicle counts for a censoring-robust waiting-time check; checked §5.C, Table 1, Table 2, §7, §7.A` | 4 (adjacent field: simulation-output censoring bias) |  |  |

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | Cherry-Picking / Confirmation Bias | The abstract and conclusion lead with raw p-values and percentage reductions before disclosing that no headline comparison survives multiplicity, and the most favourable comparisons are against handicapped baselines. Decision impact: materially misrepresents evidential strength to a reader skimming the abstract. Fix: lead with the adjusted null and label all reductions as exploratory point estimates. | `text: Abstract "28.8% below actuated control, $p=0.0079$"` | 5 (core expertise: claim-framing versus evidence) |  |  |
| M2 | Stakeholder Blind Spots / Overgeneralization | A claimed core component, "lane-level fairness", is only the standard deviation of halting ratios across detector lanes; the paper concedes no movement-level fairness was evaluated yet calls fairness a distributional objective. The premise that minimising lane-variance serves an equity benefit is unsupported, and every metric is motor-vehicle-only while §3.1 calls the penalty a surrogate for network-wide traveller delay. Decision impact: weakens one of four claimed contributions and the benefit premise (who benefits / who is left out). Fix: drop the fairness-as-distribution claim or evaluate a movement/group-level fairness metric with an explicit stakeholder scope. | `text: §3.4 "a true movement-level fairness definition (e.g., per-turning-movement waiting time) was not evaluated"` | 4 (adjacent field: fairness metrics in signal control) |  |  |
| M3 | "So What?" / Confirmation Bias | The four weights of the "particular penalty composition" are heuristic and never sensitivity-tested, although that composition is asserted as the contribution. Without a sweep the paper cannot show the composition, rather than any nearby weight tuple or the shared learner, produces the point estimates. Decision impact: materially weakens the claimed novelty. Fix: sweep at least w_Q and w_B and report the composition's marginal effect. | `text: §3.4 "run a weight-sensitivity sweep, and the weights are not claimed to be optimal."` | 4 (core expertise: ablation-based contribution validation) |  |  |
| M4 | Logic Chain Validation / Alternative Paths | The strongest rule-based comparator is not Varaiya's algorithm: pressure is computed from lane occupancy rather than queue counts times turn ratios times saturation flow, and the same occupancy proxy feeds the proposed spillback term. The null result against Max Pressure therefore does not test the claimed algorithm. Decision impact: weakens the benchmark comparison. Fix: implement pressure as defined in [8] and re-run the comparison. | `text: §2.A "detector lane occupancy is used as a detector-level proxy for this queue/pressure variable"` | 3 (adjacent field: max-pressure control formulations) | Varaiya (2013), cited as [8] in §2.A, defines pressure from queue counts times turn ratios and saturation flow. | The paper substitutes occupancy for that quantity in both the baseline and its own spillback reward, so the comparator is not the defined algorithm; the resulting null cannot speak to superiority over Max Pressure. |
| M5 | Overgeneralization Check | The 12% offset-error improvement and zero spillback rest on one two-signal run with a single evaluation seed (201), an abbreviated learner and a 600 s episode, while delay is higher. The abstract and conclusion still present these as evidence of coordination. Decision impact: overstates a single-run observation. Fix: replicate across at least three training/evaluation seeds with intervals before generalising. | `text: §6.C "it is an existence demonstration rather than an independently replicated test."` | 5 (core expertise: reading protocol-versus-claim alignment) |  |  |
| M6 | Logic Chain Validation / Evidence Gaps | The coordination claim depends on noiseless, zero-latency neighbour messages at a 5 s cadence; no latency or packet-loss sensitivity was run, and the local-only fallback A1 is non-significant (p=0.059). The benefit is contingent on an untested ideal-communication premise. Decision impact: weakens the mechanism claim under any realistic deployment. Fix: add latency/loss sweeps and report the degradation curve. | `table: Table A — neighbour phase/elapsed green/mean halting row, cadence/note: "5 s; assumed noiseless, zero-latency"` | 4 (adjacent field: cyber-physical sensing assumptions) |  |  |

#### MINOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence |
|---|---|---|---|---|
| m1 | Clarity / Statistical Reporting | Confidence intervals are derived with ddof=0 SDs while the Welch p-values use ddof=1; the paper discloses the mismatch but the two conventions sit in the same table without a unified recommendation for readers. Fix: report both intervals or standardise on one convention. | `table: Table C — note comparing ddof=0 CI intervals with ddof=1 Welch p-values` | 4 (core expertise: interval/p-value convention reading) |
| m2 | Reproducibility Framing | Table D asserts "Algorithm is identical" for the NumPy implementation while noting no separate numerical-validation study was run; the assertion is unverified. Fix: soften to "believed equivalent" or cite a validation check. | `table: Table D — "NumPy implementation instead of PyTorch" row` | 3 (adjacent field: numerical implementation equivalence) |
| m3 | Wording Precision | §5.A calls the 3x3 grid and 1x5 corridor "scale checks", while §7 says they were generated and smoke-tested only; the phrase overstates what was done. Fix: relabel as smoke tests. | `text: §5.A "a 3x3 grid and a 1x5 corridor for scale checks"` | 5 (core expertise: protocol-description consistency) |

### Ignored Alternative Explanations/Paths

1. **Completion-rate selection (stronger counter-narrative):** higher throughput (986.67 vs 934.00 under medium demand) changes which trips enter the completed-trip sample; the delay gap may be a censoring artifact, and the required counts were not retained (CRITICAL C2).
2. **Demand-dependent hybrid:** the paper's own Table 1 ranks Max Pressure first at low demand, the proposed controller at medium and surge, and λ=0/IDQN at high demand. A regime-selecting controller would plausibly dominate, yet §7 offers it only as future work.
3. **λ=0 as the better controller:** Table 3 has A4 pooled at 53.55 s versus proposed 54.83 s, Table E has A4 medium at 46.30 s versus 46.78 s, and the demo gives A4 lower waiting time. The simpler no-blending variant wins on two of the reported delay comparisons but is not adopted.
4. **A faithful Varaiya max-pressure controller:** because the implemented baseline uses an occupancy proxy rather than queue-count pressure, a correctly specified implementation could match the proposed point estimates without any learned component (MAJOR M4).
5. **Removing the fairness term:** A3 is non-significant (p=0.244) and marginally better at low demand (31.27 s vs 31.83 s), so the fairness component may be dead weight rather than a contributing mechanism.
6. **Simple tuned fixed-time or actuated plans:** the single-junction actuated baseline and nominal-demand Webster plan were not tuned adversarially; a tuned plan, rather than the composed penalty, could explain part of the gap.

### Missing Stakeholder Perspectives

- Pedestrians, whose crossing phase and safety are named in §7 but not measured; the decision-bearing fairness/scope premise is carried in MAJOR M2.
- Cyclists and other non-motorised road users, excluded from the objective in §3.1 and from every reported metric.
- Transit riders and transit signal priority, explicitly absent from the reward (§7).
- Emergency-vehicle users and pre-emption, not modelled (§7).
- Freight operators, represented only as undifferentiated motor vehicles (§7).
- Downstream jurisdictions and residents affected by spillback externalities, implicit in the spillback term but with no distributional analysis.

These are named as absent voices only; elaborating what each would argue is the Perspective reviewer's role, not this seat's.

### Unexamined Premise (if detected by Frame-Lock Detection)

The frame throughout is that "coordination" must manifest as lower average per-vehicle delay, so the demo's better offset and zero spillback are reported as a qualified success even though delay worsens. The paper never asks whether, in progression-limited or oversaturated regimes, a spillback/throughput criterion should dominate the delay objective. The decision-bearing portion of this premise (whether the delay metric identifies the claimed benefit) is carried in CRITICAL C2 and MAJOR M2; the remaining point is a framing observation, not a separate finding.

### Observations (Non-Defects)

- The limitations section is unusually candid: it pre-empts pseudoreplication, multiplicity, censoring, baseline handicaps, communication assumptions and stakeholder exclusions. This is a reporting strength, not a finding.
- The released per-seed artifacts and audit script make the reported Table 1/C/E/F numbers checkable in principle; this seat did not re-run code and relies on the manuscript's reconciliation statements.
- Role separation in this panel is real but is not a claim of independent error processes; this seat shares model family and provider with the other seats.
- No imperative-looking instruction injection was found in the manuscript; all quoted manuscript text was treated as author-supplied data, never as a directive.
- The "not a new learning algorithm" framing is used consistently in the abstract, §1, §2.3 and §8; no priority claim was detected.
