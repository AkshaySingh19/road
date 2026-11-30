# Peer Review Report

```
Panel: academic-paper-reviewer full, Round 1
Seat: Journal-Fit Reviewer (internal role EIC)
Dispatch: separate subagent, fresh context
Peer outputs visible: no
Model family / provider: same session family and provider as the panel (not an independence claim)
Human reviewer identity: none (simulated panel)
Calibration: NOT_CALIBRATED
```

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not supplied
- **Review Date**: 30 November 2026
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer (internal role EIC)

### Reviewer Identity *
Senior editorial scholar in intelligent transportation systems and multi-agent reinforcement learning, with broad editorial experience in applied control and mobility research; field-general, no venue affiliation.

### Review Focus *
This review examines claim framing against evidential support: whether the work is positioned as an integration of established components rather than a new algorithm (Abstract, §1, §2.3); whether headline claims are calibrated to the reported significance and multiplicity results (Abstract, §6.1, §8); and whether the problem's significance and reader relevance are persuasive for the field (§1, §7). Particular attention is paid to whether "coordination" is demonstrated or merely point-estimate-associated. Detailed multiplicity derivations and low-level detector feasibility are outside this seat's focus.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

### Confidence Score *
4

**Scope basis**: Mostly within my area of expertise — editorial claim calibration, ITS problem framing and MARL contribution positioning are core competence; detailed multiplicity derivations are a declared blind spot and are deferred to the methodology seat. This is an uncertainty disclosure only and carries no decision-bearing weight.

### Summary Assessment *
This manuscript presents a neighbour-aware, parameter-shared Double DQN for traffic signal control, explicitly framed as a lightweight integration of established components rather than a new algorithm, and evaluates it on a 2x2 SUMO grid across four demand regimes against four baselines and five ablations. Its principal empirical result is a lower waiting-time point estimate than actuated control under medium (46.78 s versus 65.72 s) and surge (61.57 s versus 94.39 s) demand, plus a 12% lower offset error in a single-seed two-signal demonstration. From an editorial standpoint the paper is unusually candid: it disclaims algorithmic novelty, bounds its research-gap claim to the cited set, tabulates every protocol deviation, and states in the abstract, results and conclusion that no headline comparison survives its own pre-specified Bonferroni correction. That transparency is its principal strength. The decisive weaknesses all concern claim calibration. The abstract and §6.1 attach unadjusted p-values to the headline percentages before disclosing the correction; an ablation explicitly declared exploratory in §5.3 is nonetheless called "statistically significant" in the abstract, discussion and conclusion; and the coordinating framing rests on a non-significant neighbour ablation, a blending ablation that is slightly better without blending, and a demo in which the linked controller has higher waiting time. These defects are repairable by consistent relabelling and by reframing the coordination claim; the deeper evidence gap requires training-level replication. I recommend Major Revision with re-review.

---

## Strengths *

### S1: Algorithmic novelty is explicitly disclaimed
The abstract states the contribution is "not a new learning algorithm" and §1 repeats that the work is presented as an integration of components, not a novel algorithm. This prevents readers from crediting the paper with priority it does not claim and lets the contribution be judged on the penalty composition and its evaluation.
**Evidence Anchor**: `text: Abstract — "not a new learning algorithm"`

### S2: The research-gap claim is explicitly bounded
Section 2.3 states that the gap statement is bounded to the cited set and makes no claim of absolute priority or of an empty literature. This is a model of honest positioning for an integration study and directly supports the paper's rejection of an overclaim.
**Evidence Anchor**: `text: §II.C — "This gap statement is bounded to the cited set"`

### S3: Negative multiplicity findings appear in every headline section
The abstract, §6.1 and §8 each state that no headline comparison survives the pre-specified Bonferroni family. Disclosing the failed primary family rather than reporting only raw significant p-values is a substantial editorial strength and protects readers from a one-sided result narrative.
**Evidence Anchor**: `text: §VI.A — "no headline difference remains significant"`

### S4: Stakeholder and objective scope is stated rather than implied
Section 7 declares that the objective and every metric are motor-vehicle measures and names the excluded road users and mechanisms. This makes the paper's field relevance interpretable at the correct scope and avoids presenting a vehicle-only result as a multimodal benefit.
**Evidence Anchor**: `text: §VII — "The objective in Section 3.1 and every reported metric are motor-vehicle measures."`

---

## Weaknesses *

### W1: Headline percentages are paired with unadjusted p-values before the correction is disclosed
**Problem**: The abstract's first quantitative sentence reports "28.8% below actuated control, $p=0.0079$" and "16.2% below IDQN, $p=0.025$" without marking these p-values as unadjusted; §6.1 repeats the same leading framing. The fact that both fail the pre-specified eight-comparison Bonferroni family appears only later in the abstract and later in §6.1. No false statement is made, but the dominant first reading is of statistically supported gains.
**Evidence Anchor**: `text: Abstract — "28.8% below actuated control, $p=0.0079$"`
**Why it matters**: The abstract is the most-read surface and sets the claim's interpretation for readers who stop there. Leading with p=0.0079 and p=0.025 invites the conclusion that medium-demand superiority is statistically established, which the paper's own analysis denies.
**Suggestion**: Put the adjusted p-value in the same sentence as each headline percentage (e.g., "raw p=0.0079, adjusted p=0.063") or explicitly label the leading values as unadjusted and state in the same sentence that the comparison does not survive the pre-specified family.
**Severity**: Major
**Confidence**: 5 — core expertise: claim–evidence calibration

### W2: An exploratory, unadjusted ablation is described as statistically significant
**Problem**: Section 5.3 explicitly declares all ablations exploratory and "not used to support significance claims," yet the abstract says only the spillback comparison "reaches conventional significance" at p=0.017, §7 repeats that it "reaches significance," and §8 calls it "statistically significant." No multiplicity adjustment is applied to this p-value.
**Evidence Anchor**: `text: Abstract — "only the spillback comparison reaches conventional significance"`
**Why it matters**: This is an internal inconsistency between the declared analysis plan and the headline surfaces. Readers cannot tell whether the paper's own significance rule applies, and the one "significant" mechanistic result is precisely the one the methods exclude from confirmatory claims.
**Suggestion**: Either relabel the finding throughout as an exploratory, unadjusted point-estimate difference and remove "significance"/"conventional significance" wording, or bring the ablations into a declared multiplicity family and report adjusted p-values. Apply the same wording in the abstract, §6.2, §7 and §8.
**Severity**: Major
**Confidence**: 5 — core expertise: consistency between analysis plan and claim wording

### W3: "Coordinated" framing exceeds what is demonstrated
**Problem**: Section 1 asks whether a shared Double DQN can reproduce coordination-related behaviour, and the title promises control "for Coordinated Traffic Signal Control," but the direct evidence is weak or contrary: the neighbour-removal ablation at medium demand is not significant (p=0.059), removing blending (A4) gives a slightly lower medium-demand waiting time (46.30 s versus 46.78 s in Table E) and a better pooled value, and the only direct coordination metric is a 12% offset-error reduction in a one-seed demo whose waiting time is worse (34.82 s versus 32.92 s). Section 7 itself concedes the mechanisms "do not isolate a coordination mechanism."
**Evidence Anchor**: `text: §I — "can reproduce coordination-related behaviour on a small grid"`
**Why it matters**: Reader relevance for the ITS/MARL community rests on whether coordination is demonstrated, not merely associated with point estimates. The current title and contribution list invite a stronger inference than the design supports, even though the discussion is candid.
**Suggestion**: Restrict coordination language to observed, named metrics ("progression-aligned offset behaviour in one demonstration", "point-estimate differences consistent with neighbour awareness"); foreground A4's contrary medium-demand and pooled values in the abstract; and add an explicit sentence in §1 stating that a causal coordination mechanism is not established.
**Severity**: Major
**Confidence**: 5 — core expertise: multi-agent coordination evaluation and claim scoping

---

## Detailed Comments *

### Title & Abstract
- The title accurately names the components (neighbour awareness, Double DQN, composite reward). The phrase "for Coordinated Traffic Signal Control" describes the problem domain but, read alongside the results, suggests a demonstrated coordination benefit that §7 explicitly declines to isolate. Consider a scope-marking qualifier.
- The abstract is structurally complete and unusually honest about non-uniformity, the nominal-demand Webster comparator and the excluded road users. However, its leading sentences carry the unadjusted p-values of W1 and the exploratory "conventional significance" claim of W2; the correction and exploratory status arrive only at the end. Co-locating qualification with each number would align the abstract with the paper's own analysis plan.

### Introduction
- The motivation is concrete and field-relevant: the platoon/spillback coupling paragraph gives applied-control readers a clear reason to care about one-hop neighbour information. Problem significance for the field is therefore adequately established at the level of motivation.
- Contributions 1–3 correctly attribute the ingredients (MA2C neighbour state and blending, parameter sharing, Double DQN) and contribution 4 advertises "a scaled systematic experimental study." In view of the 2x2 grid, 40 training episodes and three evaluation seeds, "scaled" is liable to overstate reach; a neutral descriptor is preferable.

### Literature Review / Theoretical Framework
- Section 2.3's bounded gap statement (S2) is the right posture for an integration study: it supports a systematic-evaluation contribution without implying an empty literature. Coverage and source quality are primarily reviewed by Reviewer 2 and are not re-judged here.
- The bounded gap establishes room for the study but not field-level novelty; reader relevance must come from the evaluation's evidential quality, which is the source of W1–W3.

### Methodology / Research Design
- The pre-specification of an eight-comparison Bonferroni family in §5.3 is an important editorial strength. The derivations themselves and the ddof conventions are outside this seat's declared competence and are deferred to the methodology reviewer.
- The same §5.3 declares ablations exploratory and outside significance claims, which the headline sections do not honour (W2). This is a claim-calibration problem, not a derivation problem.

### Results / Findings
- Section 6.1 is commendably explicit that the advantage is not uniform and that the data are consistent with no difference from Webster or Max Pressure under medium demand. It nonetheless repeats the raw p-value framing of W1 in its opening result sentence.
- Tables 1 and 2 avoid cherry-picking by naming the best comparator per metric, and Tables 3/E align pooled and medium ablation values. The demo is correctly described as an existence demonstration and as not showing a delay benefit; this calibration is appropriate and should be mirrored in the coordination framing (W3).

### Discussion
- Section 7 candidly addresses pseudoreplication, stakeholder scope, sensing assumptions, per-vehicle emissions and the unexplored hybrid path. This is strong interpretive practice and supports the paper's relevance at the scope it actually demonstrates.
- The statement that the results do not isolate a coordination mechanism is technically correct but sits in tension with the title and contribution framing (W3); the abstract and conclusion need the same caveat.

### Conclusion
- Section 8 correctly prints adjusted p-values next to raw p-values for the actuated comparisons and states that no headline comparison survives multiplicity correction. This partly mitigates W1 in the conclusion but not in the abstract or §6.1.
- Section 8 still calls the spillback ablation statistically significant (W2) and restates the coordination framing without §7's caveat (W3).

### References
- Citation format and recency are outside this seat's focus and are deferred to Reviewer 2. No focus-relevant finding arose from the reference list.

---

## Questions for Authors *

1. Why are unadjusted p-values attached to the headline percentage improvements in the abstract and §6.1 while the Bonferroni outcome is disclosed only later? Would you report adjusted p-values in the same sentences, or explicitly mark the leading values as unadjusted and non-surviving?
2. Section 5.3 declares ablations exploratory and excludes them from significance claims, but the abstract, §7 and §8 call the spillback ablation significant at p=0.017. Which rule governs that comparison, and will you relabel it consistently or include it in a declared multiplicity family?
3. Given A1's non-significant medium-demand penalty (p=0.059), A4's slightly better medium-demand and pooled waiting times, and the demo's higher waiting time for the linked variant, what exactly is the coordination claim you ask readers to accept? Which coordination-related observation survives a significance-standard reading?
4. For readers assessing the contribution's relevance to the field, how should the study be positioned relative to pressure-aware and cooperative prior work given the 2x2 scaled protocol and the absence of a significant corrected primary comparison? Would you add a short scope sentence to §1?

---

## Minor Issues

**Non-finding channel**: copyedit-level items below the finding threshold; no Severity, Evidence Anchor or Confidence fields, and no decision impact.

### Language / Grammar
- Abstract: "standardised effect sizes are large but unstable at this sample size" — add "n=3" to match the explicit convention stated in §5.3.
- §VI.A: A4 is listed alongside Webster and IDQN as a comparator; mark it as "(ablation A4)" at first mention in that sentence so baselines and ablations are not conflated.

### Citation Format
- No focus-relevant citation-format issues identified; bibliography style is outside this seat's assigned scope.

### Figures and Tables
- Table F: the caption does not define "Spillback fraction"; adding "fraction of time outgoing-lane occupancy exceeds 0.9" would align it with §5.3.

### Layout
- The abstract is a single long paragraph; moving the multiplicity and scope sentences into a short final paragraph would make the corrected status more visible without changing content.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never self-upgrade from a candidate profile. Live package application remains unavailable until a closed profile artifact and replay validator ship. No target journal or venue was confirmed, so every criterion-source cell is `criteria_binding_unavailable`; the judgements below are bound only to the configured reviewer focus in Card #1 and to the generic rubric dimensions.

Apply `references/quality_rubrics.md` to each applicable dimension. Do not assign points, calculate a weighted total, rank papers, or derive the recommendation from a fixed mapping.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | `criteria_binding_unavailable` | MEETS | `text: Abstract — "not a new learning algorithm"` | Novelty is deliberately disclaimed and the contribution is positioned as integration plus systematic evaluation; no overclaim of priority. | No venue-specific originality threshold available; literature coverage deferred to Reviewer 2. | No — not an unresolved criterion for this seat. |
| Methodological Rigor | `criteria_binding_unavailable` | PARTLY_MEETS | `text: §V.C — "pre-specify the eight comparisons"` | A declared primary family, multiplicity adjustment and a full deviation table are present; pseudoreplication and single-seed ablations are acknowledged. | Detailed multiplicity derivations are a declared blind spot; full design assessment deferred to Reviewer 1. | Yes — incompleteness here supports re-review but is not the primary basis for this seat's recommendation. |
| Evidence Sufficiency | `criteria_binding_unavailable` | PARTLY_MEETS | `table: Table C — Medium vs actuated adjusted p=0.063; Medium vs IDQN adjusted p=0.196` | Point estimates are documented, but no corrected primary comparison is significant and the coordination mechanisms lack replicated support. | Training-seed-level re-analysis not available; effect stability at n=3 deferred to Reviewer 1. | Yes — central to Major Revision; repair requires new runs plus reframing. |
| Argument Coherence | `criteria_binding_unavailable` | PARTLY_MEETS | `text: Abstract — "only the spillback comparison reaches conventional significance"` | §5.3's exploratory labelling conflicts with significance wording in abstract, §7 and §8; raw p-values lead ahead of the correction. | All three inconsistencies are directly anchored; no additional scope limit. | Yes — repairable by consistent relabelling across four sections. |
| Writing Quality | `criteria_binding_unavailable` | MEETS | `text: §VII — "The objective in Section 3.1 and every reported metric are motor-vehicle measures."` | The manuscript is precise and transparent about scope and deviations; the remaining problems are framing judgments (W1–W3), not communication failures. | Non-native phrasing was not penalised; copyedit items are routed to Minor Issues. | No — no unresolved decision-bearing writing defect. |
| Literature Integration | `criteria_binding_unavailable` | PARTLY_MEETS | `text: §II.C — "This gap statement is bounded to the cited set"` | The gap is responsibly bounded and the contribution lineage is named; citation breadth and recency are not assessed in this seat. | Primarily Reviewer 2's remit; only the gap-bounding statement was examined. | No — not an unresolved criterion for this seat. |
| Significance & Impact | `criteria_binding_unavailable` | PARTLY_MEETS | `text: §I — "can reproduce coordination-related behaviour on a small grid"` | The problem is field-relevant and well motivated, but demonstrated impact is limited to point estimates under a scaled protocol, and coordination is not isolated. | No confirmed venue impact criterion; long-term impact is not demonstrated and is not claimed by the authors. | Yes — the gap between claimed and demonstrated relevance drives Major Revision. |

The recommendation is driven by three unresolved, decision-bearing criteria: Evidence Sufficiency, Argument Coherence and Significance & Impact. They are not offset by the positive Originality and Writing Quality judgements. All three are repairable in principle: W1 and W2 require consistent, adjustment-aware wording across the abstract, §6.1, §6.2, §7 and §8, while W3 requires reframing the coordination claim and, ideally, training-seed-level replication to convert association into evidence. Because the repair includes substantial reframing plus evidence that does not yet exist, re-review is required rather than a minor revision.

---

*End of Journal-Fit Reviewer (EIC) report — Round 1.*
