# Editorial Decision Package

## Manuscript Information
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Manuscript source**: `BT0821_Code/paper/draft_filled.md`
- **Review round**: 1
- **Decision date**: 29 November 2026
- **Panel**: 5 role-separated seats (Journal-Fit Reviewer, Peer Reviewer 1 Methodology, Peer Reviewer 2 Domain, Peer Reviewer 3 Perspective, fixed Devil's Advocate)

## Calibration Resolution
`calibration_status: NOT_CALIBRATED`

No calibrated live profile was applied. All five seats and this package remain `NOT_CALIBRATED`; no score or aggregate was computed from confidence values.

## Review Panel Provenance (#540/#740)

- **Typed observation manifest**: `paper/review/panel_provenance_manifest.json` (records five distinct subagent session IDs, `peer_outputs_visible: false`, actor type `model`, model family `opencode`, provider `opencode`, no human reviewer).
- **Artifact validation**: **FAILED** — the shipped `review_panel_provenance.py` rejects the manifest because the canonical `reviewer_full` contract raw-byte digest drifted from the pinned constant in the installed skill (`shared/contracts/reviewer/full.json` hashes to `900290ba…` while the script pins `d958bc2a…`). No validated artifact was produced. Per the fail-visible rule, all axes below are rendered `unknown` and no clean provenance is claimed.

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model (observed) | distinct subagent session (observed) | false (observed) | opencode (observed) | opencode (observed) | none |
| R1 | methodology | model (observed) | distinct subagent session (observed) | false (observed) | opencode (observed) | opencode (observed) | none |
| R2 | domain | model (observed) | distinct subagent session (observed) | false (observed) | opencode (observed) | opencode (observed) | none |
| R3 | perspective | model (observed) | distinct subagent session (observed) | false (observed) | opencode (observed) | opencode (observed) | none |
| DA | da | model (observed) | distinct subagent session (observed) | false (observed) | opencode (observed) | opencode (observed) | none |

| Provenance axis | Status |
|---|---|
| Role-separated | `unknown` (observed true; validation failed) |
| Within-panel invocation-context separation | `unknown` (observed true; validation failed) |
| Blind to peer outputs | `unknown` (observed true; validation failed) |
| Model-family distinct | `unknown` (observed false — one family) |
| Provider distinct | `unknown` (observed false — one provider) |
| Human-reviewer distinct | `unknown` (observed none) |

- **Binary independence claim**: Not computed. Role separation is observed but not certified by the failed carrier; persona diversity is never relabelled independence.
- **Correlated-error disclosure**: Model-family provenance is incomplete; cross-family separation is not established. All five seats shared one model family and provider, so correlated errors are possible. This is a correlated-error risk, not proof of any particular error.
- **Artifact failure flag**: `PROVENANCE_ARTIFACT_FAILED` — pinned-contract digest drift in the installed skill.

---

## Part 1: Editorial Decision Letter

Dear Author(s),

Thank you for submitting your manuscript titled *Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control*. It was reviewed by five role-separated seats whose raw observations are recorded above; their reports are appended.

### Decision: Major Revision

All four scoring seats independently recommend Major Revision. The Devil's Advocate filed one CRITICAL issue. The paper is not rejected: its question is answerable, its data are largely auditable, and every decision-bearing defect is repairable by re-analysis, re-reporting and precise rewriting rather than by a new research programme. Acceptance is blocked because the single direct coordination artifact contradicts the manuscript's claims, and because the inferential layer does not support the significance language built on it.

### Consensus Analysis

#### Points of Agreement (Consensus)

**[CONSENSUS-3] (agree = 3 of 4 non-DA; R2 silent)** — SC-1: the two-signal demo claims in §6.3 and the abstract are not supportable from the supplied `results_pair/coordination.csv`; the artifact gives the opposite spillback ordering (proposed 0.151 vs A4 0.087), different waiting times (35.66 vs 38.83 s) and different offset/throughput values from the prose. Raised by EIC (W9), R1 (W12), R3 (W5); R2 silent. The DA issues the same sub-claim as CRITICAL C1 (DA corroboration, not a vote).

**[CONSENSUS-3] (agree = 3 of 4 non-DA; R2 silent)** — SC-2: Table 2's "Best baseline" row is Webster in every column although Webster is not best on travel time, queue, throughput, stops or spillback under medium demand; the text's "lowest spillback ... among the listed controllers" is therefore unsupported. Raised by EIC (Minor Issues, Tables), R1 (W10), R3 (W4); R2 silent. DA M2 corroborates.

**[CONSENSUS-3] (agree = 3 of 4 non-DA; R3 silent)** — SC-8: the manuscript is not self-contained and contains a dangling "Algorithm 1" reference (§4.2), with definitions deferred to an unsupplied project report. Raised by EIC (W7, W8), R1 (W13), R2 (Minor Issues); R3 silent.

#### Below the Consensus Bar

- **[CORROBORATED] EIC + R1 — SC-4a**: no effect sizes, confidence intervals or power/sensitivity statement accompany three-seed comparisons (EIC W7; R1 W3, W9). DA M4 corroborates.
- **[CORROBORATED] EIC + R1 — SC-5**: the 18% surge gain over Webster is advertised in the abstract although the comparison is non-significant (p = 0.29) and the Webster plan is deliberately nominal-demand (EIC W4; R1 W4). DA M6 corroborates.
- **[CORROBORATED] EIC + R2 — SC-7**: the §1 contribution list and §2.3 gap present MA2C-style neighbour state and spatially discounted neighbour reward as novel, and mischaracterise MA2C as using only a local reward (EIC W1; R2 W1, W3).
- **[CORROBORATED] R2 + R3 — SC-9**: the composite reward is under-specified — no formula or scale for S_i, a 0.6 reward threshold versus a 0.9 diagnostic threshold without explanation, and no statement of how neighbour rewards are obtained at training time (R2 W4, W6; R3 W4).
- **[SINGLE-REVIEWER] R1 — SC-3, DA-corroborated**: §6.2 states λ=0 "increases waiting time by only 1.0%" under medium demand, but A4 is 46.30 s versus 46.78 s, i.e. 1.0% lower (R1 W8; DA M3).
- **[SINGLE-REVIEWER] R1 — SC-4b, DA-corroborated**: three evaluation seeds of one trained policy are treated as independent and 36 uncorrected Welch tests are reported; the headline p values do not survive family-wise correction (R1 W1, W2; DA M4).
- **[SINGLE-REVIEWER] EIC — SC-6, DA-corroborated**: "coordinated behaviour" is asserted in the abstract and §4.1 while the only direct coordination evidence is a small, discrepant demo and A4 (λ=0) is marginally better pooled (EIC W3; DA strongest counter-argument).
- **[SINGLE-REVIEWER] R3 — SC-10, DA-corroborated**: the objective is "network-wide traveller delay" but all metrics are motor-vehicle measures; pedestrians, emergency vehicles, transit users and side-street users are unstated (R3 W3; DA M1).
- **[SINGLE-REVIEWER] R2 — SC-13**: §2.2's "first deep Q-learning for traffic signals" claim is unsupported by its citations, and PressLight plus fairness-aware deep-RL signal control are absent from the gap argument (R2 W2, W3).
- **[SINGLE-REVIEWER] R2 — SC-14, DA-corroborated**: §8 claims training cost is independent of network size, whereas only the parameter count is independent (R2 W7; DA M5).
- **[SINGLE-REVIEWER] R1 — SC-15**: waiting time is computed from completed trips while throughput differs by up to ~9%; unfinished-vehicle censoring is unaddressed (R1 W7).
- **[SINGLE-REVIEWER] R1 — SC-16**: IDQN's hyperparameters and tuning budget are undocumented (R1 W5).
- **[SINGLE-REVIEWER] R1 — SC-17**: ablations rest on one training seed (R1 W6).
- **[SINGLE-REVIEWER] EIC — SC-18**: contribution 4 calls a scaled study "complete" (EIC W2).
- **[SINGLE-REVIEWER] EIC — SC-19**: §8 extends the significant IDQN result at medium demand to surge demand without reporting that p value (EIC W5).
- **[SINGLE-REVIEWER] EIC — SC-20**: medium-demand ablation percentages are not tabulated and cannot be reconstructed from Table 3 (EIC W6).
- **[SINGLE-REVIEWER] R2 — SC-21**: §3.1 says "minimise" an objective built from negative rewards while §4.1 maximises return (R2 W5).
- **[SINGLE-REVIEWER] R3 — SC-11**: the neighbour message conflates locally sensed quantities with controller-to-controller state; sensing/communication sources and cadence are unstated (R3 W1, W2).
- **[SINGLE-REVIEWER] R3 — SC-12**: raw CO2 totals track throughput rather than emission efficiency (R3 W6).

#### Points of Disagreement
None among the four scoring seats: all recommend Major Revision. The Devil's Advocate's CRITICAL C1 is corroborated by three scoring seats and is adjudicated below.

### Devil's Advocate Adjudication

- **C1 (demo artifact/claim contradiction)**: **VALIDATED**. EIC W9, R1 W12 and R3 W5 independently note the same unauditable or contradictory demo evidence, and the dispatcher directly inspected `results_pair/coordination.csv`, which disagrees with §6.3 on spillback, waiting time, offset error and throughput. The author must reconcile the published numbers with a released artifact or identify the exact run that produced them. A validated CRITICAL blocks Accept; it does not, by itself, force Reject.
- **M1 (stakeholder premise)**: acknowledged and assigned as SC-10; the manuscript must bound the objective to motor-vehicle delay.
- **M2–M6, m1–m4**: mapped to SC-2, SC-3, SC-4b, SC-5, SC-14, SC-9, SC-8, SC-7, SC-11 and SC-12 respectively; no DA CRITICAL beyond C1.

### Decision Rationale

The four scoring seats reach Major Revision from different starting points: the Journal-Fit Reviewer from claim–evidence calibration, the methodology seat from inferential validity, the domain seat from provenance and reward specification, and the perspective seat from deployment and stakeholder scope. Their agreement is not a vote count but converging evidence about the same boundary: the paper reports an honest, reproducible simulation comparison, yet its central claims — coordination and superiority — rest on comparisons that are either non-significant, uncorrected, or contradicted by the released coordination artifact. The methodology seat reproduced theWelch statistics from `eval.csv`, which supports arithmetic auditability but not the independence assumption behind them; 36 tests at α = 0.05 would be expected to yield roughly 1.8 false positives, and the headline p values (0.0079, 0.025, 0.024) do not survive a Bonferroni family of 16. The domain seat verified that the one-hop reward blending is a restricted case of MA2C's spatially discounted reward and that two directly overlapping works are missing, so the originality framing must be narrowed. The perspective seat and the DA both identify a stakeholder scope the paper never states. Critically, the demo artifact contradicts the paper on all four reported quantities, so the only direct coordination evidence is currently unauditable. None of these defects requires a new control algorithm: re-analysis with an explicit independent unit, corrected tables, an exact artifact, narrowed contribution language and a stakeholder-scope statement can repair them. Reject would be disproportionate because the design, ablations and candour are genuine; Minor Revision would be inadequate because the CRITICAL artifact mismatch and the inferential defects change what the data support. Major Revision with re-review is therefore the evidence-consistent decision.

### Blocking Issues (immutable roadmap order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | §6.3/abstract demo numbers contradict the released `coordination.csv` | EIC, R1, R3, DA | `dataset: results_pair/coordination.csv — proposed spillback 0.151 vs A4 0.087` | R1 |
| R2 | Inferential layer: pseudoreplication, 36 uncorrected tests, no effect sizes/CIs | R1, DA, EIC | `dataset: results/tables/welch_tests.csv, 36 tests` | R2 |
| R3 | Contribution framing and coordination claim outrun the evidence (MA2C attribution, λ=0 direction) | EIC, R2, R1, DA | `text: §1 contribution 2; text: §6.2 "increases waiting time by only 1.0%"` | R3 |

---

## Part 2: Revision Roadmap

### Required Revisions (Must Fix)

| Ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Reconcile §6.3 and the abstract with the exact released demo artifact; publish the seed/run and correct spillback, waiting time, offset and throughput, or replace the demo claims with tabulated per-seed statistics | SC-1 | critical | `dataset: results_pair/coordination.csv` | 5 | EIC/R1/R3/DA | must_fix | section + artifact | claim_withdrawn_until_audited |
| R2 | Re-analyse with an explicit independent unit (training seed or paired evaluation seeds), pre-specify a primary comparison family, report adjusted p values plus effect sizes and 95% CIs | SC-4a, SC-4b | major | `dataset: results/tables/welch_tests.csv` | 5 | R1/EIC/DA | must_fix | re_analysis | inference_qualified |
| R3 | Restate contributions as a lightweight MA2C-style integration; correct the §6.2 A4 direction error and bound the coordination claim to what is measured | SC-7, SC-3, SC-6 | major | `text: §1; text: §6.2` | 5 | EIC/R2/R1/DA | must_fix | section | claim_narrowed |
| R4 | Replace Table 2's "Best baseline" row with per-metric best comparators (named) and remove unsupported "lowest spillback" wording | SC-2 | major | `table: Table 2` | 5 | EIC/R1/R3/DA | must_fix | section | comparator_auditable |
| R5 | Add the surge-aware Webster arm or remove/qualify the 18% Webster headline in the abstract and §8 | SC-5 | major | `text: §7 nominal-demand disadvantage` | 4 | EIC/R1/DA | must_fix | section + new run | claim_qualified |
| R6 | Make the manuscript self-contained: insert Algorithm 1 (or remove the reference), inline the observation convention, demand calibration and full protocol, and add a structured deviation table with inference consequences | SC-8 | major | `absence: §4.2 Algorithm 1` | 5 | EIC/R1/R2 | must_fix | section + appendix | reproducibility_restored |
| R7 | Specify the reward fully: formula and range for S_i, weight-scale rationale, approach-level fairness definition, reconcile θ=0.6 vs 0.9, and state the training-time neighbour-reward channel | SC-9 | major | `equation: §3.4 blended reward` | 4 | R2/R3 | must_fix | section | method_reproducible |
| R8 | State that the objective and all metrics cover motor-vehicle delay only; name excluded road users and mechanisms affecting them in §7; bound abstract/§8 wording | SC-10 | major | `absence: §7 stakeholder scope` | 5 | R3/DA | must_fix | section | scope_disclosed |
| R9 | Correct literature priority and gap: drop unsupported "first", cite PressLight and fairness-aware deep-RL control, and describe MA2C's neighbour reward and neighbour state accurately | SC-13 | major | `text: §2.2 "first"; §2.3 gap` | 4 | R2 | must_fix | section | attribution_corrected |
| R10 | Report generated/completed/unresolved vehicle counts and a censoring-robust waiting-time sensitivity check; document IDQN hyperparameters and use ≥2 training seeds for ablations | SC-15, SC-16, SC-17 | major | `dataset: results/eval.csv, surge throughput spread` | 4 | R1 | must_fix | re_analysis + new runs | validity_qualified |

### Suggested Revisions (Should Fix / Consider)

| Ref | Revision Item | Sub-Claim(s) | Severity | Source | Obligation |
|---|---|---|---|---|---|
| S1 | Add a source-by-source sensing/communication mapping, message cadence and latency/loss sensitivity or local-only fallback | SC-11 | major | R3 | should_fix |
| S2 | Report CO2 per vehicle (and per vehicle-km if distances differ) | SC-12 | minor | R3 | should_fix |
| S3 | Give a detector-to-observation mapping and label simulation-only components | SC-11 | minor | R3 | should_fix |
| S4 | Replace "complete experimental study" with "scaled systematic study" and qualify §8's IDQN-at-surge wording | SC-18, SC-19 | minor | EIC | should_fix |
| S5 | Add a per-scenario ablation table so the medium-demand percentages are checkable | SC-20 | minor | EIC | should_fix |
| S6 | Fix the §3.1 objective direction (maximise negative penalty) | SC-21 | minor | R2 | should_fix |
| S7 | Change "training cost independent of network size" to "parameter count independent ...; per-step computation scales with N" | SC-14 | minor | R2/DA | should_fix |
| S8 | Evaluate or discuss the demand-dependent hybrid policy (Max Pressure low, proposed medium/surge, λ=0 high) as an alternative path | SC-6 | minor | DA | consider |

### Source-Traceability Checklist

- [ ] R1 — must_fix: reconcile demo artifact and claims
- [ ] R2 — must_fix: re-analyse inference with adjusted p, effect sizes, CIs
- [ ] R3 — must_fix: narrow contribution/coordination claims; correct A4 direction
- [ ] R4 — must_fix: correct Table 2 comparator
- [ ] R5 — must_fix: surge-aware Webster or qualified headline
- [ ] R6 — must_fix: self-contained protocol and Algorithm 1
- [ ] R7 — must_fix: complete reward specification
- [ ] R8 — must_fix: stakeholder scope statement
- [ ] R9 — must_fix: literature priority and gap correction
- [ ] R10 — must_fix: censoring, IDQN documentation, ablation seeds
- [ ] S1–S8 — should_fix / consider as listed

### Response Letter Instructions
Use `templates/revision_response_template.md` to answer each REV and S item, include change markup and a page/paragraph cross-reference table, and respond explicitly to DA CRITICAL C1.

### Closing
We encourage a substantially revised manuscript addressing the above; the revision will require re-review.

---

## Part 3: Reviewer Report Summary (Appendix)

| Seat | Recommendation | Confidence | Key point |
|---|---|---|---|
| Journal-Fit Reviewer | Major Revision | 5 | Claim strength outruns §6.1 evidence; coordination asserted more than demonstrated; protocol not self-contained. |
| R1 Methodology | Major Revision | 4 | Pseudoreplication, 36 uncorrected tests, no effect sizes/CIs, censoring risk, A4 direction error. |
| R2 Domain | Major Revision | 4 | MA2C components presented as new; wrong "first" attribution; missing PressLight/fairness work; reward under-specified. |
| R3 Perspective | Major Revision | 4 | Motorist-only objective unstated; communication vs sensing conflated; demo artifact contradiction; CO2 not normalised. |
| Devil's Advocate | N/A — findings only | per finding | CRITICAL C1: demo claims contradict the released artifact; strongest counter-argument is that gains are against weak baselines. |

Full reports: `paper/review/phase1_eic.md`, `phase1_methodology.md`, `phase1_domain.md`, `phase1_perspective.md`, `phase1_da.md`.

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Wei, Hua et al. (2019) "PressLight: Learning Max Pressure Control to Coordinate Traffic Signals in Arterial Network" doi:10.1145/3292500.3330949 | Found in an index |
| R2 | 2 | Li, Chenghao et al. (2020) "Fairness Control of Traffic Light via Deep Reinforcement Learning" doi:10.1109/CASE48305.2020.9216899 | Found in an index |
| R2 | 3 | Wiering, Marco (2000) "Multi-agent reinforcement learning for traffic light control" | Title not matched; no DOI or arXiv ID to check |
| R2 | 4 | van der Pol, Elise et al. (2016) "Coordinated Deep Reinforcement Learners for Traffic Light Control" | Title not matched; no DOI or arXiv ID to check |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

---

## Attachment: Reviewer Claim Check (advisory, #1002)

## Attachment: Reviewer Claim Check (advisory, #1002)

Coverage: partial. Not read: Journal-Fit Reviewer, Reviewer 1, Reviewer 2, Reviewer 3, Devil's Advocate.
No report could be read, so no finding was checked.

---

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body, English abstract (partial)
Not in this input: Chinese abstract.
Not checked:
- Body, line 44: IQL (the initials before its parentheses do not spell it)
- Body, line 131: IDQN (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 27 | Not defined | DQN | 9 |
| Body | 28 | Not defined | SUMO | 6 |
| Body | 44 | Not defined | IA2C | 1 |
| Body | 44 | Not defined | MA2C | 2 |
| Body | 104 | Not defined | ReLU | 1 |
| Body | 122 | Not defined | TraCI | 1 |
| Body | 137 | Not defined | HBEFA | 1 |
| Body | 141 | Not defined | CPU | 1 |
| EN abstract | 13 | Not defined | DQN | 4 |
| EN abstract | 13 | Not defined | SUMO | 1 |
