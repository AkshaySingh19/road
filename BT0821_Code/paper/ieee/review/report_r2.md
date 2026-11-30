```
Panel: academic-paper-reviewer full, Round 1
Seat: Peer Reviewer 2 (Domain)
Dispatch: separate subagent, fresh context
Peer outputs visible: no
Model family / provider: same session family and provider as the panel (not an independence claim)
Human reviewer identity: none (simulated panel)
Calibration: NOT_CALIBRATED
```

# Peer Review Report

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not provided
- **Review Date**: 30 November 2026
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain) — Card #3.

### Reviewer Identity *
Senior transportation-systems researcher specialising in traffic signal control, max-pressure theory and RL-based adaptive control, familiar with both classical fixed-time formulations and recent learning-based controllers.

### Review Focus *
I assess domain fidelity of the classical and pressure-based formulations, the observation/reward definitions against detector feasibility and their stated sources, the fairness and spillback definitions including the two occupancy thresholds, the completeness of the cited set behind the bounded research-gap claim, and the distributional consequences of the motor-vehicle-only objective. Advanced multiplicity correction and cross-disciplinary stakeholder theory are outside my remit and are not assessed here.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

### Confidence Score *
**4** — Mostly within my area of expertise, high confidence.

Scope basis: traffic signal control, Webster/max-pressure theory and detector-derived state are core expertise; the multi-agent RL internals and multiplicity-adjusted inference are partly outside my scope and are not the basis of my findings.

### Summary Assessment *
This paper evaluates a shared-parameter Double DQN for a 2x2 signalised grid in which each agent observes a four-neighbour summary and is trained with a penalty combining queue, stops, lane-level fairness and downstream spillback, blended with neighbours' penalties. Experiments across four demand regimes compare Webster fixed-time, actuated control, a detector-occupancy Max Pressure proxy and IDQN, with five ablations and a two-signal offset demonstration. From a traffic-engineering perspective the formulation is careful: Webster's cycle formula and the signal-timing constraints are faithful, simulator-only fields are explicitly flagged, and the motor-vehicle-only objective and excluded users are stated rather than implied. The main strengths I found are exactly this fidelity of the classical formulations and the explicit scope disclosures. The main weaknesses are an unvalidated substitution of lane occupancy for Varaiya's turn-ratio-weighted queue pressure in the Max Pressure comparator, an unstated detector source for the stops term of the reward, and a related-work set that omits closely related composite-reward and neighbour-aware deep-RL studies. Because the authors themselves decline statistical superiority and explicitly bound their novelty claim, these defects weaken domain fidelity and positioning rather than invalidate the reported point estimates. I recommend Major Revision: the study survives, but comparator fidelity, detector-source accounting and related-work completeness require substantial revision before the engineering claims can be relied upon.

---

## Strengths *

### S1: Classically correct Webster benchmark statement
The paper states the canonical Webster cycle expression with the correct roles of lost time and critical flow ratios, and correctly characterises it as a stationary-demand benchmark that cannot respond to the surge scenario. This anchors the fixed-time comparator in the standard traffic-engineering formulation rather than an ad hoc plan.
**Evidence Anchor**: `equation: §2.1 — Webster C_0=(1.5L+5)/(1-Y) with L lost time and Y sum of critical flow ratios`

### S2: Honest, bounded research-gap claim
The research gap is explicitly scoped to the enumerated methods and refuses absolute priority. This is the appropriate historiographic stance for an integration paper and prevents the reader from mistaking a composed reward for an algorithmic novelty.
**Evidence Anchor**: `text: §2.3 "This gap statement is bounded to the cited set; we make no claim of absolute priority or of an empty literature."`

### S3: Experimentally realistic phase-duration safeguards
Minimum and maximum green and an inserted yellow are enforced in the environment, so the learner cannot command unsafe phase durations. This is a meaningful domain safeguard that many RL signal-control studies omit.
**Evidence Anchor**: `text: §3.3 "A green phase must last at least 10 s and is forced to end after 60 s."`

### S4: Explicit simulator-state versus hardware-output distinction
The paper labels fields that are simulator state rather than claimed detector measurements, which is essential for interpreting a detector-level coordination claim honestly.
**Evidence Anchor**: `text: §3.2 "are simulator state that a physical deployment would need to obtain from detectors or a message"`

### S5: Explicit motor-vehicle-only scope disclosure
The objective and all metrics are clearly declared to concern motor vehicles only, and the mechanisms affecting excluded road users are named rather than silently assumed away. This avoids the common error of presenting a vehicle-delay optimum as a multimodal network benefit.
**Evidence Anchor**: `text: §7 "The objective in Section 3.1 and every reported metric are motor-vehicle measures."`

---

## Weaknesses *

### W1: Max Pressure comparator replaces queue pressure with unvalidated lane occupancy
**Problem**: Varaiya's pressure is defined from queue counts weighted by turn ratios and saturation flow; the implementation instead selects a phase from the difference of incoming and outgoing lane occupancies, with no stated mapping from occupancy to vehicle count, no turn-ratio or saturation-flow weighting, and no check that the theoretical stability conditions of max-pressure control are approximated.
**Evidence Anchor**: `text: §2.1 "in our implementation, detector lane occupancy is used as a detector-level proxy for this queue/pressure variable"`
**Why it matters**: Occupancy is a time-fraction measurement and is not linearly equivalent to queue length; it depends on detector geometry, vehicle length and fleet composition. The paper calls Max Pressure a "strong rule-based comparator" and draws regime conclusions from it (best at low demand, indistinguishable at medium), but those conclusions are about a proxy whose fidelity to max-pressure theory is untested. A reader cannot tell whether the proposed controller fails to beat max-pressure control or merely fails to beat a weakened surrogate of it.
**Suggestion**: Calibrate or at least bound the occupancy-to-queue mapping (e.g. report the implied storage count at the two thresholds), include turn ratios or saturation flows in the pressure term or justify their omission, and add a sensitivity check with a queue-count pressure implementation before using Max Pressure as the theoretical benchmark.
**Severity**: Major
**Confidence**: 5 — core expertise: max-pressure theory and detector-based state estimation.

### W2: No stated detector source or cadence for the stops term of the reward
**Problem**: The composite penalty's stops component uses a count of moving-to-halted transitions on incoming lanes, yet Table A enumerates sources and cadences only for observation fields; no detector source, aggregation rule or cadence is given for this reward signal, which cannot be read directly from a single stop-line occupancy detector without vehicle tracking or dual-loop speed classification.
**Evidence Anchor**: `absence: Table A — expected a detector source and cadence for the reward signal n^{m->h}; checked Table A, §3.4, §5.4, §7`
**Why it matters**: The contribution is advertised as a lightweight detector-level penalty composition. If one of its four terms requires trajectory-level information that the stated sensing configuration does not supply, the deployability claim for the composite reward is weaker than presented, and the ablation attributing a benefit to that term rests on a signal that could not be reproduced in the field.
**Suggestion**: Add the reward signals (not only observations) to the source map, state explicitly how moving-to-halted transitions are derived from detector data, or recompute the term from the same stop-line occupancy stream used for the halting ratio and report the resulting change.
**Severity**: Major
**Confidence**: 4 — core expertise: traffic detector data and signal-control state estimation.

### W3: Bounded gap claim omits closely related composite-reward and neighbour-aware work
**Problem**: The related-work enumeration and the resulting gap categories omit prominent studies that combine learned pressure/composite penalties with multi-agent or neighbour-state coordination. The claim is explicitly bounded to the cited set, but that set is incomplete in precisely the two dimensions the paper claims as its contribution.
**Evidence Anchor**: `absence: §2 Related Work — expected discussion of closely related learned composite-reward and neighbour-aware deep-RL signal-control studies; checked §2.1, §2.2, §2.3, References`
**Why it matters**: A reader assessing whether this penalty composition or its one-hop neighbour summary has already been studied cannot do so from the cited set. The bounded phrasing limits the logical damage but does not remove the practical need to position the work against the nearest prior art; this bears directly on the Originality and Literature Integration judgements below.
**Suggestion**: Add the nearest composite-reward and graph/neighbour-state coordination studies to §2, state explicitly which of the three gap categories they fall into, and restate the bounded gap claim after that comparison.
**Severity**: Major
**Confidence**: 4 — core expertise: RL-based adaptive signal control literature.

### W4: Neighbour phase and elapsed green justified by an unsubstantiated "upstream detector proxy"
**Problem**: Table A offers two alternative sources for the neighbour fields; the short-range message path is feasible, but the alternative of recovering another signal's current phase and normalised elapsed green from an upstream detector is asserted without mechanism or validation.
**Evidence Anchor**: `text: Table A "Short-range message from adjacent controller, or upstream detector proxy"`
**Why it matters**: The neighbour observation is the largest medium-demand ablation point estimate, so the physical realism of how those fields are obtained matters for the coordination claim. The paper assumes noiseless zero-latency delivery and offers A1 as a fallback, but the fallback comparison is non-significant, so the value of the neighbour message is not established independently of the sensing assumption.
**Suggestion**: Either drop the detector-proxy alternative and rely solely on the stated message channel, or specify and test a reconstruction method for phase and elapsed green from upstream detector arrivals.
**Severity**: Minor
**Confidence**: 4 — core expertise: detector-based signal state observation.

### W5: Fairness term conflates within-approach and between-approach dispersion
**Problem**: The fairness penalty is the standard deviation of halting ratios over all incoming detector lanes, with no separation of lanes belonging to the same approach and no weighting by demand, yet it is labelled and justified as lane-level or approach-level equity.
**Evidence Anchor**: `equation: §3.4 — F_i = std over incoming lanes of halting ratio x_{iℓ}; within-approach dispersion treated as unfairness`
**Why it matters**: With two lanes per approach, dispersion across eight lanes can be driven by imbalance within a single approach rather than by inequity between competing approaches or users, so minimising this term does not necessarily produce the distributional outcome implied by the word "fairness". The paper partially discloses this, but the weight justification still relies on the equity interpretation.
**Suggestion**: Report the fairness ablation with the term restricted to between-approach dispersion, and rename the quantity as a lane-balance regulariser unless a movement- or user-level equity interpretation is demonstrated.
**Severity**: Minor
**Confidence**: 5 — core expertise: fairness definitions in signal control.

### W6: The two occupancy thresholds lack a physical storage calibration
**Problem**: The reward uses a spillback threshold of 0.6 while the diagnostic flags 0.9; the paper correctly notes they are different quantities by design, but gives no occupancy-to-vehicle-count or storage-fraction calibration for either value.
**Evidence Anchor**: `equation: §3.4 — B_i threshold θ=0.6 versus diagnostic threshold 0.9; no occupancy-to-storage calibration reported`
**Why it matters**: Without a mapping from occupancy to stored vehicles, neither threshold can be interpreted as a physical spillback risk, so the claim that the lower threshold "starts penalising incoming spillback risk before a lane is nearly full" is asserted rather than demonstrated for these links and vehicle lengths.
**Suggestion**: State the detector length, effective vehicle length and 300 m link storage implied by each threshold, and relate the 0.6 value to the queue-count pressure used by the comparator.
**Severity**: Minor
**Confidence**: 4 — adjacent domain knowledge: detector occupancy and link storage geometry.

---

## Detailed Comments *

### Title & Abstract
The title accurately signals a neighbour-aware Double DQN with a composite reward and does not claim algorithmic novelty, which is consistent with the manuscript's framing. The abstract is appropriately cautious about statistical support, but its phrase "coordination-related behaviour" is not defined operationally; from a domain standpoint it would be clearer to name the observed quantities (offset error and spillback fraction) explicitly, since the waiting-time point estimates do not survive multiplicity correction and the paper itself declines a delay-superiority claim.

### Introduction
The coupling motivation (a green that drains one approach can create downstream spillback) is domain-correct and well stated. The contribution list correctly attributes parameter sharing and one-hop neighbour state to MA2C and disclaims priority for deep Q-learning on signals. The claim that local queue rewards provide "no explicit incentive" for fairness or downstream clearance is fair for the cited queue-only controllers but is too broad given learned pressure-aware rewards already in the literature; this connects to W3.

### Literature Review / Theoretical Framework
Webster's formula is stated correctly (S1). The Max Pressure discussion is the weakest part of the framework: Varaiya's pressure is a turn-ratio- and saturation-flow-weighted queue difference, and the stability result is conditional on serving a phase that maximises that pressure; substituting occupancy without a mapping or weighting (W1) changes the object being compared. PressLight and the fairness study are cited, but the nearest learned composite-reward and graph/neighbour coordination work is absent (W3), so the three-category gap statement is not a complete partition of the relevant set. The bookkeeping about spatial discounting in MA2C is accurate and the decision to restrict blending to one uniform hop is properly attributed.

### Methodology / Research Design
The action model, 5 s decision interval, yellow insertion and minimum/maximum green are domain-realistic (S3). The observation dimension check (2+1+16+8+20 = 47) is arithmetically correct, and the simulator-state disclosure is commendable (S4). My domain concerns are in the reward and observation sourcing: the stops term has no source entry (W2), the detector-proxy path for neighbour fields is unsubstantiated (W4), the fairness statistic conflates within- and between-approach imbalance (W5), and the two thresholds have no storage interpretation (W6). I do not assess the evaluation-seed unit of analysis, Bonferroni family, or ddof convention here; those are outside my scope.

### Results / Findings
The domain reading of the results is appropriately restrained: Max Pressure wins at low demand, Webster and IDQN are at least as good at high demand, and no headline comparison survives the stated multiplicity family. Table 2 correctly names a best comparator per column rather than implying a single dominant baseline, and the observation that IDQN has the lowest spillback fraction is an honest counterpoint. The ablation narrative is careful not to interpret the negative $\lambda=0$ pooled change as evidence that blending is harmful. My reservation is that all these comparisons inherit the comparator-fidelity issue of W1: "Max Pressure" here is an occupancy proxy, so "Max Pressure is best at low demand" should be read as "the occupancy-difference rule is best at low demand."

### Discussion
The stakeholder-scope paragraph is a genuine strength (S5): it names pedestrians, cyclists, transit riders, emergency vehicles and freight, and states that bus priority and emergency pre-emption are absent. From a domain perspective I would add that the lane-level fairness term does not act on any of those mechanisms (W5), so even the distributional objective is vehicle-internal. The sensing paragraph is candid about noiseless zero-latency assumptions, but the A1 fallback being non-significant leaves the neighbour-message value unestablished. The emissions discussion correctly notes that per-vehicle-kilometre values are unavailable; this is a throughput-confounding issue rather than a modelling error. The hybrid-policy paragraph is appropriately labelled as an untested path, not a result.

### Conclusion
The conclusion does not over-infer: it reports adjusted p-values alongside raw ones, concedes that no headline comparison survives multiplicity correction, and limits the two-signal result to offset error and spillback rather than delay. This is well calibrated to the evidence. It could be strengthened domain-wise by conditioning the phrase "coordinated traffic signal control" on the demonstrated quantities, given that delay benefits are not established and the comparator is a proxy.

### References
The set covers the classical benchmark, max-pressure origins, foundational DQN and Double DQN, MA2C, MPLight, PressLight, a fairness study and SUMO, which is a reasonable backbone. It is incomplete in the two areas raised in W3, and the formatting points below are copyedit-level.

---

## Questions for Authors *

1. What calibration or validation supports the use of lane occupancy in place of turn-ratio- and saturation-flow-weighted queue counts in the Max Pressure baseline, and how would the low- and medium-demand conclusions change under a queue-count implementation?
2. From which detector measurement is the moving-to-halted transition count for the stops term derived, and can the composite reward be recomputed from the same detector streams that supply the halting ratios and outgoing occupancies?
3. Which of the three gap categories in §2.3 would IntelliLight-style learned composite rewards and CoLight-style neighbour/graph coordination fall into, and does adding them change the bounded research-gap statement?
4. Is the fairness standard deviation computed over both lanes of each approach, and if so, why is within-approach imbalance treated as unfairness rather than only between-approach imbalance?

---

## Minor Issues

**Non-finding channel:** the items below are copyedit-level and carry no Severity, Evidence Anchor or Confidence fields.

### Language / Grammar
- Reference [7] contains a duplicated qualifier ("no. Technical Paper No. 39").
- §6.A uses "at least as good as the proposed controller" for a set of controllers with non-significant differences; "no worse in point estimate" would be more precise.
- Abstract uses "coordination-related behaviour" without an operational definition (see Detailed Comments).

### Citation Format
- Reference [12] renders backslash-escaped underscores (`deeprl\_signal\_control`) in the printed bibliography; normalise to plain or italic text.
- Access-date style is inconsistent across web sources; only [12] carries an access date.
- Reference [13] embeds "PMLR 162" inline rather than in a consistent proceedings/volume field.

### Figures and Tables
- Table 2 shows only the Webster baseline row plus an aggregated "best comparator" row, so three baselines are named but not tabulated; showing all four would make the comparison auditable.
- Figure 1 is referenced by filename rather than a conventional caption in §6.B; the two-signal timeline image in §6.C is likewise not given a figure number.
- Table A is placed inside §3.4 while Tables B–F appear later; a single table list would aid navigation.

### Layout
- Table numbering runs A, B, C, then D, E, F across sections; this is internally consistent but non-sequential relative to appearance order.
- The two-signal demo paragraph in §6.C combines artifact provenance, SHA-256 digest and interpretation in one dense paragraph; splitting provenance from interpretation would improve readability.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never self-upgrade from a candidate profile. Live package application remains unavailable until a closed profile artifact and replay validator ship.

Criterion source for every row below: `criteria_binding_unavailable` (no target venue was confirmed).

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | `criteria_binding_unavailable` | PARTLY_MEETS | W3; S2; §1 contribution list | Novelty is properly disclaimed, but the bounded gap is drawn from an incomplete cited set. | Domain literature knowledge only; no exhaustive search performed. | Yes — repairable by adding nearest prior art and restating the gap. |
| Methodological Rigor | `criteria_binding_unavailable` | PARTLY_MEETS | W1, W2, W4, W6; S3 | Domain-level rigour is sound in timing constraints and observation bookkeeping, but comparator fidelity and reward-source accounting are incomplete. | Multiplicity, seed units and ddof conventions not assessed (outside my scope). | Yes — repairable by calibration and source documentation. |
| Evidence Sufficiency | `criteria_binding_unavailable` | PARTLY_MEETS | W1; §6.A; Table C as reported | Point estimates are reported and claims are calibrated to them, but the headline comparisons do not survive correction and the comparator may be a weak surrogate. | Statistical assessment deferred to the methodology seat. | Partly — not repairable without new runs, but current claims are already qualified. |
| Argument Coherence | `criteria_binding_unavailable` | MEETS | S2, S5; §7 limitations | Claims track evidence closely; no multimodal or statistical over-inference found. | No domain-level incoherence detected. | No |
| Writing Quality | `criteria_binding_unavailable` | MEETS | Detailed Comments above; Minor Issues | Structure is clear and limitations are explicit; only copyedit items remain. | Formatting items only. | No |
| Literature Integration | `criteria_binding_unavailable` | PARTLY_MEETS | W3; References | Backbone references are appropriate, but closely related composite-reward and neighbour-aware studies are missing. | Not a systematic literature review. | Yes — repairable by citation and repositioning. |
| Significance & Impact | `criteria_binding_unavailable` | PARTLY_MEETS | S1, S3; W1; Table D | The problem is field-relevant and the formulation is faithful, but evidence comes from a 2x2 grid under a scaled budget and the comparator fidelity is uncertain. | Generalisation claims are already limited by the authors. | Partly — bounded by design, not a blocker from this seat. |

The unresolved decision-bearing criteria from my seat are Originality, Literature Integration and the domain-fidelity component of Methodological Rigour. All three are repairable by bounded, documentable work: add the nearest related studies and restate the gap, document or derive the detector source for each reward term, and calibrate or qualify the occupancy-based Max Pressure proxy. Evidence Sufficiency is not repairable within the released data, but the manuscript's own claims are already qualified to match it, so it does not block acceptance from this seat on its own. The strengths on Argument Coherence and Writing Quality do not offset the three PARTLY_MEETS judgements above; I do not trade one criterion against another.

I recommend Major Revision rather than Minor because the fixes require rewording of the comparative claims in §2, §6 and §8, a new source map for reward signals, and either calibration or an explicit downgrading of the Max Pressure comparator — substantial revision with re-review, while the central integration study survives.
