# Peer Review Report

```
Panel: academic-paper-reviewer full, Round 1
Seat: Peer Reviewer 3 (Perspective / cross-disciplinary)
Dispatch: separate subagent, fresh context
Peer outputs visible: no
Model family / provider: same session family and provider as the panel (not an independence claim)
Human reviewer identity: none (simulated panel)
Calibration: NOT_CALIBRATED
```

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not supplied in the brief or manuscript
- **Review Date**: 30 November 2026
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective / cross-disciplinary)

### Reviewer Identity *
Cyber-physical systems and responsible-autonomy researcher with a practical deployment perspective, specialising in sensing/communication assumptions and human-centred mobility equity.

### Review Focus *
I assess whether the claimed coordination behaviour can survive realistic sensing and communication conditions, whether the detector-derived neighbour state is deployable, and who gains or loses under the motor-vehicle-only objective. I also examine the emissions and throughput interpretation and the untested demand-dependent hybrid alternative. RL algorithm internals and multiplicity details are primarily other seats' remit.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

### Confidence Score *
4

| Score | Meaning |
|-------|---------|
| 5 | Completely within my area of expertise, I am very confident in my assessment |
| 4 | Mostly within my area of expertise, high confidence |
| 3 | Partially within my area of expertise, moderate confidence |
| 2 | Some aspects outside my expertise, somewhat uncertain about my assessment |
| 1 | Mostly outside my expertise, my opinion is for reference only |

Scope basis: core expertise in cyber-physical sensing/communication assumptions and mobility equity; adjacent knowledge of RL internals and significance testing. Confidence is a scope disclosure only and does not alter severity or decision bearing.

### Summary Assessment *
The paper formulates network signal control as a decentralised partially observable multi-agent problem and evaluates a shared-parameter Double DQN whose agents observe four neighbours and optimise a composite penalty of queue, stops, lane-level fairness and spillback, blended with neighbours' training penalties. Results on a 2x2 SUMO grid show lower waiting-time point estimates under medium and surge demand, but no headline comparison survives Bonferroni correction, and a two-signal demo shows better progression offset with slightly higher delay. From my deployment perspective the study is unusually candid: it explicitly discloses the motor-vehicle-only scope, maps every observation field to an assumed source, and refuses to overclaim the demo or the untested hybrid path. That transparency is its principal strength. The critical weaknesses are that the neighbour message is assumed noiseless and zero-latency with no robustness experiment, that no concrete sensing pathway establishes the detector-derived neighbour state, and that distributional consequences for non-motor-vehicle users are disclosed but never measured. A further artifact-level concern is that the surge waiting-time advantage coincides with the lowest completed throughput among learned controllers and high spillback, with completion counts unavailable. I recommend Major Revision: these defects are repairable through additional simulation experiments, recorded counts and reported metrics rather than a redesign of the controller.

---

## Strengths *

### S1: Explicit and unambiguous stakeholder-scope disclosure
The paper states the scope limitation in Section 3.1, repeats it in the abstract, and in Section 7 names the excluded users and the specific mechanisms (crossing phases, transit priority, pre-emption, freight) that go unmeasured. This prevents a vehicle-only result from being implicitly sold as a multi-modal benefit, which is the single most common overreach in applied signal-control papers.
**Evidence Anchor**: `text: §7 Stakeholder scope "The objective in Section 3.1 and every reported metric are motor-vehicle measures"`

### S2: Observation fields mapped to assumed sources and cadence
Table A, together with Section 3.2, distinguishes simulator state from directly measurable detector outputs and states the zero-latency, no-loss assumption explicitly rather than burying it. This makes the deployment gap auditable by readers.
**Evidence Anchor**: `text: §3.2 Observation "Fields marked simulated are simulator state that a physical deployment would need to obtain from detectors or a message"`

### S3: Correct handling of throughput-confounded emissions
The manuscript refuses to present raw CO2 as an efficiency measure, reports a per-vehicle figure instead, and states why per-vehicle-kilometre emissions are unavailable. This is methodologically honest about a metric that is frequently misused.
**Evidence Anchor**: `text: §7 Emissions and throughput "Raw CO2 totals scale with throughput, so they are not an emission-efficiency measure"`

### S4: Calibrated framing of the untested hybrid path
The paper identifies that different controllers win in different demand regimes but explicitly declines to claim that a switching policy would improve performance. This is appropriate restraint from a deployment standpoint.
**Evidence Anchor**: `text: §7 Demand-dependent hybrid policy "we do not claim that such a hybrid would improve performance"`

### S5: Coordination demo reports the unfavourable metric
The two-signal demonstration reports the higher mean waiting time of the linked variant alongside the favourable offset, throughput and spillback results, and explicitly declines to read the demo as a delay improvement.
**Evidence Anchor**: `text: §6.3 Coordination demo "not as evidence of lower per-vehicle delay"`

---

## Weaknesses *

### W1: No robustness testing of the neighbour message
**Problem**: The perceived coordination benefit depends on neighbour observations (A1 removal produces the largest medium-demand point-estimate penalty), yet the main experiments assume noiseless, zero-latency delivery at 5 s cadence and no experiment varies latency, packet loss, detector dropout or message staleness. Section 7 acknowledges the gap and defers it to future work, but the contribution is motivated partly as a lightweight detector-based deployment.
**Evidence Anchor**: `absence: §7 Sensing and communication — expected a latency, packet-loss and detector-failure sensitivity experiment for the neighbour message; checked §3.2, §5.2, §5.4, §6.3, §7`
**Why it matters**: A CPS controller whose advantage rests on a one-hop link is not demonstrated to be deployable until the link is impaired. Without a robustness curve, the reader cannot tell whether the A1-to-proposed gap survives realistic 100–500 ms delays or intermittent missing neighbours, or whether the policy degrades gracefully to the local-only fallback.
**Suggestion**: Add a sensitivity study in which communication delay (e.g. 0, 1, 2, 3 decision steps), packet-loss probability and detector-failure rate are swept for the proposed controller and A1, reporting waiting time and offset error; include a graceful-degradation rule for missing neighbour slots.
**Severity**: Major
**Confidence**: 5 — core expertise: cyber-physical sensing and communication assumptions

### W2: Detector-derived neighbour state is assumed rather than established
**Problem**: Table A assigns neighbour phase, elapsed green and mean halting ratio to a "short-range message from adjacent controller, or upstream detector proxy", and downstream occupancy to a "simulated/assumed available" detector, but no derivation, calibration or feasibility argument is given for obtaining these quantities from physical detectors. The observation vector also includes outgoing-lane occupancy that the text concedes is simulator state.
**Evidence Anchor**: `absence: Table A and §7 Sensing and communication — expected a concrete derivation of neighbour phase, elapsed green and halting ratio from detectors or messages at 5 s cadence; checked Table A, §3.2, §5.2, §7`
**Why it matters**: The claimed reproducibility and low-cost deployment hinge on this mapping. If neighbour phase and elapsed green require dedicated controller-to-controller messaging rather than existing loops, the "lightweight detector configuration" framing and the parameter-count scalability argument lose practical force, and the partial-observability problem is effectively solved by an uncosted communication channel.
**Suggestion**: Specify the minimal hardware and message payload required, show how occupancy-based estimates of halting ratio are calibrated against ground truth, and quantify the additional communication infrastructure needed per junction.
**Severity**: Major
**Confidence**: 4 — core expertise: detector-derived state feasibility

### W3: Distributional consequences are disclosed but never assessed
**Problem**: Section 7 lists pedestrians, cyclists, transit riders, emergency vehicles and freight as excluded and describes plausible mechanisms, but no metric, proxy or sensitivity analysis of any of these effects is reported, and the lane-level fairness term is never connected to realised equity between road-user groups. Section 3.1 additionally calls the penalty a surrogate for "network-wide traveller delay" before narrowing the scope, leaving a wording tension.
**Evidence Anchor**: `absence: §7 Stakeholder scope — expected any quantitative or qualitative distributional analysis of phase/offset effects on non-motor-vehicle users; checked §3.1, §3.4, §5.2, Table 2, §7`
**Why it matters**: Disclosure avoids deception but does not resolve the practical-significance question. Signal timing reallocates waiting time and safety risk across modes; a controller that reduces vehicle delay by lengthening or mistiming crossing phases may improve one aggregate while worsening a vulnerable group, which is exactly the distributional harm a responsible-autonomy framing should surface.
**Suggestion**: Add at least one non-vehicle proxy (pedestrian waiting or crossing-opportunity count, transit delay, or emergency pre-emption interruption) to the evaluation, or explicitly narrow all "network-wide" wording and state that no equity claim is intended; explain why the lane-level standard deviation is a credible proxy for approach-level equity.
**Severity**: Major
**Confidence**: 5 — core expertise: human-centred mobility equity

### W4: Emissions claim limited to unnormalised, untested per-vehicle CO2
**Problem**: Per-vehicle-kilometre emissions cannot be computed because trip distances were not retained, and no significance test is applied to either the raw or per-vehicle CO2 figure. The reported medium-demand comparison therefore rests on a throughput-dependent ratio with unknown uncertainty.
**Evidence Anchor**: `text: §7 Emissions and throughput "Per-vehicle-kilometre emissions cannot be reported because trip distances are not recorded"`
**Why it matters**: Environmental performance is a primary motivation for adaptive signal control in the introduction; without distance normalisation and uncertainty, the paper cannot support even a modest emissions claim, and the direction of the effect could change if route lengths differ across controllers.
**Suggestion**: Record per-vehicle route length from SUMO tripinfo and report CO2 per vehicle-kilometre with the same evaluation-seed variability already used for waiting time; label the result exploratory if multiplicity is not adjusted.
**Severity**: Minor
**Confidence**: 4 — adjacent field: environmental metrics in traffic simulation

### W5: Demand-dependent hybrid alternative left entirely unevaluated
**Problem**: The manuscript documents that Max Pressure wins at low demand, the proposed controller at medium and surge, and lambda-zero or IDQN at high demand, then offers a switching hybrid only as future work. No hybrid policy is implemented or bounded, and no estimate of the cost of regime detection is given.
**Evidence Anchor**: `text: §7 Demand-dependent hybrid policy "A demand-dependent hybrid controller that selects among them would therefore be a plausible alternative path, but it was not evaluated"`
**Why it matters**: For a practitioner the most consequential question is whether to switch controllers by regime, not which single controller to deploy; leaving it untested limits the actionable value of the systematic comparison the paper otherwise provides.
**Suggestion**: Implement a simple demand-threshold hybrid using the existing baselines and report its performance, or state explicitly what additional evaluation budget would be required and why regime switching is infeasible within the current learner.
**Severity**: Minor
**Confidence**: 3 — adjacent field: deployment policy alternatives

### W6: Surge waiting-time advantage conflicts with throughput and spillback
**Problem**: In the released artifact, the surge/proposed row has the lowest completed throughput among learned controllers (864.333 vehicles) and a spillback fraction of 0.361, higher than IDQN (0.335), A1 (0.326) and A3 (0.323). Section 7 states that waiting time uses completed trips only and that generated, arrived and unresolved counts were not retained, so the surge delay advantage may be partly a completed-trip selection effect rather than a network improvement.
**Evidence Anchor**: `dataset: results/tables/means.csv — surge/proposed row: throughput 864.333 vehicles and spillback_frac 0.361`
**Why it matters**: The surge scenario is one of only two headline regimes. If the lower mean waiting time is accompanied by fewer completions and more spillback time, the deployment-relevant interpretation reverses: the controller may be holding vehicles in the network rather than clearing them.
**Suggestion**: Record generated, arrived and unresolved vehicle counts per evaluation seed and report a censoring-robust waiting-time or completion-rate sensitivity check alongside the surge result; qualify the surge claim if the effect does not survive.
**Severity**: Major
**Confidence**: 4 — adjacent field: interpreting released simulation artifacts

---

## Detailed Comments *

### Title & Abstract
- The title accurately advertises neighbour awareness, composite reward and coordination, and the abstract correctly labels the work as an integration rather than a new algorithm.
- The abstract states the vehicle-only scope in its final sentence, which is commendable, but it leads with "coordination-related behaviour" framing; a reader skimming the first half could miss the scope restriction. Consider moving the scope sentence earlier or adding it to the keyword-adjacent summary.

### Introduction
- The motivation that a controller can "move congestion rather than remove it" is persuasive and directly motivates the spillback term.
- The paper is explicit that the contribution is the penalty composition and its evaluation, which sets realistic expectations for a cross-disciplinary reader.

### Literature Review / Theoretical Framework
- Literature coverage is primarily Reviewer 2's remit. From my perspective the bounded research-gap statement is appropriately modest and does not claim priority, which is appropriate for an integration study.
- No multi-modal or responsible-autonomy literature is cited to contextualise the stakeholder-scope discussion in Section 7; adding one or two references would make that discussion better grounded in a known framework rather than an ad hoc disclaimer. (Primarily a suggestion, not a finding.)

### Methodology / Research Design
- Observation design and cadence are clearly specified in Section 3.2 and Table A, and the 5 s decision interval with 3 s yellow and 10–60 s green constraints is plausible for controller integration; see W1 and W2 for the missing robustness and sensing derivation.
- The execution-time separation (state message at run time, rewards only in centralised training) is correctly documented and avoids a common leakage error.
- The fairness term is defined across detector lanes rather than turning movements; the authors acknowledge this, but the discussion in Section 7 should connect it more explicitly to the equity question raised in W3.

### Results / Findings
- Table 2 is careful to name the best comparator per metric rather than declaring a single winner, which prevents an overly favourable reading of secondary metrics.
- The two-signal demo reports the higher waiting time for the linked variant (34.82 s versus 32.92 s) and is appropriately described as an existence demonstration; see S5.
- The surge throughput and spillback values in the released artifact warrant the sensitivity check described in W6; this is the most consequential result-level gap from a deployment viewpoint.
- Figures 1 and 2 are referenced but the transmitted text provides only file paths, so panel-level interpretation relies on the accompanying image files rather than descriptive captions.

### Discussion
- Section 7 is the strongest part of the paper for my seat: it addresses stakeholder scope, sensing assumptions, emissions normalisation, protocol deviations and the unexplored hybrid path in separate, explicitly labelled paragraphs.
- However, these paragraphs stop at disclosure. The stakeholder and sensing discussions need at least one measured or bounded analysis to move from transparency to evidence (W1, W3).
- The statement that AI-assisted tools were used, with research decisions retained by the authors, is appropriately clear.

### Conclusion
- The conclusion faithfully restates the adjusted p-values, the non-superiority at low and high demand, and the scenario-dependence of blending; it does not over-infer from the demo.
- Future work lists the correct repair items (latency and detector-failure studies, censoring counts, per-kilometre emissions, hybrid evaluation), but presents them as indefinite future directions rather than commitments needed to support the current claims; see W1, W4, W5, W6.

### References
- The cited set covers the classical, RL and multi-agent literature relevant to the controller design.
- From my focus, there is no citation supporting the stakeholder or responsible-autonomy framing; this is a minor integration gap rather than a correctness problem.

---

## Questions for Authors *

1. What is the concrete sensing and message architecture that supplies neighbour phase, elapsed green and mean halting ratio at 5 s cadence on physical detectors, and how does the A1-to-proposed gap change when latency, packet loss or detector dropouts are introduced?
2. Beyond the disclosure in Section 7, which non-motor-vehicle users are most affected by the phase and offset changes, and can you report even a single proxy measure (pedestrian crossing opportunity, transit delay or pre-emption interruption) from the existing SUMO runs?
3. Under surge demand the proposed controller records 864.333 completed vehicles and a 0.361 spillback fraction, the weakest throughput among learned controllers; were generated, arrived and unresolved vehicle counts recorded, and could the lower mean waiting time be a completed-trip selection effect?
4. Is a demand-threshold hybrid that delegates low demand to Max Pressure and high demand to Webster or lambda-zero implementable within your framework, and what additional evaluation would be needed to establish whether it dominates the single-controller policy?

---

## Minor Issues

**Non-finding channel (#574 A2/A3 boundary):** these are copyedit-level items below the finding threshold and carry no severity, anchor or confidence.

### Language / Grammar
- Section 3.1: "surrogate for network-wide traveller delay" sits awkwardly beside the immediate statement that all metrics are motor-vehicle measures; change to "network-wide motor-vehicle delay".
- Section 6.3: the SHA-256 digest is embedded in a long prose sentence; move it to a short artifact-manifest note for readability.

### Citation Format
- Reference [12]: the URL escapes underscores as `deeprl\_signal\_control`, which renders literally in Markdown; use a plain URL or encode the underscores.

### Figures and Tables
- Figure 1 and Figure 2 are cited by filename only in the transmitted text; add captions that name the panels and the quantity plotted.
- Table 2's third row label "Best comparator (named)" is clear but could specify that it excludes the proposed controller in the caption rather than only in the footnote.

### Layout
- Table A appears at the end of Section 3.4 although it documents fields defined in Section 3.2; consider moving it directly after the observation equation.
- Section 7's "A. Acknowledged limitations and pending work" is a subsection of Discussion but reads as a stand-alone checklist; consider a labelled paragraph or an appendix.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never
self-upgrade from a candidate profile. Live package application remains
unavailable until a closed profile artifact and replay validator ship.

Criterion source for every row: `criteria_binding_unavailable` (no target journal or venue was confirmed).

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | criteria_binding_unavailable | NOT_ASSESSED | — | Framed explicitly as integration of established components; novelty judgement is outside my remit. | Literature-coverage and novelty expertise not my seat. | No |
| Methodological Rigor | criteria_binding_unavailable | PARTLY_MEETS | W1 absence anchor; W6 dataset anchor | Design and protocol deviations are documented, but no communication-impairment test and no censoring check for the surge headline. | I do not audit multiplicity derivations; those belong to Reviewer 1. | Yes |
| Evidence Sufficiency | criteria_binding_unavailable | PARTLY_MEETS | W2 absence anchor; W3 absence anchor; W4 text anchor | Sensing feasibility, distributional effects and distance-normalised emissions are disclosed but not evidenced. | Assessment limited to my deployment and equity focus. | Yes |
| Argument Coherence | criteria_binding_unavailable | MEETS | S1 text anchor; S4 text anchor | Claims are consistently calibrated; minor wording tension between "network-wide" and vehicle-only scope. | No venue-specific coherence standard available. | No |
| Writing Quality | criteria_binding_unavailable | MEETS | S2 text anchor | Observation sources, assumptions and limitations are stated clearly and in a structured way. | Copyedit items are in Minor Issues, not findings. | No |
| Literature Integration | criteria_binding_unavailable | NOT_ASSESSED | — | Primarily Reviewer 2's remit; only the absent stakeholder literature is noted as a suggestion. | No independent completeness check performed. | No |
| Significance & Impact | criteria_binding_unavailable | PARTLY_MEETS | W3 absence anchor; W5 text anchor | Practical significance is constrained by vehicle-only objective, unvalidated sensing and an unevaluated hybrid alternative. | Impact judged from a deployment/equity perspective only. | Yes |

The unresolved decision-bearing criteria are Methodological Rigor (communication robustness and surge censoring), Evidence Sufficiency (sensing derivation, distributional metrics, per-kilometre emissions) and Significance & Impact (practical relevance to non-vehicle users and regime switching). All three are repairable by new simulation runs, recorded counts and additional reported metrics rather than by redesigning the controller, so they support Major Revision rather than rejection. Strengths on Argument Coherence and Writing Quality do not offset these partially met criteria.
