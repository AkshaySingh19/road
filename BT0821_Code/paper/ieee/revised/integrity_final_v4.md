# Stage 4.5 FINAL INTEGRITY REPORT — v4 (post re-review)

- **Mode:** Final Verification, READ-ONLY. Only this report and derived deliverable manifests were written; the manuscript, bibliography, results and review artifacts were not modified.
- **Date:** 2026-11-30
- **Subject:** `paper/ieee/revised/paper_v4_ieee.md`, `paper_v4.docx`, `paper_v4.pdf`, `paper_v3.bib`
- **Comparison base:** v1 (`paper/final/paper.md`), v3 (`paper_v3_source.md`), and released CSV artifacts in `results/`, `results_pair/`
- **Checks executed:** `final_integrity_v4.py`; raw output in `final_integrity_v4_output.txt`
- **Prior gate:** Stage 3′ verification = Major Revision (manual derivation under closed B1–B6 rules; contract checker unavailable in this install). Its four residuals were patched into v4 and are re-verified here.

**Overall verdict: PASS — 4/4 checks PASS, zero blocking failure modes.** Advisory notes are non-gating. No number, citation, claim bound or derived output failed verification.

---

## 1. Manuscript info

| Field | Value |
|---|---|
| Title | Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control |
| Author / date | Avi, Harshita Singh / November 2026 |
| Version | v4 — IEEE style (Times New Roman; title 16 pt, section headings 14 pt, body 12 pt) |
| Structure | Abstract; §I–§VIII; Tables A–F and 1–3; 17 numbered references |
| v4 markdown hash | `794bc49b636a23ab…` |
| DOCX hash | `56f1fb55f947e2f1…` |
| PDF hash | `93f27b2c1519c4ea…` (22 pages, Word 2024 producer) |
| Bibliography hash | `7aa6998e73c60dae…` (17 entries) |

## 2. Check 1 — Numbers / tables / figures: PASS

- Table 1: all 20 waiting-time cells match `results/tables/means.csv` to 2 dp (zero mismatches).
- Table C: 12 rows present (8 original + 4 high-demand). Every reduction, raw p and 16-comparison adjusted p recomputes from `results/eval.csv` and `results/tables/welch_tests.csv`; the high-demand actuated row is 26.29 s, raw p=0.0008, adjusted p=0.0126.
- Table F: all four two-signal quantities match `results_pair/coordination.csv`.
- Both referenced figures exist (`results/figures/ablations.png`, `results_pair/phase_timeline.png`) and were read during Phase 0.
- No fabricated or unreconciled numeric value found; all newly added numbers were derived by `reanalyze.py` from released CSVs.

## 3. Check 2 — Citations: PASS

- 17 BibTeX entries; 17 sequential numeric references `[1]`–`[17]`; zero unresolved `@key` tokens; both Round-2 additions (`colight2019`, `fang2024fairness`) resolve.
- Bibliographic details for the two additions come from the project's own `paper/deep_research_report.md` reference list; no live external lookup was possible in this environment. This is disclosed as an advisory, not treated as an independently verified record.
- All 15 original entries carry forward from the earlier gate's verification.

## 4. Check 3 — Claim bounds: PASS

Required bounds verified present: novelty disclaimer, no uniform superiority, no causal coordination mechanism, censoring/completion uncertainty, lane-balance renaming, Max Pressure proxy qualification, motor-vehicle-only scope.
Verified absent: "reaches conventional significance", "no corrected primary comparison is significant", "16-dim", dangling "Eq. 4", "Algorithm is identical", "for scale checks".
No new claim exceeds the released evidence; pending experiments remain described as pending in §7/§8 and in the response letter.

## 5. Check 4 — Output consistency: PASS

- DOCX carries the 16/14/12 Times New Roman style rule, all 17 references, and the four high-demand Table C rows.
- PDF was exported from that DOCX with Word 2024 (producer metadata verified); 22 pages.
- IEEE markdown, DOCX and PDF were generated from the same v4 source in one build.

## 6. AI research failure-mode checklist (7/7 re-run)

| Mode | Outcome | Basis |
|---|---|---|
| 1 Implementation bug passing self-review | CLEAR (bounded) | U-1 evidence and 3/3 targeted component tests from the earlier gate stand; no code or result file changed in v4. No full static audit was run. |
| 2 Hallucinated citation | CLEAR (bounded) | 17/17 keys resolve; two new entries sourced from the project's verified research report, with the no-live-lookup limitation disclosed above. |
| 3 Hallucinated experimental result | CLEAR | Every v4 number recomputed or carried forward from released artifacts. |
| 4 Shortcut reliance | CLEAR | No causal coordination or delay-benefit claim; A4 and censoring caveats retained. |
| 5 Bug reframed as insight | CLEAR | No surprise/novelty language; contrary ablations reported openly. |
| 6 Methodology fabrication | CLEAR | No new method claims; code-facing numbers unchanged from the earlier gate. |
| 7 Frame-lock | CLEAR | Bounded integration framing; hybrid and full protocol left as future work. |

No mode blocks.

## 7. Advisory notes (non-gating)

1. **Editorial risk unchanged:** the Stage 3′ decision is still Major Revision; the data-dependent must-fix items (≥2 training seeds per ablation, completion/censoring counts, latency/loss robustness, matched IDQN, queue-count Max Pressure, weight sweep, per-km emissions, hybrid) remain disclosed as pending, not performed.
2. **Contract checker unavailable:** the Stage 3′ decision was a manual derivation under closed rules; `scripts/check_re_review_synthesis.py` was not installed.
3. **PDF layout:** pagination and visual placement of tables were not rendered/inspected; only text and producer metadata were checked.
4. **Citation verification:** no live web lookup for the two new references in this environment.
5. **Coverage:** no `claim-registry/1.0`, evidence passport or figure-table trace was supplied; these checks are coverage-bounded factual checks, not a certificate of absolute correctness.

## 8. Final recommendation

**GO — proceed to Stage 5 FINALIZE for the IEEE v4 package, with the advisory notes attached.** All four mandated checks pass; the four Stage 3′ residuals are verified fixed; no blocking failure mode remains. The disclosed experimental gaps are editorial acceptance risks, not integrity defects.
