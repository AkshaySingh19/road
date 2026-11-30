# Verification Review Report — Stage 3′ (Round 2)

## Judge Record (#539)

- **Verification judge**: session model family (same family that drove the revision)
- **Round-1 panel provenance**: `[ARTIFACT-UNAVAILABLE]` — no `review-panel-provenance/1.0` artifact was built in this install (no `scripts/` directory). All six axes recorded as `unknown`; no independence claim is made.
- **Blind cross-model pass**: `not_configured`
- **Pre-committed criteria**: `89291ffbeab2ef09` — `review/re_review/precommitments.md` (manual markdown form; schema validator unavailable)
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md` § Phase 1 / Phase 2A / Phase 2B / Decision Derivation; no-contract manual derivation
- **Reviewer configuration**: `round1_cards_reused` — frozen cards from `review/cards.md`; `field_analyst_agent` not re-run
- **Routing**: `card_mapped` for persona labelling; this is a routing label, not independent judgement (one verifier call was used because the three-call contract harness is unavailable)
- **Apply-report chain**: `not_run_no_reports` — no patch 1.1 / apply-report 1.3 artifacts were produced for this revision
- **Evidence seen by the judge**: original manuscript (SHA `8aa7c5367cf0fa96`), revised manuscript (SHA `703444bdd6b7f953`), frozen Round-1 cards, Round-1 decision package (SHA `cb42ef3f44704bc5`), pre-committed criteria. Response letter (SHA `dd8fbf65262204fb`) was withheld in Phase 2A and revealed only in Phase 2B.
- **Judging budget**: one Phase 2A subagent pass plus one Phase 2B integration pass in the main session
- **Author-adjudication sidecar**: absent. The response letter was used only as claim evidence, never as an author-triage input.

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

## Decision

**Major Revision** — derived by rule B4 (two must_fix items are PARTIALLY_ADDRESSED with `residual_obligation_class: must_fix`).

## Revision Response Checklist

### must_fix — Required Revisions

| Transport ref | Original requirement (abridged) | Author's claim (Phase 2B) | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality assessment |
|---|---|---|---|---|---|---|---|
| R1 | Adjusted p alongside every headline percentage in Abstract and §6.1 | Claims all headline percentages carry raw and adjusted p in both surfaces | PARTIALLY_ADDRESSED | Abstract, §6.1 | PARTIAL | not_configured | 18.0% surge-vs-Webster headline still shows raw p=0.2862 only; adjusted p=1.000 is in Table C but not co-located. Residual obligation: must_fix. |
| R2 | Consistent exploratory framing of ablation p=0.017 | Claims wording removed across all four surfaces | FULLY_ADDRESSED | Abstract, §6.2, §7, §8 | YES | not_configured | All four surfaces now call it exploratory / non-confirmatory. |
| R3 | Coordination claim restricted to observed metrics; no causal mechanism; A4 foregrounded | Claims all three elements present | FULLY_ADDRESSED | Abstract, §1, §7, §8 | YES | not_configured | All three elements are present; A4's contrary direction is qualitative in §8 rather than numeric, which does not break the committed pattern. |
| R4 | Unit, both families, df, LOO, no confirmatory language | Claims all four elements reported | FULLY_ADDRESSED | §5.3, Table C, Abstract, §6.1, §8 | YES | not_configured | 8- and 16-column adjustments, df 2.08–3.91 and LOO ranges are in Table C; descriptive language is consistent. One new reporting defect is recorded below as a separate issue. |
| R5 | Censoring counts or explicit qualification of delay claims | Claims claims qualified in §7 and §8 | FULLY_ADDRESSED | §7, §8 | YES | not_configured | Both surfaces state a completion-rate explanation cannot be excluded; no robustness claim was added. |
| R6 | Max Pressure proxy calibrated or qualified wherever conclusions are drawn | Claims §2.1, §5.2 and §6.1 qualified | PARTIALLY_ADDRESSED | §2.1, §5.2, §6.1 | PARTIAL | not_configured | Committed pattern also named §6.2; that section contains no proxy qualification. The author did not claim §6.2 was fixed. Residual obligation: must_fix. Scope note below. |
| R7 | Reward and observation sources mapped; unmeasurable terms flagged | Claims Table A extended and stops term flagged | FULLY_ADDRESSED | Table A, §3.2, §3.4 | YES | not_configured | Reward rows added; stops term labelled simulator state with unresolved deployment source; detector proxy marked unvalidated. |
| R8 | Robustness sweep OR explicit statement that neighbour value is unknown under impairment | Claims no-sweep statement added | FULLY_ADDRESSED | §3.2, §7 | YES | not_configured | Both statements present; no robustness claim was added. |
| R9 | Fairness not presented as equity; scope narrowed; no-equity-claim | Claims all three elements present | FULLY_ADDRESSED | §3.1, §3.4, §7, §8 | YES | not_configured | Lane-balance renaming, motor-vehicle-only wording and explicit no-equity-claim are present. Abstract opening still says "lane-level fairness" but makes no equity claim. |
| R10 | Matched comparator OR no causal attribution of IDQN gap | Claims gap called descriptive | FULLY_ADDRESSED | §4.3, §6.1, §8 | YES | not_configured | Differences in observation, penalty, sharing and tuning are enumerated; gap is descriptive with no causal attribution. |

### should_fix — Suggested Revisions

| Transport ref | Author's claim | Response Status | Verified? | Quality assessment |
|---|---|---|---|---|
| S1 | Nearest composite-reward/graph work added | FULLY_ADDRESSED | YES | CoLight and fairness-aware MARL added with reference entries and placed in gap categories. Bibliographic accuracy was not externally re-checked in this round. |
| S2 | Composition called untested configuration | FULLY_ADDRESSED | YES | Explicit "not a validated optimum" statement present. |
| S3 | CI/effect convention standardised | FULLY_ADDRESSED | YES | Table C uses ddof=1 CIs, dual effect sizes, df and LOO; instability flagged. |
| S4 | Corridor travel time left pending | NOT_ADDRESSED | NO | §5.3 still lists corridor travel time as recorded, with no result and no unresolved marker. An acknowledgment in the response letter does not satisfy the manuscript-side criterion. |
| S5 | Existing no-data emissions disclosure retained | FULLY_ADDRESSED | YES | Disclosure retained; no emissions-efficiency claim added. |
| S6 | Hybrid retained as untested future work | FULLY_ADDRESSED | YES | §7 and §8 make no performance claim. |
| S7 | Aggregated copyedit partly done | PARTIALLY_ADDRESSED | PARTIAL | Smoke-test relabel and NumPy softening done; figure captions, digest placement and reference formatting unchanged. Residual obligation: consider. |

**should_fix_addressed_rate** = 6/7 = 85.7% (FULLY: S1, S2, S3, S5, S6; PARTIALLY: S7; NOT: S4). Threshold ≥80% met.

## New Issues (frozen at `[EVIDENCE-COMMITTED]`)

1. **Regression — 16-comparison significance claim not supported by Table C** (severity: minor-to-moderate; confidence: high)
   - **Description**: §5.3, §6.1 and §8 assert that under the outcome-independent 16-comparison family the only significant result is high demand versus actuated control (adjusted p = 0.0126) and that "both adjustments are reported in Table C". Table C contains only the eight medium/surge rows and does not contain the 0.0126 value; §7's inferential-limitations paragraph discusses only the eight-family result.
   - **Typed anchor**: `text: §5.3 — "Both adjustments are reported in Table C."`; `table: Table C — eight medium/surge rows only, no high-demand row containing 0.0126`
   - **Attribution**: `regression` — both the 16-family minimum claim and the "reported in Table C" assertion are new in the revision; the original had only the eight-family table.
   - **Nearest roadmap item / non-match**: R4 required reporting both families; the committed R4 pattern is satisfied in §5.3/Table C for the eight tabulated rows. The defect is an internal completeness failure of a newly asserted number, not a failure of the committed R4 pattern.
   - **Decision effect**: none under B3 because the attributed severity is minor-to-moderate, not major or critical.

## Decision Derivation (closed rules, manual)

| Step | Rule | Result |
|---|---|---|
| G0 | Manifest complete / hash-bound | `[DEGRADED]` — input manifest 1.1 and checker unavailable in this install; no sidecar or evidence bundle. Recorded, not silently treated as pass. |
| G1 | Silent verdict change | None: no Phase 2B verdict differs from its Phase 2A value; adjustment ledger is empty. |
| G2 | Pending user-input state | None (no dissents, no pending escalation, no divergences). |
| B1 | Critical MADE_WORSE or critical regression | No. |
| B2 | ≥50% must_fix NOT_ADDRESSED / MADE_WORSE | No (0/10). |
| B3 | Any must_fix NOT/MADE_WORSE/CANNOT_VERIFY, or major regression new issue | No (new issue is minor-to-moderate). |
| B4 | Any PARTIALLY_ADDRESSED with `residual_obligation_class: must_fix` | **Fires** — R1 and R6 → **Major Revision**. |
| B5 | Minor-floor conditions | Not reached (B4 first). |
| B6 | Accept | Not reached. |

**Decision state: Major Revision.** No escalation floors, no `reject_recommended` flag. Stage 3′ output domain contains no Reject.

## Adjustment Ledger

Empty. Phase 2B read the response letter and found no author pointer that located manuscript evidence satisfying a partially-committed criterion:
- R1: the letter claims all surfaces are updated, but the 18.0% Webster headline in both committed surfaces still carries raw p only. No upgrade.
- R6: the letter does not claim §6.2 was fixed; the committed §6.2 surface therefore remains unmet. No upgrade.
- S4: the letter acknowledges the item as pending; an acknowledgment is not a manuscript-side fix. No upgrade.

**Scope note (not an adjustment):** the committed R6 surface list included §6.2, which was derived from the synthesizer's precommitment rather than from the Round-1 roadmap wording ("before drawing conclusions against Max Pressure", which occur in §6.1). Correcting that over-specification now would change the yardstick after evidence exposure, so it is recorded as a note for the next round and does not alter this round's verdict.

## Commitment Ledger

Not applicable: no revision-coach Step 3.5 commitment objects were produced, so no per-commitment fulfillment verification was possible.

## Checker and artifact availability

`scripts/check_re_review_synthesis.py`, the revision-roadmap/1.1 machine core, the author-adjudication sidecar, the revision-evidence bundle, the input manifest and the patch/apply-report chain are **not present in this install**. The decision above is therefore a **manual derivation under the protocol's closed B1–B6 rules**, not a checker-certified Stage 3′ outcome. It is fail-visible: every missing artifact is named here rather than assumed present.

## Next step

Because the decision is Major Revision, the protocol activates residual coaching (gap analysis, root-cause diagnosis, trade-off decisions, action plan; maximum five dialogue rounds). The author may say "just fix it" to skip coaching. Two must-fix residuals (R1, R6), one should-fix residual (S4) and one regression new issue (16-family claim) remain.
