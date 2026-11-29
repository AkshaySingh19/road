# Review Letter

## Decision

Major Revision. All four scoring reviewers reached the same recommendation from different angles. The study design and its honest reporting of non-uniform results are sound, but the paper's central claims rest on comparisons that are non-significant or uncorrected, and the only direct coordination evidence disagrees with the artifact released for it. Acceptance is also blocked by a contribution framing that presents existing multi-agent components as new. Every issue can be repaired by re-analysis, re-reporting and precise rewriting; rejection would be disproportionate, and minor revision would not address the artifact contradiction.

## Strengths

- The results section states plainly that the advantage is not uniform, names controllers that win at other demand levels, and labels differences against fixed-time and pressure control as non-significant. This calibration is appropriate for a scaled study.
- Protocol deviations are disclosed with concrete numbers, including grid size, episode length, episode counts, seed counts and demand recalibration.
- The component-wise ablation design and the warning against misreading the pooled ordering are useful and honest.
- The comparator set includes a strong rule-based controller and an independent learner rather than weak baselines only.
- The formulation, observation dimension arithmetic and Double DQN target are specified clearly enough to follow, and the parameter-count scalability claim is stated correctly where it is derived.

## Required Changes

Evidence and artifacts

1. [§6.3; abstract; §7; §8] The reported demo quantities disagree with the released coordination artifact on spillback, waiting time, offset error and throughput. Identify the exact run and seed that produced the published numbers and release that artifact, or correct all four quantities and remove the claim that spillback is eliminated.
2. [Table 2; §6.2] The comparator row named best baseline is Webster in every column, although Webster is not best on travel time, queue, throughput, stops or spillback under medium demand. Replace it with per-metric best comparators, name each model, and remove the unsupported statement that spillback is lowest among the listed controllers.
3. [Abstract; §8; §5.2] The surge gain over Webster is presented as a headline although the comparison is non-significant and the Webster plan uses nominal demand by design. Add a surge-aware fixed-time arm, or remove and qualify the percentage and state that it compares against an uninformed plan.

Inference and reporting

4. [§5.3; §6.1; results/tables/welch_tests.csv] Three evaluation episodes of one trained policy are treated as independent, and thirty-six uncorrected tests are reported. Declare the independent unit, pre-specify a primary comparison family, report adjusted p values together with effect sizes and confidence intervals, and label the remaining tests exploratory.
5. [§5.3; §6.1; §5.2; §5.4] Waiting time is computed from completed trips while throughput differs materially across controllers, IDQN settings and tuning are not documented, and ablations use one training seed. Report generated, arrived and unresolved vehicle counts with a censoring-robust sensitivity check, give a hyperparameter table for all learned controllers, and train ablations with at least two seeds.

Claims and positioning

6. [§1; §2.3; §6.2; §8; abstract] The contribution list presents neighbour observation, neighbour-reward blending and parameter sharing as new although they are established multi-agent components, and the medium-demand effect of removing blending is stated in the wrong direction. Restate the work as a lightweight integration with a particular composite local penalty, correct the direction of the result, and bound the coordination claim to what the measurements support.

Method and scope

7. [§4.2; §3.2; §5.1; §5.4; §7] The manuscript refers to an algorithm block that is not present and defers observation definitions, demand calibration and the full protocol to a document outside the submission. Insert the pseudocode or remove the reference, inline those definitions, and add a structured deviation table with the consequence of each deviation for inference.
8. [§3.4; §5.3] The reward is under-specified: the stops term has no formula or stated scale, the reward spillback threshold differs from the evaluation threshold without explanation, fairness is defined over lanes rather than approaches, and the training-time source of neighbour rewards is unstated. Define each term, justify the weights and thresholds, and state that neighbour rewards are available to the trainer but not at execution.
9. [§3.1; §5.3; §7; abstract; §8] The objective is described as traveller delay but every metric is a motor-vehicle measure. State that the objective and results cover motor-vehicle delay only, name the road users and modes outside the scope, and explain the mechanisms by which phase and offset choices affect them.
10. [§2.2; §2.3] The claim that deep Q-learning was first applied to traffic signals is unsupported by its citations, and directly overlapping work on pressure-aware and fairness-aware deep reinforcement learning is absent. Correct the chronology, remove the priority claim unless a source is supplied, and describe the gap narrowly in terms of reward composition and implementation.

## Suggested Changes

11. [§3.1; §3.2; §7] Provide a source-by-source mapping of observation fields to local detectors or transmitted messages, state the message cadence and assumed latency, and add a sensitivity check with delayed or missing messages or present the local-only ablation as a fallback.
12. [Table 2; §5.3] Report emissions per vehicle, and per vehicle-kilometre if trip distances differ, rather than raw totals that scale with throughput.
13. [§3.2; §5.1] Map each observation component to a measurable detector quantity, label simulation-only quantities, and state where outgoing-lane occupancy is measured.
14. [§1; §8] Replace the description of the study as complete with language that reflects a scaled systematic study, and qualify the conclusion about independent-DQN comparisons under surge demand.
15. [§6.2; Table 3] Add a per-scenario ablation table so the medium-demand percentages can be reconstructed from reported values.
16. [§3.1] Correct the objective direction so that maximising the return of negative rewards is described consistently with the learning target.
17. [§8] Change the claim about training cost to a claim about parameter count, and note that per-step computation still grows with the number of junctions.
18. [§6.1; §7] Evaluate or discuss a demand-dependent hybrid controller as an alternative path, since the reported numbers favour different controllers in different regimes.

## Questions for the Authors

- Which run and seed produced the two-signal numbers, and how should they be reconciled with the released coordination artifact?
- Are evaluation seeds shared across controllers, and were the weights from the second training seed ever evaluated?
- During training, how is each neighbour reward computed when the neighbour message carries only a presence flag, phase, elapsed green and mean halting ratio?
- Do the authors agree that the blending equation is a restricted case of prior spatially discounted neighbour reward, and will the contribution be restated accordingly?
- Does traveller delay include any mode other than motor vehicles, and which road users are affected but unmeasured?
- Which sensor or message supplies each observation field, at what update rate, and where is outgoing-lane occupancy detected?

## Appendix

### How This Review Was Run

Five AI-simulated reviewer roles ran: a Journal-Fit Reviewer, three peer reviewers covering methodology, domain and cross-disciplinary perspective, and a fixed adversarial reviewer. An editorial synthesis combined their reports into this decision. This letter is for reading; a re-review or a revision coach works from the decision package rather than from this letter.

### Limits of This Review

The review is AI-simulated and is not calibrated against human reviewers. Most of the manuscript was read, but the phase-timeline figure could not be read as a legible timeline, and the algorithm block referenced in the method section was absent from the submitted manuscript, so neither was assessed. The advisory checks did not verify every quotation in the reports.

### Reviewer Summaries

- The Journal-Fit Reviewer found the question answerable and the non-uniform reporting commendable, but judged that claim strength outruns the evidence and that the protocol is not self-contained.
- The methodology reviewer reproduced the reported test statistics from the data but found the independence assumption, multiplicity, effect-size reporting, censoring risk and one direction error unresolved.
- The domain reviewer verified that neighbour state and neighbour-reward blending are established multi-agent components, corrected the deep-learning chronology, and identified missing directly overlapping work and reward-specification gaps.
- The cross-disciplinary reviewer identified a motorist-only objective that is not disclosed, a communication requirement described as a detector requirement, and a demo artifact contradiction.
- The adversarial reviewer argued that the gains are concentrated against weak baselines and filed a critical data-versus-claim contradiction about the demo.

### Advisory Checks

- The acronym check listed acronyms used before definition, including DQN, SUMO, MA2C, ReLU, TraCI and HBEFA.
- The suggested-reference check found two recommended works in bibliographic indexes and did not match two others; it does not verify that any source supports a recommendation.
- The reviewer claim check could not read the reviewer reports and checked no finding.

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
| 18 | S8 |
