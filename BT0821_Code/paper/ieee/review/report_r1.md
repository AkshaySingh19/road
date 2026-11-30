# Peer Review Report

```
Panel: academic-paper-reviewer full, Round 1
Seat: Peer Reviewer 1 (Methodology)
Dispatch: separate subagent, fresh context
Peer outputs visible: no
Model family / provider: same session family and provider as the panel (not an independence claim)
Human reviewer identity: none (simulated panel)
Calibration: NOT_CALIBRATED
```

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: Not supplied (simulated panel; no submission identifier appears in the manuscript or panel brief)
- **Review Date**: 30 November 2026
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
Quantitative experimental-design researcher specialising in simulation-based evaluation of RL control systems and multiplicity-adjusted inference, with expertise in pseudoreplication and small-sample effect-size instability.

### Review Focus *
I examine the unit of analysis used in the significance tests (evaluation seeds versus training seeds), the pre-specified eight-comparison Bonferroni family and its adjusted p-values, the stability of effect sizes and confidence intervals at n = 3 including the ddof = 0/ddof = 1 convention, the reproducibility of per-seed statistics from the released artifacts, and ablation replication and completion/censoring accounting. My overriding question is whether every statistical claim in the abstract and conclusion is supportable by the design that produced it.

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

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration. Scope basis: core expertise — simulation-based experimental design, pseudoreplication, multiplicity-adjusted inference and small-sample effect-size instability.

### Summary Assessment *
The paper evaluates a shared-parameter Double DQN with a composite queue/stops/fairness/spillback penalty and one-hop neighbour observations on a 2×2 SUMO grid, comparing Webster, actuated, Max Pressure and IDQN across four demands, five ablations and a two-signal demonstration. Its main empirical finding is lower waiting-time point estimates under medium and surge demand relative to actuated control, with no headline comparison surviving its own pre-specified Bonferroni correction. From my review-focus perspective the statistical reporting is unusually transparent: raw and adjusted p-values are both given, the evaluation-seed unit and the resulting pseudoreplication are named, and every Table 1/C/3/E/F number reconciles with the released CSV artifacts. The decisive weaknesses are inferential rather than arithmetic. The analysed unit excludes training runs, three evaluation seeds per cell cannot carry the reported Welch p-values (the two-sided permutation floor is 0.10), the primary family is selected with reference to where a benefit was claimed, and ablation significance is simultaneously disallowed by the declared protocol and used to support the spillback mechanism claim, despite one training seed per ablation. None of these is concealed or fabricated, and all are repairable through additional training seeds, more evaluation seeds, a family fixed independently of outcomes and release of censoring counts. I recommend Major Revision: the descriptive contribution and its transparent disclosure stand, but the inferential superstructure requires substantial re-analysis and re-review.

---

## Strengths *

### S1: Exhaustive, side-by-side reporting of raw and Bonferroni-adjusted inference
Table C prints all eight primary comparisons with reductions, CIs, Cohen's d, raw p and Bonferroni-adjusted p in one table, and §5.3 states the family size and adjusted threshold explicitly. This lets a reader see without inference that no headline comparison survives correction; the paper does not bury the adjusted values.
**Evidence Anchor**: `table: Table C — column "Bonferroni-adjusted p" (0.063 to 1.000) alongside all eight raw p-values`

### S2: Per-seed statistics are reproducible from the released artifacts
Recomputing reductions, effect sizes and Welch p-values from `results/eval.csv` (seeds 101–103) reproduces Table C; Table 1, Table 3, Table E and Table F likewise reconcile with `results/tables/means.csv`, `results/tables/welch_tests.csv` and `results_pair/coordination.csv`. This is a genuine verifiability strength for an evaluation-focused paper.
**Evidence Anchor**: `dataset: results/eval.csv — per-seed avg_wait_s for seeds 101–103 reproduce every Table C reduction, d and raw p`

### S3: The analysed unit and its pseudoreplication are stated, not hidden
Section 5.3 explicitly identifies the evaluation seed as the unit and acknowledges that the tests do not replicate at the training-run level; §7 repeats this as an inferential limitation. Even though this disclosure does not cure the defect, it is a strength of scientific reporting that allows the reader to discount the p-values correctly.
**Evidence Anchor**: `text: §5.3 "This makes the tests evaluate variability across evaluation seeds of essentially the same trained policy"`

### S4: The ddof convention mismatch is disclosed with a worked example
Section 5.3 tells the reader that summary SDs use ddof = 0 while Welch tests use ddof = 1, and quantifies the resulting CI narrowing. Stating the convention and its direction prevents silent over-interpretation of the intervals.
**Evidence Anchor**: `text: §5.3 "the Welch $p$-values are computed from the same seeds with the sample convention (ddof = 1)"`

---

## Weaknesses *

### W1: Evaluation seeds are analysed as if they were independent replications of the controller
**Problem**: The tests use the three evaluation-seed runs of essentially one trained policy per model and scenario; training seeds (0 and 1 for the proposed controller and IDQN) never enter the tests. Section 5.3 says this "does **not** provide replication at the level of the training run", yet §6.1 and the abstract still foreground raw p-values for the medium and surge comparisons.
**Evidence Anchor**: `text: §5.3 "The sample units in the reported tests are the three evaluation-seed runs (seeds 101, 102, 103)"`
**Why it matters**: The effective sample size for comparing controllers is overstated. The p-values describe how much one fitted policy's behaviour varies with simulation seed; they cannot support an inference that the training procedure itself reliably yields a better controller. Because learning-run variance is unmeasured, a difference that is stable across three evaluation seeds could disappear under a different training seed.
**Suggestion**: Re-analyse using training-seed-level means as the units (at least two, preferably five, training seeds per arm), or, if retraining is infeasible in this revision, remove all significance language for controller comparisons and label the tests strictly as within-policy run variability with no generalization to the learner.
**Severity**: Major
**Confidence**: 5 — core expertise: pseudoreplication and experimental-unit design in simulation studies

### W2: Three evaluation seeds cannot support the reported Welch p-values
**Problem**: Each cell of Table C contains n = 3 observations per group. Welch's t with a data-estimated degrees-of-freedom parameter is fragile at six total observations and unequal variances; the reported p as low as 0.0079 rests entirely on normality assumptions that cannot be checked from three values. For 3-versus-3 groups an exact two-sided permutation test has C(6,3) = 20 allocations, so the smallest attainable two-sided p is 2/20 = 0.10 — an order of magnitude above 0.0079.
**Evidence Anchor**: `dataset: results/eval.csv — n = 3 evaluation seeds (101, 102, 103) per model × scenario; Table C raw p as low as 0.0079`
**Why it matters**: The inferential contrast between "raw p = 0.0079" and "adjusted p = 0.063" is produced by a test whose own small-sample validity is questionable. Readers may interpret the raw p-values as strong evidence when no distribution-free test with three seeds could reach even 0.05. The paper notes that effect sizes and CIs are unstable at n = 3 but does not extend that caution to the p-values themselves.
**Suggestion**: Report leave-one-evaluation-seed-out p-values and the achieved Welch df for each primary comparison, state explicitly that the p-values are parametric and approximate at n = 3, and add a nonparametric sensitivity analysis that reports its resolution floor rather than implying p < 0.05 is attainable with these seeds.
**Severity**: Major
**Confidence**: 5 — core expertise: small-sample and nonparametric inference

### W3: The "pre-specified" eight-comparison family is selected with reference to the observed benefit
**Problem**: Section 5.3 defines the primary family as the comparisons "under the two regimes where a benefit was claimed, medium and surge demand". A family defined by where a benefit was claimed is outcome-dependent; it is not pre-specified in the FWER-controlling sense. The choice materially changes conclusions: the released `welch_tests.csv` gives high-demand versus actuated p = 0.0008, which under a fixed 16-comparison family would be significant (≈0.013), but that scenario is excluded from the declared family.
**Evidence Anchor**: `text: §5.3 "under the two regimes where a benefit was claimed, medium and surge demand"`
**Why it matters**: Bonferroni control is valid only for a family fixed before looking at outcomes. If medium and surge were chosen after seeing favourable point estimates, the stated α_adj = 0.00625 does not control error over the comparisons actually examined. Conversely, a fixed all-scenario family would introduce a significant result the paper currently excludes, so the family choice is decision-relevant in both directions.
**Suggestion**: Define the family by a rule independent of results (for example, the primary metric across all four scenarios and four baselines, i.e. 16 comparisons), report both the 8- and 16-comparison adjustments side by side, and document when and how the regime choice was fixed; if medium and surge were chosen a priori on substantive grounds, state that rationale explicitly.
**Severity**: Major
**Confidence**: 4 — core expertise: multiplicity adjustment; mild uncertainty about the authors' unrecorded protocol timing

### W4: Ablation significance is disallowed by the protocol and then used to support a mechanism claim
**Problem**: Section 5.3 declares that all ablations are exploratory and "are not used to support significance claims", but §6.2, §7, the abstract and the conclusion all report p = 0.017 for removing spillback as "reaches conventional significance" and §7 uses it as the basis for the spillback mechanism claim. All ablations have one training seed.
**Evidence Anchor**: `text: §5.3 "and are not used to support significance claims"; §7 "it is the only ablation component whose removal reaches significance under medium demand ($p=0.017$)"`
**Why it matters**: The paper cannot both place a comparison outside significance-bearing inference and rely on that comparison's significance to validate a proposed component. With one training seed, even a corrected ablation p-value would not generalise beyond that run. This inconsistency is the clearest internal threat to argument coherence in a paper whose contribution is an evaluated component composition.
**Suggestion**: Choose one framing and apply it throughout: either describe p = 0.017 as a descriptive, exploratory p-value with no confirmatory force, or bring the ablations into a declared, multiplicity-adjusted family with at least two training seeds each and report training-seed-level p-values. Remove "reaches significance" from the abstract, §6.2, §7 and the conclusion if the exploratory framing is retained.
**Severity**: Major
**Confidence**: 5 — core expertise: inference-protocol consistency and ablation design

### W5: Confidence intervals and Cohen's d are computed with the ddof = 0 convention and are known to be too narrow
**Problem**: Table C's intervals use population SDs (ddof = 0) while the Welch p-values use sample SDs (ddof = 1). The paper itself notes the medium-versus-actuated interval is [12.00, 25.87] rather than [10.42, 27.44], and d = 8.03 is driven by a within-group SD of 1.09 s at n = 3.
**Evidence Anchor**: `table: Table C — medium vs actuated: CI [12.00, 25.87], d = 8.03 (sample-SD CI [10.42, 27.44] given in §5.3)`
**Why it matters**: The reported intervals systematically understate uncertainty, and standardised effect sizes of 4–8 at n = 3 are numerically unstable rather than evidence of a large population effect. Although the paper warns against reading them as population estimates, they remain the only intervals printed in the main results table, so a reader can easily over-read precision.
**Suggestion**: Recompute all CIs and d with ddof = 1 uniformly (or use a bias-corrected effect size such as Hedges' g with its small-sample correction), and place a per-column footnote in Table C stating that d is not a stable population estimate at n = 3.
**Severity**: Minor
**Confidence**: 5 — core expertise: effect-size estimation and small-sample interval construction

### W6: No completion/censoring accounting despite a completed-trips-only waiting-time metric
**Problem**: Waiting time is computed from completed trips only, and generated, arrived and unresolved vehicle counts were not retained; throughput differs by up to about 9% across controllers. No censoring-robust sensitivity check was possible.
**Evidence Anchor**: `absence: released results artifacts — expected generated/arrived/unresolved vehicle counts for a censoring-robust waiting-time check; checked eval.csv, means.csv, welch_tests.csv, §7`
**Why it matters**: If a controller leaves a different number of vehicles unresolved at episode end, comparing mean waiting time over completed trips can favour whichever controller sheds its hardest trips into the censored set. A 9% throughput spread is large enough that differential censoring could plausibly produce or erase the reported 28.8% and 34.8% reductions against actuated control. This bears directly on the primary metric.
**Suggestion**: Release per-run generated/arrived/unresolved counts and report a common-cohort or censoring-adjusted waiting-time analysis (for example, waiting time conditional on arrival before a fixed cutoff), and show that the medium and surge rankings survive it.
**Severity**: Major
**Confidence**: 4 — core expertise: simulation-based evaluation; mild uncertainty about SUMO trip-end semantics

### W7: A metric declared as recorded is absent from the released evaluation data
**Problem**: Section 5.3 lists corridor travel time among the recorded metrics, but `corridor_travel_s` is `nan` in all 120 rows of `results/eval.csv` and no corridor-travel-time result appears in any table.
**Evidence Anchor**: `dataset: results/eval.csv — corridor_travel_s is nan in all 120 data rows; §5.3 lists corridor travel time as recorded`
**Why it matters**: A reader cannot audit a metric that the paper says was collected but does not release. This is a narrow reproducibility gap rather than a threat to the headline waiting-time claims.
**Suggestion**: Either release the corridor travel time column with the artifacts or remove it from the metric list in §5.3.
**Severity**: Minor
**Confidence**: 4 — core expertise: artifact auditing; adjacent to my usual remit

---

## Coverage Receipt (conditional *)

Not required: both Strengths and Weaknesses lists are non-empty.

---

## Detailed Comments *

### Title & Abstract
- The title is accurate to what was implemented; it does not claim a new algorithm, which matches the framing throughout.
- The abstract correctly states that none of the headline differences survives Bonferroni adjustment and that effects are unstable at n = 3. However, it opens each demand result with the raw p-value ("$p=0.0079$", "$p=0.025$", "$p=0.024$") and places the null result near the end, so a reader extracting the first sentence of each result retains an unjustified impression of significance. I suggest leading each comparison with the adjusted p-value and labelling the raw values as unadjusted. The abstract's p = 0.29 for surge versus Webster is a rounded rendering of Table C's 0.2862; make the rounding consistent across abstract, §6.1 and Table C.
- The claim "only the spillback comparison reaches conventional significance ($p=0.017$)" in the abstract is inconsistent with the exploratory framing of §5.3 (see W4).

### Introduction
- Contribution 4 promises "statistical significance tests with multiplicity adjustment". The tests exist and the adjustment is applied within a declared family, so the item is not false, but W1–W3 mean the contribution should be described as an exploration of within-policy run variability rather than confirmatory controller comparison.

### Literature Review / Theoretical Framework
- Not assessed in this seat; literature coverage and the bounded gap claim are primarily Reviewer 2's responsibility. I draw no inference from them.

### Methodology / Research Design
- §3.4: the heuristic penalty weights and the absence of a weight-sensitivity sweep are disclosed. That disclosure is appropriate, but it means the composite reward's claimed composition is not separately optimised; my review treats the composition as one tested configuration, not a validated optimum.
- §5.3 (unit of analysis): W1. The unit choice is openly justified as evaluating "variability across evaluation seeds of essentially the same trained policy", yet the paper still uses the resulting p-values in confirmatory language in §6.1 and §8. The correct reading is descriptive.
- §5.3 (primary family): W3. The phrase "under the two regimes where a benefit was claimed" is the pivotal wording; a reader needs a rule independent of the observed benefit to trust the FWER claim.
- §5.3 (effect sizes): W5. The ddof mismatch is disclosed, but Table C itself should carry the caveat, not only the prose below it.
- §5.3 (test choice): Welch's unequal-variance test is a reasonable default given unequal spreads, but at n = 3 per cell its df estimate is unstable (W2). Reporting the Welch df for each of the eight comparisons would make this visible.
- §5.4 (protocols): Table D is an exemplary disclosure device and lists the relevant inferential consequences. It correctly records one training seed per ablation and three evaluation seeds, which is exactly why the accompanying significance language in §6.2 cannot stand as confirmatory (W1, W4).
- §5.4: the eight primary comparisons are pre-specified only over medium and surge; all other comparisons, including the high-demand actuated test with p = 0.0008, are labelled exploratory. This is internally consistent with W3's critique but means the paper deliberately excludes its smallest p-value from confirmatory support.

### Results / Findings
- §6.1, Table 1 and Table C: the numbers are reproducible from the released artifacts (S2). The narrative correctly declines to claim uniform superiority and correctly reports that no primary comparison survives adjustment. The remaining issue is the prominence of raw p-values (W1, W2).
- §6.2, Table 3 and Table E: the point-estimate ablation pattern is clearly presented, but the significance statement for A2 conflicts with §5.3 (W4), and the one-training-seed design means no ablation uncertainty is replicated at the training level.
- §6.2, Table F: I verified the four demo values against `results_pair/coordination.csv`. The paper properly declines to read the demo as a delay benefit. The single evaluation seed and abbreviated learner are disclosed; no additional inferential claim rests on the demo, so I raise no finding on it.
- §6.1, Table 2: secondary metrics are correctly not significance-tested. The "best comparator (named)" row is a useful device that avoids declaring a single winning baseline.

### Discussion
- §7 "Inferential limitations" contains the paper's strongest methodological writing: it names pseudoreplication, the failed multiplicity adjustment, unstable effect sizes and the pending training-seed-level re-analysis. This section is the main reason my recommendation is Major Revision rather than Reject — the defects are understood and stated.
- §7 "Protocol and reproducibility" discloses that waiting time uses completed trips only and that censoring counts were not retained (W6). This is correctly listed as pending work, but it still undermines the primary metric until the check is performed.
- §7 "Demand-dependent hybrid policy" is appropriately framed as an untested alternative path, not a result.
- §7 "Acknowledged limitations and pending work" (R2, R5, R10) covers the same gaps I raise. My findings differ in that I treat them as decision-bearing for the current inferential claims rather than neutral future-work items; transparently listing a limitation does not by itself repair the claim it qualifies.

### Conclusion
- The conclusion is careful: it reports both raw and adjusted p-values, states that no headline comparison survives multiplicity correction, declines to extend the medium IDQN result to surge, and acknowledges scenario-dependent benefits. It does not over-infer on the headline comparisons. The residual problems are the abstract-level framing (W1–W2) and the spillback significance wording carried over from §6.2 (W4).
- The future-work list is specific and, notably, names the exact re-analyses that would resolve W1, W2, W4 and W6.

### References
- Not assessed in this seat; citation format and reference quality are outside my methodology focus. I note no statistical-method reference is cited for the Benjamini-style multiplicity discussion (none is attempted) — Bonferroni is standard and needs no citation.

---

## Questions for Authors *

1. Was the choice of medium and surge as the two primary regimes fixed before any outcome was examined? If so, what pre-specified rule or substantive rationale defined the family, and can you provide a dated protocol or analysis-plan artifact that records it? If not, will you re-specify the family independently of outcomes and report the 16-comparison adjustment alongside the eight-comparison one?
2. What justifies treating p = 0.0079 as reliable when each group has three evaluation seeds and Welch degrees of freedom are estimated from six observations? Please report the Welch df for each of the eight comparisons and a leave-one-evaluation-seed-out sensitivity analysis, and state explicitly whether you accept the 0.10 two-sided resolution floor of a permutation test at n = 3 versus 3.
3. Section 5.3 declares ablations exploratory and unusable for significance claims, but §7 uses the A2 p = 0.017 to support the spillback mechanism. Which framing governs that claim, and will you remove the significance wording from the abstract, §6.2, §7 and the conclusion, or instead replicate ablations across training seeds and place them in a declared adjusted family?
4. Can you release per-run generated, arrived and unresolved vehicle counts and report a censoring-robust waiting-time sensitivity check, given that throughput varies by up to about 9% across controllers and waiting time is computed from completed trips only?

---

## Minor Issues

**Non-finding channel (#574 A2/A3 boundary):** entries here are copyedit-level items BELOW the finding threshold — they carry no Severity/Evidence Anchor/Confidence fields and never enter Schema 6 `weaknesses[]`.

### Language / Grammar
- Abstract and §6.1 use p = 0.29 while Table C reports 0.2862; standardise to three or two decimal places throughout.
- §6.2 says the spillback comparison "reaches conventional significance"; if the exploratory framing is kept, replace with "has the smallest exploratory p-value".

### Citation Format
- No action required from this seat; reference formatting was not assessed here.

### Figures and Tables
- Table C should carry a per-column footnote that d and the CIs use ddof = 0 SDs and are not stable population estimates at n = 3.
- The released `results/tables/welch_tests.csv` contains both primary and ablation rows without a flag distinguishing them; adding a `family` column would prevent readers treating exploratory rows as confirmatory.
- Table 3's "Change vs. proposed" column has no uncertainty annotation; a footnote that each ablation uses one training seed would help, although §6.2 already states this in prose.

### Layout
- Section 5.3 prints the CI discrepancy in prose; moving the example into a Table C footnote would put the caveat where the numbers are read.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

Current seat reports cannot know the final actual panel topology and never
self-upgrade from a candidate profile. Live package application remains
unavailable until a closed profile artifact and replay validator ship.

Apply `references/quality_rubrics.md` to each applicable dimension. Do not assign points, calculate a weighted total, rank papers, or derive the recommendation from a fixed mapping.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | `criteria_binding_unavailable` | NOT_ASSESSED | — | Literature-novelty judgement is Reviewer 2's seat; I assess only the methodological design and inference. | No venue-specific originality standard available. | No |
| Methodological Rigor | `criteria_binding_unavailable` | PARTLY_MEETS | W1, W2, W3, W4, W6 | Design disclosure and arithmetic verification are strong, but the analysed unit excludes training runs, n = 3 cannot carry the p-values, the family is outcome-selected, ablation significance is inconsistently applied, and censoring is unaccounted. | Assessment limited to design and inference; no venue rubric was supplied. | Yes |
| Evidence Sufficiency | `criteria_binding_unavailable` | PARTLY_MEETS | W1, W2, W6; Table C | The artifacts support qualified point estimates and exact reproducibility, but not training-level generalization, reliable small-sample inference, or censoring-robust delay comparisons. | Simulation-only evidence; deployment outcomes are outside this seat. | Yes |
| Argument Coherence | `criteria_binding_unavailable` | PARTLY_MEETS | W4 | Section 5.3 excludes ablations from significance claims while §7 uses an ablation p-value to support a mechanism claim. | Other coherence aspects are outside my review focus. | Yes |
| Writing Quality | `criteria_binding_unavailable` | MEETS | §5.3, Table D, §7 "Inferential limitations" | The statistical protocol, deviations and their consequences are written clearly and precisely. | Language-level copyedit only; no venue rubric was supplied. | No |
| Literature Integration | `criteria_binding_unavailable` | NOT_ASSESSED | — | Deferred to Reviewer 2 (domain seat). | No literature assessment performed in this seat. | No |
| Significance & Impact | `criteria_binding_unavailable` | PARTLY_MEETS | Table C; §7 "Protocol and reproducibility" | Impact claims are correctly scoped to qualified point estimates with no statistically supported headline benefit, and no scale evidence beyond the 2×2 grid; the honest limitation list partly offsets but does not remove this gap. | Methodological significance only; venue-specific impact standards unavailable. | Yes (scope-limited) |

The unresolved decision-bearing criteria are Methodological Rigor, Evidence Sufficiency, Argument Coherence and Significance & Impact (within my methodological scope). Each is repairable, but not by copyediting: repair requires retraining with multiple training seeds per arm, more evaluation seeds or an explicit downgrade of the tests to descriptive status, a multiplicity family fixed independently of outcomes, one consistent framing of ablation significance, and release of completion counts for a censoring-robust check. Because the needed work is substantial and would change the inferential claims, re-review is required. No single defect alone invalidates the carefully qualified descriptive claim, so I do not recommend Reject; equally, the clarity of the disclosure on Writing Quality does not numerically offset the rigour failures above.
