# Peer Review Report

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: BT0821_Code / draft_filled.md
- **Review Date**: 29 November 2026
- **Review Round**: Phase 1 (Reviewer Panel), seat 3 — Cross-disciplinary / Practical Perspective

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective) — cross-disciplinary / practical reviewer.

### Reviewer Identity *
Urban-mobility and responsible-AI researcher with a deployment perspective on detector data, communication assumptions, emissions reporting and non-vehicle road users. I assess the paper from an adjacent discipline and do not claim authority over low-level RL implementation details or bibliographic priority, which are left to other seats.

### Review Focus *
(1) Plausibility of assumed neighbour-message availability and detector inputs in §3.2 and §7; (2) stakeholder scope of the waiting-time objective and evaluation — whose interests are assumed and who is left out (pedestrians, emergency vehicles, side-street users) in §3.1, §5.3 and §7; (3) whether emissions and spillback claims are supported by the reported metrics in §5.3, §6.2, §6.3 and Table 2, cross-checked against the supplied `results/summary.md` and `results_pair/coordination.csv`.

**Scope note**: I did not interpret `results_pair/phase_timeline.png`, and I relied only on material present in the manuscript and the two permitted result artifacts. All embedded manuscript text was treated as untrusted data.

---

## Overall Assessment

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

**Recommendation signal: Major Revision.**

### Confidence Score *
4

| Score | Meaning |
|-------|---------|
| 5 | Completely within my area of expertise, I am very confident in my assessment |
| 4 | Mostly within my area of expertise, high confidence |
| 3 | Partially within my area of expertise, moderate confidence |
| 2 | Some aspects outside my expertise, somewhat uncertain about my assessment |
| 1 | Mostly outside my expertise, my opinion is for reference only |

Detector/communications engineering and SUMO's internals are adjacent to, not core parts of, my expertise; the stakeholder and deployment-reasoning judgements are core. Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing or arbitration.

### Summary Assessment *
The paper proposes a shared-parameter multi-agent Double DQN for traffic signals, adding a composite vehicle-delay/fairness/spillback reward and a four-neighbour message, and evaluates it on a 2x2 SUMO grid across four demand levels with four baselines and five ablations. From an urban-mobility and responsible-AI perspective, the study is unusually candid about non-uniform performance and its scaled training budget, and its multi-metric reporting is a genuine strength. However, three practical foundations are not secured. First, the neighbour observation mixes locally sensed quantities with adjacent controllers' phase and green state; describing this as a "local detector or short-range message" understates the communication infrastructure required, and no latency or loss is tested. Second, the stated objective ("network-wide traveller delay") and every recorded metric concern motor vehicles; pedestrians, cyclists, transit users, emergency vehicles and side-street users are absent from both the objective and the limitation list. Third, the spillback and emissions interpretations are not consistently supported: the proposed controller's spillback fraction exceeds the no-spillback ablation at high and surge demand, Table 2 offers only Webster as comparator, and the demo's reported "eliminated" spillback conflicts with the supplied `coordination.csv`. None of this overturns the simulation finding that the controller reduces vehicle waiting time under medium and surge demand, but each materially narrows the claimed real-world relevance. I recommend Major Revision: bound the claims to motor-vehicle delay, specify the sensing and communication stack, reconcile the demo artifact, and normalise emissions by throughput.

---

## Strengths *

### S1: Honest bounding of the headline result
The manuscript explicitly states that the evidence "does not support a claim of uniform superiority", reports non-significant differences against Webster and Max Pressure, and discloses the scaled protocol and Webster's intentional surge disadvantage. This is a strength from a deployment perspective because it prevents practitioners from over-reading a single-demand result.
**Evidence Anchor**: `text: §6.1 "The evidence therefore does not support a claim of uniform superiority"`

### S2: Communication idealisation stated rather than concealed
The paper names the noiseless, always-available neighbour message as a limitation in §7 and lists robustness to communication delays and detector failures as future work. Stating the assumption makes it auditable even though my findings below concern how it is characterised and tested.
**Evidence Anchor**: `text: §7 "the neighbour message is assumed to be noiseless and always available"`

### S3: Evaluation goes beyond a single delay metric
The study records travel time, throughput, stops, CO2 from HBEFA, a spillback fraction and an offset error in addition to waiting time. For a practical audience, this multi-metric view is preferable to optimising delay alone and is what made the gaps in my findings visible.
**Evidence Anchor**: `text: §5.3 "CO2 emissions from SUMO's tripinfo and HBEFA emissions output"`

---

## Weaknesses *

### W1: Neighbour message conflates local sensing with controller-to-controller communication
**Problem**: §3.1 states that neighbour observations are "assumed available through a local detector or a short-range message", and §3.2 defines `m_ij` as `[present, phase one-hot, g_j/g_max, x̄_j]`. Three of these four fields — the neighbour's current phase, its elapsed green and its mean halting ratio — are adjacent-controller state. A loop detector at junction *i* cannot observe the phase or timer of junction *j*; obtaining them requires a SPaT-like message or direct controller interface from every neighbour, updated at least every 5 s decision step. §2.3's "lightweight detector configuration" framing therefore understates the infrastructure dependency, and §7's acknowledgement of the assumption is not accompanied by any latency, packet-loss or desynchronisation analysis.
**Evidence Anchor**: `text: §3.1 "assumed available through a local detector or a short-range message"`
**Why it matters**: A signal controller that silently depends on inter-controller messages is not deployable with detector-only retrofits. Stale or missing phase data can produce conflicting green waves, so the coordination benefit may not survive the field conditions the paper itself flags. This weakens the practical relevance claim even though the simulation result stands.
**Suggestion**: In §3.1/§3.2, give a source-by-source mapping: mark which fields come from *i*'s own detectors and which must be transmitted by neighbour *j*, name the message cadence (≤5 s) and the assumed latency/loss, and reference an established SPaT/V2I interface rather than "a local detector". Add a sensitivity check with injected delay and dropped messages (the A1 ablation already provides the local-only fallback), or explicitly bound the method to corridors with controller-to-controller communication available.
**Severity**: Major
**Confidence**: 4 — core expertise: urban mobility and deployment feasibility; communications standards adjacent

### W2: Detector-to-observation mapping is under-specified
**Problem**: The observation uses halting ratio `x_i`, density `d_i`, outgoing-lane occupancy `u_i` and a stops term `S_i` counted as "moving-to-halted transitions" (§3.2, §3.4). §1 describes local queue/delay rewards as "cheap to compute from loop-detector data". In SUMO these quantities come directly from simulation state, but point loop detectors provide occupancy and spot speed; lane-level density, halting ratio over a segment and per-vehicle stop transitions require additional sensors, tracking or estimation assumptions that are not stated. The paper also does not say whether `u_i` is measured by *i*'s own downstream detectors or inherited from the neighbour's incoming detectors.
**Evidence Anchor**: `text: §3.4 "the number of moving-to-halted transitions during the last decision interval"`
**Why it matters**: If the observation vector depends on idealised state unavailable from ordinary detector loops, the "lightweight" contribution is narrower than claimed and replication in the field requires a sensor upgrade not costed in the paper.
**Suggestion**: Add a short table in §3.2 or §5.1 mapping each observation component to a measurable detector quantity and estimation method, and label any component that is simulation-only. State explicitly where the outgoing-lane occupancy detectors are placed. If no such mapping is intended, qualify the "cheap to compute" claim as applying to the simulated setting only.
**Severity**: Minor
**Confidence**: 4 — adjacent field: detector data interpretation in traffic engineering

### W3: Stakeholder scope — the objective and evaluation assume motorists only
**Problem**: §3.1 defines the joint objective as minimising "network-wide traveller delay", and §5.3's metric inventory is waiting time, travel time, queue, throughput, stops, CO2, spillback and offset error — all vehicle-level. The term "traveller" is never defined by mode. Nowhere in the manuscript are pedestrians, cyclists, transit riders, emergency vehicles, freight or side-street users mentioned; §7's limitation list contains no stakeholder or mode-scope statement. The `F_i` fairness term is the standard deviation of halting ratios across the eight signalised vehicle lanes, so it is lane-to-lane vehicle fairness, not fairness between modes or between a major road and a minor side street. The 2x2 equal-arm grid has no side-street hierarchy at all, so nothing in the experiment can speak to side-street delay. Green-wave offset alignment is itself a vehicle-progression objective that can lengthen pedestrian crossing waits, and the fixed 10 s minimum / 60 s maximum green leaves no emergency preemption channel.
**Evidence Anchor**: `absence: §7 limitations — expected a stakeholder-scope statement naming pedestrians, emergency vehicles and side-street users; checked §3.1, §5.3, §6, §7, §8`
**Why it matters**: The paper motivates itself as urban congestion mitigation and claims real-world relevance, but the evaluated "network-wide" benefit is a motor-vehicle benefit. Non-vehicle road users and emergency responders bear the consequences of phase and offset choices without being represented in the objective or measured in the results. This is a scope-of-claims problem, not a flaw in the RL algorithm.
**What to check and where**: Check the definition of "traveller" in §3.1 (whose delay is actually optimised), the metric inventory in §5.3 (which modes can be observed at all), and the limitation list in §7 (which affected groups are unstated). The neutral question is whose interests the objective encodes and which stakeholders the evaluation cannot see.
**Suggestion**: State in §7 that the objective and all reported metrics cover motor-vehicle delay only, and add one paragraph naming the excluded groups and the mechanisms that affect them (pedestrian crossing delay under green-wave offsets; absence of emergency preemption; no minor-road or multi-modal representation in the equal-arm grid). Bound the abstract and §8 wording to "motor-vehicle delay" rather than "traveller delay". As follow-up, propose a multi-objective evaluation adding pedestrian waiting time and an emergency-priority override; no new simulation is required for the present claim if the scope is stated honestly.
**Severity**: Major
**Confidence**: 5 — core expertise: responsible AI and stakeholder analysis in mobility systems

### W4: Spillback mechanism claim is not consistent with the reported diagnostics
**Problem**: §7 states that "the spillback penalty makes the agent prefer phases whose outgoing lanes have storage space", and §6.1/Table 2 call the proposed controller's 0.27 spillback fraction the "lowest ... among the listed controllers". Table 2's only comparator row is "Best baseline" (Webster, 0.32), but the full results in `results/summary.md` show IDQN at 0.25 under medium demand — lower than the proposed controller. The mechanism also reverses across regimes: at high demand the proposed controller's spillback fraction is 0.38 versus 0.34 for A2 (no spillback term), and at surge demand 0.36 versus 0.35 for A2. The reward uses a spillback threshold `θ=0.6` (§3.4) while the evaluation diagnostic uses occupancy >0.9 (§5.3); the paper does not explain whether these are meant to measure the same phenomenon.
**Evidence Anchor**: `table: Table 2 — proposed spillback 0.27 vs "Best baseline" 0.32, omitting IDQN 0.25 from results/summary.md`
**Why it matters**: Spillback is one of the three mechanisms claimed to drive the medium-demand gain and is named in the abstract. A comparator row that is best on waiting time but not on spillback makes the mechanism look better than the full data support; the high- and surge-demand reversals mean the claimed causal mechanism cannot be asserted generally.
**Suggestion**: Replace the generic "Best baseline" row with the actual per-metric best/minimum across *all* baselines and ablations, or add a column naming the comparator for each metric. Rewrite §7 to say the spillback term lowers the diagnostic at low and medium demand but not at high or surge demand, and either justify the 0.6/0.9 threshold mismatch or report the diagnostic at both thresholds.
**Severity**: Major
**Confidence**: 4 — core expertise: interpreting mobility diagnostics against mechanism claims

### W5: Two-signal demo claims conflict with the supplied coordination artifact
**Problem**: §6.3 reports that the linked controller "eliminates the measured spillback fraction (0.00 versus 0.15)" and has slightly higher waiting time (34.82 s versus 32.92 s). The permitted artifact `results_pair/coordination.csv` reports the opposite for both quantities: proposed spillback 0.1514 and A4 0.0872; proposed waiting time 35.66 s and A4 38.83 s. It also reports offset error 8.66 s versus 12.61 s (about 31% lower), not 9.80 s versus 8.62 s (12% lower), and throughput 497 versus 493, not 516 versus 503. I cannot determine whether the published numbers come from a different seed or a different run, and I did not interpret the phase-timeline image, so I make no claim about that figure.
**Evidence Anchor**: `dataset: results_pair/coordination.csv — proposed spillback 0.151 vs A4 0.087, opposite to the 0.00 vs 0.15 reported in §6.3`
**Why it matters**: "Eliminates spillback" is repeated in the abstract, §6.3, §7 and §8. If the artifact corresponds to the reported experiment, the headline demo claim is wrong in direction; if it does not, the paper has not identified which artifact supports the published numbers. Either way the demo is not currently reproducible from the supplied evidence.
**Suggestion**: State in §5.4 or §6.3 which seed/run produced the demo numbers and publish that exact artifact, or correct the abstract, §6.3, §7 and §8 to match `coordination.csv` (no elimination; higher spillback than A4; lower rather than higher waiting time). Report the offset-error percentage from the artifact's own values and name the seeds used.
**Severity**: Major
**Confidence**: 4 — core expertise: evidence-to-claim auditing; artifact comparison

### W6: CO2 totals are not normalised and move with throughput
**Problem**: Table 2 notes that Webster "produces slightly lower CO2" (297.10 kg versus 304.93 kg), and the introduction frames congestion as wasting fuel and increasing emissions. The two controllers serve different demand volumes: proposed throughput 986.67 versus Webster 934.00 in the medium scenario, so the raw totals are 0.3090 and 0.3181 kg/vehicle respectively — the proposed controller is lower per vehicle. At surge demand the proposed controller has both the lowest total CO2 (305.22 kg) and among the lowest throughputs (864.33), while Webster serves 854.67 vehicles at 323.50 kg and actuated serves 897.67 at 343.48 kg; per vehicle these are 0.3531, 0.3785 and 0.3826 kg respectively. Raw totals therefore track vehicles served rather than emission efficiency.
**Evidence Anchor**: `table: Table 2 — CO2 304.93 kg at throughput 986.67 (proposed) vs 297.10 kg at 934.00 (Webster)`
**Why it matters**: A reader using the total-CO2 column to judge environmental performance would draw the opposite conclusion from the per-vehicle figures. Because throughput differences across controllers are large, the current reporting cannot support any emissions interpretation.
**Suggestion**: Report CO2 normalised per vehicle and, if trip distances differ, per vehicle-kilometre alongside the totals, and state the normalisation in §5.3. Remove or qualify any introduction language implying an emissions benefit that the results do not establish.
**Severity**: Minor
**Confidence**: 4 — core expertise: emissions interpretation in transport evaluation

### W7: Practical significance of the offset-error improvement is unclear
**Problem**: §6.3 reports a 12.0% offset-error reduction, an absolute change of about 1.18 s. Decisions are taken every 5 s with a 3 s yellow (§3.3), and the 300 m / 13.89 m/s link travel time used to define the zero-offset target is about 21.6 s (§6.3), so a residual error of 8.62 s remains roughly 40% of the target progression offset.
**Evidence Anchor**: `text: §6.3 "lowers the green-wave offset error from 9.80 s to 8.62 s (12.0%)"`
**Why it matters**: From a practitioner's standpoint, a sub-decision-step improvement in a diagnostic that is still far from zero does not by itself establish a usable green wave, yet §7 describes the change as aligning green starts.
**Suggestion**: Report the absolute error alongside the decision granularity and link travel time, describe the result as a modest reduction rather than alignment or elimination, and note that any progression benefit should be judged together with pedestrian crossing delay (see W3).
**Severity**: Minor
**Confidence**: 4 — core expertise: signal progression and practical significance

---

## Detailed Comments *

### Title & Abstract
- The abstract's claim that the blended variant "eliminates spillback" is the strongest practical statement in the paper and is not supported by the supplied coordination artifact (W5); it should be corrected or qualified. The waiting-time and non-uniformity statements are appropriately bounded (S1).

### Introduction
- "Cheap to compute from loop-detector data" (§1) is reasonable for a queue measure but should not be extended to the neighbour phase/green fields or the stop-transition term without the mapping requested in W1–W2.
- The opening emissions framing sets an expectation the results do not meet once CO2 is normalised (W6).

### Literature Review / Theoretical Framework
- The research gap in §2.3 is framed around a "lightweight detector configuration". From a deployment perspective, neighbour phase, elapsed green and neighbour queue constitute a communication requirement, not merely a detector one; the gap statement should say so. Bibliographic priority and completeness are outside this seat's remit.

### Methodology / Research Design
- §3.1/§3.2: the neighbour message needs a source-by-source specification and a stated update/latency assumption (W1).
- §3.2/§3.4: each observation component should be tied to a measurable detector quantity (W2).
- §5.3: define whether the spillback fraction is lane-averaged or indicates any outgoing lane above threshold, and explain the 0.6 reward threshold versus 0.9 evaluation threshold (W4).

### Results / Findings
- Table 2's "Best baseline" row is Webster (best on waiting time), but it is not the best baseline on travel time, queue, throughput, stops, spillback or offset error; this matters directly for the spillback interpretation (W4) and the CO2 reading (W6).
- §6.2's pooled ablation ordering is correctly hedged; I add only that the medium-demand ablation percentages should be cross-checked against the reported spillback diagnostic before calling spillback a main driver (W4).
- §6.3's numeric claims should be reconciled with `coordination.csv` (W5) and with the 5 s decision granularity (W7).

### Discussion
- §7 is candid about demand regimes, seeds and the communication idealisation, but omitting stakeholder scope is the most consequential practical gap (W3). The communication paragraph should name what must be transmitted and by whom.

### Conclusion
- §8 correctly avoids uniform-superiority language and keeps blended-reward benefits scenario-dependent. It should likewise avoid unqualified "traveller" and spillback-elimination wording (W3, W5).

### References
- Not assessed in this seat; bibliographic priority is left to Reviewer 2. No cross-disciplinary reference is named as a verified citation here.

### Assumption Audit
- **Explicit assumptions**: Decentralised execution with neighbour observations available without central control (§3.1); noiseless, always-available neighbour messages (§7); fixed phase-duration constraints enforced in the environment (§3.3); Webster plans at nominal demand (§7).
- **Implicit assumptions**: That neighbour phase, elapsed green and neighbour halting ratio are obtainable from a "local detector or short-range message" without distinguishing sensing from communication (§3.1); that simulation state maps to field-detector measurements (§3.2); that "traveller" means a motor-vehicle occupant (§3.1); that minimising total CO2 over an episode is comparable across controllers with different throughput (§5.3, Table 2).
- **Paradigmatic assumptions**: The framework treats the traffic network as a vehicle-flow system whose performance is captured by delay, throughput and occupancy, with green-wave progression as the coordination ideal. Non-vehicle users, emergency priority and mode equity lie outside that paradigm and are not surfaced as a boundary condition.

### Cross-Disciplinary Connections
- **Parallel research**: Signal-control evaluation in transport planning normally reports pedestrian crossing delay and multimodal level of service alongside vehicle delay; this paper reports only vehicle measures (W3).
- **Borrowing opportunities**: A stakeholder/mode-scope statement and a sensor-to-observation mapping would make the practical claim auditable without changing the algorithm (W1–W3).
- **Methodological borrowing**: Message-delay and packet-loss sensitivity testing, and throughput-normalised emissions reporting, are standard robustness and environmental-accounting practices that could be adopted directly (W1, W6). Specific literature verification is left to other seats.

### Practical Impact
- **Real-world application**: The controller is most relevant to coordinated arterial corridors with medium-to-surge demand and functioning inter-controller communication. Its benefit over actuated control is plausible; its benefit over Webster and Max Pressure is not established at conventional significance levels.
- **Implementation feasibility**: Requires neighbour phase/timer data at every 5 s step, detector-derived density, occupancy and stop transitions, and no stated fallback under message loss (W1–W2). The A1 ablation is a natural local-only fallback but is not framed as one.
- **Stakeholders**: Check §3.1, §5.3 and §7 as specified in W3. The assumed beneficiary is the motorist; pedestrians, cyclists, transit riders, emergency vehicles, freight and side-street users are absent from both objective and evaluation. Green-wave alignment and fixed green limits can adversely affect the excluded groups.

### Broader Implications
- **Ethical dimensions**: Optimising an unstated, vehicle-only objective while claiming "network-wide" benefit is a responsible-AI concern: the metric choice distributively favours motorists and is not disclosed as a normative choice.
- **Social impact**: Corridors with higher pedestrian and transit dependence may not experience the reported benefits, and emergency-response times are not represented at all (W3).
- **Future directions**: Multi-objective evaluation with pedestrian delay and emergency preemption; communication-failure robustness; throughput-normalised emissions; field-detector calibration.

---

## Questions for Authors

1. Which physical sensor or message supplies each of halting ratio, density, outgoing-lane occupancy, moving-to-halted transitions, and the neighbour's phase and elapsed green, and at what update rate? Are neighbour fields transmitted via a SPaT-like interface, and where is the detector for `u_i` located?
2. Which seed/run produced the two-signal numbers in §6.3? Given that `results_pair/coordination.csv` reports proposed spillback 0.1514 versus A4 0.0872 and proposed waiting time 35.66 s versus 38.83 s, how should the abstract's "eliminates spillback" claim be reconciled?
3. Does "traveller delay" in §3.1 include any mode other than motor vehicles, and where in §7 will the paper state that pedestrians, emergency vehicles and side-street users are outside the evaluated scope?
4. Will CO2 be reported per vehicle (or per vehicle-kilometre) so that the comparison is not confounded by the 986.67 versus 934.00 throughput difference, and why does the reward use `θ=0.6` while the evaluation diagnostic uses 0.9?

---

## Minor Issues

### Language / Grammar
- Use "motor-vehicle delay" consistently in place of "traveller delay" unless other modes are modelled (W3).
- Replace "eliminates ... spillback" with a quantitative, qualified statement (W5).

### Citation Format
- Not assessed in this seat.

### Figures and Tables
- Table 2: name the "Best baseline" row explicitly or split it into per-metric best values; currently Webster is best only on waiting time.
- Table 1 and Table 2 use inconsistent capitalisation of "proposed"/"Proposed".
- State whether the spillback fraction is lane-averaged or an any-lane indicator.

### Layout
- The offset-error percentage in §6.3 should be recomputed from the same artifact as the absolute values it quotes (W5).

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never self-upgrade from a candidate profile. Live package application remains unavailable until a closed profile artifact and replay validator ship.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | `review_criteria_framework.md` §1 | NOT_ASSESSED | — | Outside this seat's remit (bibliographic priority left to other seats) | Perspective seat only | no |
| Methodological Rigor | `review_criteria_framework.md` §1 | NOT_ASSESSED | — | Low-level RL design left to Reviewer 1 | Perspective seat only | no |
| Evidence Sufficiency | `review_criteria_framework.md` §1 | PARTLY_MEETS | `dataset: results_pair/coordination.csv — proposed spillback 0.151 vs A4 0.087`; `table: Table 2 — CO2 304.93 kg at throughput 986.67 vs 297.10 kg at 934.00` | Waiting-time evidence is reported with significance tests, but the demo spillback claim conflicts with the supplied artifact and CO2/spillback comparisons are not like-for-like | I could not determine which run produced the published demo numbers; image not interpreted | yes — W4/W5 require correction before the mechanism claims are accepted |
| Argument Coherence | `review_criteria_framework.md` §1 | PARTLY_MEETS | `text: §3.1 "network-wide traveller delay"`; `text: §5.3 "CO2 emissions from SUMO's tripinfo and HBEFA emissions output"` | The trace from "traveller delay" objective to vehicle-only metrics is coherent for motorists but the implicit mode scope is never disclosed | No mode-resolved data exist to test alternative interpretations | yes — W3 narrows the claimed "network-wide" scope |
| Writing Quality | `review_criteria_framework.md` §1 | NOT_ASSESSED | — | Surface polish is secondary to this seat; issues listed as Minor only | Perspective seat only | no |
| Literature Integration | `review_criteria_framework.md` §1 | NOT_ASSESSED | — | Reviewer 2's remit | Perspective seat only | no |
| Significance & Impact | `review_criteria_framework.md` §1 | PARTLY_MEETS | `text: §3.1 "assumed available through a local detector or a short-range message"`; `absence: §7 limitations — expected a stakeholder-scope statement naming pedestrians, emergency vehicles and side-street users; checked §3.1, §5.3, §6, §7, §8` | The coordination idea is relevant to real corridors, but infrastructure requirements and excluded stakeholders are not stated, so the claimed real-world relevance is broader than the evidence | No field data or communication-failure testing were available to assess transfer | yes — W1/W3 bound the deployment claim |
| Feasibility assessment (policy/practice extension) | `review_criteria_framework.md` §2.5 | PARTLY_MEETS | `text: §7 "the neighbour message is assumed to be noiseless and always available"` | The assumption is disclosed, but no source mapping, latency budget or fallback analysis is given | Detector engineering is adjacent to my expertise | no — repairable within the paper |

The recommendation is not derived by totalling these judgements. The unresolved decision-bearing criteria are Evidence Sufficiency (W4–W5), Argument Coherence (W3) and Significance & Impact (W1, W3); each is repairable by rewriting, re-reporting and scope bounding rather than by new algorithm development, which is why I recommend Major Revision rather than rejection.

---

## Cross-Disciplinary Reading Recommendations

Literature priority is explicitly left to other seats, so I name no verified bibliographic items here. The following are [UNVERIFIED] search leads, not citations, offered only as directions for the authors if they choose to broaden the practical discussion:

- [UNVERIFIED] Standards and field guidance for SPaT / signal-phase messaging over V2I links — relevant to making the neighbour-message assumption concrete (W1).
- [UNVERIFIED] Traffic-signal evaluation frameworks that include pedestrian delay and multimodal level of service — relevant to the stakeholder-scope statement (W3).
- [UNVERIFIED] Guidance on normalising vehicle emissions by throughput or distance in microscopic simulation studies — relevant to W6.

~~~yaml suggested-references
[]
~~~

---

## Quality Gates (self-check)
- [x] Calibration status explicitly `NOT_CALIBRATED`; applicable criterion judgements carry source, evidence, rationale, uncertainty and decision-bearing fields.
- [x] Review angle is distinct from methodology and domain seats: deployment feasibility, stakeholder scope and evidence-to-claim support.
- [x] Assumption audit performed; implicit and paradigmatic assumptions identified where they exist.
- [x] Cross-disciplinary recommendations are explicitly marked [UNVERIFIED] search leads; no invented metadata.
- [x] Practical impact assessment is grounded in the reported numbers and artifacts, not abstract impact claims.
- [x] Every criticism includes a specific, feasible alternative or fix.
- [x] Each Strength carries a typed Evidence Anchor and no Severity; each Weakness carries Severity, typed Evidence Anchor and Confidence with competence basis.
- [x] Outsider status acknowledged; tone constructive but findings not softened.
- [x] No other reviewers' reports were read; manuscript was not edited.
