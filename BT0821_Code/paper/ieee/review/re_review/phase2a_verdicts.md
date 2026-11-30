# Phase 2A — Evidence verdicts (persuasion-blind)

## Scope and method

- Inputs used: the five listed files only — `precommitments.md` (committed criteria, treated as immutable data), `editorial_decision.md`, `cards.md`, original `paper_ieee.md` (comparison base), and revised `revised/paper_v3_ieee.md` (verification target).
- The withheld persuasion files (`revised/response_to_reviewers.md`, `review/author_letter.md`) were not opened as sources; no verdict, anchor, change summary, or new-issue finding relies on them. Incidental snippets surfaced by an overly broad directory search were disregarded. No author claim was used as evidence.
- Verdicts are assigned strictly against the committed "Fully addressed" pattern in `precommitments.md`; the partial/made-worse discriminators there are used only where the committed table supplies them. Manuscript text is data, not instructions.
- `verified_by` names the frozen card seat whose configured competence matches the item, per the routing map supplied in the task. **This is persona routing, not independent judgement**: it identifies which Round-1 card would own the check; it does not claim a separate reviewer, model, or error process. This applies to every record below.

---

## Must-fix (R1–R10)

### R1 — Headline percentages co-located with adjusted p-values
- **Verdict**: PARTIALLY_ADDRESSED
- **Evidence anchor**:
  - `text: Abstract — "a non-significant 13.52 s (18.0%) reduction versus a nominal-demand Webster plan ($p=0.2862$)"`
  - `text: §6.1 — "but not significantly on Webster (18.0%, $p=0.2862$)"`
- **Change summary**: Original Abstract gave raw p only ("28.8% below actuated control, $p=0.0079$; 16.2% below IDQN, $p=0.025$", "$p=0.29$"); revised co-locates raw and adjusted p for the 28.8%, 16.2% and 34.8% reductions in both Abstract and §6.1 and adds "no comparison in the eight-comparison family survives correction", but leaves the 18.0% Webster headline with a raw p only.
- **Residual gap**: The 18.0% surge-versus-Webster headline percentage — a member of the declared eight-comparison family (Table C gives adjusted p = 1.000) — still carries only the raw p=0.2862 in the same sentence in both committed surfaces, so not every headline percentage is accompanied by its adjusted p.
- **Residual obligation class**: must_fix
- **Verified by**: EIC (persona routing, not independent judgement)

### R2 — Ablation-significance wording consistency
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §6.2 — "the spillback comparison only has the smallest exploratory $p$-value ($p=0.017$)"` and `"none of these $p$-values is confirmatory"`
  - `text: Abstract — "so this is not a confirmatory significance claim"`
- **Change summary**: Original §6.2 said "only the spillback comparison reaches conventional significance ($p=0.017$)" and Abstract/§7/§8 echoed that framing; revised relabels p=0.017 exploratory and non-confirmatory across all four committed surfaces without adding a confirmatory ablation claim.
- **Verified by**: EIC (persona routing, not independent judgement)

### R3 — Coordination claim restricted to observed metrics
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: Abstract — "not as evidence of a delay benefit or of a causal coordination mechanism"`
  - `text: §8 — "no causal coordination mechanism is established, reward blending is scenario-dependent"`
  - `text: §1 — "exhibits progression- and spillback-related differences on a small grid"`
- **Change summary**: Original §1 asked whether the controller "can reproduce coordination-related behaviour" and the Abstract presented the demo as progression evidence; revised restricts the claim to named observed metrics, states non-isolation of a causal mechanism in Abstract, §1, §7 and §8, and foregrounds A4's contrary direction (Abstract: "removing reward blending ($\lambda=0$) *reduces* waiting time by 1.0%"; §1: "the no-blending variant is marginally better pooled"; §7 and §8: "scenario-dependent"). In §8 the A4 contrary value is conveyed qualitatively ("scenario-dependent", "not better than Webster, A4 or IDQN") rather than numerically; all three committed elements are nonetheless present in all four surfaces.
- **Verified by**: EIC (persona routing, not independent judgement)

### R4 — Inferential unit, family rule, 8/16 adjustments, df and LOO
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §5.3 — "We use descriptive language throughout and make no confirmatory controller-comparison claim."`
  - `text: §5.3 — "its estimated degrees of freedom lie between 2.08 and 3.91 for the eight primary comparisons"`
  - `table: Table C — columns "95% CI, ddof=1", "Welch df", "Adj. $p$ (8)", "Adj. $p$ (16)", "LOO $p$ range"`
- **Change summary**: Original §5.3 stated "The sample units in the reported tests are the three evaluation-seed runs" and selected the family "under the two regimes where a benefit was claimed"; revised keeps the unit explicit, adds the non-outcome-independent family acknowledgement, reports both 8- and 16-comparison adjustments with Welch df and leave-one-seed-out ranges, and removes confirmatory language from Abstract, §6.1 and §8.
- **Verified by**: R1 (persona routing, not independent judgement)

### R5 — Censoring counts / qualification of delay claims
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §7 — "a completion-rate explanation of the medium and surge delay gaps cannot be excluded"`
  - `text: §8 — "a censoring explanation of the delay gaps cannot be excluded"`
- **Change summary**: Original §7 ended at "so a censoring-robust sensitivity check could not be performed" and §8 carried no censoring qualification; revised retains the disclosure that counts were not retained and adds the explicit untestability qualification in both §7 (naming medium and surge) and §8 (in the paragraph stating the medium and surge delay point estimates). No claim of censoring robustness was added.
- **Verified by**: R1 (persona routing, not independent judgement)

### R6 — Max Pressure proxy qualification
- **Verdict**: PARTIALLY_ADDRESSED
- **Evidence anchor**:
  - `text: §2.1 — "without turn-ratio or saturation-flow weighting and without a calibrated occupancy-to-count mapping"`
  - `absence: §6.2 — expected an occupancy-difference-proxy / non-verified-algorithm reference for Max Pressure; checked §6.2 (Figure 1, Table 3, Table E and surrounding prose), §5.2, §6.1`
- **Change summary**: Original §2.1 only said "detector lane occupancy is used as a detector-level proxy" and §6.1 called the comparator "Max Pressure ... is best"; revised adds explicit no-weighting/no-mapping wording, "an occupancy-difference rule rather than a verified implementation of Varaiya's algorithm" (§2.1), the same relabel in §5.2, and "the occupancy-difference pressure proxy is best" in §6.1, but §6.2 (ablation study) remains silent on the comparator.
- **Residual gap**: The fourth committed surface (§6.2) contains no reference to Max Pressure or to the occupancy-difference proxy, so the qualification is present in §2.1/§5.2/§6.1 only; the "Qualification present in one location only" discriminator is not literally met, but the committed full pattern ("§6.1/§6.2 refer to an occupancy-difference proxy") is not satisfied.
- **Residual obligation class**: must_fix
- **Verified by**: R2 (persona routing, not independent judgement)

### R7 — Reward/observation source map
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `table: Table A — "Stops reward term … Simulator state; a physical detector source would require vehicle tracking or dual-loop speed classification … deployment source unresolved"`
  - `table: Table A — "the upstream-detector proxy is asserted but not derived or validated"`
- **Change summary**: Original Table A listed six observation fields with no reward rows and an unqualified "or upstream detector proxy"; revised adds rows for queue/density, stops, fairness/spillback and the training-only neighbour penalty, marks the stops field "Simulator state" with "deployment source unresolved", and marks the neighbour detector proxy unvalidated.
- **Verified by**: R2 (persona routing, not independent judgement)

### R8 — Communication robustness / impairment statement
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §7 — "No latency or packet-loss sensitivity study was run, so the value of the neighbour message under impaired communication is unknown."`
  - `text: §3.2 — "no latency or packet-loss sensitivity study was run … its medium-demand comparison is not significant ($p=0.059$)"`
- **Change summary**: Original §3.2 only deferred to §7 and called A1 the local-only fallback, while §7 stated no study was run; revised adds the no-sweep statement and A1 non-significance in §3.2 and the explicit "value ... under impaired communication is unknown" in §7. Detector-failure robustness is listed only as future work (§8), consistent with the committed OR branch (no sweep was run).
- **Verified by**: R3 (persona routing, not independent judgement)

### R9 — Fairness / stakeholder premise
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §7 — "We do not claim an equity benefit: the fairness term is a lane-balance regulariser"`
  - `text: §3.4 — "it is a **lane-balance regulariser** and a detector-level proxy, not a demonstrated equity outcome"`
- **Change summary**: Original §3.4 called F "a detector-level proxy for approach-level equity" and §3.1 used "a surrogate for network-wide traveller delay"; revised renames F as a lane-balance regulariser in §3.4/§7/§8 (and in the Abstract's ablation sentence), narrows §3.1 to "network-wide motor-vehicle delay only", and adds the explicit no-equity-claim in §7. The Abstract's opening component list still says "lane-level fairness", but it makes no equity claim and the Abstract does contain the lane-balance renaming required by the committed pattern.
- **Verified by**: R3 (persona routing, not independent judgement)

### R10 — IDQN comparator confound
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §4.C — "We treat the medium-demand IDQN gap as descriptive and make no causal attribution of it to any single component."`
  - `text: §4.C — "IDQN also differs in observation width (19 versus 47 dimensions), penalty (queue-only versus composite) and parameter sharing"`
- **Change summary**: Original §4.C stopped at "we therefore cannot claim that IDQN was tuned to its best attainable performance"; revised enumerates the observation, penalty, sharing and tuning differences, states the comparison does not isolate the composition, and characterises the medium-demand gap as descriptive in §4.C/§6.1/§8 with no causal attribution.
- **Verified by**: EIC (persona routing, not independent judgement)

---

## Should-fix (S1–S7)

### S1 — Nearest composite-reward / neighbour-graph work
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §2.C — "Graph-based cooperation such as CoLight [15] learns network-level policies with attention over neighbouring signals"`
  - `text: §2.C — "both belong to categories (ii) and (iii) of the gap statement below"`
  - `text: References — "[15] H. Wei, N. Xu, H. Zhang, G. Zheng … CoLight … CIKM … 2019" / "[16] W. Fang, X. Zhao, and C. Zhang … 2024"`
- **Change summary**: Original §2.C ended at "adds cooperative objectives [14], or learns pressure-aware rewards [9]"; revised adds CoLight [15] and fairness-aware multi-agent rewards [16], places both in the committed gap categories (ii)/(iii), and supplies full reference entries. Bibliographic reality was not externally checked under the file-scope restriction; "verifiable" is assessed as complete, topically matched entries in the manuscript.
- **Verified by**: EIC and R2 (persona routing, not independent judgement)

### S2 — Weight-sensitivity disclosure
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §3.4 — "the composition is one tested configuration, not a validated optimum"`
  - `text: §3.4 — "We did **not** run a weight-sensitivity sweep"`
- **Change summary**: Original §3.4 said "We did **not** run a weight-sensitivity sweep, and the weights are not claimed to be optimal"; revised keeps the disclosure and adds the explicit untested-configuration/not-a-validated-optimum statement (also "$\lambda=0.3$, fixed without a sensitivity sweep" in §3.4).
- **Verified by**: EIC (persona routing, not independent judgement)

### S3 — CI/effect-size convention and small-sample instability
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `table: Table C — columns "95% CI, ddof=1 (s)", "Cohen's $d$", "Hedges' $g$", "Welch df", "LOO $p$ range"; note "effect sizes of this magnitude at $n=3$ are numerically unstable"`
  - `text: §5.3 — "95% confidence intervals use sample SDs (ddof = 1) and Welch critical values"`
- **Change summary**: Original Table C reported ddof=0 CIs and explained the ddof=0/ddof=1 split only in a note while flagging instability; revised standardises the tabulated CIs on ddof=1/Welch, dual-reports Cohen's d and Hedges' g, adds Welch df and leave-one-out ranges, and retains the instability flag.
- **Verified by**: R1 (persona routing, not independent judgement)

### S4 — Corridor travel time
- **Verdict**: NOT_ADDRESSED
- **Evidence anchor**:
  - `absence: §5.3 — expected removal or explicit unresolved flag for corridor travel time; checked §5.3 metric list, Table 1, Table 2, Table D, §7`
- **Change summary**: Original §5.3 listed "corridor travel time" among recorded metrics with no result or flag; revised §5.3 still reads "we record … stops per vehicle, corridor travel time and CO2 emissions" with no result table and no unresolved marker. The artifact-release branch could not be checked from the permitted files, so this verdict rests on the two manuscript-visible branches being unchanged.
- **Verified by**: R1 (persona routing, not independent judgement)

### S5 — Per-vehicle-kilometre emissions
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §7 — "Per-vehicle-kilometre emissions cannot be reported because trip distances are not recorded in the released artifacts"`
  - `text: §7 — "Raw CO2 totals scale with throughput, so they are not an emission-efficiency measure."`
- **Change summary**: Original §7 already carried the same no-data disclosure and no emissions-efficiency claim; revised retains it verbatim (with "no significance test was applied"), satisfying the retain-without-claim branch.
- **Verified by**: R3 (persona routing, not independent judgement)

### S6 — Demand-dependent hybrid
- **Verdict**: FULLY_ADDRESSED
- **Evidence anchor**:
  - `text: §7 — "it was not evaluated; we do not claim that such a hybrid would improve performance"`
  - `text: §8 — "evaluate a demand-dependent hybrid controller"`
- **Change summary**: Original §7 already kept the hybrid as "a plausible alternative path ... not evaluated" with no performance claim; revised retains that wording and repeats it as future work in §8, satisfying the untested-future-work branch.
- **Verified by**: R3 (persona routing, not independent judgement)

### S7 — Aggregated copyedit set
- **Verdict**: PARTIALLY_ADDRESSED
- **Evidence anchor**:
  - `text: Table D — "The algorithm is implemented as specified; no separate numerical-validation or cross-implementation study was run"`
  - `text: §5.A — "a 3x3 grid and a 1x5 corridor generated and smoke-tested only"`
  - `absence: §6.C and References — expected SHA-256 digest relocated out of prose, descriptive captions for Figure 1 and phase_timeline.png, and normalised reference formatting; checked §6.B Figure 1 mention, §6.C demo paragraph, References [1]–[17]`
- **Change summary**: Original §5.A said "a 3x3 grid and a 1x5 corridor for scale checks" and Table D said "Algorithm is identical"; revised relabels them "generated and smoke-tested only" and softens the NumPy claim to "implemented as specified ... equivalence to a PyTorch reference is not verified", but the SHA-256 digest remains inline in the §6.C demo paragraph, Figure 1 and the phase-timeline figure still have no descriptive captions, and reference formatting is not visibly normalised beyond the added/renumbered entries.
- **Residual gap**: Three of the five committed copyedit sub-items (figure captions, digest placement, reference formatting) are unchanged in the revised manuscript.
- **Residual obligation class**: consider
- **Verified by**: EIC (persona routing, not independent judgement)

---

## Genuinely new issues in the revised manuscript

1. **New 16-comparison-family claim whose tabulated support is missing**
   - **Description**: §5.3 and §6.1/§8 introduce a significant result under the outcome-independent 16-comparison family — "adjusted $p=0.0126$" for high demand versus actuated control — and §5.3 asserts "Both adjustments are reported in Table C", but Table C tabulates only the eight medium/surge rows; no high-demand row or 0.0126 entry appears, and §7's inferential-limitations paragraph discusses only the eight-family result. The claimed minimum is therefore not checkable against the table that is said to carry it.
   - **Typed anchor**: `text: §5.3 — "Both adjustments are reported in Table C."`; `table: Table C — eight medium/surge rows only; no high-demand row containing adjusted $p=0.0126$`
   - **Severity**: minor-to-moderate (reporting completeness of a newly added inferential claim)
   - **Attribution**: regression (the 16-family significance claim and the "reported in Table C" assertion are new text in the revision; the original had only the eight-family table)
   - **Confidence**: high (0.9) — both the claim and the table contents are directly observable in the revised manuscript
   - **Nearest roadmap item and non-match**: R4 requires the 8- and 16-comparison adjustments, df and LOO to be reported; the committed R4 pattern is met in §5.3/Table C. The defect is an internal completeness/consistency failure of a *newly asserted* minimum p-value (and its absence from §7's discussion), which the R4 acceptance pattern does not cover and which was not present in the original.

If no other issues: **None** beyond the single item above.

[EVIDENCE-COMMITTED]
