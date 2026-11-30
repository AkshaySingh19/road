# Review Letter

The author letter checker did not run in this environment; the decision package is the record.

## Decision

Your manuscript is invited to submit a substantially revised version for a second round of review. All four peer reviewers recommended major revision, and the adversarial review added two validated critical challenges. The decision rests on a gap between the paper's strong transparency and its inferential and claim surfaces: the headline surfaces lead with unadjusted significance, an ablation declared exploratory is used to support a mechanism claim, the statistical unit is evaluation seeds of essentially one trained policy, and the counts needed to rule out a completion-rate explanation of the delay advantage were not retained. Domain and deployment reviews add comparator fidelity, sensing-source and stakeholder-premise gaps. None of these defects is concealed or unfixable, but their repair requires new runs and substantial reframing rather than copyediting.

## Strengths

- The work is clearly positioned as an integration of established components, not a new learning algorithm, and the research-gap statement is explicitly bounded to the cited set. [Abstract, §1, §2.3]
- Raw and adjusted p-values are reported side by side, and the fact that no headline comparison survives the pre-specified family is stated in the abstract, results and conclusion. [Abstract, §6.1, Table C, §8]
- Every reported table number reconciles with the released per-seed artifacts, including the mean waiting times, the primary comparisons, the ablations and the two-signal demonstration. [Tables 1, C, 3, E, F]
- Protocol deviations and their inferential consequences are tabulated rather than hidden. [§5.4, Table D]
- The motor-vehicle-only objective, excluded road users, simulator-only fields and communication assumptions are stated explicitly. [§3.1, §3.2, Table A, §7]
- Signal timing constraints, the observation-dimension check and the separation of training-time rewards from execution-time inputs are carefully handled. [§3.3, §3.2, §4.3]

## Required Changes

**Claim and significance framing**

1. [Abstract, §6.1] Place each headline percentage reduction next to its Bonferroni-adjusted p-value and label the values as unadjusted exploratory point estimates; do not lead with raw p-values before disclosing that no primary comparison survives correction.
2. [Abstract, §6.2, §7, §8] Apply one consistent framing to the spillback ablation: either remove significance wording everywhere and call it the smallest exploratory p-value, or bring the ablations into a declared, replicated, adjusted family.
3. [Title, Abstract, §1, §7, §8] Restrict coordination language to the quantities actually observed, name them explicitly, state that a causal coordination mechanism is not isolated, and foreground the result that the no-blending variant is slightly better under medium demand and pooled.

**Inference and primary metric**

4. [§5.3, Table C] Reanalyse at the training-seed level with at least two, preferably five, seeds per arm; if retraining is not possible, remove confirmatory significance language and describe the tests only as within-policy run variability. Define the comparison family by a rule independent of outcomes, report both eight- and sixteen-comparison adjustments, and report Welch degrees of freedom plus a leave-one-evaluation-seed-out sensitivity result.
5. [§5.3, §6.1, §7, released artifacts] Release per-run generated, arrived and unresolved vehicle counts and a censoring-robust waiting-time sensitivity check; qualify the medium- and surge-demand delay claims if the effect does not survive.
10. [§4.3, §5.2, §6.1] Either match the independent DQN comparator on observation width, penalty and tuning budget, or remove any causal attribution of the waiting-time gap to the penalty composition; state exactly what that comparison isolates.

**Comparator and sensing fidelity**

6. [§2.1, §5.2, §6.1] Calibrate or bound the mapping from lane occupancy to queue pressure, add a queue-count pressure sensitivity comparison, or relabel the comparator and condition the low- and medium-demand conclusions on that qualification.
7. [Table A, §3.2, §3.4] Extend the source-and-cadence map to reward signals, state how moving-to-halted transitions are derived from detector data, and either specify or drop the upstream-detector proxy route for neighbour phase and elapsed green.
8. [§3.2, §5.4, §6, §7] Add a sensitivity sweep over communication delay, packet loss and detector dropout for the neighbour message, including graceful degradation to the local-only variant, and condition the coordination claim on the result.
9. [§3.1, §3.4, §7] Rename or re-derive the fairness term so it does not imply demonstrated equity; change the phrase describing the penalty as a surrogate for network-wide traveller delay so it matches the motor-vehicle-only scope; and add at least one non-vehicle proxy or an explicit statement that no equity claim is intended.

## Suggested Changes

11. [§2.1–§2.3, References] Add the nearest learned composite-reward and neighbour or graph coordination studies and restate the bounded gap claim after comparing against them.
12. [§3.4, §6.2] Sweep at least the queue and spillback weights and report the marginal contribution of the particular composition.
13. [Table C, §5.3] Standardise the interval and effect-size convention, add a per-column caveat that the reported standardised effects are unstable at three seeds, and disclose the Welch degrees of freedom.
14. [§5.3, released artifacts] Either release the corridor travel time column or remove it from the list of recorded metrics.
15. [§7, SUMO tripinfo output] Record per-vehicle route length and report emissions per vehicle-kilometre with seed variability, or drop the emissions comparison.
16. [§7] Either implement a demand-threshold controller that delegates low demand to Max Pressure and high demand to the simpler variants, or state the additional evaluation budget that would be required.
17. [Abstract, §5.1, §6.3, References] Aggregate copyedit items: add descriptive captions for the two figures, normalise reference formatting, move the artifact digest out of the prose paragraph, relabel the three-by-three and corridor networks as smoke tests rather than scale checks, and soften the unverified claim that the NumPy implementation is algorithmically identical.

## Questions for the Authors

- Which comparison, if any, isolates the penalty composition from differences in observation width, reward and tuning budget, and how will you make that explicit?
- Were medium and surge demand fixed as the primary regimes before outcomes were examined, and can you provide the analysis plan or substantive rationale that fixed the family?
- What justifies treating a p-value of 0.0079 as reliable with three evaluation seeds per group, and will you report the permutation resolution floor alongside it?
- Can you release completion counts and a censoring-robust waiting-time result for the surge comparison, where completed throughput is lowest among the learned controllers?
- Beyond disclosure, which non-motor-vehicle users are most affected by the phase and offset changes, and can any proxy be reported from the existing runs?

## Appendix

### How This Review Was Run

Five AI-simulated reviewer roles ran in separate, fresh contexts: a Journal-Fit Reviewer, three peer reviewers covering methodology, domain and cross-disciplinary deployment, and a Devil's Advocate that stress-tested the core argument. An editorial synthesis consolidated the reports into the decision and revision roadmap. Each seat was blind to the other seats' reports. This letter is for reading only; a re-review and the revision coach use the decision package, not this letter.

### Limits of This Review

This review is AI-simulated and is not calibrated against human reviewers. The whole manuscript was read, including both figures, the released per-seed data and the two-signal artifacts. The suggested-reference, reviewer-claim, acronym and author-letter checking scripts were unavailable in this environment, so those checks did not run.

### Reviewer Summaries

- The Journal-Fit Reviewer found the transparency genuine but judged the abstract, results and conclusion misaligned with the declared analysis plan.
- The methodology reviewer confirmed that the numbers reproduce exactly but found the inferential unit, small-sample p-values, outcome-selected family and missing censoring counts decision-bearing.
- The domain reviewer found the timing formulation faithful but the Max Pressure comparator and reward-source accounting incomplete.
- The cross-disciplinary reviewer found stakeholder scope well disclosed but communication robustness, sensing derivation and non-vehicle impacts unmeasured.
- The Devil's Advocate raised two validated critical challenges: the confounded comparator attribution and an untestable completion-rate explanation of the delay result.

### Advisory Checks

The suggested-reference check did not run. The reviewer-claim check did not run. The acronym check did not run. None of these checks changed the decision.

### Item Map

| Item | Record ref |
|------|------------|
| 1 | R1 |
| 2 | R2 |
| 3 | R3 |
| 4 | R4 |
| 5 | R5 |
| 6 | R6 |
| 7 | R7 |
| 8 | R8 |
| 9 | R9 |
| 10 | R10 |
| 11 | S1 |
| 12 | S2 |
| 13 | S3 |
| 14 | S4 |
| 15 | S5 |
| 16 | S6 |
| 17 | S7 |
