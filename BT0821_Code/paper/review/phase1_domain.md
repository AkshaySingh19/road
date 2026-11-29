# Peer Review Report

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: not supplied (source: `BT0821_Code/paper/draft_filled.md`)
- **Review Date**: 29 November 2026
- **Review Round**: Phase 1, simulated reviewer panel (position-blind)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain)

### Reviewer Identity *
Traffic signal control researcher familiar with Webster fixed-time design, max-pressure control, and the MA2C / MPLight / CoLight line of cooperative deep-RL control; specialises in reward design for coordinated control.

### Review Focus *
(1) Completeness and accuracy of related-work coverage and the research-gap claim in §2.1–§2.3; (2) correctness and attribution of the composite reward equations and neighbour-blending formulation in §3.4 read against §2.3; (3) consistency of the "lightweight integration, not a novel algorithm" positioning across §1, §2.3 and §8. Statistical power and deployment constraints are deliberately left to other seats.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept** — Can be published directly, only minor formatting changes needed
- [ ] **Minor Revision** — Minor revisions needed, no re-review after revision
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject** — Not suitable for publication in this journal

### Confidence Score *
4 — Mostly within my area of expertise; high confidence on reward design and MARL-for-TSC provenance, lower on the unprovided project report referenced in §3.2/§4.2.

| Score | Meaning |
|-------|---------|
| 5 | Completely within my area of expertise, I am very confident in my assessment |
| 4 | Mostly within my area of expertise, high confidence |
| 3 | Partially within my area of expertise, moderate confidence |
| 2 | Some aspects outside my expertise, somewhat uncertain about my assessment |
| 1 | Mostly outside my expertise, my opinion is for reference only |

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Summary Assessment *
The paper presents a shared-parameter Double DQN for a 2x2 signal grid in which each agent sees a four-neighbour summary and trains on a composite queue/stops/fairness/spillback penalty blended with neighbours' local rewards. The experimental write-up is notably honest: non-uniform gains, non-significant differences against Webster and Max Pressure, and an ablation in which λ=0 is marginally better pooled are all reported rather than hidden. My concern is provenance and specification, not the empirical result. The two coordination mechanisms that carry the novelty load — neighbour observations in the state and neighbour-reward blending — are already core components of MA2C (Chu et al.), which the manuscript cites but characterises only as using "a local reward" and fingerprints. §2.2 additionally attributes the first deep Q-learning for traffic signals to a 2013 linear-Q-learning system and to the generic 2015 DQN paper, and §2.3's gap argument treats sophisticated architectures as the foil while the proposed method is essentially that architecture minus fingerprints. The blended reward also requires per-lane and downstream measurements that the specified neighbour message does not contain. These are repairable by rewriting the related work, restating the contribution as integration, and specifying the training-time information channel; they do not require new simulation data. Major Revision is therefore the appropriate signal from this seat.

---

## Strengths *

### S1: Honest, bounded contribution claims in the results and conclusion
The paper explicitly refuses a uniform-superiority narrative ("The evidence therefore does not support a claim of uniform superiority") and reports that A4 (λ=0) is slightly better when scenarios are pooled. This is exactly the posture expected of an integration study rather than a claim of a new control paradigm.
**Evidence Anchor**: `text: §6.1 "The evidence therefore does not support a claim of uniform superiority"`

### S2: Accurate attribution of Max Pressure and MPLight
§2.1 correctly presents Varaiya's max-pressure control as the rule-based comparator that accounts for downstream storage, and §2.3 correctly credits MPLight with combining max-pressure into a parameter-shared deep RL agent with city-scale deployment. These attributions check out against the cited works.
**Evidence Anchor**: `text: §2.3 "incorporates max-pressure into a parameter-shared deep RL agent and demonstrated city-scale deployment"`

### S3: The scalability claim is stated correctly where it is derived
§4.1 says the *number of learnable weights* is independent of the number of intersections, which is true under parameter sharing and is the defensible form of the claim (contrast W7 in §8). The observation-dimension arithmetic in §3.2 (2+1+16+8+4x5 = 47) is also consistent.
**Evidence Anchor**: `text: §4.1 "the number of learnable weights is independent of the number of intersections"`

---

## Weaknesses *

### W1: Neighbour-reward blending and neighbour observations are MA2C components, presented as new contributions
**Problem**: Contribution 2 in §1 presents the term "a neighbour-reward blending term with weight λ that turns local optimisation into a coordinated objective" as a contribution of this paper, and §3.4 introduces it without attribution. However, MA2C (Chu et al., arXiv:1903.04527, Eq. 9) explicitly defines a spatially discounted reward r̃_{t,i} = Σ_d Σ_{j:d(i,j)=d} α^d r_{t,j}, with α interpolating between greedy (α=0) and cooperative (α=1) control; the manuscript's one-hop uniformly weighted convex combination with λ=0.3 is a restricted case of that formulation. MA2C also puts neighbouring agents' observations in each agent's state (its Eq. 10 and §V.A.2), which is the manuscript's "neighbour slots". §2.3 nevertheless describes MA2C as using "a local reward" and fingerprints, omitting the spatially discounted neighbour reward and neighbour-state components that this paper reuses.
**Why it matters**: The gap claim and contribution list are the paper's originality case. A reader familiar with MA2C will read contribution 2 as a redescription of prior work, which materially weakens the novelty claim and the literature review's reliability. The empirical work stands, but the framing does not.
**Suggestion**: State explicitly in §2.3 that MA2C comprises parameter sharing, neighbour-state augmentation, fingerprinting and spatially discounted neighbour rewards, and cite Chu et al. Eq. 9. Rewrite §1 contribution 2 as "an instantiation of MA2C-style neighbour reward blending with a composite local penalty" and reserve claimed novelty for the specific composite terms and the lightweight Double-DQN implementation. Apply the same correction to the abstract and §8.
**Severity**: Major
**Evidence Anchor**: `text: §2.3 "MA2C additionally uses a fingerprint of neighbouring agents' policies in the state and a local reward"`
**Confidence**: 5 — core expertise: MARL reward design for traffic signals; primary MA2C source verified (see Sources Checked).

### W2: False "first deep Q-learning for traffic signals" attribution
**Problem**: §2.2 states that "Deep Q-learning was first applied to traffic signals by adapting the DQN architecture" and cites El-Tantawy et al. 2013 and Mnih et al. 2015. El-Tantawy et al. 2013 is MARLIN-ATSC, a multi-agent Q-learning system with linear function approximation, published two years before DQN; Mnih et al. 2015 is the general Atari DQN paper and does not concern traffic signals. Neither citation supports the "first" claim. The early deep-RL-for-traffic-lights lineage (notably van der Pol and Oliehoek's 2016 NIPS workshop paper, attested in PressLight's bibliography) is absent, while Wiering 2000 is present in `references.bib` but never cited in the text.
**Why it matters**: A wrong priority claim plus two inapplicable citations misrepresents the field's history in the only subsection devoted to it, and it makes the paper's choice of Double DQN appear to inherit a lineage it does not have.
**Suggestion**: Replace the sentence with an accurate chronology: tabular/linear Q-learning for ATSC (e.g. Wiering 2000; El-Tantawy et al. 2013), then deep RL for traffic lights (van der Pol and Oliehoek 2016; Genders and Razavi, to be verified), then Double DQN as an off-policy stabilisation choice citing Van Hasselt et al. 2016 for the bias claim. Drop "first" unless a specific source is supplied.
**Severity**: Major
**Evidence Anchor**: `text: §2.2 "Deep Q-learning was first applied to traffic signals by adapting the DQN architecture"`
**Confidence**: 4 — core expertise: TSC RL literature; exact priority claim verified against the cited works' content and dates.

### W3: Research gap mischaracterises prior work and omits directly overlapping comparators
**Problem**: The §2.3 gap asserts that prior methods either "(i) use a local queue/delay reward with limited or no explicit fairness and spillback terms" or "(ii) require sophisticated architectures and fingerprints that are hard to reproduce with a lightweight detector configuration". Both branches are overstated. Max Pressure, which §2.1 itself credits with downstream-storage awareness, is a direct counterexample to (i); MPLight and PressLight (Wei et al., KDD 2019, DOI 10.1145/3292500.3330949) already couple pressure/spillback-shaped objectives with RL; fairness-aware deep-RL signal control also exists (Li et al., CASE 2020, DOI 10.1109/CASE48305.2020.9216899). For (ii), a policy fingerprint is a training-time policy message, not a detector requirement, so the stated obstacle is not what makes MA2C reproduced difficult — and the proposed controller retains MA2C's parameter sharing, neighbour state and neighbour reward anyway.
**Why it matters**: The gap is the justification for the whole study. As written it sets up a foil the field does not contain, so the contribution appears larger than the actual, defensible integration contribution.
**Suggestion**: Narrow the gap to what is actually distinctive: a one-hop, uniformly weighted neighbour reward combined with an explicit lane-level fairness and normalised downstream-occupancy penalty inside a simple shared Double-DQN detector-feature pipeline, tested against rule-based and independent-RL baselines under medium and surge demand. Add PressLight and the fairness-aware reference to §2.3 and explicitly say the difference is the reward composition and the lightweight implementation, not the coordination architecture.
**Severity**: Major
**Evidence Anchor**: `text: §2.3 "require sophisticated architectures and fingerprints that are hard to reproduce with a lightweight detector configuration"`
**Confidence**: 5 — core expertise: coordinated TSC literature; PressLight and the fairness paper verified in Crossref.

### W4: The blended reward needs measurements absent from the specified neighbour message
**Problem**: §3.2 defines the neighbour slot as m_ij = [present, phase one-hot, g_j/g_max, x̄_j] and §1/§3.1 claim that execution "requires no communication beyond the neighbour observations". The §3.4 blended reward needs the neighbour's full local reward r_j, which depends on its per-lane halting ratios x_{jℓ} in Q_j and F_j, its moving-to-halted count S_j, and its outgoing-lane occupancies u_{jℓ} in B_j. Only the mean halting ratio x̄_j is transmitted. The reward channel used at training time is therefore undefined, and the "compact summary" is not sufficient to reproduce the stated training objective.
**Why it matters**: This is a specification gap in the core method, not a deployment nicety: a reader cannot reconstruct the training signal from the stated observation and communication protocol, and the decentralisation claim becomes ambiguous (centralised reward access is in fact normal in MA2C, where the global reward is allowed in offline training, but the paper does not say so).
**Suggestion**: Add one explicit sentence to §3.2/§3.4 stating that neighbour rewards are computed by the simulator/trainer from each junction's full local measurements during training (as in MA2C's offline global-reward assumption) and are not needed at execution; or, if the authors intend on-controller reward exchange, extend m_ij to carry the quantities required by r_j and update the "lightweight" claim accordingly. Clarify that the no-extra-communication claim applies to inference only.
**Severity**: Major
**Evidence Anchor**: `equation: §3.4 blended reward term — r_j is not computable from the §3.2 neighbour slot`
**Confidence**: 4 — core expertise: MARL information structures; uncertainty is whether the implementation assumes centralised training, which the manuscript does not state.

### W5: Sign/direction inconsistency in the joint objective
**Problem**: §3.1 defines J = E[Σ_t Σ_i γ^t r_i^t] and says the joint objective is to "minimise network-wide traveller delay" with r_i a negative penalty. Minimising J then means making the negative penalty more negative, i.e. increasing the delay surrogate. §4.1's Double-DQN target maximises return, which is the correct direction and contradicts the written objective.
**Why it matters**: The formal problem statement and the algorithm optimise in opposite directions; this is a small but real formal error in the formulation section.
**Suggestion**: Either change "minimise" to "maximise" and note that maximising the negative penalty minimises delay, or define r_i as a positive cost and write J with a leading minus sign. Keep the §4.1 target unchanged.
**Severity**: Minor
**Evidence Anchor**: `equation: §3.1 J = E[Σ γ^t r_i^t] with negative r_i and "minimise"`
**Confidence**: 5 — core expertise: MDP objective conventions.

### W6: Composite reward terms are not on a common, fully specified scale
**Problem**: §3.4 defines Q_i, F_i and B_i but only describes S_i in prose ("moving-to-halted transitions ... normalised by total lane capacity"), giving no formula. Q_i, F_i and B_i are bounded ratios/standard deviations in [0,1] (F_i is in fact at most 0.5), whereas S_i is a transition count normalised by capacity; the weights (1.0, 0.5, 0.25, 0.5) therefore have no stated common scale. F_i = std over all incoming lanes also mixes demand heterogeneity with genuine starvation, and the literature more commonly defines fairness across approaches or phases. The reward spillback threshold θ=0.6 also differs from the diagnostic's occupancy > 0.9 threshold in §5.3 without explanation.
**Why it matters**: The paper's claimed contribution is the reward design; without a definition and scale rationale for S_i, and a justification of the fairness and threshold choices, the ablations cannot be interpreted as isolating the intended mechanisms.
**Suggestion**: Give S_i explicitly, state the normalisation range of each term, justify the weight ratios (or report a sensitivity check), define fairness over approaches/phases if that is the intent, and reconcile or justify the 0.6 versus 0.9 spillback thresholds.
**Severity**: Minor
**Evidence Anchor**: `text: §3.4 "number of moving-to-halted transitions during the last decision interval normalised by total lane capacity"`
**Confidence**: 4 — core expertise: reward shaping for coordinated TSC.

### W7: "Training cost independent of network size" overclaims the parameter-sharing result
**Problem**: §8 says the shared learner "keeps training cost independent of network size", while §4.1 correctly claims only that the number of learnable weights is independent of the number of intersections. With parameter sharing, transitions generated per environment step and the per-step forward/backward work still grow with N.
**Why it matters**: It is an overclaim in the conclusion about the practical significance of the contribution and sits uneasily with the paper's otherwise careful positioning.
**Suggestion**: Change to "keeps the number of learnable parameters independent of network size; per-step computation still scales with the number of controlled junctions".
**Severity**: Minor
**Evidence Anchor**: `text: §8 "a shared learner that keeps training cost independent of network size"`
**Confidence**: 5 — core expertise: parameter sharing in MARL.

---

## Detailed Comments *

### Title & Abstract
- The title promises a "composite reward" and "coordinated" behaviour, which the paper delivers, but the abstract's "blends this reward with the mean reward of its neighbours" is presented without acknowledging MA2C's prior spatially discounted reward (W1).

### Introduction
- The motivation (spillback moves congestion rather than removing it) is domain-appropriate and correctly motivates the downstream-occupancy term.
- The four contributions read as algorithmic novelty for items 2 and 3; the accepted framing should be a lightweight integration whose novelty is the reward composition and implementation, not the coordination mechanism (W1, W3).
- Contribution 1's "observes a fixed-size neighbourhood of four adjacent signals" is again MA2C's neighbour-state idea, not a new formulation.

### Literature Review / Theoretical Framework
- **Reference date**: November 2026, stated in the YAML front matter of `draft_filled.md` (`date: "November 2026"`, line 4). Coverage date is therefore November 2026; the review date (29 November 2026) is not needed as a fallback.
- **Coverage**: Webster (1958), Varaiya (2013), Wiering (2000, in bib only), El-Tantawy (2013), Mnih (2015), Van Hasselt (2016), Tan (1993), Chu et al. (2020), Chen et al. (2020), Zhang et al. (2022), Kolat et al. (2023) are present. Missing and directly relevant before the coverage date: PressLight (Wei et al., KDD 2019), fairness-aware deep-RL signal control (Li et al., CASE 2020), and the 2016 deep-RL-for-traffic-lights workshop lineage. See W2 and W3.
- **Integration quality**: §2.3 is closer to annotated enumeration than synthesis; it names MA2C, MPLight, CoLight-adjacent work only in passing and does not organise the field by the dimensions that matter here (state augmentation, reward decomposition, policy fingerprinting, parameter sharing). The consequence is that the paper's own position on those dimensions is never stated.
- **Research gap argument**: Not persuasive as written. It compares a lightweight implementation against a strawman version of the sophisticated literature while reusing that literature's two central coordination devices (W1, W3).
- **Theoretical framework appropriateness**: Dec-POMDP framing with parameter sharing is appropriate for this question; it is applied in §3.1–§3.2 and §4.1, not merely named. The alternative of a centralised critic with value decomposition (which would address the reward-information issue in W4) is not discussed, but the paper does not claim to propose one.
- **Application depth**: The shared-network and Double-DQN target equations are specified; the reward information channel is not (W4).

### Academic Argument Quality
- **Factual accuracy**: The "first deep Q-learning" priority claim and the description of MA2C's reward are inaccurate (W1, W2). Webster's cycle formula and the Double-DQN target are correct.
- **Argument logic**: The gap → composite reward → ablation chain is coherent once the gap is narrowed; currently the gap overstates what is new, so the ablations are asked to support a larger claim than they can (W3).
- **Terminology precision**: Varaiya's pressure is defined on queue lengths weighted by turn/storage effects, not on raw lane occupancy; calling it "difference between upstream and downstream queue occupancy" in §2.1 and §5.2 blurs the distinction between the baseline and the heuristic B_i penalty. Minor.

### Methodology / Research Design
- Only the formulation aspects relevant to this seat are assessed: reward specification (W4, W6), objective direction (W5) and scaling claim (W7). Statistical power, seed counts and deployment constraints are outside this seat's remit.

### Discussion / Conclusion
- §7 is commendably explicit about non-uniform results and limitations. §8 maintains the modest tone on outcomes but retains the "training cost independent of network size" overclaim (W7) and does not explicitly state that the contribution is an integration rather than a new algorithm (W1).

### References
- `deeprlrepo` has a malformed author field (`{{Chu, Tianshu and others}}`); `wiering2000` is typed `@article` but carries a `booktitle` and is never cited in the text. These are copyedit-level and do not change findings.

### Sources Checked (attribution verification)
- Chu, Wang, Codecà and Li, "Multi-Agent Deep Reinforcement Learning for Large-scale Traffic Signal Control", arXiv:1903.04527 (fetched via the arXiv API and ar5iv HTML): §IV.B Eq. 9 defines the spatially discounted neighbour reward; Eq. 10 and §V.A.2 include neighbour observations in the local state; §VI reports the Monaco and 5x5-grid benchmarks. This grounds W1 and W3.
- Wei et al., "PressLight: Learning Max Pressure Control to Coordinate Traffic Signals in Arterial Network", KDD 2019, DOI 10.1145/3292500.3330949 (Crossref record): existence, authorship, venue and year verified. This grounds the missing-reference item in W3.
- Li, Ma, Xia, Zhao and Yang, "Fairness Control of Traffic Light via Deep Reinforcement Learning", CASE 2020, DOI 10.1109/CASE48305.2020.9216899 (Crossref record): existence and relevance to the fairness-gap claim verified.
- The PressLight Crossref reference list contains a 2016 NIPS multi-agent-systems workshop entry by van der Pol and Oliehoek, attesting that an early coordinated deep-RL traffic-light paper exists; I could not verify its exact title from an accessible primary record in this session, so it is flagged `[UNVERIFIED]` in the suggested-references block.
- Unsuccessful lookups, recorded for transparency: arXiv title/author searches for the van der Pol paper, DBLP API (bot challenge), DuckDuckGo HTML (bot challenge), Semantic Scholar API (rate limited). No claim in this report rests on those failed lookups.

### Missing Key References
- Wei et al. (2019), *PressLight: Learning Max Pressure Control to Coordinate Traffic Signals in Arterial Network* — directly overlaps the claimed spillback/pressure-aware RL reward contribution; must be discussed, not merely omitted.
- Li et al. (2020), *Fairness Control of Traffic Light via Deep Reinforcement Learning* — contradicts the unqualified "limited or no explicit fairness" gap statement.
- Wiering (2000), *Multi-agent reinforcement learning for traffic light control*, ICML — already in `references.bib` but uncited; the earliest MARL-for-TSC anchor belongs in §2.3.
- van der Pol and Oliehoek (2016), coordinated deep RL for traffic lights, NIPS workshop — `[UNVERIFIED]` exact metadata; treat as a search lead for the §2.2 chronology, not as a confident bibliographic assertion.

### Later Work the Authors May Want to Note
None. All references recommended above were published before the November 2026 coverage date.

~~~yaml suggested-references
- title: "PressLight: Learning Max Pressure Control to Coordinate Traffic Signals in Arterial Network"
  authors: ["Wei, Hua", "Chen, Chacha", "Zheng, Guanjie", "Wu, Kan", "Gayah, Vikash", "Xu, Kai", "Li, Zhenhui"]
  year: "2019"
  doi: "10.1145/3292500.3330949"
  arxiv_id: null
- title: "Fairness Control of Traffic Light via Deep Reinforcement Learning"
  authors: ["Li, Chenghao", "Ma, Xiaoteng", "Xia, Li", "Zhao, Qianchuan", "Yang, Jun"]
  year: "2020"
  doi: "10.1109/CASE48305.2020.9216899"
  arxiv_id: null
- title: "Multi-agent reinforcement learning for traffic light control"
  authors: ["Wiering, Marco"]
  year: "2000"
  doi: null
  arxiv_id: null
- title: "Coordinated Deep Reinforcement Learners for Traffic Light Control"
  authors: ["van der Pol, Elise", "Oliehoek, Frans A."]
  year: "2016"
  doi: null
  arxiv_id: null
~~~

---

## Questions for Authors *

1. During training, how is each neighbour's r_j computed given that m_ij carries only a presence flag, phase, elapsed green and mean halting ratio? Is the trainer given centralised access to all local rewards, and does the "no communication" claim apply only at execution?
2. Do the authors agree that the §3.4 blending equation is a one-hop uniformly weighted special case of MA2C's spatially discounted reward (Chu et al., Eq. 9), and will they restate contribution 2 as an integration of that mechanism with a new composite local penalty?
3. Which source supports the word "first" in §2.2, given that El-Tantawy et al. 2013 is a linear-function-approximation Q-learning system and Mnih et al. 2015 is not a traffic-control paper?
4. With PressLight and fairness-aware deep-RL control in the literature, what precisely remains novel beyond the particular four-term reward composition and the lightweight Double-DQN implementation?

---

## Minor Issues

### Language / Grammar
- §3.2 "Following the convention of Eq. (2) in the project report" refers to a document not supplied with the submission; the observation vector should be self-contained or the artefact should be cited.
- §4.2 refers to "Algorithm 1" but no Algorithm 1 appears in the provided manuscript (I make no claim about any such algorithm's contents).

### Citation Format
- `references.bib`: `deeprlrepo` author field is double-braced and malformed; `wiering2000` is typed `@article` while containing a `booktitle`, and is uncited in the text.

### Figures and Tables
- §6.3 draws a claim about alternating greens from `results_pair/phase_timeline.png`; that image was not readable in this review environment, so I make no assessment of the figure or of the claim it supports. This is a scope limit, not a finding.

### Terminology
- "Queue occupancy" versus Varaiya's queue-length pressure (see Academic Argument Quality above); consider using "pressure" only for the Varaiya baseline and "normalised downstream occupancy" for B_i.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never self-upgrade from a candidate profile.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | `references/review_criteria_framework.md` §1 | PARTLY_MEETS | W1 text anchor; W3 text anchor | The composite penalty and lightweight implementation are real, but the two coordination mechanisms reuse MA2C and are presented as new | Unprovided project report may contain additional prior context | yes — the contribution claim is the paper's central claim |
| Methodological Rigor | `references/review_criteria_framework.md` §1 | NOT_ASSESSED | — | Reviewer 1 remit | No sprint contract supplied; standard-mode seat report | no |
| Evidence Sufficiency | `references/review_criteria_framework.md` §1 | NOT_ASSESSED | — | Statistical power and figure verification belong to other seats | `results_pair/phase_timeline.png` unreadable in this environment | no |
| Argument Coherence | `references/review_criteria_framework.md` §1 | PARTLY_MEETS | W4 equation anchor; W5 equation anchor | Gap-to-method chain is coherent after narrowing, but the objective direction and reward information channel are misspecified | Whether training used a centralised reward channel is unstated | yes — repairable by rewriting §3.1, §3.2, §3.4 |
| Writing Quality | `references/review_criteria_framework.md` §1 | NOT_ASSESSED | — | Cross-reference and citation-format items are logged under Minor Issues, not as a criterion judgement | Copyedit level only | no |
| Literature Integration | `references/review_criteria_framework.md` §1 | PARTLY_MEETS | W1 text anchor; W2 text anchor; W3 text anchor | Correct on Webster, Varaiya, MPLight; inaccurate on deep-RL priority and MA2C composition; misses PressLight and fairness-aware TSC | Exact metadata of the 2016 van der Pol workshop paper unverified | yes — the research-gap argument depends on it |
| Significance & Impact | `references/review_criteria_framework.md` §1 | MEETS | S1 text anchor; S3 text anchor | Practical value of a lightweight detector-feature controller is stated with appropriate bounds and honest non-uniform results | Deployment constraints out of this seat's remit | no |

Explain the recommendation by naming the unresolved decision-bearing criteria and their repairability. Originality and Literature Integration are partly met because prior coordination mechanisms are misattributed and overlapping comparators are missing; both are fully repairable by rewriting §1, §2.2–§2.3, the abstract and §8, with no new experiments. Argument Coherence is partly met through two bounded specification errors that are repairable by a few precise sentences and one sign change. Because every decision-bearing issue is repairable and the reported results are already appropriately hedged, the signal from this seat is Major Revision rather than Reject. Strengths on Significance & Impact do not offset the unresolved originality and literature issues.
