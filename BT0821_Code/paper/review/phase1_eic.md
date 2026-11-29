# Peer Review Report

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not provided
- **Review Date**: 29 November 2026
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer (internal role EIC) — Phase 1 review card only. This report contributes a recommendation signal and criterion-bound judgements; it does not issue an editorial decision letter.

### Reviewer Identity *
A senior transportation-systems scholar with editorial experience in AI-for-transport peer-reviewed venues, specialising in multi-agent reinforcement learning for network signal control and simulation-based evaluation. No journal or venue is named in this run; this report makes no venue-fit claim about any specific journal and evaluates the work against methodological and argumentative standards only.

### Review Focus *
This review checks three things: (1) whether the incremental-integration positioning of the §1 contributions is stated honestly; (2) whether §6.1 supports the strength of the claims made in the abstract and §8; and (3) whether the protocol deviations disclosed in §7 are sufficient for peer-reviewed readiness. Across all three, particular attention is paid to whether "coordinated behaviour" is evidenced rather than asserted. Detailed statistical validity and per-citation accuracy are explicitly deferred to other seats.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

### Confidence Score *
5
| Score | Meaning |
|-------|---------|
| 5 | Completely within my area of expertise, I am very confident in my assessment |
| 4 | Mostly within my area of expertise, high confidence |
| 3 | Partially within my area of expertise, moderate confidence |
| 2 | Some aspects outside my expertise, somewhat uncertain about my assessment |
| 1 | Mostly outside my expertise, my opinion is for reference only |

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Summary Assessment *
The paper integrates a decentralised POMDP formulation, four-neighbour observations, a composite queue/stops/fairness/spillback reward with neighbour-reward blending, and a shared-parameter Double DQN, evaluated on a SUMO 2x2 grid across four demand levels against four baselines and five ablations. The work is technically competent and unusually candid about where it does not win: §6.1 and §7 explicitly state that Max Pressure leads at low demand, that several controllers are indistinguishable at high demand, and that most differences from Webster and Max Pressure are non-significant with three evaluation seeds. The ablation design and the transparent scaled-versus-full protocol disclosure are genuine strengths.

The central weakness is a gap between claim strength and evidence. "Coordinated behaviour" is asserted in the abstract and §4.1 but only indirectly evidenced: the main grid reports no coordination metric, the explicit coordination mechanism (reward blending) is marginally worse where tested (A4 pooled, the two-signal demo's waiting time), and the positive evidence rests on a confounded ablation and a modest offset-error change in a 2-signal toy. The §1 contributions list present standard building blocks as contributions without disclosing the incremental-integration nature, and call a scaled study "complete." The abstract quotes an 18% surge gain over Webster while omitting that it is non-significant and that Webster is intentionally handicapped. Protocol deviations are disclosed in prose but not as the promised explicit list, and the paper depends on an external project report for core definitions. These are repairable through rewriting and additional reporting/analysis rather than a redesign, which is why the signal is Major Revision rather than Reject.

---

## Strengths *

### S1: Candid reporting of non-uniform performance
The paper states its own negative results plainly rather than hiding them: it reports that the advantage is not uniform, that Max Pressure is best at low demand, and that differences against Webster and Max Pressure are non-significant. This is the correct calibration for a simulation study with three evaluation seeds and materially raises trust in the reported positive results.
**Evidence Anchor**: `text: §6.1 "The evidence therefore does not support a claim of uniform superiority"`

### S2: Transparent scaled-versus-full protocol disclosure
§5.4 and §7 give concrete, numeric differences between the specified full protocol and the protocol actually run (grid size, episode length, episode count, training and evaluation seeds), plus the reason for demand recalibration. Disclosing a compute-driven downscale explicitly is better practice than presenting scaled results as if they were the specified experiment.
**Evidence Anchor**: `text: §5.4 "The full protocol specified in the project report uses a 3x3 grid, 3600 s episodes with 300 s warm-up"`

### S3: Systematic component ablations with an honest interpretation
Five ablations isolate each proposed component, and §6.2 explicitly warns that a pooled ordering in which A4 and A5 appear better should not be read as evidence that those components are harmful. This prevents a common misreading of ablation tables.
**Evidence Anchor**: `text: §6.2 "The pooled ordering should therefore not be read as evidence that any component is harmful"`

### S4: Appropriate comparator set and reproducible artefacts
The comparator set includes a strong rule-based control (Max Pressure) and a structural control (IDQN) that isolates the value of the multi-agent/composite design, rather than only weak fixed-time baselines. The stated open-source release of implementation and pipeline further supports verification.
**Evidence Anchor**: `text: §5.2 "one network per junction, trained on local observations only"`

### S5: Coherent question-to-answer arc
The gap question in §2.3 is concrete and answerable with the methods used, and the title, abstract, contribution list and conclusion track it without drifting to a different claim. The paper actually runs the ablations needed to answer the question it poses.
**Evidence Anchor**: `text: §2.3 "We ask whether a simple shared Double DQN with a carefully designed composite reward and a small neighbour message can achieve coordinated behaviour"`

---

## Weaknesses *

### W1: Incremental integration not disclosed as such in the contribution list
**Problem**: §1 lists four items as contributions, but the first three are established building blocks already credited in §2: the decentralised POMDP formulation and parameter sharing are the setting of MA2C/IA2C and MPLight, Double DQN is van Hasselt et al., and pressure/fairness-style reward terms are anticipated by MPLight and the pressure-feature work. §2.3 honestly frames the question as a test of a *simple combination*; §1 does not carry that framing and instead presents each component as a distinct contribution.
**Evidence Anchor**: `text: §1 "A shared-parameter Double DQN learner (two 128-unit hidden layers, Huber loss, hard target updates)"`
**Why it matters**: An editor and readers judge originality from the contribution list. Presenting standard components as contributions overstates the novelty and obscures the real contribution, which is the lightweight combination plus systematic ablation under a light detector configuration.
**Suggestion**: Rewrite the §1 contribution preamble to state explicitly that the work is an integration of known components, and restate the contribution as (a) the specific lightweight combination, (b) the systematic component-wise ablation, and (c) the scenario-dependent boundary conditions found. Align the abstract's "we propose" wording with the same framing.
**Severity**: Major
**Confidence**: 5 — core expertise: MARL signal-control literature.

### W2: "Complete experimental study" contradicts the paper's own scaled protocol and future work
**Problem**: Contribution 4 calls the study "complete," yet §5.4 states that the reported results use a scaled protocol (2x2 grid, 900 s episodes, 40 episodes, 2/1 training seeds, 3 evaluation seeds), and §8 defers the full protocol (3x3 grid, 3600 s, 300 episodes, 5 training and 10 evaluation seeds) to future work.
**Evidence Anchor**: `text: §1 "A complete experimental study in SUMO including four demand scenarios, four baselines, five ablations"`
**Why it matters**: The word "complete" sets an expectation the paper immediately defeats, and it compounds W1 by inflating contribution 4's perceived weight.
**Suggestion**: Replace "complete" with "systematic" or "scaled," and add one clause noting that headline numbers come from a compute-limited protocol whose full version is deferred to future work.
**Severity**: Minor
**Confidence**: 4 — core expertise: experimental reporting standards.

### W3: "Coordinated behaviour" is asserted more than evidenced
**Problem**: The abstract says coordination "emerges through the neighbour messages and the blended reward," and §4.1 says "coordination is implicit in the state and the blended reward" — but §6.1 reports no coordination metric on the main grid. The available evidence is indirect: (i) A1 removes neighbour observations, which also removes information about the neighbour's phase and queue, so the 33.1% medium-demand penalty cannot be attributed to coordination alone; (ii) the explicit coordination mechanism, reward blending, is *worse* where isolated — A4 (λ=0) is marginally better pooled and the linked demo has slightly higher waiting time; (iii) the only direct coordination measure is a 12% offset-error reduction in a 2-signal demo, against a baseline whose absolute offset error (8.62 s) remains far from zero relative to a 21.6 s link travel time, and Table 2 shows Webster with a marginally smaller offset error. §6.3's remaining visual evidence is addressed in W9.
**Evidence Anchor**: `text: Abstract "allowing coordinated behaviour to emerge through the neighbour messages and the blended reward"`
**Why it matters**: Coordination is the paper's named contribution and the organising claim of the title, abstract and §8. If the mechanism that is supposed to produce it shows no benefit where tested, the claim is asserted rather than demonstrated.
**Suggestion**: Either add direct coordination evidence on the main grid — offset error and spillback fraction with confidence intervals across evaluation seeds, plus an ablation that holds information constant while varying only the blending term — or downgrade the language to "consistent with improved progression/spillback in the tested scenarios" and state plainly that the blending term did not improve waiting time.
**Severity**: Major
**Confidence**: 5 — core expertise: evaluating coordination in MARL signal control.

### W4: Abstract overstates the surge result against Webster
**Problem**: The abstract reports "18.0% below Webster" as a headline gain, but §6.1 gives p=0.29 for that comparison (non-significant), and §7 discloses that Webster plans use nominal demand and therefore carry "an intentional disadvantage under the surge scenario." Neither caveat appears in the abstract.
**Evidence Anchor**: `text: Abstract "under surge demand 61.57 s (34.8% below actuated control and 18.0% below Webster)"`
**Why it matters**: A reader of the abstract alone would infer a significant superiority over Webster that the results and the authors' own limitations section do not support; the handicap makes the comparison especially unsuitable as a headline.
**Suggestion**: Keep the significant actuated-control comparison, and either drop the Webster figure from the abstract or report it as "18.0% below a nominal-demand Webster plan (not statistically significant, p=0.29)." Carry the same caveat into §8 if the number is repeated there.
**Severity**: Major
**Confidence**: 4 — core expertise: claim–evidence calibration in simulation studies.

### W5: §8 implies a significant reduction over IDQN at surge demand
**Problem**: §8 claims "consistent reductions in waiting time relative to actuated control and independent DQN under medium and surge demand." §6.1 lists significant reductions against IDQN only at medium demand; the surge difference (61.57 s vs 67.62 s) is numerically present but its significance is not reported.
**Evidence Anchor**: `text: §8 "consistent reductions in waiting time relative to actuated control and independent DQN under medium and surge demand"`
**Why it matters**: The conclusion extends a significance-backed claim to a comparison that was not established as significant, in the section where readers look for the settled takeaway.
**Suggestion**: Report the surge-versus-IDQN p-value in §6.1, or reword §8 to "reductions relative to actuated control at medium, high and surge demand and relative to IDQN at medium demand."
**Severity**: Minor
**Confidence**: 5 — core expertise: tracing conclusions to reported tests.

### W6: Medium-demand ablation percentages are not tabulated and cannot be checked against Table 3
**Problem**: §6.2 attributes medium-demand penalties of 33.1% (A1), 21.7% (A3) and 11.5% (A2) to the proposed controller, but Table 3 reports pooled changes of 23.2%, 8.0% and 7.8%. No medium-demand ablation table is provided, so the prose figures cannot be verified from the reported data. (I am not assessing the statistical tests themselves — that is another seat's remit.)
**Evidence Anchor**: `text: §6.2 "removing neighbour observations (A1) increases waiting time by 33.1% relative to the proposed controller"`
**Why it matters**: The paper's strongest mechanism claims rest on these medium-demand percentages; if they cannot be reconstructed, the claim chain is unverifiable.
**Suggestion**: Add a per-scenario ablation table (or a medium-demand column alongside the pooled column in Table 3) with the underlying waiting times, and reconcile the figures with the pooled table.
**Severity**: Minor
**Confidence**: 4 — adjacent field: tabular reporting conventions; statistical validation deferred.

### W7: Disclosed protocol deviations are not yet sufficient for peer-reviewed readiness
**Problem**: §1 promises "an explicit list of protocol deviations," but §7 delivers a single prose paragraph rather than a structured list or table. More importantly, the paper is not self-contained: §3.2 defers the observation convention to "the project report," §5.1 defers the demand recalibration to "the calibration note in the project report," and §5.4/§8 defer the full protocol specification to that same external document, which is not part of the manuscript. The reported configuration (2 training seeds for the main controllers, one per ablation, three evaluation seeds) leaves most comparisons non-significant, a fact the paper acknowledges but does not quantify in terms of power or uncertainty. The "algorithm is identical" claim for the NumPy implementation versus the PyTorch-based prior work is asserted without an equivalence check.
**Evidence Anchor**: `absence: §7 Discussion and Limitations — expected an explicit quantified protocol-deviation table and self-contained definitions; checked §3.2, §5.1, §5.4, §7, §8`
**Why it matters**: Reviewers and readers cannot reproduce or fully interpret the experiment from the manuscript alone. Acknowledging deviations is necessary but not sufficient; a peer-reviewed paper must make its actual protocol and definitions inspectable in-paper.
**Suggestion**: Add a dedicated protocol table listing each deviation (specified value, reported value, rationale, consequence for inference), inline the observation-vector convention, demand calibration and full-protocol specification from the project report into an appendix, report confidence intervals or power alongside the three-seed comparisons, and either demonstrate NumPy/PyTorch equivalence or drop the "identical" wording.
**Severity**: Major
**Confidence**: 4 — core expertise: simulation-based evaluation and reproducibility standards.

### W8: Referenced Algorithm 1 is absent
**Problem**: §4.2 opens "Algorithm 1 summarises one training episode," but no Algorithm 1 appears anywhere in the supplied manuscript; §4.2's prose therefore carries the entire procedural description.
**Evidence Anchor**: `absence: §4.2 Training procedure — expected the referenced Algorithm 1 pseudocode; checked §4.1, §4.2 and the full manuscript`
**Why it matters**: A dangling algorithm reference breaks the method narrative and leaves the training loop described only informally, which matters for a method-centred contribution.
**Suggestion**: Insert the algorithm pseudocode, or remove the reference and keep the prose description.
**Severity**: Minor
**Confidence**: 5 — core expertise: manuscript structure.

### W9: §6.3's visual coordination claim could not be verified from the supplied artefacts
**Problem**: §6.3 attributes the alternating-greens conclusion to a phase-timeline figure. In the supplied artefact set that figure could not be inspected, so this claim rests on prose only. I make no claim about what the figure actually shows.
**Evidence Anchor**: `figure: results_pair/phase_timeline.png — visual basis for the §6.3 alternating-greens conclusion`
**Why it matters**: A coordination claim should be backed by an inspectable artefact or by numbers; an unverifiable figure weakens an already thin evidence chain (see W3).
**Suggestion**: Supply a legible figure, or replace the visual claim with tabulated green-start times and offset statistics over evaluation seeds.
**Severity**: Minor
**Confidence**: 3 — scope limit: supplied figure could not be inspected.

---

## Detailed Comments *

### Title & Abstract
- The title is accurate about the method and the coordination framing, but "Coordinated" is a strong noun given W3; the evidence supports improved progression/spillback in one small demo more than established coordination on the main grid.
- The abstract is unusually well calibrated on non-uniformity ("The advantage is not uniform..."), which is a real strength. It is less calibrated in two places: the Webster surge figure (W4) and the unqualified coordination-emergence claim (W3).
- The abstract does not disclose that the headline numbers come from the scaled protocol; given §7's three seeds, this materially affects how definitive the numbers appear.

### Introduction
- The motivation (spillback, coupled intersections) is clear and well tied to the method. The gap question in §2.3 is answerable.
- The contribution list is the main problem area (W1, W2): standard components are presented as contributions and the study is called "complete."

### Literature Review / Theoretical Framework
- §2.3 accurately situates the work as a lightweight relative of MA2C/IA2C/MPLight, which is precisely why the §1 framing should disclose incremental integration. Per-citation accuracy and literature coverage are reviewed by other seats and not assessed here.

### Methodology / Research Design
- The formulation, observation vector, action constraints and update rule are described clearly enough to follow. The reliance on an external project report for definitions (W7) and the missing Algorithm 1 (W8) are the reporting issues within my focus. Detailed methodological validity is deferred to the methodology seat.

### Results / Findings
- §6.1 is the strongest section: it gives effect sizes, p-values, and explicit non-results. Its weakness is not the data but the uses to which the abstract and §8 put them (W4, W5).
- §6.2's mechanism percentages need a supporting table (W6). §6.3's coordination evidence is thin (W3, W9).

### Discussion
- §7 is candid and identifies the right limitations. It fails only on form and self-containment (W7) and on the fact that some caveats (Webster handicap, non-significance) do not propagate back to the abstract (W4).

### Conclusion
- §8 is appropriately modest overall — it states the controller does not outperform all baselines and that blending benefits are scenario-dependent. The remaining overreach is the IDQN-at-surge wording (W5).

### References
- Not assessed; per-citation accuracy is deferred to another seat. The manuscript's bibliography is generated from `references.bib` via the declared pandoc metadata, so no claim is made about the empty References heading.

---

## Questions for Authors *
1. Can you provide direct, seed-level coordination evidence on the main 2x2 grid — offset error, spillback fraction and their uncertainty — and show what happens to those metrics when only the blending term is varied while neighbour observations are held fixed?
2. Given that A4 (λ=0) is marginally better pooled and slightly better on waiting time in the two-signal demo, what is the evidential basis for claiming that reward blending "turns local optimisation into a coordinated objective"?
3. Will you restate the §1 contributions as an explicit incremental integration and replace "complete experimental study" with language that reflects the scaled protocol?
4. Can you inline the definitions and protocol currently deferred to the project report, and supply a structured deviation table with consequences for statistical inference?

---

## Minor Issues

### Language / Grammar
- No manuscript language corrections are warranted from my review focus; the prose reads cleanly.

### Citation Format
- Not assessed (deferred to another seat).

### Figures and Tables
- Add a per-scenario ablation table for §6.2 (W6).
- Ensure `results_pair/phase_timeline.png` is legible at print scale or replace its claims with tabulated statistics (W9).
- Table 2's "Best baseline" row mixes metrics that may come from different controllers; identify the source controller per metric in the table itself.

### Layout
- Insert the referenced Algorithm 1 or remove the cross-reference (W8).

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never self-upgrade from a candidate profile. Live package application remains unavailable until a closed profile artifact and replay validator ship. Apply `references/quality_rubrics.md` to each applicable dimension. Do not assign points, calculate a weighted total, rank papers, or derive the recommendation from a fixed mapping.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | Review Criteria Framework §1; §2.3 gap question | PARTLY_MEETS | `text: §1 "A shared-parameter Double DQN learner (two 128-unit hidden layers, Huber loss, hard target updates)"` | Genuine contribution is the lightweight combination plus ablation, but §1 presents standard components as novel contributions. | Per-citation novelty checks deferred. | yes — originality framing overstated; repairable by rewriting. |
| Methodological Rigor | Review Criteria Framework §1 | NOT_ASSESSED | — | Deferred to the methodology seat; I do not assess design validity or statistical tests. | Outside my assigned focus. | no — not assessed here. |
| Evidence Sufficiency | Review Criteria Framework §1; Empirical Research §2.1 | PARTLY_MEETS | `text: Abstract "allowing coordinated behaviour to emerge through the neighbour messages and the blended reward"` | Coordination claim lacks direct main-grid evidence; abstract's Webster gain is non-significant; medium-demand ablation numbers untabulated. | Detailed statistical validity deferred. | yes — weakens core coordination claim; repairable with added evidence/reframing. |
| Argument Coherence | Review Criteria Framework §1 | PARTLY_MEETS | `text: §8 "consistent reductions in waiting time relative to actuated control and independent DQN under medium and surge demand"` | Problem–gap–method–answer arc is coherent, but claim strength in abstract/§8 outruns §6.1 in two places. | — | yes — repairable by claim calibration. |
| Writing Quality | Review Criteria Framework §1 | PARTLY_MEETS | `text: §1 "A complete experimental study in SUMO including four demand scenarios, four baselines, five ablations"` | Prose is clear and well organised, but "complete" and the missing algorithm reference are precision/structure defects. | Non-native phrasing not penalised. | no — does not by itself invalidate the academic core. |
| Literature Integration | Review Criteria Framework §1 | NOT_ASSESSED | — | Deferred to the domain seat; per-citation accuracy explicitly out of my remit. | Outside my assigned focus. | no — not assessed here. |
| Significance & Impact | Review Criteria Framework §1; Empirical Research §2.1 conclusion conservatism | PARTLY_MEETS | `text: §6.1 "The evidence therefore does not support a claim of uniform superiority"` | The lightweight reproducible integration is useful, and impact is honestly bounded to moderate/surge demand; significance is modest and the coordination payoff unproven. | — | no — bounded impact is stated honestly and is not decision-bearing on its own. |

The unresolved decision-bearing criteria are Originality (W1), Evidence Sufficiency (W3, W4) and Argument Coherence (W5). All are repairable through rewriting, added in-paper reporting and modest additional metrics rather than a redesign, which supports Major Revision rather than Reject. Consistent with the framework's non-aggregation rule, the paper's genuine strengths in candour and ablation design do not numerically offset these failures; they are recorded as strengths on their own terms.
