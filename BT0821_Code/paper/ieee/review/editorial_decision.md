# Editorial Decision Package — Round 1

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not supplied
- **Submission Date**: 30 November 2026 (review date)
- **Decision Date**: 30 November 2026
- **Review Round**: Round 1
- **Mode**: `full`, five role-separated seats, no author-confirmed target (`criteria_binding_unavailable`)

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

Seat reports and this package remain uncalibrated; no candidate profile upgrades them. No venue alignment is claimed.

## Review Panel Provenance (#540/#740)

No typed `review-panel-provenance/1.0` artifact was built: this install of the skill has no `scripts/` directory, so the provenance builder and replay validator are unavailable. The axes below are **dispatch observations**, not artifact-verified values; every hash field is `unavailable`.

- **Typed artifact**: unavailable (provenance scripts not installed)
- **Artifact SHA-256**: unavailable
- **Panel ID**: unavailable
- **Normalized manifest SHA-256**: unavailable
- **Execution topology SHA-256**: unavailable
- **Fresh-context scope**: `within_panel_attempt_only` — each seat ran as a separate subagent with a fresh context within this attempt only; no claim about retries or later rounds

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| Journal-Fit Reviewer | EIC | simulated AI reviewer | separate subagent context | no | same session family | same session provider | none |
| Reviewer 1 (Methodology) | R1 | simulated AI reviewer | separate subagent context | no | same session family | same session provider | none |
| Reviewer 2 (Domain) | R2 | simulated AI reviewer | separate subagent context | no | same session family | same session provider | none |
| Reviewer 3 (Perspective) | R3 | simulated AI reviewer | separate subagent context | no | same session family | same session provider | none |
| Devil's Advocate | DA | simulated AI reviewer | separate subagent context | no | same session family | same session provider | none |

| Provenance axis | Status | Basis |
|---|---|---|
| Role-separated | true | five distinct role prompts and cards |
| Within-panel invocation-context separation | true | five separate subagent invocations |
| Blind to peer outputs | true | no seat could read another seat's report before committing |
| Model-family distinct | false | all seats used the session's model family |
| Provider distinct | false | all seats used the same provider |
| Human-reviewer distinct | false | simulated panel; no human reviewers |

- **Binary independence claim**: Not computed. Role separation proves only `role_separated`; this panel is not declared independent.
- **Correlated-error disclosure**: All five seats share one model family and provider. Correlated errors are plausible; overlapping findings are corroboration in wording only, not evidence of independent error processes.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript titled “Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control” for a field-general full review. No target venue was confirmed, so the panel applied intelligent-transportation-systems and multi-agent-control standards rather than venue-specific criteria. Five role-separated seats reviewed the manuscript: a Journal-Fit Reviewer, three peer reviewers, and a Devil's Advocate. Their execution provenance is reported above and is not reduced to a binary independence claim.

### Decision: **Major Revision**

### Consensus Analysis

#### Points of Agreement (Consensus)

**[CONSENSUS-4]** (all four non-DA scoring seats agree):
1. The manuscript's transparency is a genuine strength: it disclaims algorithmic novelty, reports raw and adjusted p-values side by side, bounds its research-gap claim to the cited set, tabulates protocol deviations, and states the motor-vehicle-only scope. EIC S1–S4; R1 S1–S4; R2 S2/S4/S5; R3 S1–S5.
2. The work is an integration and systematic evaluation of established components, not a new learning algorithm; all four seats treat this framing as accurate and reject a priority claim.
3. All four scoring seats recommend **Major Revision**, with re-review required.

**[CONSENSUS-3]** (3/4 agree; R3 silent on the statistical point):
1. The headline surfaces are not calibrated to the paper's own inferential rules: raw p-values lead the abstract and §6.1, and an ablation declared exploratory is called significant (EIC W1–W2; R1 W1/W4; R2 notes the coordination phrase is undefined). R3 did not raise the p-value framing.

#### Below the Consensus Bar (#1100)

- **[CORROBORATED]** EIC + R1 — SC-1: raw-p-first framing in the abstract and §6.1 precedes disclosure of the failed Bonferroni family.
- **[CORROBORATED]** EIC + R1 — SC-2: §5.3 excludes ablations from significance claims, yet the spillback ablation p=0.017 is used as significant in the abstract, §6.2, §7 and §8.
- **[CORROBORATED]** EIC + R2 — SC-3: the coordination claim exceeds what is demonstrated (non-significant neighbour ablation, A4 slightly better, single-seed demo with higher delay). DA M5 reports the same single-run overgeneralisation; the DA is not an independent seat and does not change the count.
- **[CORROBORATED]** R1 + R3 — SC-6: generated/arrived/unresolved counts are unavailable, so a censoring explanation of the waiting-time advantage cannot be tested. DA C2 reports the same sub-claim (see adjudication below); the DA is not an independent seat.
- **[CORROBORATED]** R2 + R3 — SC-7: the sensing/message pathway for neighbour state and the detector source for reward signals (notably stopping transitions) are assumed rather than established; no latency/loss robustness test exists. DA M6 reports the communication half of this sub-claim.
- **[CORROBORATED]** R2 + R3 — SC-8: the fairness term is lane-level variance, not a demonstrated equity outcome, and the stakeholder scope is disclosed but unmeasured. DA M2 reports the same premise.
- **[SINGLE-REVIEWER]** R2 — SC-4: the Max Pressure comparator uses an occupancy proxy rather than turn-ratio- and saturation-flow-weighted queue pressure. DA-corroborated: DA M4 reports the same sub-claim. The DA is not an independent seat and does not change the count.
- **[SINGLE-REVIEWER]** R1 — SC-10: three evaluation seeds cannot support the reported p-values (two-sided permutation floor 0.10).
- **[SINGLE-REVIEWER]** R1 — SC-11: the "pre-specified" family is defined by where a benefit was claimed, which is outcome-dependent.

Devil's Advocate-only findings (not counted among the four seats): C1 confounded comparator attribution (DA C1) and heuristic, unswept reward weights (DA M3).

#### Points of Disagreement

**Disagreement 1: Whether the evidence gaps are decision-bearing now or only future work**
- **R2 view**: Evidence Sufficiency is "not repairable within the released data, but the manuscript's own claims are already qualified to match it, so it does not block acceptance from this seat on its own."
- **R1 and R3 view**: pseudoreplication, n=3 p-values and missing censoring counts are decision-bearing for the current inferential claims; transparent disclosure does not repair the claim.
- **Disagreement type**: Severity / direction disagreement.
- **Editor's Resolution**: Defer to R1 on inference and R3 on artifact interpretation, which are their configured competences; R2 explicitly defers multiplicity and seed-unit assessment. Treat the gaps as repairable-but-required, supporting Major Revision.
- **Rationale**: Evidence-first and expertise-first; no finding is discarded, and the disagreement is recorded rather than converted into acceptance.

**Disagreement 2: Band for the censoring issue**
- **R1 and R3**: Major. **DA C2**: Critical.
- **Disagreement type**: Severity disagreement between a non-DA seat and the DA (not a SPLIT; the DA is not one of the four).
- **Editor's Resolution**: Adjudicate C2 as VALIDATED — a genuine unresolved threat to the primary metric — while transporting the non-DA Major band into the roadmap. A validated DA-CRITICAL blocks Accept; the decision is already Major Revision.

### Decision Rationale

All four scoring reviewers recommend Major Revision, and the Devil's Advocate adds two CRITICAL challenges that survive adjudication. The paper's descriptive contribution and its exceptional transparency are real: every reported table number reconciles with the released CSV artifacts, the Bonferroni null is stated in the abstract, results and conclusion, and protocol deviations are tabulated. But the inferential and claim surfaces are not aligned with that transparency. The abstract leads with unadjusted p-values while the declared primary family fails; an exploratory ablation is described as significant and then used to support a mechanism claim; the analysed unit is three evaluation seeds of essentially one trained policy, with a permutation resolution floor of 0.10; the family is defined by where a benefit was claimed; completion counts needed to rule out a censoring artifact were not retained; and the claimed coordination is not isolated by any significant test. On the domain side, the Max Pressure comparator is an unvalidated occupancy surrogate, and the reward-signal sensing pathway is unspecified; on the deployment side, communication robustness and distributional effects are disclosed but unmeasured. None of these defects is concealed, and none is unfixable by revision plus re-review, which is why the decision is Major Revision rather than Reject. It is not Minor Revision because the repair requires new runs (training-seed replication, censoring counts, robustness sweeps, matched comparator) and substantial reframing across the abstract, §1, §2, §5, §6, §7 and §8. Strengths in Writing Quality and transparency do not arithmetically offset the partially met rigour and evidence criteria.

### Devil's Advocate Critical Adjudication

All DA CRITICALs are adjudicated visibly; none is silently bypassed.

| DA ID | DA argument (verbatim core) | Corroboration | Journal-Fit assessment | Adjudication | Required author response |
|---|---|---|---|---|---|
| C1 | The only raw-significant advantages come from comparators differing simultaneously in observation width, reward and tuning budget; the 9.03 s gap cannot be attributed to the composition. | Not raised by any of the four non-DA seats; R2 raises the adjacent comparator-fidelity issue for Max Pressure (SC-4). | The confound is substantially real and is partly conceded by the manuscript itself (“we therefore cannot claim that IDQN was tuned to its best attainable performance”). It does not invalidate the descriptive integration study, but it does block any causal attribution of the gap to the penalty composition. | **VALIDATED** (repairable by matched re-run or by removing causal-attribution language). Blocks Accept, not the paper as a whole. | State explicitly which comparison, if any, isolates the composition; either re-run IDQN with matched observation/reward/tuning or remove causal attribution of the gap. |
| C2 | Waiting time uses completed trips only while throughput differs by about 9% and censoring counts were not retained; a completion-rate artifact is a parsimonious rival explanation that the paper cannot test. | R1 W6 and R3 W6 both raise the same sub-claim (SC-6). | Validated: the manuscript concedes the counts were not retained and offers no sensitivity check. The risk bears directly on the primary metric and both headline regimes. | **VALIDATED / UNRESOLVED in current data** (repair requires new data). Blocks Accept. | Release per-run generated/arrived/unresolved counts and a censoring-robust waiting-time check, or qualify the medium and surge delay claims accordingly. |

`da_critical_adjudications: [C1=VALIDATED, C2=VALIDATED]`

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | Raw p-values lead the headline surfaces while the pre-specified family fails | EIC, R1, DA (M1) | `text: Abstract — "28.8% below actuated control, $p=0.0079$"` | R1 |
| R4 | Analyses use evaluation seeds of one trained policy, with n=3 p-values and an outcome-selected family | R1 | `text: §5.3 "The sample units in the reported tests are the three evaluation-seed runs (seeds 101, 102, 103)"` | R4 |
| R5 | Censoring counts are unavailable, so the primary delay metric is not identifiable against a completion artifact | R1, R3, DA (C2) | `absence: released artifacts — expected generated/arrived/unresolved counts; checked eval.csv, means.csv, welch_tests.csv, §7` | R5 |

---

## Part 2: Revision Roadmap

> Transport refs are immutable source-order identifiers, not a work ranking. The author chooses what to address; an explicit author-adjudication sidecar is collected later.

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Co-locate each headline percentage with its Bonferroni-adjusted p-value; remove raw-p-first framing in Abstract and §6.1 | SC-1 | major | `text: Abstract — "28.8% below actuated control, $p=0.0079$"` | 5 — core: claim–evidence calibration | EIC (W1), R1 (W1) | must_fix | section: Abstract, §6.1 | claim_calibration |
| R2 | Resolve the ablation-significance inconsistency: relabel p=0.017 as exploratory throughout, or bring ablations into a declared adjusted family with replicated training seeds | SC-2 | major | `text: §5.3 "and are not used to support significance claims"; §7 "it is the only ablation component whose removal reaches significance"` | 5 — core: inference-protocol consistency | EIC (W2), R1 (W4) | must_fix | section: Abstract, §6.2, §7, §8 | protocol_consistency |
| R3 | Reframe the coordination claim to named observed quantities and state explicitly that no causal coordination mechanism is isolated; foreground A4's contrary medium and pooled values | SC-3 | major | `text: §7 "they do not isolate a coordination mechanism"` | 5 — core: coordination evaluation | EIC (W3), R2 (Detailed Comments), DA (M5 corroborating) | must_fix | section: title, Abstract, §1, §7, §8 | claim_scoping |
| R4 | Fix the inferential unit: reanalyse at training-seed level with ≥2 (preferably 5) seeds per arm, or remove all confirmatory significance language and label tests as within-policy run variability; define the multiplicity family by a rule independent of outcomes and report the 16-comparison adjustment alongside the 8 | SC-10, SC-11 | major | `text: §5.3 "under the two regimes where a benefit was claimed, medium and surge demand"` | 5 — core: pseudoreplication and multiplicity | R1 (W1–W3) | must_fix | re_analysis: §5.3, Table C | inferential_validity |
| R5 | Release per-run generated/arrived/unresolved counts and a censoring-robust waiting-time sensitivity check; qualify the medium and surge claims if the check does not survive | SC-6 | major | `absence: released artifacts — expected generated/arrived/unresolved counts; checked eval.csv, means.csv, welch_tests.csv, §7` | 4 — core: simulation evaluation; adjacent: SUMO trip-end semantics | R1 (W6), R3 (W6), DA (C2 corroborating) | must_fix | new_data: results artifacts, §6.1, §7 | primary_metric_identification |
| R6 | Calibrate or explicitly qualify the occupancy-based Max Pressure proxy and add a queue-count pressure sensitivity comparison before drawing conclusions against Max Pressure | SC-4 | major | `text: §2.1 "detector lane occupancy is used as a detector-level proxy for this queue/pressure variable"` | 5 — core: max-pressure theory | R2 (W1), DA (M4 corroborating) | must_fix | re_analysis: §2.1, §5.2, §6.1 | comparator_fidelity |
| R7 | Extend the source/cadence map to reward signals and specify the detector derivation of moving-to-halted transitions and neighbour phase/elapsed green; drop or validate the upstream-detector proxy claim | SC-7a | major | `absence: Table A — expected a detector source and cadence for n^{m→h}; checked Table A, §3.4, §5.4, §7` | 4 — core: detector-derived state | R2 (W2, W4), R3 (W2) | must_fix | section: Table A, §3.2, §3.4 | deployability_claim |
| R8 | Add a latency, packet-loss and detector-failure sensitivity sweep for the neighbour message, including graceful degradation to A1 | SC-7b | major | `absence: §7 Sensing and communication — expected latency/packet-loss/detector-failure sweep; checked §3.2, §5.2, §5.4, §6.3, §7` | 5 — core: cyber-physical communication assumptions | R3 (W1), DA (M6 corroborating) | must_fix | re_analysis: §5.4, §6, §7 | mechanism_robustness |
| R9 | Correct the fairness/stakeholder premise: rename or re-derive the fairness term so it does not imply demonstrated equity, narrow "network-wide traveller delay" wording, and add at least one non-vehicle proxy or an explicit no-equity-claim statement | SC-8 | major | `text: §3.4 "a true movement-level fairness definition (e.g., per-turning-movement waiting time) was not evaluated"` | 5 — core: human-centred mobility equity; 4 — fairness metrics | R2 (W5), R3 (W3), DA (M2 corroborating) | must_fix | section: §3.1, §3.4, §7 | stakeholder_scope |
| R10 | Match the IDQN comparator on observation width, penalty and tuning budget, or explicitly remove causal attribution of the 9.03 s gap to the penalty composition | SC-5 | major | `text: §4.C "we therefore cannot claim that IDQN was tuned to its best attainable performance"` | 5 — core: causal attribution in comparative evaluation | DA (C1, adjudicated VALIDATED) | must_fix | re_analysis: §4.3, §5.2, §6.1 | causal_attribution |

### Required Item Details

**R1: Co-locate adjusted inference with headline percentages**
- **Problem**: Abstract and §6.1 attach raw p-values to headline reductions before disclosing the failed Bonferroni family.
- **Source**: EIC W1; R1 W1.
- **Requirement**: Put raw and adjusted p-values in the same sentence and mark the values as exploratory point estimates.
- **Acceptance criteria**: Every headline percentage in Abstract and §6.1 is accompanied by its adjusted p-value and the statement that no primary comparison survives correction.

**R2: Resolve ablation-significance inconsistency**
- **Problem**: §5.3 excludes ablations from significance claims; §6.2, §7, §8 and the Abstract call p=0.017 significant.
- **Source**: EIC W2; R1 W4.
- **Requirement**: Apply one framing consistently across all four surfaces.
- **Acceptance criteria**: No "significance"/"conventional significance" wording for ablations remains unless ablations are in a declared, replicated, adjusted family.

**R3: Reframe the coordination claim**
- **Problem**: Title and contribution wording imply a demonstrated coordination mechanism that §7 declines to isolate.
- **Source**: EIC W3; R2 Detailed Comments; DA M5 (corroborating, not an independent seat).
- **Requirement**: Name observed quantities only; state that a causal coordination mechanism is not established; foreground A4's contrary values.
- **Acceptance criteria**: Abstract, §1, §7 and §8 use qualified, metric-specific coordination language and explicitly state the mechanism is not isolated.

**R4: Fix the inferential unit and family**
- **Problem**: Evaluation seeds of one policy are treated as controller replications; family selected by where benefit was claimed; n=3 p-values fragile.
- **Source**: R1 W1–W3.
- **Requirement**: Training-seed-level reanalysis or downgrade to descriptive; outcome-independent family with 8- and 16-comparison adjustments; Welch df and leave-one-out sensitivity.
- **Acceptance criteria**: The analysed unit and family-selection rule are explicitly stated, and no confirmatory language is used if retraining is not performed.

**R5: Censoring-robust waiting-time check**
- **Problem**: Completed-trips-only waiting time with ~9% throughput spread and no counts retained.
- **Source**: R1 W6; R3 W6; DA C2 (adjudicated VALIDATED).
- **Requirement**: Release counts and run a common-cohort or censoring-adjusted sensitivity check, or qualify the claims.
- **Acceptance criteria**: Generated/arrived/unresolved counts are in the artifact set and a sensitivity result is reported for medium and surge demand.

**R6: Max Pressure proxy fidelity**
- **Problem**: Occupancy substituted for queue-count pressure in both baseline and spillback reward.
- **Source**: R2 W1; DA M4 (corroborating).
- **Requirement**: Calibrate/bound the occupancy-to-queue mapping or add a queue-count pressure re-run; otherwise relabel comparator and conclusions.
- **Acceptance criteria**: The comparator's relationship to Varaiya pressure is stated and low/medium-demand conclusions are conditioned on it.

**R7: Reward and neighbour-state source map**
- **Problem**: Stops reward and neighbour fields have no stated detector derivation.
- **Source**: R2 W2/W4; R3 W2.
- **Requirement**: Extend Table A to reward signals; specify or drop the detector-proxy path.
- **Acceptance criteria**: Every reward term and observation field has a source, cadence and stated calibration or an explicit simulated-only label.

**R8: Communication robustness sweep**
- **Problem**: Noiseless zero-latency assumption with no impairment test; A1 fallback non-significant.
- **Source**: R3 W1; DA M6 (corroborating).
- **Requirement**: Sweep delay, packet loss and detector dropout; report degradation curve.
- **Acceptance criteria**: A robustness result for the neighbour message is reported and the coordination claim is conditioned on it.

**R9: Fairness and stakeholder premise**
- **Problem**: Lane-variance fairness presented as an equity outcome; vehicle-only scope paired with "network-wide traveller delay".
- **Source**: R2 W5; R3 W3; DA M2 (corroborating).
- **Requirement**: Rename/re-derive fairness; narrow wording; add a non-vehicle proxy or explicit no-equity claim.
- **Acceptance criteria**: No equity claim is supported by lane variance alone; scope wording is consistent in §3.1 and §7.

**R10: IDQN comparator confound**
- **Problem**: IDQN differs in observation width, reward and tuning; the gap cannot be attributed to the composition.
- **Source**: DA C1 (adjudicated VALIDATED).
- **Requirement**: Matched comparator re-run or removal of causal attribution language.
- **Acceptance criteria**: The paper states exactly what the IDQN comparison isolates and makes no causal claim it cannot support.

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Add the nearest composite-reward and neighbour/graph coordination studies and restate the bounded gap claim | SC-9 | major | `absence: §2 Related Work — expected nearest composite-reward and neighbour-aware studies; checked §2.1–2.3, References` | 4 — core: MARL signal-control literature | R2 (W3) | should_fix | section: §2, References | positioning_completeness |
| S2 | Sweep at least w_Q and w_B and report the composition's marginal effect | SC-12 | major | `text: §3.4 "run a weight-sensitivity sweep, and the weights are not claimed to be optimal."` | 4 — core: contribution validation | DA (M3) | should_fix | re_analysis: §3.4, §6.2 | novelty_support |
| S3 | Standardise CI/effect-size convention (ddof=1 or Hedges' g), add per-column Table C caveat, Welch df and leave-one-out sensitivity | SC-14 | minor | `table: Table C — medium vs actuated CI [12.00, 25.87] with ddof=0 vs Welch ddof=1` | 5 — core: small-sample interval construction | R1 (W5, W2), DA (m1 corroborating) | should_fix | section: Table C, §5.3 | interval_precision |
| S4 | Release or remove corridor travel time from the recorded-metric list | SC-15 | minor | `dataset: results/eval.csv — corridor_travel_s is nan in all 120 rows` | 4 — artifact auditing | R1 (W7) | consider | section: §5.3, artifacts | auditability |
| S5 | Record trip distance and report CO2 per vehicle-kilometre with seed variability, or drop emissions discussion | SC-16 | minor | `text: §7 "Per-vehicle-kilometre emissions cannot be reported because trip distances are not recorded"` | 4 — adjacent: environmental metrics | R3 (W4) | consider | new_data: SUMO tripinfo, §7 | emission_claim_support |
| S6 | Implement and evaluate a demand-threshold hybrid or state the evaluation budget needed | SC-17 | minor | `text: §7 "A demand-dependent hybrid controller that selects among them would therefore be a plausible alternative path, but it was not evaluated"` | 3 — adjacent: deployment policy | R3 (W5) | consider | re_analysis: §7 | practical_relevance |
| S7 | Aggregate copyedit: figure/table captions, reference formatting, SHA digest placement, "scale checks"→"smoke tests", soften "Algorithm is identical" | minor issues | minor | `text: §5.A "a 3x3 grid and a 1x5 corridor for scale checks"` | 4 — copyedit consolidation | EIC, R1, R2, R3, DA (Minor Issues) | consider | sentence: Abstract, §5, §6, References | readability |

### Source-Traceability Checklist

- [ ] R1 — must_fix: co-locate adjusted p-values with headline percentages
- [ ] R2 — must_fix: consistent ablation-significance framing
- [ ] R3 — must_fix: reframe coordination claim to observed metrics
- [ ] R4 — must_fix: inference unit, family rule and small-sample reports
- [ ] R5 — must_fix: censoring counts and sensitivity check
- [ ] R6 — must_fix: Max Pressure proxy calibration or qualification
- [ ] R7 — must_fix: reward/neighbour-state source map
- [ ] R8 — must_fix: communication robustness sweep
- [ ] R9 — must_fix: fairness and stakeholder premise
- [ ] R10 — must_fix: IDQN comparator confound
- [ ] S1 — should_fix: nearest related work
- [ ] S2 — should_fix: weight-sensitivity sweep
- [ ] S3 — should_fix: CI/effect-size convention
- [ ] S4 — consider: corridor travel time
- [ ] S5 — consider: per-kilometre emissions
- [ ] S6 — consider: hybrid policy evaluation
- [ ] S7 — consider: aggregated copyedit

### Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: NOT PROVIDED
- No deadline, duration or work estimate is inferred.

### Response Letter Instructions

Please use the format in the skill's `templates/revision_response_template.md` to respond to every revision item by item. Must include: response and revision description for each Required Revision; response for each Suggested Revision (adopted or reason for non-adoption); change markup; and a cross-reference table of new page numbers or paragraphs. Because this is a Major Revision, the revised manuscript will be sent for re-review.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: Exceptional transparency, but raw-p-first framing, exploratory ablation called significant, and an unisolated coordination claim are repairable claim-calibration failures.

### Reviewer 1 (Methodology) Summary
- Recommendation: Major Revision | Confidence: 5
- Key Point: Numbers reconcile exactly, but the analysed unit is evaluation seeds of one policy, n=3 cannot carry the p-values, the family is outcome-selected, and censoring is untested.

### Reviewer 2 (Domain) Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: Formulation is faithful, but the Max Pressure comparator is an unvalidated occupancy proxy, the stops reward has no detector source, and nearest related work is missing.

### Reviewer 3 (Perspective) Summary
- Recommendation: Major Revision | Confidence: 4
- Key Point: Strong scope disclosure, but communication robustness, sensing derivation, non-vehicle impacts and surge throughput/censoring are disclosed rather than evidenced.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key Challenge: Two validated CRITICALs — confounded comparator attribution and an untestable censoring rival explanation of the primary delay result.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

The suggested-reference check did not run: the skill's `scripts/` directory is not installed in this environment.

## Attachment: Reviewer Claim Check (advisory, #1002)

The reviewer claim check did not run: the skill's `scripts/` directory is not installed in this environment.

## Attachment: Acronym Check (advisory, #849)

The acronym check did not run: the skill's `scripts/` directory is not installed in this environment.

---

## Closing

We encourage you to carefully consider the reviewers' comments and submit a substantially revised manuscript. The revised manuscript will undergo another round of review. The decision package, not the author letter, is the record used by re-review.
