# Peer Review Report

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript ID**: BT0821_Code / draft_filled.md
- **Review Date**: 29 November 2026
- **Review Round**: Round 1 — Phase 1 reviewer panel

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
Transportation-simulation methodologist specialising in microsimulation experiment design, seeded replication and statistical inference for RL-based signal control.

### Review Focus *
I assess whether the scaled protocol, seeding and warm-up in §5.4 support the §6.1 comparisons; whether Welch tests on episode-level samples are suitable and whether effect sizes/uncertainty are reported (§5.3, §6.1); and whether the baseline comparison is fair, especially Webster with nominal demand and the IDQN comparator (§5.2, §7). Literature novelty, venue fit and deployment context are left to other seats.

**Coverage caveats applied**: `results_pair/phase_timeline.png` was not readable and "Algorithm 1" (cited in §4.2) is absent from the supplied draft. I make no claim about their contents; where relevant I note only that they could not be verified.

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

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Summary Assessment *
The paper proposes a shared-parameter neighbour-aware Double DQN with a composite reward for coordinated signal control and evaluates it in SUMO on a 2x2 grid against four baselines and five ablations. The experimental design is broadly appropriate: components are ablated one at a time, demand scenarios are defined in advance, evaluation uses held-out seeds, and the authors explicitly disclose that the reported results come from a scaled protocol and that several differences are non-significant. The test statistics in `results/tables/welch_tests.csv` are internally reproducible: I recomputed the medium actuated and medium IDQN comparisons from the three episode-level values in `results/eval.csv` (sample SD, n = 3 per group) and obtained the reported t and p values.

However, the inferential layer does not currently support the headline comparisons. There are exactly three evaluation records per model-scenario, sharing seeds 101-103 across controllers, yet §5.3/§7 describe the sample as training seeds multiplied by evaluation seeds; treated as independent episodes this is pseudoreplication and discards seed pairing. Thirty-six uncorrected Welch tests are reported, and the three headline p values (0.0079, 0.025, 0.024) do not survive family-wise correction. No effect size or confidence interval appears in the paper, no power or precision justification is given, and ablations rest on a single training seed. The Webster comparator is deliberately configured with a nominal-demand plan under surge, and IDQN's tuning protocol is not documented. Waiting time is computed from completed trips while throughput differs by up to ~9% across controllers, raising an unaddressed censoring concern. One ablation sentence (§6.2, A4) states the wrong direction of effect. These are repairable with re-analysis and rewriting; the core design survives, so I recommend Major Revision.

---

## Strengths *

### S1: Episode-level aggregation with auditable test statistics
The authors aggregate to episode-level samples rather than treating individual vehicles as independent observations, which is the correct unit for an RL policy comparison. `results/tables/welch_tests.csv` reports both t statistics and p values for every comparison, and spot checks reproduce them from `results/eval.csv` under n = 3, sample SD and Welch df.
**Evidence Anchor**: `dataset: results/tables/welch_tests.csv, medium actuated t=-8.028, p=0.00793`

### S2: Protocol deviations and non-significance are disclosed
§5.4 states the scaled budget and §7 acknowledges the 2x2 grid, recalibrated demand, single-CPU limitation, nominal-demand Webster plan, NumPy implementation and the independence caveat. §6.1 explicitly labels the Webster and Max Pressure differences as not statistically significant rather than claiming uniform superiority.
**Evidence Anchor**: `text: §7 "Welch tests use episode-level samples (training seeds multiplied by evaluation seeds), which slightly overstates the independence"`

### S3: Component-wise ablation design
Five ablations (A1-A5) remove one component at a time while retaining the same training schedule (visible in `results/train.csv`), which is a defensible way to isolate the contribution of neighbour observations, spillback, fairness, blending and demand diversity.
**Evidence Anchor**: `text: §5.2 "Five ablations isolate the proposed components: A1 removes neighbour observations; A2 removes the spillback term"`

---

## Weaknesses *

### W1: Episode-level Welch tests violate the independence/pairing structure
**Problem**: `results/eval.csv` contains exactly three records per model-scenario (seeds 101, 102, 103) for every controller, including the baselines. §5.3 and §7 nevertheless describe the sample as "training seeds multiplied by evaluation seeds", which would imply six records for the proposed controller and IDQN (two training seeds x three evaluation seeds). The second training seed's weights appear unused in the reported evaluation, and the three episodes are repeated evaluations of one trained policy. Because the same seed values recur across controllers, the design is at least partly paired, yet an unpaired Welch test is used.
**Evidence Anchor**: `dataset: results/eval.csv — exactly 3 rows per model x scenario (seeds 101, 102, 103) for all 10 models`
**Why it matters**: Repeated evaluations of one policy are not independent replicates; treating them as such understates variance and inflates Type I error. Ignoring a matched-seed structure forfeits the variance reduction a paired analysis would provide. The stated n also does not match the data, which is a reproducibility failure. This directly affects every p value in §6.1.
**Suggestion**: Declare the independent unit explicitly. Average the three evaluation seeds within each training seed, then treat training seed as the unit (n = 2 for proposed/IDQN, n = 1 for ablations). If evaluation seeds are matched across controllers, use a paired test or a mixed model with training seed as a random effect and seed as a repeated factor; report the per-training-seed values. Reconcile §5.3/§7 with the actual `eval.csv` structure or supply the missing records.
**Severity**: Major
**Confidence**: 5 — core expertise: microsimulation replication and inference

### W2: No multiplicity correction across 36 comparisons
**Problem**: `results/tables/welch_tests.csv` reports 36 tests (4 scenarios x 9 comparators) with no Bonferroni, Holm or FDR adjustment mentioned in §5.3. Restricting the family to the 16 baseline comparisons, Bonferroni alpha = 0.003125; the headline p values 0.0079 (medium actuated), 0.025 (medium IDQN) and 0.024 (surge actuated) all exceed it. Only high actuated (p = 0.00079) survives. Across the full 36-test family the same three also fail.
**Evidence Anchor**: `dataset: results/tables/welch_tests.csv, medium actuated p=0.00793; medium idqn p=0.02452; surge actuated p=0.02433`
**Why it matters**: With 36 uncorrected tests at alpha = 0.05, roughly 1.8 false positives are expected. The abstract and §6.1 rest on comparisons that would not be declared significant under family-wise control, so the central empirical claim is overstated.
**Suggestion**: Pre-specify a primary family (the four baselines x four scenarios), apply Holm or Benjamini-Hochberg, and report both raw and adjusted p values. Label the unadjusted results explicitly as exploratory. If the headline claims are to be retained, they must be supported by the full protocol with adequate power rather than by uncorrected tests.
**Severity**: Major
**Confidence**: 5 — core expertise: statistical inference in simulation experiments

### W3: No effect sizes or uncertainty in the reported comparisons
**Problem**: Tables 1-3 report point estimates only. §5.3 specifies the test but not any standardized effect size or confidence interval, and `welch_tests.csv` has an `improvement_pct` column but no Cohen's d and no CI (the ± SD values exist only in `results/summary.md`, not in the manuscript).
**Evidence Anchor**: `table: Table 1 — waiting-time means only, no SD, 95% CI or standardised effect size`
**Why it matters**: Relative percentage alone cannot convey precision, and APA 7.0 requires an effect size for every reported test. Without CIs, the non-significant Webster and Max Pressure gaps cannot be judged as genuinely small versus merely imprecise; e.g. the surge gap is 18.0% but the per-seed SDs are about 10-12 s.
**Suggestion**: Add mean ± SD (or 95% CI) to every cell of Tables 1-2, and report Cohen's d with 95% CI for each Welch comparison in a supplement or a compressed table. Interpret magnitudes with field-appropriate benchmarks rather than significance alone.
**Severity**: Major
**Confidence**: 5 — core expertise: statistical reporting standards

### W4: Webster comparator is handicapped by a nominal-demand plan under surge
**Problem**: §5.2 states the Webster cycle and splits are "computed from the nominal demand of the scenario", and §7 concedes this gives Webster "an intentional disadvantage under the surge scenario". The 18.0% surge advantage over Webster is therefore measured against a fixed plan that, by construction, cannot anticipate the 900-to-1350 veh/h ramp.
**Evidence Anchor**: `text: §5.2 "cycle and splits computed from the nominal demand of the scenario; a fixed plan cannot anticipate the surge"`
**Why it matters**: A deliberately suboptimal baseline cannot support a claim that the learned controller outperforms fixed-time control under surge. The disclosure in §7 is welcome but does not repair the comparison, and the abstract still reports the 18.0% gap as a result.
**Suggestion**: Add a surge-aware fixed-time arm (peak-demand Webster plan or a two-plan time-of-day schedule) and report the proposed controller against it. Alternatively, restrict the surge claim to the actuated and pressure comparators and state that the Webster number is a known lower bound, not a fair benchmark.
**Severity**: Major
**Confidence**: 4 — adjacent field: fixed-time signal plan design

### W5: IDQN baseline configuration and tuning are not documented
**Problem**: §5.2 defines IDQN by what it lacks (neighbour slots, downstream occupancy, queue-only reward) but gives no architecture size, learning rate, replay buffer, target-update interval, gradient steps per environment step or tuning procedure. §4.1 details these only for the shared proposed learner. §5.4 gives IDQN the same two training seeds and 40 episodes, but no matched-budget or search declaration appears anywhere.
**Evidence Anchor**: `absence: §5.2 — expected IDQN hyperparameters and tuning budget; checked §4.1, §5.2, §5.4, §7`
**Why it matters**: The 16.2% medium-demand gain over IDQN is attributed to the proposed mechanisms, but an under-configured comparator is a plausible alternative explanation. Fairness cannot be audited without the configuration.
**Suggestion**: Provide a single hyperparameter table for all learned controllers, state explicitly that IDQN used identical optimiser/replay/update settings apart from the ablated components, and declare whether any tuning search was performed. If IDQN was intentionally untuned, say so and bound the claim to "against an untuned independent learner".
**Severity**: Major
**Confidence**: 4 — adjacent field: RL baseline design

### W6: Ablation claims rest on one training seed
**Problem**: §5.4 states "one seed per ablation", confirmed by `results/train.csv` where A1-A5 appear only with seed 0. §6.2 nevertheless draws mechanism conclusions (A1 +33.1%, A3 +21.7%, A2 +11.5% under medium demand) and `welch_tests.csv` reports p values for these ablations from three evaluation episodes of that single policy.
**Evidence Anchor**: `text: §5.4 "two training seeds for the proposed controller and IDQN, one seed per ablation"`
**Why it matters**: With one training seed, the three episode-level observations are repeated measures of one policy, so ablation differences are confounded with training-seed noise. The ordering of A1/A2/A3 could change under another seed; the medium A3 gap is in fact non-significant (p = 0.244).
**Suggestion**: Train every ablation with at least the same two training seeds as the proposed controller, aggregate evaluation seeds within training seed, and report the seed-level spread. Until then, describe the ablation percentages as single-run illustrations, not as measured component contributions.
**Severity**: Major
**Confidence**: 5 — core expertise: seeded replication in RL experiments

### W7: Waiting time is conditional on trip completion and completion rates differ
**Problem**: §5.3 states per-vehicle waiting time is taken from SUMO's tripinfo output, which contains only vehicles that complete their trip. `results/eval.csv` shows substantial throughput differences within a scenario (surge: proposed 864.33 vs A1 942.00 and max_pressure 915.33; medium: proposed 986.67 vs Webster 934.00), but no generated, completed or still-in-network vehicle counts are reported anywhere.
**Evidence Anchor**: `dataset: results/eval.csv, surge throughput column — proposed 864.33 vs A1 942.00; no completion or censoring statistics`
**Why it matters**: If a controller leaves more vehicles unresolved at episode end, those vehicles are excluded from the waiting-time mean. The controller with the lowest surge waiting time also has the lowest throughput, a pattern consistent with censoring bias. This threatens the primary metric's validity independently of the t-test issues.
**Suggestion**: Report generated, arrived, completed and abandoned vehicle counts per episode. Add a censoring-robust companion metric (e.g. mean waiting time with unfinished vehicles imputed at the episode deadline, or time-to-clear), and verify that the waiting-time ranking is unchanged. Clarify whether the 90 s warm-up also excludes departures from tripinfo.
**Severity**: Major
**Confidence**: 4 — adjacent field: SUMO tripinfo semantics and microsimulation metric design

### W8: Direction of the λ=0 ablation effect is misstated
**Problem**: §6.2 says setting λ=0 (A4) "increases waiting time by only 1.0% under medium demand". The data show the opposite: A4 medium is 46.30 s versus proposed 46.78 s, i.e. A4 is about 1.0% lower, and `welch_tests.csv` records a negative improvement for the proposed controller. Table 3 likewise shows A4 at -2.3% pooled.
**Evidence Anchor**: `text: §6.2 "Setting $\lambda=0$ (A4) increases waiting time by only 1.0% under medium demand"`
**Why it matters**: This reverses the direction of the reward-blending mechanism result and contradicts §7's correct statement that the λ=0 ablation is marginally better pooled. It is a factual error in a claim-bearing sentence.
**Suggestion**: Rewrite the sentence to state that λ=0 slightly *reduces* medium-demand waiting time (46.30 s vs 46.78 s) and is marginally better pooled, then align the mechanism discussion in §7 and the conclusion accordingly.
**Severity**: Major
**Confidence**: 5 — verified directly against `results/tables/means.csv` and `welch_tests.csv`

### W9: No power or precision justification for n = 3
**Problem**: §5.3 and §7 acknowledge only three evaluation seeds, but no a priori power analysis, minimum detectable effect or sensitivity statement appears. Welch df in `welch_tests.csv` are roughly 2-5 at n = 3 per group.
**Evidence Anchor**: `text: §7 "With three evaluation seeds most differences from Webster and Max Pressure are not statistically significant"`
**Why it matters**: The authors correctly label non-significant differences as non-significant, but with this sample size non-significance is uninformative about equivalence. The phrase "statistically indistinguishable" in the abstract is acceptable only if paired with an explicit Type II error caveat.
**Suggestion**: Report the smallest effect detectable with 80% power at the observed SDs, or present equivalence tests (TOST) with a pre-declared margin if the intent is to claim comparability. State clearly that n = 3 supports neither equivalence nor absence of an effect.
**Severity**: Minor
**Confidence**: 5 — core expertise: power analysis

### W10: Table 2 "Best baseline" is undefined and secondary-metric claims lack support
**Problem**: The "Best baseline" row in Table 2 reproduces Webster's values in every column, but Webster is not best on travel time, throughput or spillback under medium demand. The text then says throughput and travel-time gains are "clearer" than delay gains without any inferential test for those metrics. Separately, `eval.csv` has `corridor_travel_s = nan` for all 120 rows though §5.3 says it is recorded.
**Evidence Anchor**: `table: Table 2 — "Best baseline" equals Webster (297.10 kg CO2, 8.89 s offset); selection rule unstated`
**Why it matters**: An unlabelled selection rule can mislead readers into treating Webster as uniformly second-best, and "clearer" implies statistical support that was not provided.
**Suggestion**: Rename the row (e.g. "Webster") or define the selection rule per column. Either test the secondary metrics with the same multiplicity handling or describe them strictly as observed sample means. Remove the corridor-travel-time claim or supply the missing data.
**Severity**: Minor
**Confidence**: 4 — adjacent field: results presentation in simulation studies

### W11: Non-significant point estimates presented without their uncertainty in the abstract
**Problem**: The abstract reports "18.0% below Webster" under surge but does not note that this comparison has p = 0.29. §6.1 also describes the Webster and Max Pressure differences as "generally small and non-significant", which conflates magnitude with significance for the 18.0% surge case.
**Evidence Anchor**: `text: Abstract "under surge demand 61.57 s (34.8% below actuated control and 18.0% below Webster)"`
**Why it matters**: Readers may read an unqualified percentage as an established effect; a large but imprecise estimate is not a small effect.
**Suggestion**: Attach the p value or CI to the surge-Webster clause in the abstract, and replace "small and non-significant" in §6.1 with "non-significant and imprecisely estimated" where the point estimate is large.
**Severity**: Minor
**Confidence**: 5 — core expertise: statistical interpretation

### W12: Coordination-demo claims lack inspectable episode-level data
**Problem**: §6.3 reports offset error (9.80 -> 8.62 s), throughput (503 -> 516), spillback (0.00 vs 0.15) and waiting time (34.82 vs 32.92 s) for a two-signal pair, but none of these appear in `eval.csv`, `train.csv` or `results/tables/`, and no seed count is given. The qualitative interpretation of `results_pair/phase_timeline.png` could not be verified because that artifact was not readable in this review; I make no claim about its contents.
**Evidence Anchor**: `absence: results/ — expected two-signal demo episode-level records with seeds; checked eval.csv, train.csv, results/tables/`
**Why it matters**: "Eliminates spillback" is a binary claim from what appears to be a single run without uncertainty, and the offset-error improvement cannot be audited. A demo is acceptable, but its numbers must be traceable.
**Suggestion**: Add a small demo table with per-seed offset error, spillback fraction, throughput and waiting time, state the number of seeds, and either provide a readable phase-timeline figure or replace the qualitative claim with the quantitative offset metric.
**Severity**: Minor
**Confidence**: 4 — adjacent field: coordination diagnostics

### W13: Reproducibility gaps in the training protocol and code availability
**Problem**: The abstract states the implementation and pipeline are open source but no repository URL appears in the manuscript. §5.1 mentions a "calibration note in the project report" for the recalibrated demand levels without giving the calibration criterion. §5.4 describes a resumable runner that stops at a wall-clock budget without stating whether this can truncate episodes or alter the seeded trajectory. §4.2 cites Algorithm 1, but no algorithm block is present in the supplied draft; I make no claim about its intended contents. §5.3 names HBEFA but no SUMO version is given.
**Evidence Anchor**: `absence: §4.2 — expected Algorithm 1 pseudocode block; checked §4.2 and the full draft through §8`
**Why it matters**: These omissions prevent an independent run from reproducing the reported numbers, which is especially consequential given the scaled, budget-limited protocol.
**Suggestion**: Add a data/code availability statement with a persistent identifier, state the SUMO version and demand-calibration criterion, specify how the resumable runner preserves RNG state across wall-clock stops, and include the training pseudocode inline in §4.2.
**Severity**: Minor
**Confidence**: 4 — adjacent field: reproducibility practice

---

## Detailed Comments *

### Methodology / Research Design
- The 2x2 grid, 900 s episodes and 90 s warm-up are proportionally consistent with the full protocol (3600 s / 300 s), so the warm-up choice itself does not undermine the comparison. However, 900 s episodes leave many trips unresolved at the deadline (see W7), and the evaluation sample is three records per cell (W1).
- The demand schedule in `results/train.csv` cycles low/medium/high/surge with directional ratios 1:1, 2:1 and 3:1, matching §5.1; the calibration from 300/500/700 to 600/900/1200 veh/h is disclosed but its basis is not reproducible (W13).
- The component-wise ablation structure is sound in principle but under-replicated (W6).

### Analysis Methods
- Welch's test is a reasonable default for unequal variances, but the paper supplies no evidence that episode means are approximately normal and n = 3 makes such a check uninformative. The more serious problems are the independence structure (W1), multiplicity (W2), missing effect sizes/CIs (W3) and lack of power justification (W9).
- Arithmetic recomputation: I reproduced the medium-actuated comparison from `eval.csv` (means 65.715 vs 46.782; sample SDs 3.863 and 1.329; Welch t = -8.029, df ~ 2.47, two-tailed p ~ 0.0079) and the medium-IDQN comparison (t = -4.585, df ~ 2.69, p ~ 0.0245). The reported test statistics are consistent with n = 3, sample SD and unpaired Welch. This supports auditability of the statistics, not their inferential validity.

### Results / Findings
- §6.1 is careful to call non-significant differences non-significant, which I regard as a genuine strength. The main defects are the uncorrected p values (W2), the absence of uncertainty (W3), and the direction error for A4 (W8).
- §6.2's medium-demand percentages (A1 33.1%, A3 21.7%, A2 11.5%) check out against `results/tables/means.csv`, but the single-seed design (W6) limits what they establish.
- §6.3's demo numbers are not present in any supplied data artifact (W12).

### Discussion
- §7 appropriately bounds the claims to moderate and surge demand and discloses the main protocol deviations. It does not, however, revisit the family-wise error issue, the censoring risk, or the fact that the second training seed is absent from the evaluation file.

### Conclusion
- §8's statement that the controller "does not outperform all baselines at every demand level" is consistent with the data. The phrase "consistent reductions in waiting time relative to actuated control and independent DQN under medium and surge demand" should be qualified by the multiplicity finding (W2) and the surge-throughput penalty (W7).

### Methodological Fallacies Detected
- **Pseudoreplication / ecological mismatch**: repeated evaluation episodes of one trained policy treated as independent replicates (W1).
- **Survivorship bias risk**: tripinfo-based means exclude unfinished trips while throughput differs materially across controllers (W7).
- **Multiple comparisons without correction**: 36 unadjusted tests (W2).
- **Under-powered non-significance**: n = 3 with no sensitivity analysis (W9).

---

## Questions for Authors
1. How are evaluation seeds 101-103 constructed, and why does `eval.csv` contain only three records per model-scenario when §5.3/§7 describe training seeds multiplied by evaluation seeds? Were the weights from training seed 1 ever evaluated?
2. Are evaluation seeds 101-103 the same demand realisations for every controller? If so, why was an unpaired Welch test used instead of a paired analysis?
3. What Webster cycle and splits were used under surge (nominal 900 veh/h, ramped average, or peak 1350 veh/h), and can a peak-demand Webster plan be added as a sensitivity check?
4. What are the generated, completed and unresolved vehicle counts per episode, and is waiting time computed only over completed trips?
5. Were IDQN's hyperparameters matched to the proposed learner, and was any tuning search performed for either?

---

## Minor Issues

### Language / Grammar
- §6.2: "increases waiting time by only 1.0%" should read "reduces" (see W8).
- §6.1: "generally small and non-significant" should distinguish magnitude from precision (see W11).

### Figures and Tables
- Table 2: define or rename the "Best baseline" row.
- Table 1: use consistent model-name capitalisation across Tables 1 and 2.

### Layout
- §4.2: insert the training pseudocode inline so the cited Algorithm 1 is present in the manuscript.

---

## Criterion-Bound Judgements *

Calibration status: `NOT_CALIBRATED`

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | review_criteria_framework.md §1 | NOT_ASSESSED | — | Left to the literature/novelty seat | Reviewer remit boundary | no |
| Methodological Rigor | review_criteria_framework.md §1 | PARTLY_MEETS | `dataset: results/eval.csv`; `text: §5.4 "one seed per ablation"` | Design is appropriate but replication, multiplicity and unit-of-analysis defects weaken the inference | SUMO configuration files not supplied | yes — affects all §6.1 claims |
| Evidence Sufficiency | review_criteria_framework.md §1 | PARTLY_MEETS | `absence: results/ — expected two-signal demo records; checked eval.csv, train.csv, results/tables/` | Main-grid data are provided; demo data and effect-size/CI evidence are not | Demo artifact readability caveat | yes — §6.3 claims unauditable |
| Argument Coherence | review_criteria_framework.md §1 | NOT_ASSESSED | — | Primarily an editorial/synthesis judgement | Reviewer remit boundary | no |
| Writing Quality | review_criteria_framework.md §1 | NOT_ASSESSED | — | Left to other seats | Reviewer remit boundary | no |
| Literature Integration | review_criteria_framework.md §1 | NOT_ASSESSED | — | Explicitly outside this seat's assignment | Reviewer remit boundary | no |
| Significance & Impact | review_criteria_framework.md §1 | NOT_ASSESSED | — | Deployment/impact judgement left to other seats | Reviewer remit boundary | no |
| Internal validity (empirical) | review_criteria_framework.md §2.1 | PARTLY_MEETS | `text: §5.2 "cycle and splits computed from the nominal demand of the scenario"` | Fairness defects in baseline setup and censoring risk create alternative explanations for the surge and IDQN gaps | Demand calibration note not supplied | yes |
| Statistical reporting completeness | review_criteria_framework.md §2.1 | DOES_NOT_MEET | `dataset: results/tables/welch_tests.csv, 36 uncorrected tests`; `table: Table 1` | Effect sizes, CIs, multiplicity control and power justification are absent | raw per-episode values are available in `eval.csv`, so repair is feasible | yes |
| Conclusion conservatism | review_criteria_framework.md §2.1 | MEETS | `text: §7 "With three evaluation seeds most differences from Webster and Max Pressure are not statistically significant"` | Non-significant results are labelled as such; the A4 direction error is a local correction rather than a systemic overclaim | Equivalence language should still be avoided | no |
| Reproducibility | review_criteria_framework.md §1 / statistical standards §1.6 | PARTLY_MEETS | `absence: §4.2 — expected Algorithm 1 block; checked §4.2 and the full draft` | Seed encoding, code URL, SUMO version and resumable-runner behaviour are not specified | Implementation may be available externally, but no link is in the manuscript | yes |

Explain the recommendation by naming the unresolved decision-bearing criteria and their repairability: Methodological Rigor, Internal validity, Statistical reporting completeness and Reproducibility remain unresolved. All are repairable through re-analysis of the existing episode-level data plus a small number of additional runs (matched-seed/paired analysis, multiplicity correction, effect sizes and CIs, matched-seed ablations, surge-aware Webster, completion-count reporting); none requires a new research programme. Strengths on conclusion conservatism do not offset these failures.

---

## Quality Gates
- [x] Calibration Status is explicitly `NOT_CALIBRATED`; all applicable criterion judgements carry source, evidence, rationale, uncertainty and decision-bearing fields
- [x] Review strictly focuses on methodology aspects, without crossing into literature review or cross-disciplinary perspectives
- [x] Uses criteria appropriate to the quantitative empirical paradigm
- [x] Each Weakness includes problem, impact, improvement suggestion, Severity, typed Evidence Anchor and Confidence
- [x] Common methodological fallacies checklist consulted (pseudoreplication, survivorship bias, multiple comparisons, low power)
- [x] Whether conclusions extend beyond data support explicitly assessed
- [x] Tone is professional and constructive throughout
- [x] Phase 0 coverage caveats respected: no claims about phase timeline contents or absent Algorithm 1 contents
