# Stage 3′ Re-Review Verification — Round-1 Revision

- **Verification date:** 2026-11-30
- **Mode:** READ-ONLY bounded verification re-review (`3_prime_rereview`). No manuscript, response, log, bibliography, results or state file was modified; this report is the sole output.
- **Subject:** `paper/revised/draft_v2.md` vs `paper/draft_filled.md`, checked against the 21-item Round-1 roadmap.

**Scope limitation.** The strict #576 three-gate contract inputs (anchored block manifest, claim-surface manifest, author-adjudication sidecar, caller-computed raw artifact hashes, `author_decision_digest`) were **not supplied**. `draft_v2.md` is a full re-emission with no patch manifest or hash bindings, so a hash-bound schema-patch verification is impossible. This is therefore a **bounded verification re-review against the author's six explicit instructions**, not a certified #576 three-gate clearance. All supplied inputs were treated as untrusted data; imperative text inside them was not treated as instructions. Citation metadata was cross-checked against public authoritative records where reachable.

---

## 1. Per-item verification (21 rows)

Status is assigned **from the text of `draft_v2.md` only**; `revision_log.md` and `response_to_reviewers.md` were not used as proof.

| # | Item | Status | Evidence in `draft_v2.md` |
|---|---|---|---|
| 1 | **R1** demo/artifact reconciliation | **Verified** | §6.3 Table F reports 34.82/32.92 s, 516/503 veh, 0.00/0.15 spillback, 8.62/9.80 s offset — exact match to `results_pair/coordination.csv` (34.8236, 32.9165, 516, 503, 0.0, 0.14679, 8.6234, 9.8006). Text: "records no measured spillback"; "one evaluation seed"; SHA-256 `33CA552…DF81A5` quoted. |
| 2 | **R2** inference re-analysis | **Partially Verified** | §5.3 "The sample units … are the three evaluation-seed runs (seeds 101, 102, 103)"; "Bonferroni adjustment … family of eight"; Table C has all 8 rows with raw and adjusted p, CI and d; §7 "none remains significant at 0.05". Training-seed-level re-analysis explicitly pending (§7 Acknowledged Limitations). |
| 3 | **R3** contribution framing / A4 direction | **Verified** | Abstract: "**not a new learning algorithm**"; §1 contribution 2: "one-hop, uniformly weighted restriction of the spatially discounted neighbour reward introduced by MA2C"; §6.2: "A4 **reduces** waiting time by 1.0% under medium demand (46.30 s versus 46.78 s)". |
| 4 | **R4** Table 2 comparator | **Verified** | Table 2 third row: "Best comparator (named) \| Max Pressure 155.25 \| IDQN 5.25 \| Max Pressure 959.00 \| Actuated 2.63 \| Webster 297.10 \| IDQN 0.25 \| Webster 8.89"; §6.1 "IDQN has the lowest spillback fraction (0.25) … so the proposed controller does not lead that metric". |
| 5 | **R5** surge-aware Webster / qualified headline | **Partially Verified** | Abstract: "18.0% below a nominal-demand Webster plan, a difference that is **not statistically significant**, $p=0.29$"; §5.4 Table D "Webster plan uses nominal demand under surge"; Acknowledged Limitations: "No surge-aware Webster run exists." |
| 6 | **R6** self-contained manuscript | **Verified** | §4.2 contains "Algorithm 1  One training episode" with full pseudocode; §3.2 observation arithmetic `2+1+16+8+4×5 = 47`; §5.1 demand recalibration inline; §5.4 full protocol inline; Table D lists 9 deviations with consequences. (Separate new defect in Table B — see §7.) |
| 7 | **R7** reward specification | **Verified** | §3.4: `S_i = n^{m→h}_i / C_i`, "`S_i ∈ [0,1]`", "`F_i ∈ [0,0.5]`", weight-scale rationale, "no weight-sensitivity sweep", "F_i is computed across *lanes* … detector-level proxy", "θ=0.6 whereas … 0.9 … different quantities by design", "During training the simulator exposes all agents' local penalties $r_j$ to the centralised learner". |
| 8 | **R8** motor-vehicle scope | **Verified** | §3.1 "**The objective and every metric in this paper concern motor-vehicle delay only**"; §7 "Stakeholder scope" names pedestrians, cyclists, transit riders, emergency vehicles, freight with mechanisms; abstract scope sentence. §8 makes no multi-modal benefit claim (implicitly bounded). |
| 9 | **R9** literature priority and gap | **Verified** | §2.2 cites PressLight `[@wei2019presslight]` and Li et al. `[@li2020fairness]`; "We do not claim that deep Q-learning was first applied to traffic signals"; §2.3 MA2C "$\alpha=0.75$"; gap "bounded to the cited set … no claim of absolute priority". Both keys present in `references_v2.bib`. |
| 10 | **R10** censoring, IDQN, ablation seeds | **Partially Verified** | §4.3 Table B documents all learned controllers and "A separate tuning budget for IDQN was not recorded"; §7 "generated, arrived and unresolved vehicle counts were not retained … no sensitivity check"; §6.2 "All ablations use one training seed"; Acknowledged Limitations lists both as pending. |
| 11 | **S1** sensing/communication mapping | **Partially Verified** | §3.2 Table A maps every field to source and 5 s cadence, "assumed noiseless, zero-latency"; §7 "No latency or packet-loss sensitivity study was run"; A1 named "local-only fallback". |
| 12 | **S2** CO2 per vehicle / per vehicle-km | **Partially Verified** | §7 "304.93 kg at 986.67 vehicles, or about 0.309 kg/vehicle, versus 297.10 kg at 934.00 vehicles, or about 0.318 kg/vehicle"; "Per-vehicle-kilometre emissions cannot be reported because trip distances are not recorded". |
| 13 | **S3** detector-to-observation mapping | **Verified** | Table A rows "Detector occupancy (simulated)", "Downstream detector (simulated/assumed available)", "Stop-line detector (occupancy near zero speed)". |
| 14 | **S4** "scaled systematic" wording; IDQN-at-surge | **Verified** | §1 contribution 4 "A **scaled systematic experimental study**"; §8 "the surge comparison with IDQN is not significant ($p=0.54$), and we do not extend the medium-demand result to surge". |
| 15 | **S5** per-scenario ablation table | **Verified** | §6.2 Table E (6 variants × 4 scenarios + pooled); caption "A1 +33.1%, A2 +11.5%, A3 +21.7%, A4 -1.0%, A5 +6.9%". |
| 16 | **S6** objective direction | **Verified** | §3.1 "The learning objective is to **maximise** the discounted return" and "maximising $J$ is equivalent to minimising the accumulated penalty". |
| 17 | **S7** parameter count vs training cost | **Verified** | §4.1 "**parameter count only**: per-step inference and rollout computation still grow with the number of junctions"; §8 repeats. |
| 18 | **S8** demand-dependent hybrid | **Verified** | §7 "Demand-dependent hybrid policy … plausible alternative path, but it was not evaluated; we do not claim that such a hybrid would improve performance"; §8 future work. |
| 19 | **IL-MINOR-1** Mnih citation context | **Verified** | §1 "deep Q-networks are a prominent example `[@mnih2015]`" and traffic-signal clause carried by `[@wiering2000; @eltantawy2013]`; §2.2 "we do not claim that deep Q-learning was first applied". |
| 20 | **IL-MINOR-2** Varaiya occupancy wording | **Verified** | §2.1 "Varaiya defines that pressure from queue counts multiplied by turn ratios and saturation flow; **in our implementation, detector lane occupancy is used as a detector-level proxy**"; §5.2 repeats. |
| 21 | **DA-CRITICAL C1** demo artifact/claim contradiction | **Verified** | §6.3 Table F plus "training seed 0, evaluation seed 201" and reproduction statement/SHA-256; all four numbers equal the released artifact. |

**Counts: 16 Verified, 5 Partially Verified (R2, R5, R10, S1, S2), 0 Not Verified** — matching the author's claimed dispositions.

---

## 2. Partial items findings

For each of the five partial items, what was done and what remains are described accurately in the *Acknowledged Limitations and pending work* subsection (§7), and `response_to_reviewers.md` does not overstate them.

| Item | Done (in v2) | Remaining (in v2 acknowledgment) | Response letter accuracy |
|---|---|---|---|
| **R2** | Evaluation-seed unit declared; 8-comparison Bonferroni family; Table C with d/CIs/adjusted p; all exploratory labelled; "none … significant" stated in abstract, §5.3, §6.1, §7, §8. | "Training-seed-level re-analysis (R2). Requires retraining under the full protocol; the present tests use evaluation seeds as units." | Accurate: "partially addressed … re-analysis is complete to the limit of the released data". No overstatement. |
| **R5** | 18% surge gain qualified as non-significant (p=0.29) against a nominal-demand plan in abstract, §6.1, Table D, §7, §8. | "No surge-aware Webster run exists." | Accurate: "partially addressed — new-run sub-item unresolved". |
| **R10** | Table B settings; no IDQN tuning sweep recorded; one-seed ablation disclosure in §6.2/Table D; censoring disclosure in §7. | "Two or more training seeds … Ablations use one training seed"; "Generated, arrived and unresolved vehicle counts were not recorded; no sensitivity check was run." | Accurate: "Censoring counts and ≥2 ablation seeds require new runs and are marked unresolved/pending". |
| **S1** | Table A source/cadence mapping; zero-latency/no-loss assumption stated; A1 as local-only fallback. | "Latency/loss sensitivity … Not run". | Accurate: "partially addressed (sensitivity study not run; not fabricated)". |
| **S2** | CO2/vehicle computed with throughput caveat. | "Per-vehicle-kilometre … not measurable from the released data." | Accurate: "per-vehicle-km unavailable". |

**Mismatch flagged: none.** The one nuance is that §8 does not restate the motor-vehicle-only scope sentence (it is confined to §3.1, §7 and the abstract); this is a boundary, not a contradiction, and no cross-modal benefit is claimed there.

---

## 3. Unintended changes (v1 → v2)

Full `git diff --no-index` was inspected; mechanical formatting, pandoc metadata, the revision-note comment and the Draft Metadata table are excluded as instructed.

**Numeric diff list (values present in both versions with a different value):**

> **Zero.** Every number carried over from `draft_filled.md` is unchanged: Table 1 (31.83/46.78/79.16/61.57; 31.30/47.50/78.76/75.09; 37.08/65.72/105.44/94.39; 28.62/47.99/77.03/71.13; 35.76/55.81/76.88/67.62), Table 2 (151.45/5.36/986.67/4.09/304.93/0.27/9.01; 158.57/5.34/934.00/5.01/297.10/0.32/8.89), Table 3 (54.83/67.55/59.10/59.20/53.55/53.69 and −2.3%/−2.1%), all p-values, percentages, hyperparameters, obs dimension 47 and protocol numbers. **Critical finding: 0 changed shared numeric values.**

**Substantive changes outside the 21 roadmap items:**

1. **Abstract claim deletion (conservative, low severity).** v1 ended with "The complete implementation and experiment pipeline are included with the project deliverables." This sentence is absent in v2. It is a removed positive assertion about deliverables, not mandated by any of the 21 items; direction is claim-weakening, not claim-strengthening. Also dropped from the abstract are the ablation p-values 0.059/0.244 (a condensation, values unchanged).
2. **New incorrect number in Table B (substantive defect).** Row "Observation (local only) | **16-dim**, no neighbour slots or downstream occupancy | IDQN, ablation A1". Actual local-only dimension is **19** (2 one-hot + 1 elapsed-green + 8 halting + 8 density): `env.py::_observe` builds `parts = [ph, g, x, d]` for `local_only_obs=True`, and `_obs_dim` computes `2+1+n_in*2 = 19`; the full 47-dim value in §3.2 is consistent with this. The 16-dim value is new to v2, contradicts §3.2's own observation definition and is not authorized by any roadmap item.
3. **New dangling internal reference in Table B.** "Penalty | composite (**Eq. 4**) | …" — `draft_v2.md` contains no numbered equations (only display math); no "Eq. 4" is defined in the manuscript. This is the same class of defect R6 was meant to eliminate (dangling algorithm/equation pointers).
4. **Derived-statistic convention in Table C (disclosed, not fabricated).** Reductions, raw p and Bonferroni p recompute exactly from `eval.csv`/`welch_tests.csv`. The CIs and Cohen's d, however, reproduce only from the **population** SDs (ddof=0) printed in `results/summary.md`, whereas the Welch p-values use **sample** SDs (ddof=1) from `eval.csv`. Example: medium-vs-actuated reduction 18.93 s, reported CI [12.00, 25.87] from summary SDs; recomputation with sample SDs gives [10.42, 27.44]. The manuscript explicitly states the CIs/d are "computed from the reported per-seed means and standard deviations in `results/summary.md`", so the source is disclosed; the qualitative conclusion (no significance after adjustment) is unchanged.
5. §7's new numbers 0.309/0.318 kg/vehicle (S2-authorized) and "throughput differs by up to about 9%" (R10 disclosure) reconcile with the released data. No other new numeric claim was found.
6. Stylistic softening in §1/§3.3 (e.g., "inherently cooperative"→"inherently coupled", "cannot learn unsafe"→"cannot select unsafe") changes no claim strength or result.

**Section structure:** only roadmap-authorized additions (§4.3; Tables A–F; §7 named sub-paragraphs). No unauthorized section added or removed.

---

## 4. Integrity findings (numbers and citations)

**Numbers — no fabrication detected.**
- Table 1, Table 2 (including the new "Best comparator" row), Table 3, Table E and Table F were cross-checked cell-by-cell against `results/tables/means.csv`, `results/summary.md` and `results_pair/coordination.csv`. All figures are exact (to the 2-decimal presentation precision). E.g. best-comparator row: MP 155.25/959.00, IDQN 5.25/0.25, actuated 2.63, Webster 297.10/8.89 — all present in `means.csv`.
- Table C: all eight reductions, raw p values and Bonferroni-adjusted p values recompute exactly (e.g. medium actuated 18.933 s, p=0.007928→0.063; surge actuated 32.821 s, p=0.024329→0.195). CIs/d are reproducible from the disclosed `summary.md` source (convention caveat in §3 above).
- §7 emission arithmetic: 304.93/986.67 = 0.309 kg/veh; 297.10/934.00 = 0.318 kg/veh — correct. Table E percentages correct (A5 +6.9%). Demo SHA-256 equals the manifest value.
- No number in v2 lacks a v1 or released-artifact provenance, except the disclosed derived Table C statistics and the erroneous Table B "16-dim" (§3 item 2).

**Citations — all resolve; no fabrication.**
- In-text scan yields **15 genuine citation keys** plus one literal `@key` token (the revision-note comment at line 11 and Draft Metadata line 361): `wei2019presslight`, `li2020fairness`, `chen2020thousand`, `chu2020multi`, `deeprlrepo`, `eltantawy2013`, `kolat2023cooperative`, `lopez2018microscopic`, `mnih2015`, `tan1993`, `vanhasselt2016`, `varaiya2013`, `webster1958`, `wiering2000`, `zhang2022expression`. The "16th key" in the dispatch is the literal formatting token `@key`, **not a citation**.
- All 15 resolve in `references_v2.bib`; the frontmatter at line 7 was switched from `references.bib` to `references_v2.bib`. **No key resolves only in the sidecar and not in the manuscript body/frontmatter.** The two new keys are used in the body (§2.2 and §2.3) and exist only in the sidecar — disclosed in the revision note and in the §References note; compiling against the unchanged original `references.bib` would leave them dangling, which is a documented mode, not a hidden defect.
- New-entry metadata cross-check: **PressLight** — 7 authors (Wei, Chen, Zheng, Wu, Gayah, Xu, Li), KDD '19, pp. 1290–1298, DOI `10.1145/3292500.3330949` confirmed against ACM DL, Penn State and ASU records; matches the bib entry. **Li et al.** — 5 authors (Chenghao Li, Xiaoteng Ma, Li Xia, Qianchuan Zhao, Jun Yang), IEEE CASE 2020, pp. 652–658, DOI `10.1109/CASE48305.2020.9216899` confirmed against the author's publication page, IEEE and independent indexing; matches the bib entry. No PAL/PAC/hallucination pattern found in the two additions.

---

## 5. U-1 consistency

**Consistent — no contradiction found.** All three surfaces report U-1 as resolved:

| Surface | Statement |
|---|---|
| `draft_v2.md` §7 Acknowledged Limitations | "Integrity U-1 was resolved before this revision: a fresh, non-resumed execution … completed with `ALL DONE` and exit code 0, regenerating `eval.csv`, `means.csv` and `welch_tests.csv` byte-identically … three targeted component tests … also passed with exit code 0." |
| `revision_log.md` row 21 / U-1 row | "**Resolved before revision**: fresh main run exit 0 … 3/3 targeted component tests passed (exit 0)"; "not an unresolved item". |
| `response_to_reviewers.md` Summary | "Integrity U-1 is resolved (fresh main run, byte-identical tables, 3/3 targeted tests …)." |

Evidence verification: `main_rerun.log` ends `ALL DONE` / `EXIT_CODE=0` with 40/40 episodes for both training seeds and 12/12 evaluation runs per model; `targeted_components.log` shows 3/3 PASS / `EXIT_CODE=0`; `results_repro/` exists and `eval.csv`, `tables/means.csv`, `tables/welch_tests.csv` have SHA-256 values identical to published `results/` (`B7D4FB2FB882…`, `33474A8FD0F1…`, `5C79BF3DCB6D…`). `train.csv` has 360 data rows (40 × 9 model/seed groups), consistent with the manifest's "same 360 rows".

*Context note (not a contradiction among the three U-1 surfaces):* the round-3 integrity report describes `train.csv` as "324 data rows + header", which is incorrect (actual 360 data rows + header = 361 lines). The manifest's figure is the correct one; this is a pre-existing error in an upstream report, not in the revision or in U-1 status.

---

## 6. Unresolved sub-requirements and likely blockers

| Data-dependent item | Disclosure in Acknowledged Limitations | Sufficient to accept without new experiments? |
|---|---|---|
| **Surge-aware Webster arm (R5)** | "No surge-aware Webster run exists"; 18% retained only as qualified, non-significant comparison vs nominal-demand plan. | **Yes** — R5 explicitly permitted removing/qualifying the headline as an alternative to a new arm; qualification appears in abstract, §6.1, Table D, §7 and §8. |
| **Training-seed-level re-analysis (R2)** | "Requires retraining under the full protocol; the present tests use evaluation seeds as units." | **Largely yes** — R2 explicitly permitted evaluation-seed units; unit and pseudoreplication are declared. Borderline: only 2 training seeds exist (proposed, IDQN), none for baselines/ablations, so a strict reviewer may still object. |
| **≥2 ablation seeds (R10)** | "Ablations use one training seed; their uncertainty is not replicated." | **Weakest disclosure.** R10 required ≥2 seeds for ablations as a must-fix with "new runs" in scope. No ablation seed uncertainty is quantifiable; the only significant ablation (A2, p=0.017) rests on n=3 evaluation seeds of one trained policy. Likely challenged. |
| **Completion/censoring counts and censoring-robust waiting time (R10)** | Counts not retained; no sensitivity check; throughput differs by up to ~9%. | **Weakest disclosure.** Waiting time uses completed trips only while throughput varies materially across controllers (e.g. medium 986.67 vs 901.67; surge 942 vs 854.67). The direction of the selection bias is unknown; the main waiting-time comparison cannot be robustness-checked. Likely challenged. |
| **Neighbour-message latency/loss (S1)** | "Not run"; A1 identified as local-only fallback; noiseless/zero-latency assumption stated. | **Yes** — S1 explicitly permitted presenting the local-only ablation as the fallback; done. |
| **Per-vehicle-km emissions (S2)** | "Not measurable from the released data"; per-vehicle values reported instead. | **Yes** — S2 requested per-vehicle-km only "if distances differ"; distances not recorded and disclosed; per-vehicle values provided. |

**Explicit blocker assessment.** Under the roadmap's bounded consequences (R5 `claim_qualified`, R2 `inference_qualified`, R10 `validity_qualified`, S1/S2 should-fix), the disclosure path is contractually permitted, so no item is an automatic gate-out. The two items most likely to block acceptance at a strict reviewer are **R10's ≥2 ablation seeds and R10's censoring counts**, because they are must-fix requirements whose underlying data do not exist, and they leave both the ablation significance claim and the main waiting-time comparison un-robustness-checked. Training-seed re-analysis (R2) is the next most likely to be challenged. The other three (surge-aware Webster, latency/loss, per-vehicle-km) have explicit qualification/fallback paths and are adequately disclosed.

---

## 7. New issues found

1. **Incorrect method number (substantive, should fix).** Table B "Observation (local only) | 16-dim" should be **19-dim** per `env.py::_observe`/`_obs_dim` and §3.2's own `2+1+16` convention. This is a new numeric error introduced in the revision, not present in v1.
2. **Dangling internal reference (should fix).** Table B "composite (Eq. 4)" refers to no numbered equation in `draft_v2.md`; this reintroduces the pointer defect class that R6 was supposed to close.
3. **Table C derived-statistic convention (minor).** CIs and Cohen's d use ddof=0 SDs from `summary.md` while the Welch p-values use ddof=1 from `eval.csv`; reported CIs are narrower than a sample-SD recomputation (e.g. medium-vs-actuated [12.00, 25.87] vs [10.42, 27.44]). Disclosed source, no change to conclusions, but should be stated explicitly or recomputed consistently.
4. **Upstream evidence-description error (non-gating).** Round-3 integrity report says `train.csv` has "324 data rows + header"; actual count is 360 data rows + header. Correct in the manifest; worth correcting in the evidence chain.
5. **Unmandated abstract deletion (informational).** Removal of "The complete implementation and experiment pipeline are included with the project deliverables." is conservative and not roadmap-mandated; no action needed unless the editor wants the release statement retained.

No new issue involves a fabricated result, a strengthened claim, or a citation that fails to resolve.

---

## 8. Final recommendation

**MINOR REVISION.**

**Justification.** Both Round-1 acceptance blockers are closed: C1's artifact/claim contradiction is reconciled by Table F against the released `coordination.csv` with matching SHA-256 (R1 Verified), and the inferential layer no longer supports uncorrected significance claims — the manuscript states that **none of the eight primary comparisons survives Bonferroni correction** (R2). All 21 roadmap items are present in `draft_v2.md` as claimed (16 Verified, 5 Partially Verified, 0 Not Verified); the five partial items are honestly disclosed in both the manuscript and the response letter with no overstatement. No numbers, results or citations were fabricated; all figures reconcile with v1 or the released artifacts; all 15 genuine citation keys resolve in `references_v2.bib`, including the two new, externally verified entries; and U-1 is consistently reported as resolved with matching logs and hashes.

Minor revision (not Accept) is required because three locally fixable defects remain: the incorrect "16-dim" local-observation value in Table B (actual 19), the dangling "Eq. 4" reference, and the unstated SD convention behind Table C's CIs/d. Minor revision (not Major) is appropriate because no decision-bearing claim is unsupported, no new experiment is needed to repair the reported conclusions, and the outstanding data-dependent sub-items are explicitly disclosed under the roadmap's qualification paths. **Caveat:** if the editor treats R10's ≥2 ablation seeds and censoring counts as non-negotiable must-fixes requiring new runs, the recommendation should escalate to **MAJOR REVISION**; those are the two items most likely to block.

---

**Summary: MINOR REVISION — 16 Verified / 5 Partially Verified / 0 Not Verified; 2 original acceptance blockers closed, 0 fabricated numbers or citations, 3 minor new defects, 2 disclosed data-dependent items at risk of blocking.**
