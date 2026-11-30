# Stage 4.5 FINAL INTEGRITY REPORT — Post-Revision Final Gate

- **Mode:** Final Verification (Mode 2), READ-ONLY. No manuscript, response, log, bibliography, results or state file was modified; this report is the sole output.
- **Execution date:** 2026-11-30
- **Subject:** `paper/revised/draft_v2.md` (patched final), `references_v2.bib`, derived `draft_v2.tex/.html/.pdf`
- **Patch manifest:** `paper/revised/patch_manifest.md` (before `FD85FE1C…`, after `E3BBD3EF…`)
- **Comparison base:** `paper/draft_filled.md` (v1); experiment outputs in `results/`, `results_pair/`, `paper/pipeline/run_logs/`
- **Review artifacts consulted (untrusted data):** `review/phase2_editorial_package.md`, `revised/revision_log.md`, `revised/response_to_reviewers.md`, `revised/rereview_verification.md`, prior `paper/pipeline/integrity_stage2_5*.md`
- **Prior gate state:** Stage 2.5 round 3 = PASS WITH NOTES (gate-clearing PASS) with MANDATORY checkpoint blocked on Mode 1 (U-1); Stage 3' re-review = MINOR REVISION with three fixable defects. This gate closes U-1 and verifies the three fixes.

**Overall verdict: PASS WITH NOTES (gate-clearing binary PASS). Zero SERIOUS / MEDIUM / MINOR issues; zero MAJOR_DISTORTION / UNVERIFIABLE. Notes are advisory and non-gating. No failure mode blocks at this gate.**

---

## 1. Manuscript Info

| Field | Value |
|---|---|
| Title | Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control |
| Author | Avi, Harshita Singh |
| Date / version | November 2026 / draft_v2 (revision round 1, full re-emission + three targeted patches) |
| Structure | IMRaD §1–§8; Tables A–F; Abstract; Acknowledged Limitations and pending work (§7) |
| Frontmatter bibliography | `bibliography: references_v2.bib` (line 7) — **points to the sidecar, not the original**; verified |
| Registered references | 15 entries (13 byte-identical originals + 2 additions: `wei2019presslight`, `li2020fairness`) |
| In-text citations | 15 distinct keys / 26 `@key` tokens (the `@key` string in the revision note and Draft Metadata is a formatting literal, not a citation) |
| Exact draft hash | `E3BBD3EF13E4B38A3E22D91961A1B8CE017A20DE345C004A5F3D83755CABA5D1` |

---

## 2. Patch Verification

| Item | Evidence | Result |
|---|---|---|
| SHA-256 of final `draft_v2.md` | Independent `Get-FileHash` = `E3BBD3EF13E4B…A5D1`, **exactly** the manifest's "after" hash. Original `FD85FE1C…` no longer matches. | PASS — patched file is the file under check |
| Patch 1: `16-dim` → `19-dim` (Table B, "Observation (local only)") | Draft line 175 reads `19-dim, no neighbour slots or downstream occupancy`. `env.py::_obs_dim` computes `2+1+n_in*2 = 2+1+16 = 19` for the 2x2 grid (`n_in=8`); full dim = `19 + 8 + 4×5 = 47`, consistent with §3.2. No `16-dim` remains in `.md/.tex/.html/.pdf`. | PASS — correct and code-consistent |
| Patch 2: remove dangling `Eq. 4` | Table B composite-penalty row now reads `composite (queue, stops, fairness, spillback)`. Search for literal `Eq. 4` returns 0 hits in all four formats. The only numbered-pointer-style citation left is `Chu et al., Eq. 9` in §2.3, which is a genuine external-equation pointer, not a dangling internal one. | PASS |
| Patch 3: SD-convention (ddof) note after Table C | Draft line 220 now states summary SDs use `ddof = 0`, Welch `p` uses `ddof = 1`, intervals are narrower than sample-SD recomputation, with the worked example `[12.00, 25.87]` vs `[10.42, 27.44]`. Independently recomputed from `eval.csv`: ddof=0 gives `[11.98, 25.88]`; ddof=1 gives `[10.42, 27.44]` — both reproduce the stated values to 2-decimal presentation precision. | PASS — note is accurate and reproducible |
| Scope discipline | The three patches are the only differences from the Stage-3' draft; no new experiment, result, claim or reference was introduced by the patch. | PASS |

---

## 3. Check 1 — NUMBERS / TABLES / FIGURES

**Verdict: PASS.** Every number, table cell and figure reference in the final draft is supported by v1 or a logged experiment output; no unsupported value found.

### Evidence (independent recomputation, this run)

- **`results/eval.csv`** = 120 rows (10 models × 4 scenarios × 3 evaluation seeds 101/102/103); **`means.csv`** = 40 rows; **`welch_tests.csv`** = 36 rows; **`coordination.csv`** = 2 rows. Hashes: `B7D4FB2F…` (eval), `33474A8F…` (means), `5C79BF3D…` (welch), `33CA5521…` (coordination) — all match the run-log manifest.
- **Table 1** (5 controllers × 4 scenarios): all 20 cells match `means.csv` to 2-decimal precision (e.g. proposed 31.828/46.782/79.156/61.565 → 31.83/46.78/79.16/61.57; actuated 105.441/94.386 → 105.44/94.39).
- **Table 2** (medium secondary metrics): proposed and Webster rows match `means.csv` exactly; the "Best comparator (named)" row is correct in every column — MP travel 155.255 / throughput 959.00; IDQN queue 5.251 / spillback 0.247; actuated stops 2.628; Webster CO2 297.104 / offset 8.89. The prose statement that IDQN (0.25), not the proposed controller (0.27), leads spillback is correct.
- **Table 3 (pooled ablations)** and **Table E (per-scenario ablations)**: all 6×5 and 6×4 cells reproduce from `means.csv` (e.g. pooled 54.833/67.551/59.097/59.203/53.551/53.691 → 54.83/67.55/59.10/59.20/53.55/53.69). All quoted medium changes recompute: A1 +33.13%→33.1%, A2 +11.52%→11.5%, A3 +21.72%→21.7%, A4 −1.02%→−1.0%, A5 +6.90%→6.9%.
- **Table F (demo)**: `34.82 / 32.92 s`, `516 / 503 veh`, `0.00 / 0.15` (raw 0.0 / 0.14679), `8.62 / 9.80 s` (raw 8.62343 / 9.80058) — exact match to `coordination.csv`. Offset reduction `(9.80058−8.62343)/9.80058 = 12.01% → 12.0%` ✓. Quoted SHA-256 equals the file's actual hash.
- **Table C (Bonferroni / CI / d)** — all 8 rows independently recomputed:
  - Reductions (comparator − proposed) match to 2 dp: 0.72, 18.93, 1.21, 9.03, 13.52, 32.82, 9.56, 6.05.
  - Raw `p` from `welch_tests.csv` matches: 0.8848, 0.0079, 0.6925, 0.0245, 0.2862, 0.0243, 0.3124, 0.5430. Bonferroni ×8 yields 1.000, 0.063, 1.000, 0.196, 1.000, 0.195, 1.000, 1.000 — **all match**; smallest adjusted `p = 0.063 > 0.05`, so "none significant" is correct.
  - Cohen's `d` and 95% CIs recomputed from per-seed means and population (ddof=0) SDs with Welch–Satterthwaite df reproduce every published value (e.g. medium actuated `d = 8.03`, CI `[11.98, 25.88]` → `[12.00, 25.87]`; surge Webster `d = 1.23`, CI `[-11.54, 38.58]`). The convention caveat in the manuscript is accurate.
- **Derived per-vehicle CO2 claims:** `304.93 / 986.67 = 0.309 kg/veh` and `297.10 / 934.00 = 0.318 kg/veh` — correct; the "raw totals scale with throughput" caveat is present.
- **Protocol / hyperparameter numbers** (Δt=5 s, 3 s yellow, 10/60 s greens, 300 m, 13.89 m/s, weights 1/0.5/0.25/0.5, θ=0.6 vs 0.9, λ=0.3, lr 5e−4, γ=0.95, 128 units/batch, buffer 50k, target 500, episodes/seeds, 600/900/1200 and surge 900→1350) match the Stage-2.5 round-3 code cross-check of `config.py`, `env.py`, `controllers.py`, `coordination_demo.py`; the revision changed none of them.
- **Ablation p-values** in §6.2 (`p=0.059 / 0.017 / 0.244`) equal `welch_tests.csv` medium rows (0.058808 / 0.016875 / 0.244031).
- **Figures:** `results/figures/ablations.png`, `phase_timeline.png`, `learning_curves.png`, `waiting_by_scenario.png` and `results_pair/timeline_*.csv` (240 rows, `t_s` 0–239) exist; the manuscript's Figure 1 points to `ablations.png`, whose underlying values are Table E / `means.csv`. No `figure_table_trace[]` was supplied → C3 trace-unavailable advisory (non-gating); no independent VLM rendering check performed.
- **v1 → v2 numeric diff:** zero shared numeric values changed (Stage-3' re-review finding, confirmed here by spot-check). The only new numerics are the disclosed derived Table C statistics, the corrected `19`, and the S2-derived 0.309/0.318 values; none is fabricated.

---

## 4. Check 2 — CITATIONS

**Verdict: PASS.** All in-text keys resolve; no fabricated or unverifiable entry; frontmatter points to the correct bibliography.

### Evidence

- Programmatic extraction: bib entries = 15; in-text distinct keys = 15; **dangling = 0; orphan = 0**. Keys: `chen2020thousand, chu2020multi, deeprlrepo, eltantawy2013, kolat2023cooperative, li2020fairness, lopez2018microscopic, mnih2015, tan1993, vanhasselt2016, varaiya2013, webster1958, wei2019presslight, wiering2000, zhang2022expression`.
- `references_v2.bib` vs original `references.bib`: 13 original entries are **byte-identical** (added: exactly the two R9 keys; removed/changed: none). Hence the Stage-2.5 round-3 fresh WebSearch verification of those 13 against primary sources (TRID, Nature, AAAI OJS, PMLR, MDPI, IEEE Xplore, SUMO DLR, GitHub, DSpace Utrecht, ML Anthology) carries forward unchanged.
- Frontmatter line 7: `bibliography: references_v2.bib` ✓ (v1 used `references.bib`). Both new keys are used in body §2.2/§2.3 and rendered in the PDF bibliography.
- **PressLight (`wei2019presslight`):** verified live against ACM DL (`dl.acm.org/doi/10.1145/3292500.3330949`), KDD 2019 site, PSU Pure, researchr and the authors' BibTeX — 7 authors (Wei, Chen, Zheng, Wu, Gayah, Xu, Li), KDD '19, pp. 1290–1298, DOI `10.1145/3292500.3330949`. Matches the bib entry exactly. (One KDD web page uses a shortened title variant; the canonical proceedings/ACM record matches the entry.) VERIFIED.
- **Li et al. (`li2020fairness`):** verified live against IEEE Xplore/Crossref (`doi.org/10.1109/case48305.2020.9216899`), the CASE 2020 proceedings TOC (researchr/proceedings.com) and multiple indexing records — 5 authors (Chenghao Li, Xiaoteng Ma, Li Xia, Qianchuan Zhao, Jun Yang), IEEE CASE 2020, pp. 652–658, DOI `10.1109/CASE48305.2020.9216899`. Matches the bib entry exactly. VERIFIED.
- Five-type hallucination scan (TF/PAC/IH/PH/SH) and DOI-misdirection: none detected in the two additions; DOIs resolve to the named works; author lists match a single authoritative record each.
- Citation-context integrity: IL-MINOR-1 (Mnih bound to general RL/DQN clause) and IL-MINOR-2 (Varaiya occupancy = this paper's detector-level proxy) are both fixed in §1/§2.1/§2.2/§5.2 and were re-verified at Stage 3'. No priority claim remains ("We do not claim that deep Q-learning was first applied to traffic signals"; gap bounded "to the cited set").
- No "difficult to verify" gray-zone verdict was used; no fabrication was auto-fixed.

---

## 5. Check 3 — CLAIM BOUNDS

**Verdict: PASS.** Abstract, introduction and conclusion stay within results and acknowledged limitations.

| Required bound | Evidence in final draft | Result |
|---|---|---|
| No uniform-superiority claim | Abstract: "The advantage is not uniform: Max Pressure is better at low demand, and several controllers are statistically indistinguishable at high demand." §6.1: "does not support a claim of uniform superiority"; high demand Webster/A4/IDQN ≥ proposed. §8: "does not outperform all baselines at every demand level". | PASS |
| Medium/surge benefits bounded | Point-estimate advantages over actuated only; Webster/MP differences labelled non-significant; surge 18% vs Webster qualified as non-significant vs a nominal-demand plan (§5.4 Table D, §7, §8). Demo bounded to progression/spillback diagnostics, explicitly "not … evidence of lower per-vehicle delay". | PASS |
| Non-significance after Bonferroni stated | Abstract: "with three evaluation seeds … a pre-specified family of eight primary comparisons, and Bonferroni adjustment, none of the headline differences remains significant at the 0.05 level". §5.3/§6.1/§7/§8 repeat it; smallest adjusted `p=0.063`. Conclusion gives raw **and** adjusted `p` side by side. | PASS |
| Motor-vehicle-only scope stated | Abstract: "All metrics are motor-vehicle measures; pedestrians, cyclists, transit users and other road users are outside the scope." §3.1 bolded scope sentence; §7 "Stakeholder scope" names excluded users and mechanisms. §8 makes no multi-modal claim (boundary, not contradiction). | PASS |
| "Integration, not novel algorithm" framing retained | Abstract: "**not a new learning algorithm**"; §1: "integration of components … not as a novel algorithm"; contributions 2–3 attribute neighbour state, one-hop blending, parameter sharing and Double DQN to MA2C/van Hasselt; §2.3 gap bounded; §8: "lightweight integration of established components". | PASS |
| No absolute novelty language | No "first"/"novel algorithm"/"state of the art" claim about the method; the only "first" is "first 60% of training". "We do not claim priority for that adaptation" and "We do not claim that deep Q-learning was first applied to traffic signals" present. | PASS |
| U-1 described as resolved | §7 Acknowledged Limitations: "Integrity U-1 was resolved before this revision … ALL DONE and exit code 0 … byte-identically … three targeted component tests … also passed with exit code 0." Corroborated by `main_rerun.log`, `targeted_components.log`, hashes. | PASS |
| R10 gaps stated plainly as not run, no implied partial results | See verbatim wording below; §6.2, §5.4 Table D, §7 and §8 all state one seed / counts not retained / retraining required; §8 future work lists them as to-do. No partial ablation-seed or censoring result is reported. | PASS |

### Final R10 limitation wording (verbatim, from §7 Acknowledged Limitations and the patch manifest)

> * **Two or more training seeds for every ablation (R10).** Ablations use one training seed; their uncertainty is not replicated.*
>
> * **Completion/censoring counts and censoring-robust waiting time (R10).** Generated, arrived and unresolved vehicle counts were not recorded; no sensitivity check was run.*

---

## 6. Check 4 — OUTPUT CONSISTENCY

**Verdict: PASS.** Derived outputs carry the patched content and match `draft_v2.md` in content.

| Output | Hash (SHA-256) | Patched content evidence |
|---|---|---|
| `draft_v2.md` | `E3BBD3EF…A5D1` | Matches patch-manifest "after" hash |
| `draft_v2.tex` | `7EA17877…F2A21` | `19-dim` present; `ddof = 0`/`ddof = 1` present; no `Eq. 4`, no `16-dim`; Tables A–F and all key numbers present; citeproc `\bibitem`s for all 15 refs incl. two new ones |
| `draft_v2.html` | `BC3CB019…CFD1` | `19-dim` present; `ddof` note present; no `Eq. 4`; `references_v2.bib` named in body |
| `draft_v2.pdf` | `4E1E1DAD…7651` | 17 pages; `19-dim` present once; `16-dim` = 0 hits; `Eq. 4` = 0 hits; `ddof = 0/1` present; 46.78/61.57/34.82/8.62/12.0%/0.309–0.318 all present; coordination SHA-256 present; 15-entry bibliography incl. PressLight and Li et al. with both DOIs; abstract text matches Markdown sentence-for-sentence |

The `.tex` was therefore generated from the patched Markdown (it carries all three fix signatures), and the PDF was regenerated from the same patched source. **Layout/pagination caveat (separate, non-gating):** the PDF text layer shows Pandoc typographic substitutions (`𝑝`, `𝜆`, ligatures) and line wrapping; the 17-page pagination and visual placement of Tables A–F were not independently rendered/visually inspected. This is a formatting observation only — no content mismatch was found.

---

## 7. Consistency Findings (draft_v2.md ↔ revision_log.md ↔ response_to_reviewers.md)

| Topic | draft_v2.md | revision_log.md | response_to_reviewers.md | Finding |
|---|---|---|---|---|
| U-1 | §7: resolved before revision; fresh run `ALL DONE`/exit 0; byte-identical `eval.csv`/`means.csv`/`welch_tests.csv`; 3 targeted tests exit 0; logs in `paper/pipeline/run_logs/` | Row 21 + U-1 row: "Resolved before revision … 3/3 targeted component tests passed (exit 0)"; "not an unresolved item" | Summary: "Integrity U-1 is resolved (fresh main run, byte-identical tables, 3/3 targeted tests … manifest.md)" | **Consistent.** Evidence verified this run: `main_rerun.log` ends `ALL DONE`/`EXIT_CODE=0`; `targeted_components.log` ends 3×PASS/`EXIT_CODE=0`; file hashes equal manifest values. |
| R10 — ablation seeds | §6.2 "All ablations use one training seed"; Table D; Acknowledged Limitations (verbatim above); §8 "retrain ablations with at least two seeds" | U-R10b: "Ablations were run with one seed; new runs required"; item 10 "partially addressed" | R10: "Censoring counts and ≥2 ablation seeds require new runs and are marked unresolved/pending" | **Consistent.** No partial seed results implied. |
| R10 — censoring counts | §7 "generated, arrived and unresolved vehicle counts were not recorded … no sensitivity check was run"; §8 "record completion and censoring counts" | U-R10a: "Counts were not retained in released artifacts" | R10: "counts … require new runs"; S2/R10 status "partially addressed" | **Consistent.** |
| Boundary note | §8 does not restate the motor-vehicle scope sentence (it is in §3.1, §7 and the abstract); no cross-modal benefit claimed there | Same framing | R8 response bounded to §3.1/§7/abstract/§8 | Boundary, not contradiction (as Stage 3' also noted). |

No inconsistency or auto-fixed discrepancy among the three surfaces.

---

## 8. AI Research Failure Mode Checklist (mandatory, 7/7, re-run at Stage 4.5)

| Mode | Outcome | Evidence | Blocks? |
|---|---|---|---|
| 1 — Implementation bug passing AI self-review | **CLEAR** (bounded) | The Stage-2.5 blocking gap (U-1) is closed: `main_rerun.log` = full 40-episode run, `ALL DONE`/`EXIT_CODE=0`, 12/12 evaluation runs per model; `targeted_components.log` = 3/3 PASS (`composite reward + neighbour blending`, `Double-DQN target update`, `Welch pipeline recomputation`), `EXIT_CODE=0`; independent re-execution regenerated `eval.csv`/`means.csv`/`welch_tests.csv` byte-identically (hashes `B7D4FB2F…`, `33474A8F…`, `5C79BF3D…`). No suspiciously round effect sizes; SDs vary across conditions (medium: proposed ±1.09 vs A1 ±5.79 vs A3 ±8.83). Residual: no full static code audit; targeted tests cover the four named components, not every line; logs do not include a separate warnings stream. These are scope limits, not an unresolved evidence gap. | No |
| 2 — Hallucinated citation | **CLEAR** | 15/15 keys resolve with 0 dangling/0 orphan; 13 originals byte-identical to the round-3 WebSearch-verified set; two new entries verified live this run against ACM DL/PSU/IEEE/CASE TOC with matching authors, venue, pages and DOIs. 5-type scan clean. | No |
| 3 — Hallucinated experimental result | **CLEAR** | All tables/percentages/p-values/CIs/d recomputed from `eval.csv`, `means.csv`, `welch_tests.csv`, `coordination.csv`; demo hash matches; 3 eval seeds per group as declared; no number lacks v1 or released-artifact provenance. | No |
| 4 — Shortcut reliance | **CLEAR** (bounded; prior SUSPECTED resolved by claim narrowing) | The previously SUSPECTED interpretation is no longer asserted: §7 states the results "do not isolate a coordination mechanism" and "the value of the neighbour message is not established as a causal source of the delay gains"; §6.2 states reward blending "is not supported as a source of lower waiting time in this run"; abstract/conclusion report non-uniform, point-estimate-only benefits and expressly decline uniform superiority and causal claims. A1 (p=0.059) and A4 (better pooled) are disclosed openly rather than storied. Residual scientific caveat (not an integrity block): no equal-information single-agent comparator was run; a strict reviewer may still want one. | No |
| 5 — Bug reframed as novel insight | **CLEAR** | No "surprisingly"/"unexpectedly"/"counterintuitively"/"hindsight"; no novelty claim; A4's contrary direction reported openly (λ=0 *reduces* waiting time 1.0% at medium demand). | No |
| 6 — Methodology fabrication | **CLEAR** (bounded) | All Methods numbers were independently matched to `config.py`/`env.py`/`controllers.py` in round 3 and none changed in revision; the one corrected Methods number (19-dim) now matches `env.py::_obs_dim`. Revision-note/response explicitly state no experiment was fabricated or data file modified. | No |
| 7 — Frame-lock at early pipeline stage | **CLEAR** (bounded) | No "in hindsight"/"we realized later"; contribution is explained by the chosen framing; limitations openly state non-uniform superiority, pseudoreplication and the unrun full protocol; hybrid controller offered only as unevaluated future work. | No |

**Blocking outcomes: NONE.** Mode 1's Stage-2.5 INSUFFICIENT EVIDENCE is resolved by U-1 evidence; Mode 4's Stage-2.5 SUSPECTED is resolved by the bounded claim language. No SUSPECTED or INSUFFICIENT-EVIDENCE mode remains at this gate.

---

## 9. Unresolved Items and Their Disposition

| ID | Item | Disposition in final artifact | Gate effect |
|---|---|---|---|
| U-1 (integrity) | Main-run log + targeted component tests | **Resolved** (logs, exit codes, byte-identical regenerated tables, 3/3 tests); stated as resolved in all three revision surfaces | None |
| U-R2 | Training-seed-level re-analysis (retraining required) | Explicitly pending in §7/§8; evaluation-seed unit and pseudoreplication declared | Advisory — scientific acceptance risk only |
| U-R5 | Surge-aware Webster fixed-time arm | No run invented; 18% qualified as non-significant vs nominal-demand plan; future work | Advisory — R5 permitted claim qualification |
| U-R10a | Completion/censoring counts and censoring-robust waiting time | Verbatim limitation above; counts not retained; no sensitivity check | Advisory — **most likely editorial challenge (must-fix item with no data)** |
| U-R10b | ≥2 training seeds for ablations | Verbatim limitation above; one seed; uncertainty not replicated | Advisory — **most likely editorial challenge** |
| U-S1 | Neighbour-message latency/loss sensitivity | Not run; A1 local-only fallback stated | Advisory — S1 permitted fallback |
| U-S2 | CO2 per vehicle-km | Not measurable (trip distances not recorded); per-vehicle values given | Advisory — S2 permitted |
| C1 (DA critical) | Demo artifact/claim contradiction | Resolved upstream; Table F + SHA-256 reconcile all four quantities; stated in §6.3 and response letter | None |

No unresolved item was silently dropped; none was auto-fixed by this agent.

---

## 10. Advisory Notes (non-gating)

1. **Coverage:** no `claim-registry/1.0`, E1.1 coverage report, evidence source folder, experiment-provenance passport or `figure_table_trace[]` was supplied. E1 coverage state = `E1-COVERAGE-UNRESOLVED`; semantic extraction completeness = `not_machine_detectable`; C3 = trace-unavailable. The checks above are coverage-bounded factual checks, not a certificate that the paper or research is 100% correct.
2. **Phase D originality** was not performed in this dispatch. WebSearch heuristic comparison, where used, is not professional plagiarism detection; coverage is limited to publicly searchable literature. Use Turnitin/iThenticate before formal submission if required.
3. **Tool limitation / retrieval:** the 13 unchanged references were verified in Stage 2.5 round 3; this gate did not re-run a fresh Semantic Scholar batch (no S2 tooling exposed) but verified the two *new* entries live. No "difficult to verify" verdict was used.
4. **Editorial risk:** R10's ≥2 ablation seeds and censoring counts were originally `must_fix`; they are disclosed under `validity_qualified`, which Stage 3' judged contractually permitted. If the editor treats them as non-negotiable new-run requirements, acceptance could escalate to Major Revision — this is a reviewer/editor judgement, not an integrity failure.
5. **Layout:** PDF pagination/typographic substitutions were observed but not visually audited (Check 4 caveat).
6. **Upstream error (non-gating):** the round-3 report says `train.csv` has "324 data rows + header"; actual is 360 data rows + header (manifest is correct). This is a stale description in an upstream report, not in the final manuscript or results.

---

## 11. Final Recommendation

**GO — proceed to Stage 5 FINALIZE / submission, with the advisory caveats in §10 attached.**

Justification: all four mandated checks PASS; the three Stage-3' minor defects are verified fixed and hash-bound; all 15 references resolve with no fabrication (both new entries live-verified); every number, table value and derived statistic reconciles with v1 or the logged outputs; claim bounds, U-1 resolution and the R10 disclosures are consistent across the manuscript, revision log and response letter; and the 7-mode checklist has no blocking outcome (the two prior blocking/SUSPECTED modes are resolved). Stage 4.5's IRON RULE is satisfied by PASS with zero issues. The residual R10 data gaps are explicitly disclosed and are editorial acceptance risks, not integrity defects; they are not silently dropped.

---

**One-line summary: GO — 4/4 checks PASS (Numbers/Tables/Figures PASS; Citations PASS; Claim Bounds PASS; Output Consistency PASS), zero blocking failure modes, zero issues, advisory notes only.**
