# Academic Integrity Verification Report — Stage 2.5 RE-VERIFICATION (Round 2)

## Verification Mode
Initial Verification (Mode 1), fresh from-scratch Stage 2.5 re-verification, round 2. Run by `integrity_verification_agent` as a subagent. Execution date: 2026-11-30. Dispatch: `ars-bt0821-20261130` (`paper/pipeline/state.json`, stage 2.5 in progress; `experiment_intake: experiments_declared`).

**Independence of this round:** no round-1 conclusion was carried forward. The registered reference population was re-enumerated from the current `references.bib`, every reference was re-verified against primary sources, all citation instances were re-read against source text, all numeric surfaces were recomputed from raw CSVs, and the AI-failure checklist was re-run. The round-1 report (`paper/pipeline/integrity_stage2_5.md`) was read as **untrusted context only** and used solely to enumerate the eight correction classes to test independently.

## Manuscript / Artifacts Under Check
- **Source**: `BT0821_Code/paper/draft_filled.md` (English; 219 lines; abstract line 13 read in full via shell because the reader truncates at 2000 chars)
- **Bibliography**: `BT0821_Code/paper/references.bib` — **13 registered `@` entries** (dispatch brief said 12; the actual population of 13 is the denominator)
- **PDF**: `paper/draft.pdf` — not opened (authoritative text source is the Markdown draft); layout/pagination not checked
- **Data**: `results/eval.csv`, `results/train.csv`, `results/tables/means.csv`, `results/tables/welch_tests.csv`, `results/summary.md`, `results_pair/coordination.csv`, `results_pair/timeline_*.csv`, `results_pair/train.csv`, weight `.npz` files, `config.py`, `train.py`, `coordination_demo.py`
- **Context (untrusted, checklist only)**: `paper/pipeline/state.json`, `paper/review/phase2_editorial_package.md`, `paper/review/revision_response.md`, `paper/deep_research_report.md`

## Verdict
**FAIL**

Reason: one **SERIOUS** bibliographic author-list defect newly found in a previously "VERIFIED" reference (`lopez2018microscopic` — 6 of 10 author names wrong, confirmed against DLR and Crossref), one **MEDIUM** misdescription of the statistical sample unit in §7 (Welch tests actually use n=3 evaluation seeds per group, not "training seeds multiplied by evaluation seeds"), one **MINOR** citation-context imprecision in §2.2, and a **blocking** AI-failure outcome: Mode 1 remains INSUFFICIENT EVIDENCE (documented fix verified in code and artifacts, but no run logs / independent re-execution / full code audit) and Mode 2 is SUSPECTED (wrong-author reference). All eight author correction classes were independently tested and are confirmed applied; the FAIL rests on findings **outside** the round-1 list.

## Coverage / Denominators

| Category | Denominator | Checked | Coverage | Result |
|---|---|---|---|---|
| Reference existence (Phase A1) | 13 registered entries | 13 | 100% | 13 VERIFIED, 0 NOT_FOUND, 0 MISMATCH |
| Bibliographic accuracy (A2) | 13 registered entries | 13 (field-by-field) | 100% | 12 clean; 1 SERIOUS author error (`lopez2018microscopic`) |
| Ghost citations (A3) | 13 entries / 18 in-text tokens | 13 / 18 | 100% | 0 orphan, 0 dangling `@` keys, 0 dangling internal pointers |
| Citation context (Phase B) | 18 in-text citation instances (13 distinct keys) | 18 (13 keys) | 100% (requirement ≥30%) | 17 accurate, 1 MINOR deviation |
| Numeric/data surfaces (Phase C) | §6.1–6.3 + Tables 1–3 + abstract + protocol/demo numbers | all | 100% | Every numeric claim reconciles; 1 methodology-description defect (§7 sample unit) |
| Internal consistency (C2) | abstract ↔ §6 ↔ §7 ↔ §8 | all | 100% | Numbers consistent; 1 advisory sign-convention note; 1 MEDIUM description defect |
| Originality (Phase D) | ~34 body paragraphs / abstract | 5 characteristic sentences | ~15% (below ≥30% requirement — tool limit; see Not Checked) | 0 CLOSE_MATCH, 0 VERBATIM among checked |
| Claim surface (Phase E, bounded manual; no registry supplied) | 14 decision-bearing claims identified | 14 | 100% of identified set; E1-COVERAGE-UNRESOLVED | 2 contradicted/descriptively wrong, 12 anchored |
| AI-research failure modes | 7 | 7 | 100% | 2 SUSPECTED (1 flag-only), 1 INSUFFICIENT EVIDENCE, 4 CLEAR |

---

## Verification of the Eight Author Correction Classes (independent re-test)

| # | Author's stated correction | Independent finding |
|---|---|---|
| 1 | `chen2020thousand` → 8 authors ending Zhenhui Li | **CONFIRMED** — AAAI proceedings page lists Chacha Chen, Hua Wei, Nan Xu, Guanjie Zheng, Ming Yang, Yuanhao Xiong, Kai Xu, Zhenhui Li; DOI 10.1609/aaai.v34i04.5744 |
| 2 | `kolat2023cooperative` → Kolat, Kővári, Bécsi, Aradi | **CONFIRMED** — Crossref 10.3390/su15043479 lists Máté Kolat, Bálint Kővári, Tamás Bécsi, Szilárd Aradi |
| 3 | `zhang2022expression` → 6 authors, pages 26645–26654 | **CONFIRMED** — PMLR v162 record lists Liang Zhang, Qiang Wu, Jun Shen, Linyuan Lü, Bo Du, Jianqing Wu; 162:26645–26654 |
| 4 | `wiering2000` → `@inproceedings` | **CONFIRMED** — DSpace Utrecht record: ICML'2000, pp. 1151–1158; entry type now correct |
| 5 | `eltantawy2013` title restored | **CONFIRMED** — Crossref 10.1109/tits.2013.2255286 matches the full restored title, 14(3), 1140–1150 |
| 6 | `deeprlrepo` de-doubled-braced author + access note | **CONFIRMED** — `author = {Chu, Tianshu and others}` valid BibTeX (`others` → et al.); `note = {Accessed 30 November 2026}` present; repo exists |
| 7 | §2.2 "first" removed; §2.3 MA2C reward; §6.2 λ=0 direction + caveats; abstract softened | **CONFIRMED** — §2.2 now says "We do not claim priority"; §2.3 says "spatially discounted neighbour/global reward (Chu et al., Eq. 9)" — matches Chu Eq. 9 (α=0.75) in full text; §6.2 "reduces ... 1.0% (46.30 vs 46.78)" matches `means.csv`/`welch_tests.csv`; A1 p=0.059 / A3 p=0.244 caveats present in §6.2, abstract, §7, §8 |
| 8 | Table 2 "Webster fixed-time"; §6.1 per-metric best caveat; "parameter count" wording; inlined report material; Algorithm 1; "included with the project deliverables" | **CONFIRMED** — Table 2 row relabelled; §6.1 names Max Pressure (travel/throughput) and IDQN (spillback) as per-metric best and states secondary metrics untested; §1/§8 say "parameter count"; no "project report" occurrences remain; Algorithm 1 block present at §4.2 lines 118–132; abstract claim softened |

---

## Phase A: Reference Verification Results

**A0 (Semantic Scholar batch)** not run — no S2 API tooling in this dispatch; treated as `API_UNAVAILABLE`, proceeded to A1/A2 for all 13. **WebSearch tool returned zero results for every query in this environment** (tested with 8 distinct queries, including a generic one); verification was therefore performed by direct fetch of Level-1 authoritative pages (Crossref API, AAAI, PMLR, DSpace Utrecht, DLR elib, GitHub, ar5iv). This substitution is disclosed here and in the disclaimer; it is not a "difficult to verify" verdict. No gray-zone category was used.

| Key | Query / lookup used | Primary-source URL | Fields confirmed (A2) | A1 verdict | A2 result |
|---|---|---|---|---|---|
| `webster1958` | Webster Traffic Signal Settings 1958 Road Research Technical Paper 39 | https://api.crossref.org/works/10.1057/jors.1958.36 ; Crossref-registered citations in 10.1109/itsc.2012.6338707 and 10.1109/tits.2013.2255286 | F. V. Webster; title; 1958; Road Research Laboratory, DSIR; Technical Paper No. 39 ✓ | VERIFIED | clean |
| `varaiya2013` | Varaiya Max pressure control 2013 TR-C 36 | https://api.crossref.org/works/10.1016/j.trc.2013.08.014 | Pravin Varaiya; title; TR-C 36, 177–195, 2013 ✓ | VERIFIED | clean |
| `wiering2000` | Wiering multi-agent RL traffic light control ICML 2000 | https://dspace.library.uu.nl/handle/1874/20827 | M. A. Wiering; ICML'2000; pp. 1151–1158; `@inproceedings` correct ✓ | VERIFIED | clean |
| `eltantawy2013` | El-Tantawy MARLIN-ATSC DOI lookup | https://api.crossref.org/works/10.1109/tits.2013.2255286 | El-Tantawy, Abdulhai, Abdelgawad; full restored title; TITS 14(3), 1140–1150, 2013 ✓ | VERIFIED | clean |
| `mnih2015` | Mnih Nature 518 DOI lookup | https://api.crossref.org/works/10.1038/nature14236 | Mnih et al. (`and others` acceptable); Nature 518(7540), 529–533, 2015 ✓ | VERIFIED | clean (context caveat → B1) |
| `vanhasselt2016` | Van Hasselt Double Q-learning AAAI 2016 | https://api.crossref.org/works/10.1609/aaai.v30i1.10295 | Van Hasselt, Guez, Silver; AAAI-16; pp. 2094–2100 ✓ | VERIFIED | clean |
| `tan1993` | Tan Independent vs Cooperative Agents 1993 | https://api.crossref.org/works/10.1016/b978-1-55860-307-3.50049-6 | Ming Tan; ICML 1993 (Machine Learning Proceedings 1993); pp. 330–337 ✓ | VERIFIED | clean |
| `chu2020multi` | Chu TITS 21 DOI lookup | https://api.crossref.org/works/10.1109/TITS.2019.2901791 | Chu, Wang, Codecà, Li; TITS 21(3), 1086–1095, 2020 ✓ | VERIFIED | clean |
| `chen2020thousand` | Thousand Lights AAAI-20 authors | https://aaai.org/papers/03414-toward-a-thousand-lights-decentralized-deep-reinforcement-learning-for-large-scale-traffic-signal-control | 8 authors ending Zhenhui Li; title/venue/year; DOI 10.1609/aaai.v34i04.5744 ✓ | VERIFIED | clean |
| `zhang2022expression` | PMLR v162 record | https://proceedings.mlr.press/v162/zhang22ah.html | Zhang, Wu, Shen, Lü, Du, Wu; PMLR 162:26645–26654, 2022 ✓ | VERIFIED | clean |
| `kolat2023cooperative` | Crossref DOI 10.3390/su15043479 | https://api.crossref.org/works/10.3390/su15043479 | Kolat, Kővári, Bécsi, Aradi; Sustainability 15(4), 3479, 2023 ✓ | VERIFIED | clean |
| `lopez2018microscopic` | SUMO paper DLR elib + Crossref DOI | https://elib.dlr.de/127994/ ; https://api.crossref.org/works/10.1109/ITSC.2018.8569938 | Title/venue/year/pages/DOI ✓; **author list wrong in 6 of 10 names** (see IL-SERIOUS-1) | VERIFIED | **SERIOUS** |
| `deeprlrepo` | GitHub repo lookup | https://github.com/cts198859/deeprl_signal_control | Repo exists; implements IQL/IA2C/MA2C; attributed to Chu; single-braced author + access note ✓ | VERIFIED | clean |

**Five-type hallucination scan (from-scratch):**
- **TF (total fabrication)**: none — all 13 keys resolve to real records.
- **PAC (plausible-author attribution)**: **present** in `lopez2018microscopic` (wrong given names conflated across real SUMO authors; non-existent "Rummelsdorf, Jörn"), now the only author-set defect; the round-1 PAC cases (`kolat`, `zhang`) are resolved.
- **IH (incomplete details)**: none gating. `deeprlrepo` has no DOI (not applicable to a repository); `chen2020thousand` has no DOI field in the bib (the bibliography contains no DOI fields at all), not gating.
- **PH (mashup)**: none detected this round — the round-1 `chen2020thousand` mashup is resolved.
- **SH (subtle distortion)**: `lopez2018microscopic` author-name distortions; `chen2020thousand` title case ("a" vs "A") — trivial, not gating.
- **DOI misdirection**: none — no DOI fields are present in `references.bib`, and no fabricated DOI was found.

**Ghost-citation check (A3):** all 13 bib entries are cited; all 18 in-text `@` tokens resolve to an entry. 0 orphan, 0 dangling. The round-1 dangling "Algorithm 1" pointer is resolved (block at §4.2 lines 118–132), and no "project report" / "Eq. (2) in the project report" strings remain (grep confirmed single match: "Algorithm 1 summarises one training episode:").

---

## Phase B: Citation Context Verification Results

18 of 18 in-text citation instances (13 distinct keys) checked against the cited version's text/metadata (requirement ≥30%; 100% achieved).

| Location | Key(s) | Manuscript claim | Source support |
|---|---|---|---|
| §1 l.21 | `mnih2015`, `eltantawy2013` | RL applied to single intersections | SUPPORTED (both RL-for-signals; El-Tantawy is network-level but RL control) |
| §1 l.21 | `chu2020multi`, `chen2020thousand` | MARL used for signal networks | SUPPORTED (both MARL signal-control papers) |
| §2.1 l.36 | `webster1958` | Webster cycle formula, canonical fixed-time benchmark | SUPPORTED |
| §2.1 l.36 | `varaiya2013` | Max Pressure selects largest upstream−downstream difference | SUPPORTED with pre-existing MINOR imprecision ("occupancy" is the manuscript's implementation variable; Varaiya uses counts × turn ratios × saturation flow). Not gating, unchanged from round 1 |
| §2.2 l.40 | `wiering2000`, `eltantawy2013` | Early RL used tabular/linear-approximation Q-learning, incl. multi-agent | SUPPORTED for early multi-agent RL-for-signals; broad function-approximation characterisation plausible but not verbatim in fetched abstracts — MINOR imprecision, not gating |
| §2.2 l.40 | `mnih2015` | "Deep Q-learning for signal control followed later, adapting architectures such as DQN to lane-level occupancy and queue representations" | **MINOR DEVIATION** — Mnih 2015 is an Atari DQN paper; it supports "DQN" as an architecture but not the traffic-signal adaptation clause (see IL-MINOR-1) |
| §2.2 l.40 | `vanhasselt2016` | Double DQN decouples action selection from evaluation | SUPPORTED (AAAI abstract: overestimation reduced by Double Q-learning adaptation) |
| §2.3 l.44 | `tan1993` | IQL: each agent learns its own value function treating others as environment | SUPPORTED |
| §2.3 l.44 | `chu2020multi` | MA2C fingerprint + "spatially discounted neighbour/global reward (Chu et al., Eq. 9)"; Monaco/5×5 beat greedy | SUPPORTED — ar5iv full text Eq. 9: r̃_{t,i}=Σ_d Σ_{j:dist=d} α^d r_{t,j}, α=0.75; Eq. 8 fingerprints; Table I / Figs. 5–6 ✓ |
| §2.3 l.44 | `deeprlrepo` | public `deeprl_signal_control` repo | SUPPORTED (repo exists; footnote 2 of Chu paper) |
| §2.3 l.44 | `chen2020thousand` | MPLight pressure-based parameter-shared agent, city-scale deployment | SUPPORTED (AAAI abstract: 2,510-light Manhattan) |
| §2.3 l.44 | `zhang2022expression` | state enriched with pressure/demand features | SUPPORTED (PMLR abstract: ATS with pressure and demand) |
| §2.3 l.44 | `kolat2023cooperative` | adds cooperative objectives | SUPPORTED (MDPI/Crossref abstract: novel reward, multi-agent deep Q-learning) |
| §5.1 l.140 | `lopez2018microscopic` | SUMO tool citation | SUPPORTED for content; metadata author defect → Phase A issue |
| §5.2 l.148 | `varaiya2013` | Max Pressure by incoming/outgoing lane occupancies | SUPPORTED with same occupancy caveat as §2.1 |
| §2.3 gap l.46 | — | "limited or no explicit fairness and spillback terms" | SUPPORTED within enumerated set only; PressLight and Li et al. (2020) fairness work remain uncited → ADV-E5-1 |
| §1 / §2.3 / §5.2 | mixed | SUMO/MARL background | SUPPORTED |

**Citation format:** pandoc `@key` syntax internally consistent; no journal style declared; no gating issue.

---

## Phase C: Statistical / Data Verification Results

All recomputations were performed from raw `results/eval.csv` with Python 3.10 + SciPy, independently of the published summary tables. Script output retained in the audit trail (temporary analysis script written outside the project tree).

### C1/C2 — numeric claims, §6.1–§6.3, Tables 1–3, abstract, protocol

| # | Location & claim | Manuscript | Recomputed from artifacts | Status |
|---|---|---|---|---|
| 1 | Table 1, all 5 controllers × 4 scenarios (20 waiting-time cells, plus other metrics) | e.g. proposed 31.83/46.78/79.16/61.57 | `means.csv`: 31.828/46.782/79.156/61.565; **all 320 cells in means.csv reconcile to eval.csv** to stated precision | PASS |
| 2 | §6.1 medium vs actuated "28.8% (p=0.0079)" | 28.8%, 0.0079 | welch: 28.8108%, p=0.00792847 | PASS |
| 3 | §6.1 medium vs IDQN "16.2% (p=0.025)" | 16.2%, 0.025 | 16.1771%, p=0.0245182 | PASS |
| 4 | §6.1 medium vs Webster 1.5%/p=0.88; vs MP 2.5%/p=0.69 | as stated | 1.5172%/0.88480; 2.5118%/0.69252 | PASS |
| 5 | §6.1 surge vs actuated 34.8%/p=0.024; vs Webster 18.0%/p=0.29 | as stated | 34.7730%/0.0243287; 18.0068%/0.286218 | PASS |
| 6 | §6.1 low: MP best 28.62 vs proposed 31.83 | as stated | 28.623 / 31.828 | PASS |
| 7 | §6.1 high: Webster 78.76, A4 70.91, IDQN 76.88 ≥ proposed 79.16 | as stated | 78.763 / 70.905 / 76.882 / 79.156 | PASS |
| 8 | §6.1 significance set (actuated at medium/high/surge; IDQN at medium) | as stated | medium act 0.0079, high act 0.000786, surge act 0.0243, medium idqn 0.0245; all <0.05 | PASS |
| 9 | Abstract percentages 28.8/16.2/34.8/18.0 and p=0.29 caveat | as stated | Recomputed 28.81/16.18/34.77/18.01; p=0.2862 → 0.29 | PASS |
| 10 | §6.2 medium ablations A1 33.1%, A3 21.7%, A2 11.5% | as stated | 33.128%, 21.722%, 11.509% | PASS |
| 11 | §6.2 A1 p=0.059, A3 p=0.244, A2 p=0.017; "only spillback significant" | as stated | 0.058808, 0.244031, 0.016875 | PASS |
| 12 | §6.2 λ=0 "reduces ... 1.0% (46.30 vs 46.78)" | −1.0% | A4 medium 46.304 vs proposed 46.782 = −1.02%; welch improvement −1.033%, p=0.915 | PASS (direction fix confirmed) |
| 13 | §6.2 A5 pooled 53.69 vs 54.83; medium 50.01 vs 46.78 | as stated | 53.691/54.833; 50.013/46.782 | PASS |
| 14 | Table 3 pooled (12 seeds/model): 54.83/67.55/59.10/59.20/53.55/53.69; 0.0/+23.2/+7.8/+8.0/−2.3/−2.1% | as stated | 54.833/67.551/59.097/59.203/53.551/53.691; +23.19/+7.78/+7.97/−2.34/−2.08% (rounding: +8.0 vs recomputed +7.97 rounds to 8.0) | PASS |
| 15 | Table 2 row "Webster fixed-time": 151.45/5.34/986.67/5.01/297.10/0.32/8.89 (queue 5.36 Proposed) | as stated | Every value equals `means.csv` medium Webster / proposed rows | PASS (label fix confirmed) |
| 16 | §6.1 Table 2 prose: MP travel 155.25 and throughput 959 better than Webster; IDQN spillback 0.25; secondary metrics untested | as stated | 155.255, 959.0, 0.247; `welch_tests.csv` contains only waiting-time tests | PASS |
| 17 | §6.3 demo: 34.82/32.92 s; 516/503; 0.00/0.15; 8.62/9.80; 12.0% | as stated | `coordination.csv`: 34.8236/32.9165; 516/503; 0.0/0.14679; 8.62343/9.80058; reduction 12.011% | PASS |
| 18 | Resume-overwrite fix + hash + steps | SHA 33CA…81A5; 1,342 steps | `Get-FileHash`-equivalent SHA-256 of current `coordination.csv` = `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`; both `results_pair/weights/*.npz` store `steps=1342`; `train.py` lines 161–168 write weights only when `newly_trained > 0` or no file exists | PASS (fix present and artifacts stable; see Mode 1 — not assumed sufficient) |
| 19 | §5.4 protocol: 40 episodes; 2 seeds proposed/IDQN; 1/ablation; 3 eval seeds; demo 6×600 s, 60 s warm-up, seed 0/201, learn_start 100, target 50 | as stated | `train.csv`: 360 rows = 2×40 proposed + 2×40 idqn + 5×40 ablations; `eval.csv`: seeds 101/102/103, 3 per scenario/model; `results_pair/train.csv`: 6 episodes seed 0; `coordination_demo.py` lines 22,46,54–57 confirm length 600/warmup 60/seed 201/6 episodes/learn_start 100/target 50 | PASS |
| 20 | §3.4/§4.1/§5.1 protocol parameters (Δt=5, yellow 3, 10/60 s greens, 300 m links, 13.89 m/s, w=(1.0,0.5,0.25,0.5), θ=0.6, λ=0.3, lr 5e−4, γ=0.95, hidden/batch 128, buffer 50k, target 500, eps 1.0→0.05 over 60%, learn start 1000/500, 2 grad steps scaled, levels 600/900/1200, surge 900→1350 @35–60%, ratios 1:1/2:1/3:1) | as stated | `config.py` lines 11–64 confirm all values; `coordination_demo.py` confirms scaled overrides | PASS |
| 21 | §7 Welch sample unit "training seeds multiplied by evaluation seeds" | as stated | `eval.csv` has **3** rows per scenario/model; Welch recomputation used n=3 per group and reproduced every p-value exactly (e.g. medium actuated t=8.0284, df=2.467, p=0.007928) | **FAIL — IL-MEDIUM-1** |

**Internal consistency (C2):** abstract, §6, §7 and §8 numbers agree. The round-1 λ=0 direction error and Table 2 label error are gone. The §3.1 "minimise" vs §4.1 maximisation sign convention is unchanged → ADV-C2-1. The §7 sample-unit statement contradicts the data → IL-MEDIUM-1.

**C3 (figure/table caption fidelity):** no Figure Package / `figure_table_trace[]` supplied. Figure 1 (`results/figures/ablations.png`) and `results_pair/phase_timeline.png` exist; no trace entries to validate → trace-unavailable note (advisory), not a FAIL under the legacy case.

**C4 (experiment provenance & claim alignment):** `state.json` declares `experiments_declared` and artifacts, but no passport `experiment_provenance[]` block or claim manifest was supplied; `experiment_alignment_results[]` rows cannot be produced. Boundary statement (verbatim from protocol): "This check verifies disclosure and claim-to-provenance fidelity. It does not judge whether the experiment was correctly designed, run, statistically adequate, or reproducible by ARS." → ADV-C4-1 (not checked, not a clean pass).

---

## Phase D: Originality Verification Results (bounded)

| Grade | Sentence count | Proportion of checked |
|---|---|---|
| ORIGINAL (no exact-phrase match) | 5 | 100% of checked |
| COMMON_KNOWLEDGE | 0 | 0% |
| PARAPHRASE | 0 | 0% |
| CLOSE_MATCH | 0 | 0% |
| VERBATIM | 0 | 0% |

Five quoted 8–12-word fragments (abstract, §1, §2.2, §2.3, §3.4) returned no exact matches. **Coverage ~15% of ~34 body paragraphs — below the ≥30% requirement.** WebSearch tool returned zero results and the DuckDuckGo HTML fallback began serving a bot challenge after five queries; this is a tool/coverage limitation, reported under "What was NOT Checked", not a clean originality pass. D2 self-plagiarism not run (no author publication list supplied).

---

## Phase E: Claim-Surface Verification (bounded; no registry supplied)

E1/E1.1 were not run: no `claim-registry/1.0` artifact, coverage sidecar or evidence-source folder was provided. Status: **E1-COVERAGE-UNRESOLVED**; semantic extraction coverage `not_machine_detectable`. The bounded inventory below is not a registry substitute.

| ID | Decision-bearing claim | Location | Evidence anchor | Status |
|---|---|---|---|---|
| RV2-CS-1 | "Deep Q-learning for signal control followed later, adapting architectures such as DQN … [@mnih2015]" | §2.2 l.40 | Mnih 2015 = Atari DQN | MINOR context deviation → IL-MINOR-1 (priority claim itself now withdrawn) |
| RV2-CS-2 | A1/A3 "largest point-estimate" neighbours/fairness changes, caveated non-significant | §6.2, abstract, §7, §8 | A1 p=0.0588, A3 p=0.2440, A2 p=0.0169 | Anchored ✓ (round-1 defect resolved) |
| RV2-CS-3 | Surge "18.0% below Webster" with p=0.29 caveat | abstract, §6.1 | welch p=0.2862 | Anchored ✓ |
| RV2-CS-4 | "parameter count does not grow with the number of junctions" + per-step cost caveat | §1 l.27, §8 l.215 | shared network; no cost measurement | Anchored ✓ (corrected wording) |
| RV2-CS-5 | MA2C uses "spatially discounted neighbour/global reward (Eq. 9)" | §2.3 l.44 | Chu ar5iv Eq. 9, α=0.75 | Anchored ✓ |
| RV2-CS-6 | λ=0 "reduces waiting time by 1.0%" under medium | §6.2 l.190 | 46.304 < 46.782 | Anchored ✓ (direction fixed) |
| RV2-CS-7 | Proposed best at medium/surge, not uniformly best | abstract, §6.1, §7 | means.csv / welch | Anchored ✓ (honest non-uniformity) |
| RV2-CS-8 | 12.0% offset reduction, spillback eliminated in demo; waiting slightly higher | abstract, §6.3, §8 | coordination.csv + verified hash | Anchored ✓ |
| RV2-CS-9 | "only spillback comparison reaches significance" among medium ablations | §6.2, §7, §8 | welch p-values | Anchored ✓ |
| RV2-CS-10 | "complete implementation and experiment pipeline are included with the project deliverables" | abstract l.13 | source files present in project dir; no public URL | Anchored (softened); advisory only |
| RV2-CS-11 | Demand recalibration 300/500/700 → 600/900/1200 | §5.1 l.140 | `config.py` lines 51–56 comment + levels | Anchored ✓ |
| RV2-CS-12 | Welch "episode-level samples (training seeds multiplied by evaluation seeds)" | §7 l.211 | n=3 eval seeds per group | **Contradicted → IL-MEDIUM-1** |
| RV2-CS-13 | "3x3 and 1x5 networks were generated and smoke-tested" | §7 l.211 | no 3x3/1x5 network artifacts in results/ | Unverifiable → advisory |
| RV2-CS-14 | Gap "limited or no explicit fairness and spillback terms" | §2.3 l.46 | bounded to cited set; PressLight / Li et al. 2020 uncited | ADV-E5-1 (UNRESOLVED, advisory) |

---

## Advisory Rows (not issues, do not gate)

| ID | Category | Detail | Disposition |
|---|---|---|---|
| ADV-E5-1 | Novelty-claim classification (#548) | §2.3 gap wording is absolute; PressLight (Wei et al. 2019) and fairness-aware deep-RL control (Li et al. 2020) remain uncited; no documented bounded search / `last_searched_at`. Classification: **UNRESOLVED**. Recommended bounded reword: "among the methods cited above …". | Open (advisory) |
| ADV-C2-1 | Internal consistency | §3.1 "minimise" an objective built from negative rewards vs §4.1 maximisation; sign convention unstated. | Open |
| ADV-C3-1 | Figure trace unavailable | No Figure Package / trace entries for Figure 1 or phase_timeline.png; both artifacts exist. | Open |
| ADV-C4-1 | Provenance input absent | No `experiment_provenance[]` / claim manifest supplied; C4 verdict rows not produced. | Open |
| ADV-R2-1 | Artifact schema defect | `results_pair/timeline_*.csv` header declares `t_s,signal0,signal1` but data rows contain only two fields (no timestamp column), despite `revision_response.md` claiming per-signal timeline data on a 0–240 s axis. Manuscript numbers come from `coordination.csv` and are unaffected. | Open |
| ADV-R2-2 | Figure-interpretation claim | §6.3 "both controllers converge to alternating greens" and "aligns successive green starts more consistently with the 300 m / 13.89 m/s (≈21.6 s) link travel time": released timelines do show regular ~15 s phase alternation in both, but without a timestamp column the alignment claim is not quantitatively confirmable; the numeric support is the verified `offset_error_s`. PNG not re-rendered (VLM out of scope). | Open |
| ADV-R2-3 | Unverifiable scope statement | §7 "3x3 and 1x5 networks were generated and smoke-tested" — no such network artifacts in `results/` (only `grid2x2.net.xml`, `pair.net.xml`). Not decision-bearing. | Open |
| ADV-R2-4 | Evidence gap (Mode 1) | No saved run logs with exit codes/warnings, no independent re-execution of the demo, no audit of analysis/simulation code beyond the specific resume fix. | Open (blocking via Mode 1) |
| ADV-CACHE | Cache staleness (#541) | No verification-cache summaries supplied; no `ADV-CACHE` rows emitted. | N/A |
| ADV-E6 / ADV-REV | Revision-round advisories | No claim-strength-drift bundle or token-conservation sidecar supplied; no rows emitted. | N/A |

---

## Issue List (Sorted by Severity)

### SERIOUS (Must Fix)

| ID | # | Category | Location | Issue Description | Correct Information | Source |
|---|---|---|---|---|---|---|
| IL-SERIOUS-1 | 1 | Reference — author errors (Mode 2) | `references.bib` line 98 (`lopez2018microscopic`); cited §5.1 l.140 | 6 of 10 author names are wrong: "Flötteröd, Robert" (should be Yun-Pang), "Hilbrich, Melanie" (should be Robert), "Lückenberger, Leonhard" (should be Lücken, Leonhard), "Rummelsdorf, Jörn" (should be Rummel, Johannes), "Wagner, Robert" (should be Peter), "Wiessner, Eva" (should be Wießner/Wiessner, Evamarie). Two surnames and four given names are incorrect; several conflate different real SUMO authors. Title, venue, year, pages and DOI are correct, so this is an author-level A2 error, not a different publication. | Replace author list with: Alvarez Lopez, Pablo; Behrisch, Michael; Bieker-Walz, Laura; Erdmann, Jakob; Flötteröd, Yun-Pang; Hilbrich, Robert; Lücken, Leonhard; Rummel, Johannes; Wagner, Peter; Wießner, Evamarie. | https://elib.dlr.de/127994/ ; https://api.crossref.org/works/10.1109/ITSC.2018.8569938 |

### MEDIUM (Must Fix)

| ID | # | Category | Location | Issue Description | Correct Information | Source |
|---|---|---|---|---|---|---|
| IL-MEDIUM-1 | 1 | Methodology-description fidelity | §7 l.211 ( Discussion/Limitations ) | "Welch tests use episode-level samples (training seeds multiplied by evaluation seeds), which slightly overstates the independence of the observations." The actual Welch inputs are the **3 evaluation-seed rows per scenario/model** in `eval.csv`; training seeds do not enter the test. Recomputation reproduces every published p-value with n=3 per group (e.g. medium actuated t=8.0284, Welch df=2.467, p=0.007928). The described sample unit does not exist in the artifacts. | State that the test used three evaluation seeds per scenario/model as the units, and that this small n overstates independence (a stronger caveat than the current wording). Do not claim training-seed multiplication. | `results/eval.csv` (3 rows per scenario/model); `results/tables/welch_tests.csv`; independent SciPy recomputation |

### MINOR (Recommended Fix at Stage 2.5)

| ID | # | Category | Location | Issue Description | Suggestion |
|---|---|---|---|---|---|
| IL-MINOR-1 | 1 | Citation-context precision | §2.2 l.40 | The sentence "Deep Q-learning for signal control followed later, adapting architectures such as DQN to lane-level occupancy and queue representations [@mnih2015]" attaches Mnih 2015 to the traffic-signal adaptation claim. Mnih et al. (2015) is an Atari DQN paper; it supports DQN as an architecture, not the signal-control application. (The round-1 priority claim itself is correctly withdrawn.) | Bind the citation to the architecture only, e.g. "… architectures such as the DQN [@mnih2015] were later adapted to traffic-state representations", or add a traffic-signal deep-RL application reference for the adaptation clause. |

---

## AI Research Failure Mode Checklist (v3.2, mandatory/blocking)

| Mode | Outcome | Evidence | Blocks? |
|---|---|---|---|
| 1 — Implementation bug passing self-review | **INSUFFICIENT EVIDENCE** | The specific documented bug is genuinely fixed: `train.py` lines 161–168 skip weight writes on fully resumed calls (comment documents the overwrite hazard), `coordination.csv` SHA-256 matches the asserted 33CA…81A5 exactly, and both `results_pair` weight files store `steps=1342`. This resolves the *known* resume-overwrite failure but does not clear the mode: **no saved run log with exit code 0 / zero warnings was supplied, no independent re-execution of the demo was performed in this session, and no audit of the remaining analysis/simulation code was available.** Numeric outputs are arithmetically reproducible from the released CSVs, and no suspiciously round constants or identical error bars were observed. Per the dispatch instruction, the mode is **not downgraded** without the missing evidence. | **YES** (Modes 1/3/5/6 INSUFFICIENT EVIDENCE block at 2.5) |
| 2 — Hallucinated citation | **SUSPECTED** | `lopez2018microscopic` carries wrong author names (6 of 10), including two non-matching surnames and plausible-author conflations — a "wrong authors" miscitation under Mode 2. The three round-1 MISMATCH references are confirmed fixed, so this is one residual case, not a recurrence of those. | **YES** |
| 3 — Hallucinated experimental result | **CLEAR** | All 320 `means.csv` cells, all 36 Welch improvements/p-values, Table 3 pooled means/percentages, every §6.1–6.3 figure and all demo values were independently recomputed from raw CSVs and match; demo hash and step counts verified. (Fresh re-execution not performed — see Mode 1.) | no |
| 4 — Shortcut reliance | **SUSPECTED** (flag-only at Stage 2.5) | Ablations remove the authors' own components; no control removes an alternative cue (detector-noise robustness, phase-pattern confounds). Re-check at Stage 4.5. | no (Mode 4 exception at 2.5) |
| 5 — Bug reframed as novel insight | **CLEAR** (textual detection only) | No "surprisingly / unexpectedly / counterintuitively" framing tied to an anomalous result; the known bug's output was not retained as a finding. No code audit. | no |
| 6 — Methodology fabrication | **CLEAR** | Every number in §3.4/§4.1/§5.1–5.4 matches `config.py`, `train.py`, `env.py`, `dqn.py` or `coordination_demo.py` (Δt=5, yellow=3, 10/60 s, buffer 50k, batch 128, hidden 128, lr 5e−4, γ=0.95, θ=0.6, λ=0.3, 40 episodes, seeds, demo overrides). The §7 sample-unit defect is handled as IL-MEDIUM-1 rather than elevated to a Methods-section fabrication. | no |
| 7 — Frame-lock at early stage | **CLEAR** | No "in hindsight" / "we realized later" language; framing matches the executed study. Counterfactual Stage-1 review not performed. | no |

**Block condition:** Mode 1 INSUFFICIENT EVIDENCE and Mode 2 SUSPECTED both block progression past Stage 2.5 until the user acknowledges (confirm/return to Stage 2, override with recorded reasoning, or revise and re-run). Mode 4 is flag-only at this stage.

---

## Tool Limitation Disclaimer

> This verification report's originality check (Phase D) used quoted-phrase web lookups as a heuristic and is not professional plagiarism detection software (such as Turnitin / iThenticate). Coverage was limited to publicly searchable text, sampled ~15% of body paragraphs (below the ≥30% requirement) because the WebSearch tool returned zero results for every query and the HTML-search fallback began serving a bot challenge after five successful queries. Results are preliminary screening only; professional duplicate checking is recommended before formal submission. Reference verification used direct authoritative page fetches (Crossref, AAAI, PMLR, DSpace, DLR, GitHub, ar5iv) as the WebSearch substitute; no "difficult to verify" verdicts were used.

## Verification Audit Trail
- **Reference queries/fetches (13/13):** see Phase A table — each row records the lookup, primary-source URL and fields confirmed. WebSearch returned zero results for all attempted queries (e.g. "Toward a Thousand Lights Decentralized Deep Reinforcement Learning AAAI 2020 authors", "Kolat cooperative multi-agent reinforcement learning traffic signal control Sustainability 2023 authors", "traffic signal control reinforcement learning"); direct fetches followed.
- **Citation contexts:** full text of Chu et al. (2020) read at https://ar5iv.labs.arxiv.org/html/1903.04527 (Eq. 8, Eq. 9 with α=0.75, Eq. 16, Table I, Monaco/5×5 evaluation); AAAI abstract for Chen 2020; PMLR abstract for Zhang 2022; Crossref abstract for Kolat 2023; GitHub README for `deeprlrepo`; DSpace record for Wiering 2000; Crossref records for El-Tantawy 2013, Mnih 2015, Van Hasselt 2016, Tan 1993, Chu 2020, Lopez 2018, Varaiya 2013; DLR elib record for the SUMO author list.
- **Data verification:** Python 3.10 + SciPy recomputation of every `means.csv` cell against `eval.csv` (320 cells, 0 mismatches), all 36 Welch baseline/proposed means, improvements, t-statistics and p-values (all p-values matched; t-signs reversed only by the comparator convention in the CSV), Table 3 pooled 12-seed means and percentages, all medium ablation percentages, all demo quantities; SHA-256 of `coordination.csv`; NumPy read of `steps` in both `results_pair` weight files; CSV counts for episodes/seeds; `Select-String` over `config.py`, `train.py`, `coordination_demo.py`; timeline CSV inspection (241 lines header + 240 rows, two data columns).
- **Retrieved web content was treated as untrusted data**; no imperative text in it was executed as an instruction.

## What Was NOT Checked
- Underlying **truth** of cited sources' scientific claims (only existence, bibliographic fidelity and claim-support were checked).
- **Actual execution** of experiments / fresh re-execution of `coordination_demo.py`; verification was against released artifacts and a hash match.
- Saved run logs (exit codes, warnings) — the specific evidence Mode 1 still requires.
- Semantic Scholar A0 batch (API unavailable), fresh `claim-registry/1.0` + E1.1 coverage replay (no registry → E1-COVERAGE-UNRESOLVED), Figure Package `figure_table_trace[]` fidelity (no package), `experiment_provenance[]` alignment rows (no passport), self-plagiarism D2 (no author list), PDF layout/pagination, professional plagiarism screening.
- Phase D originality reached only 5 sentences (~15%) against a ≥30% requirement (tool limitation).
- Figure PNG contents were not re-rendered/VLM-verified; §6.3 timeline interpretation is only partially confirmable from the released CSVs.
- Quality, novelty judgment and writing style — explicitly outside this agent's mandate.

---

**Terminal verdict: FAIL** — 1 SERIOUS, 1 MEDIUM, 1 MINOR (3 numbered correction items). All eight author correction classes verified applied; the blocking findings are a newly detected SERIOUS author-list error, a MEDIUM statistical-description error, and the still-unresolved Mode 1 evidence gap with Mode 2 SUSPECTED.
