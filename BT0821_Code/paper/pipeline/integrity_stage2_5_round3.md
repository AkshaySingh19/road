# Academic Integrity Verification Report — Stage 2.5 RE-VERIFICATION (Round 3, final allowed integrity round)

## Verification Mode

Fresh, from-scratch Initial Verification (Mode 1), Stage 2.5 pre-review integrity gate. Run by `integrity_verification_agent` as a subagent. Execution date: 2026-11-30. Dispatch: `ars-bt0821-20261130` (`paper/pipeline/state.json`: stage `2.5` in progress; `experiment_intake: experiments_declared`).

**Independence of this round:** no prior verdict was carried forward. The registered reference population was re-enumerated from the current `references.bib`; every entry was re-verified against primary sources through new searches/fetches; every in-text citation instance was re-read; every numeric surface was recomputed from the raw CSVs with a fresh Python/SciPy script; the 7-mode checklist was re-run from the raw artifacts. `integrity_stage2_5.md` and `integrity_stage2_5_round2.md` were read as **untrusted context only**, used solely to enumerate the author's stated corrections for independent re-testing.

## Manuscript / Artifacts Under Check

- **Source**: `BT0821_Code/paper/draft_filled.md` (219 lines; abstract read in full via shell because the reader truncates at 2000 chars)
- **Bibliography**: `BT0821_Code/paper/references.bib` — **13 registered `@` entries** (this is the denominator; the dispatch brief's "12" is not the actual population)
- **Data**: `results/eval.csv` (120 rows), `results/train.csv` (324 data rows + header), `results/tables/means.csv` (40 rows), `results/tables/welch_tests.csv` (36 rows), `results/summary.md`, `results/networks/*.net.xml` (3 files), `results_pair/coordination.csv`, `results_pair/timeline_*.csv` (2 files), `results_pair/weights/*.npz` (2 demo files), `results_pair/progress.json`
- **New Mode-1 evidence**: `paper/pipeline/run_logs/` — `tests_basic.log`, `coordination_demo.log`, `network_smoke.log`, `manifest.md`
- **Code cross-check only** (not a code audit): `config.py`, `env.py`, `controllers.py`, `dqn.py`, `train.py`, `coordination_demo.py`, `networks.py`, `tests/test_basic.py`
- **PDF** `paper/draft.pdf` — not opened; the Markdown source is authoritative for this check
- **Context (untrusted, checklist only)**: `paper/pipeline/state.json`, prior integrity reports

## Terminal Verdict

**PASS WITH NOTES** — gate-clearing binary: **PASS** (zero SERIOUS, zero MEDIUM, zero MAJOR_DISTORTION, zero UNVERIFIABLE in the Phase A–E registered/sampled populations).

**But the MANDATORY Stage 2.5 checkpoint does NOT clear.** Failure Mode 1 remains **INSUFFICIENT EVIDENCE (blocking)** and Mode 4 is **SUSPECTED (flag-only at Stage 2.5)**. Per the failure-mode protocol, a blocking mode is not a Phase A–E issue and does not change the PASS/FAIL verdict, but the pipeline cannot advance until the user answers the Mode 1 checkpoint. This is recorded as unresolved item U-1 below; no author action was taken in this round (this agent does not edit files, and round 3 is the final allowed integrity round).

## Coverage / Denominators

| Category | Denominator | Checked | Coverage | Result |
|---|---|---|---|---|
| Reference existence (A0/A1) | 13 registered entries | 13 | 100% | 13 VERIFIED, 0 NOT_FOUND, 0 MISMATCH |
| Bibliographic accuracy (A2) | 13 registered entries | 13 (field-by-field) | 100% | 13 clean; 0 SERIOUS/MEDIUM/MINOR |
| Ghost citations (A3) | 13 entries / 18 in-text `@` tokens | 13 / 18 | 100% | 0 orphan, 0 dangling `@`, 0 dangling internal pointers |
| Citation context (Phase B) | 18 in-text instances (13 distinct keys) | 18 (13 keys), against primary-source text/abstracts | 100% (requirement ≥30%) | 16 clean; 2 MINOR imprecisions (1 key + 1 key cited twice) |
| Statistical/data surfaces (C1/C2) | §6.1–§6.3, Tables 1–3, abstract, §3–§5 protocol/demo numbers | all | 100% | Every numeric claim reconciles with raw CSVs/artifacts; 0 issues |
| Claim surface (bounded manual; no registry supplied) | 14 decision-bearing claims enumerated freshly | 14 | 100% of enumerated set; **E1-COVERAGE-UNRESOLVED** | 0 unsupported, 0 contradicted, 0 non-significant-as-established |
| AI-research failure modes | 7 | 7 | 100% | 5 CLEAR, 1 SUSPECTED (flag-only), 1 INSUFFICIENT EVIDENCE (blocking) |
| Originality (D1) / self-plagiarism (D2) | — | not in dispatch scope | — | see "What was NOT checked" |

---

## Phase A: Reference Verification Results

**A0 (Semantic Scholar batch)**: no S2 API tooling was exposed in this dispatch → `API_UNAVAILABLE`; proceeded to A1/A2 for all 13, per the routing rule. **A0.5 cache staleness**: no verification-cache fields were supplied → no advisory rows. **A2 enforcement rule**: every entry below carries a search query, a top result URL, and field-by-field confirmation. No "difficult to verify" / gray-zone verdict was used.

| Key | A1 search query | Top result URL (primary/authoritative) | A2 fields confirmed | Verdict |
|---|---|---|---|---|
| `webster1958` | Webster 1958 "Traffic Signal Settings" Road Research Laboratory Technical Paper No. 39 | https://trid.trb.org/View/113579 ; https://catalog.hathitrust.org/Record/001673709 | F. V. Webster; title; 1958; Road Research Laboratory, DSIR; Technical Paper No. 39 ✓ | **VERIFIED** |
| `varaiya2013` | Varaiya 2013 "Max pressure control of a network of signalized intersections" TR-C 36 177-195 DOI | https://www.sciencedirect.com/science/article/pii/S0968090X13001782 ; https://trid.trb.org/view/1279571 | Pravin Varaiya; title; TR-C 36, 177–195, 2013; DOI 10.1016/j.trc.2013.08.014 ✓ | **VERIFIED** |
| `wiering2000` | Wiering 2000 "Multi-agent reinforcement learning for traffic light control" ICML 1151 1158 | https://dspace.library.uu.nl/items/ee628417-768c-49fd-a515-30a757eaca76 ; https://research.rug.nl/en/publications/multi-agent-reinforcement-learning-for-traffic-light-control | Marco Wiering; title; ICML 2000, pp. 1151–1158; `@inproceedings` type correct ✓ | **VERIFIED** |
| `eltantawy2013` | El-Tantawy Abdulhai Abdelgawad 2013 MARLIN-ATSC IEEE TITS 14 3 1140 1150 DOI | https://trid.trb.org/View/1287136 ; https://openalex.org/works/W2088595989 | El-Tantawy, Abdulhai, Abdelgawad; full restored title; TITS 14(3) 1140–1150, 2013 ✓ | **VERIFIED** |
| `mnih2015` | Mnih Kavukcuoglu Silver 2015 "Human-level control through deep reinforcement learning" Nature 518 529 533 | https://www.nature.com/articles/nature14236 ; https://pubmed.ncbi.nlm.nih.gov/25719670/ | Mnih, Kavukcuoglu, Silver + others; Nature 518(7540) 529–533, 2015 ✓ | **VERIFIED** |
| `vanhasselt2016` | van Hasselt Guez Silver 2016 "Deep Reinforcement Learning with Double Q-learning" AAAI 2094 2100 | http://ojs.aaai.org/index.php/AAAI/article/view/10295 ; https://dl.acm.org/doi/10.5555/3016100.3016191 | van Hasselt, Guez, Silver; AAAI-16, 2094–2100; DOI 10.1609/aaai.v30i1.10295 ✓ | **VERIFIED** |
| `tan1993` | Tan Ming 1993 "Multi-Agent Reinforcement Learning: Independent vs. Cooperative Agents" ICML 330 337 | https://mlanthology.org/icml/1993/tan1993icml-multi ; https://dl.acm.org/doi/10.5555/3091529.3091572 | Ming Tan; title; ICML 1993, 330–337; DOI 10.1016/B978-1-55860-307-3.50049-6 ✓ | **VERIFIED** |
| `chu2020multi` | Chu Wang Codeca Li 2020 "Multi-Agent Deep Reinforcement Learning for Large-Scale Traffic Signal Control" IEEE TITS 21 3 1086 1095 | https://ieeexplore.ieee.org/document/8667868 ; https://trid.trb.org/View/1691432 | Chu, Wang, Codecà, Li; TITS 21(3) 1086–1095, 2020 ✓ | **VERIFIED** |
| `chen2020thousand` | Chen Wei Xu Zheng Yang Xiong Xu Li 2020 "Toward a Thousand Lights" AAAI authors | https://ojs.aaai.org/index.php/AAAI/article/view/5744 ; https://pure.psu.edu/en/publications/toward-a-thousand-lights-decentralized-deep-reinforcement-learnin | 8 authors: Chen, Wei, Xu, Zheng, Yang, Xiong, Xu, **Zhenhui Li**; AAAI-20; DOI 10.1609/aaai.v34i04.5744 ✓ | **VERIFIED** |
| `zhang2022expression` | Zhang Wu Shen Lü Du Wu 2022 "Expression might be enough" ICML PMLR 162 26645 26654 | https://proceedings.mlr.press/v162/zhang22ah.html | Liang Zhang, Qiang Wu, Jun Shen, Linyuan Lü, Bo Du, Jianqing Wu; PMLR 162:26645–26654, 2022 ✓ | **VERIFIED** |
| `kolat2023cooperative` | Kolat Kővári Bécsi Aradi 2023 "Multi-Agent Reinforcement Learning for Traffic Signal Control: A Cooperative Approach" Sustainability 15 3479 | https://www.mdpi.com/2071-1050/15/4/3479 | Máté Kolat, Bálint Kővári, Tamás Bécsi, Szilárd Aradi; Sustainability 15(4) 3479, 2023 ✓ | **VERIFIED** |
| `lopez2018microscopic` | Alvarez Lopez Behrisch Bieker-Walz Erdmann Flötteröd Hilbrich Lücken Rummel Wagner Wießner 2018 "Microscopic Traffic Simulation using SUMO" | https://sumo.dlr.de/docs/Publications.html ; https://elib.dlr.de/127994/ ; https://ieeexplore.ieee.org/document/8569938 | **10 authors exactly as registered**: Alvarez Lopez (Pablo), Behrisch (Michael), Bieker-Walz (Laura), Erdmann (Jakob), Flötteröd (Yun-Pang), Hilbrich (Robert), Lücken (Leonhard), Rummel (Johannes), Wagner (Peter), Wießner (Evamarie); ITSC 2018, 2575–2582 ✓ | **VERIFIED** |
| `deeprlrepo` | github cts198859 deeprl_signal_control Chu repository | https://github.com/cts198859/deeprl_signal_control | Repo exists; "multi-agent deep reinforcement learning for large-scale traffic signal control"; linked from Chu 2020 footnote 2; author single-braced, access note present ✓ | **VERIFIED** |

**Independent check of the round-2 author correction (`lopez2018microscopic`)**: confirmed. The SUMO official publications page, the DLR elib record, IEEE Xplore, ACM DL and OpenAlex all list the same 10-author sequence now present in `references.bib`. No residual author-name, year, venue, page or DOI error remains. The correction class is fully closed.

### Five hallucination-pattern scan (from scratch)

- **TF (total fabrication)**: none — all 13 keys resolve to real records.
- **PAC (plausible-author attribution)**: none — all author lists now match the primary records, including the previously defective `lopez2018microscopic`, `chen2020thousand`, `zhang2022expression`, `kolat2023cooperative`.
- **IH (incomplete details)**: none gating. No DOI fields exist in the bibliography at all (this is why metadata-only indexing previously missed author errors); a repository needs no DOI; `deeprlrepo` carries an access note.
- **PH (mashup)**: none detected — all title/author/venue/page combinations match a single publication.
- **SH (subtle distortion)**: none gating. `chen2020thousand` uses AAAI's "Toward A Thousand Lights" title casing, matching the official proceedings page.
- **DOI misdirection**: none — no DOI field is present in `references.bib`; no fabricated DOI exists.

### Ghost-citation check (A3)

- `@` keys in bibliography: **13**. In-text `@` tokens: **18** (13 distinct). Counts: `mnih2015`×2, `eltantawy2013`×2, `chu2020multi`×2, `chen2020thousand`×2, `varaiya2013`×2, and 8 keys ×1.
- **Orphan references: 0. Dangling `@` citations: 0.** Every bib entry is cited; every in-text key resolves.
- Internal pointers checked: the Algorithm 1 block exists (§4.2, lines 118–132); no "project report" / "Eq. (2) in the project report" placeholder strings remain. 0 dangling internal pointers.

---

## Phase B: Citation Context Verification Results

All **18/18** in-text instances (13 distinct keys) were checked against primary-source text (requirement ≥30%, i.e. ≥6; 100% achieved). Notable source-text checks:

| Location(s) | Key | Manuscript claim | Source text checked | Finding |
|---|---|---|---|---|
| §2.1 | `webster1958` | `C0=(1.5L+5)/(1−Y)`, canonical fixed-time benchmark | FHWA Traffic Signal Timing Manual Eq. 6-1 gives `C=(1.5L+5)/(1.0−Y)`; Webster 1958 record confirms DSIR Technical Paper 39 | SUPPORTED |
| §2.1, §5.2 | `varaiya2013` | MP selects largest upstream−downstream difference; "difference between incoming and outgoing lane **occupancies**" | Varaiya full text (ScienceDirect PDF): pressure = queue-count difference at adjacent links (× turn ratios × saturation flow); MP "depends only on the queues adjacent to the intersection". Direction of the claim is faithful; "occupancy" is this paper's implementation proxy, not Varaiya's variable | SUPPORTED with pre-existing MINOR wording imprecision → IL-MINOR-2 |
| §2.2 | `mnih2015` | "architectures such as the DQN [@mnih2015] were adapted to lane-level occupancy and queue representations. We do not claim priority for that adaptation." | Nature full text: introduces DQN on Atari. Citation now attaches only to the DQN architecture; the traffic-signal adaptation clause is no longer attributed to Mnih and the priority claim is explicitly disclaimed | SUPPORTED — round-2 fix confirmed |
| §1 | `mnih2015`, `eltantawy2013` | "RL has been applied successfully to single intersections [@mnih2015; @eltantawy2013]" | Mnih 2015 = Atari DQN, not traffic signals; El-Tantawy = network-level MARLIN-ATSC (with independent per-intersection mode) | MINOR context imprecision → IL-MINOR-1 |
| §2.2 | `vanhasselt2016` | Double DQN decouples action selection from value evaluation | AAAI full text: Double Q-learning adaptation to DQN reduces overestimation ✓ | SUPPORTED |
| §2.3 | `tan1993` | IQL: each agent treats others as part of environment | ML Anthology + paper abstract: independent agents benchmark, other agents as environment ✓ | SUPPORTED |
| §2.3 | `chu2020multi` | MA2C fingerprint + "spatially discounted neighbour/global reward (Chu et al., Eq. 9)"; Monaco and 5×5 beat greedy | ar5iv full text: Eq. (8) = policy fingerprints; Eq. (9) = `r̃_{t,i}=Σ_d Σ_{j:dist=d} α^d r_{t,j}`, α=0.75; Table I (Monaco) and §VI-B3 (5×5, R̄ −414 MA2C vs −972 Greedy) ✓ | SUPPORTED |
| §2.3 | `deeprlrepo` | public `deeprl_signal_control` repository | GitHub repo exists; Chu 2020 footnote 2 links it ✓ | SUPPORTED |
| §2.3 | `chen2020thousand` | MPLight: max-pressure in parameter-shared deep RL; city-scale deployment | AAAI-20 official page/abstract: pressure concept, implicit coordination, 2,510 lights in Manhattan ✓ | SUPPORTED |
| §2.3 | `zhang2022expression` | state enriched with pressure and demand features | PMLR abstract: ATS with efficient pressure and effective running vehicles ✓ | SUPPORTED |
| §2.3 | `kolat2023cooperative` | adds cooperative objectives | MDPI abstract/full text: novel reward, multi-agent deep Q-learning ✓ | SUPPORTED |
| §5.1, §5.2 | `lopez2018microscopic`, `varaiya2013` | SUMO tool citation; MP baseline | Tool citation ✓; MP caveat as above | SUPPORTED (see IL-MINOR-2) |
| §2.3 (research gap) | — | "methods either (i) local queue/delay reward with limited or no explicit fairness and spillback terms, or (ii) require sophisticated architectures..." | SUPPORTED **within the enumerated set only**; PressLight and fairness-aware Li et al. (2020) remain uncited | Advisory ADV-E5-1 (novelty-bounded; non-gating) |

**Citation format**: pandoc `@key` syntax internally consistent; no journal style declared; no gating issue.

---

## Phase C: Statistical / Data Verification Results

All recomputations were performed from raw `results/eval.csv` (120 rows) with Python 3.10 / NumPy 2.2.6 / SciPy 1.15.3, independently of the published tables. `means.csv` was cross-checked cell-by-cell (320 numeric cells, **0 mismatches**); all 36 `welch_tests.csv` rows were recomputed with `scipy.stats.ttest_ind(..., equal_var=False)` on n=3 evaluation seeds per group (**0 mismatches** in `p_value` and `improvement_pct`).

| # | Location & claim | Manuscript | Recomputed from artifacts | Status |
|---|---|---|---|---|
| 1 | Table 1, 5 controllers × 4 scenarios | proposed 31.83/46.78/79.16/61.57; others as printed | 31.828/46.782/79.156/61.565; webster 31.298/47.503/78.763/75.086; actuated 37.081/65.715/105.441/94.386; MP 28.623/47.987/77.030/71.129; IDQN 35.762/55.811/76.882/67.615 | PASS |
| 2 | §6.1 medium vs actuated 28.8%, p=0.0079 | as stated | 28.8108%, p=0.0079285 | PASS |
| 3 | §6.1 medium vs IDQN 16.2%, p=0.025 | as stated | 16.1771%, p=0.0245182 | PASS |
| 4 | §6.1 medium vs Webster 1.5%/p=0.88; vs MP 2.5%/p=0.69 | as stated | 1.5172%/0.88480; 2.5118%/0.69252 | PASS |
| 5 | §6.1 surge vs actuated 34.8%/p=0.024; vs Webster 18.0%/p=0.29 | as stated | 34.7730%/0.0243287; 18.0068%/0.286218 | PASS |
| 6 | §6.1 low: MP best 28.62 vs proposed 31.83 | as stated | 28.623 / 31.828 | PASS |
| 7 | §6.1 high: Webster 78.76, A4 70.91, IDQN 76.88 ≥ proposed 79.16 | as stated | 78.763 / 70.905 / 76.882 / 79.156 | PASS |
| 8 | §6.1 "significant reductions ... actuated at medium, high and surge; IDQN at medium" | as stated | medium act 0.00793, high act 0.000786, surge act 0.02433, medium IDQN 0.02452 — all <0.05; all other baseline comparisons >0.05 | PASS |
| 9 | Abstract 28.8/16.2/34.8/18.0%, p=0.29 caveat, 46.78 s, 61.57 s | as stated | 28.81/16.18/34.77/18.01%; p=0.2862; mean waits 46.782 / 61.565 | PASS |
| 10 | §6.2 medium ablations A1 +33.1%, A3 +21.7%, A2 +11.5% | as stated | (62.280−46.782)/46.782=33.13%; 21.72%; 11.51% | PASS |
| 11 | §6.2 A1 p=0.059, A3 p=0.244, A2 p=0.017; "only spillback significant" | as stated | 0.058808 / 0.244031 / 0.016875 | PASS |
| 12 | §6.2 A4 "reduces ... 1.0% (46.30 vs 46.78)"; pooled better | as stated | 46.304 vs 46.782 = −1.02%; welch −1.033%, p=0.915; pooled 53.551 vs 54.833 | PASS (round-1 direction error closed) |
| 13 | §6.2 A5 pooled 53.69 vs 54.83; medium 50.01 vs 46.78 | as stated | 53.691/54.833; 50.013/46.782 | PASS |
| 14 | Table 3 pooled, 12 seeds/model: 54.83/67.55/59.10/59.20/53.55/53.69; 0.0/+23.2/+7.8/+8.0/−2.3/−2.1% | as stated | 54.833/67.551/59.097/59.203/53.551/53.691; +23.19/+7.78/+7.97/−2.34/−2.08% | PASS |
| 15 | Table 2 medium: 151.45/5.36/986.67/4.09/304.93/0.27/9.01 (Proposed); 158.57/5.34/934.00/5.01/297.10/0.32/8.89 (Webster) | as stated | All 14 values equal `means.csv` medium proposed/Webster rows | PASS (round-1 row-label defect closed) |
| 16 | §6.1 prose: MP travel 155.25 and throughput 959 better than Webster; IDQN spillback 0.25; secondary metrics untested | as stated | 155.255 / 959.0 / 0.247; `welch_tests.csv` contains waiting-time tests only | PASS |
| 17 | §6.3 demo: 34.82/32.92 s; 516/503; 0.00/0.15; 8.62/9.80; 12.0% | as stated | `coordination.csv`: 34.8236/32.9165; 516/503; 0.0000/0.14679; 8.62343/9.80058; reduction 12.011% | PASS |
| 18 | §6.3 "re-running regenerates an identical coordination.csv" | asserted | SHA-256 of current file = `33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5`, identical to the manifest's post-re-execution value; both demo `.npz` files store `steps=1342` with `W1` shape (47,128) | PASS (reproducibility of this artifact) |
| 19 | §5.4 protocol: 40 episodes; 2 training seeds proposed/IDQN; 1 seed/ablation; 3 eval seeds; demo 6×600 s, 60 s warm-up, seed 0/201, learn_start 100, target 50 | as stated | `eval.csv`: 3 seeds (101/102/103) × 4 scenarios × 10 models; `train.csv`: 40 episodes × 9 model/seed groups; `coordination_demo.py` lines 22, 46, 54–57 confirm 600 s/60 s/seed 201/6 episodes/learn_start 100/target 50 | PASS |
| 20 | §3.4/§4.1/§5.1 config numbers (Δt=5, yellow 3, 10/60 s greens, 300 m, 13.89 m/s, w=(1,0.5,0.25,0.5), θ=0.6, λ=0.3, lr 5e−4, γ=0.95, hidden/batch 128, buffer 50k, target 500, eps 1→0.05 over 60%, learn start 1000/500, 2 grad steps, levels 600/900/1200, surge 900→1350 @35–60%, ratios 1:1/2:1/3:1) | as stated | `config.py` lines 11–64; `env.py` lines 255–267; `controllers.py` lines 10–39 confirm all values | PASS |
| 21 | §3.2 obs_dim = 47; §7 "3x3 and 1x5 were generated and smoke-tested" | as stated | 2+1+16+8+4×5=47; `env.py::_obs_dim` computes dynamically from first TLS node; `network_smoke.log` = `grid3x3 47`, `corridor5 47`; all three `.net.xml` files exist | PASS |
| 22 | `results_pair/timeline_*.csv` header `t_s,…` | explicit t_s 0–239 | Both files: 240 rows, header `t_s,signal0,signal1`, contiguous 0–239 | PASS (round-2 fix confirmed) |
| 23 | §7 Welch sample unit: "three evaluation-seed runs per scenario/controller; training seeds do not enter the test; n=3 overstates independence and is underpowered" | as stated | Welch recomputation used n=3 (seeds 101/102/103) per group and reproduced all 36 p-values exactly; training seeds appear only in `train.csv`, never in `eval.csv`/`welch_tests.csv` | PASS (round-2 fix confirmed) |

### Internal consistency (C2)

Abstract ↔ §6 ↔ §7 ↔ §8 agree on every number and on the qualification that gains are regime-dependent and only the spillback ablation is significant. No changed finding was left stale in the abstract. No sign-convention or comparator-label contradiction remains.

### Claim-surface verification (decision-bearing claims)

Freshly enumerated 14 claims; 14/14 anchored or correctly qualified:

- **Anchored**: medium/surge mean waits; all four medium and two surge percentage improvements and p-values; low-demand MP lead; high-demand non-superiority; ablation point estimates and p-values; λ=0 direction ("reduces ... 1.0%"); A5 pooled/medium direction; demo offset/throughput/spillback/wait; n=3 sample-unit disclosure.
- **Correctly qualified, not established as significant**: Webster/MP differences at medium, Webster at surge, A1/A3 ablations, high-demand comparisons, "best of the tested controllers" (stated as a point estimate among the five main controllers and immediately qualified as non-significant vs Webster/MP).
- **Unsupported / contradicted / non-significant-as-established**: **0**.

**E1 registry absent** → `E1-COVERAGE-UNRESOLVED`; semantic extraction coverage remains `not_machine_detectable`. The 14-claim set above is a bounded manual surface, not a certified complete registry.

---

## AI Research Failure Mode Checklist (mandatory, 7/7)

| Mode | Outcome | Evidence | Blocks? |
|---|---|---|---|
| 1 — Implementation bug passing AI self-review | **INSUFFICIENT EVIDENCE** (narrowed scope) | New evidence fairly assessed: `tests_basic.log` shows 5/5 PASS (toy DQN gradients, obs shape/min-green, Webster/MP action validity, net+route generation, short finite rollout) and `ALL 5 CHECKS PASSED`; `coordination_demo.log` shows clean completion; `network_smoke.log` shows `grid3x3 47`, `corridor5 47`; SHA-256 of `coordination.csv` matches the manifest exactly and both demo weights store `steps=1342`. No suspiciously round effect sizes; error bars vary across conditions (e.g. medium: proposed ±1.09, A1 ±5.79, A3 ±8.83). **Residual (U-1)**: no saved execution log with captured exit code/warnings for the *main* 2×2 training/evaluation run producing Tables 1–3; no independent re-execution of that run; the five unit tests do not exercise the composite reward, λ-blending, Double-DQN target, ablation isolation or the Welch pipeline; exit codes are asserted in author-written `manifest.md`, not embedded in the log files; logs carry no command/timestamp/version | **YES** |
| 2 — Hallucinated citation | **CLEAR** | 13/13 references re-verified against primary sources; the round-2 `lopez2018microscopic` author defect is independently confirmed fixed; 0 orphan, 0 dangling; 5-type scan clean | No |
| 3 — Hallucinated experimental result | **CLEAR** | All 120 eval rows and 36 Welch rows recomputed exactly; means/tables reconcile; 3 eval seeds per group as claimed; weights and demo artifacts exist; demo byte-identical on re-execution | No |
| 4 — Shortcut reliance | **SUSPECTED** (flag-only at Stage 2.5) | A1 (no neighbour obs) gives the largest medium-demand point-estimate penalty (+33.1%, p=0.059) but is not significant; A4 (λ=0) is marginally *better* pooled, so reward blending is not isolated as the source of gains; no equal-information single-agent comparator (IDQN uses local observations only). Flag for Stage 3 devil's advocate; re-check at Stage 4.5 where SUSPECTED blocks | No (flag-only at 2.5) |
| 5 — Bug reframed as novel insight | **CLEAR** | Zero occurrences of "surprisingly"/"unexpectedly"/"counterintuitively"/"hindsight"; no "first" novelty claim (single "first" is "first 60% of training"); A4's contrary result is reported openly rather than storied | No |
| 6 — Methodology fabrication | **CLEAR** (bounded) | Every Methods number matches `config.py`, `env.py`, `controllers.py`, `coordination_demo.py`; Webster plan, SUMO actuated program (minDur=10/maxDur=60), MP action, reward weights/threshold/blending all present in code | No |
| 7 — Frame-lock at early pipeline stage | **CLEAR** (bounded) | No "in hindsight"/"we realized later"; contribution is explained by the chosen framing, and limitations openly state non-uniform superiority and the unrun full protocol | No |

**Block condition applied**: Mode 1 is INSUFFICIENT EVIDENCE → checkpoint blocked. Mode 4 is SUSPECTED but Mode 4 is flag-only at Stage 2.5 → shown, not blocking. The author cannot cure U-1 within this round (this agent does not edit or execute the main pipeline; round 3 is the final allowed integrity round).

---

## Issue List (Sorted by Severity)

No SERIOUS or MEDIUM issues. Two MINOR issues (recommended at Stage 2.5, must-fix at Stage 4.5) and one non-gating unresolved blocking failure-mode item.

### SERIOUS (Must Fix)

| ID | # | Category | Location | Issue | Correct Information | Source |
|---|---|---|---|---|---|---|
| — | — | — | — | None | — | — |

### MEDIUM (Must Fix)

| ID | # | Category | Location | Issue | Correct Information | Source |
|---|---|---|---|---|---|---|
| — | — | — | — | None | — | — |

### MINOR (Recommended Fix at Stage 2.5; Must Fix at Stage 4.5)

| ID | # | Category | Location | Issue Description | Suggestion |
|---|---|---|---|---|---|
| IL-MINOR-1 | 1 | Citation context | Abstract? No — §1 Introduction, line 21 | "RL has been applied successfully to single intersections [@mnih2015; @eltantawy2013]" cites Mnih 2015, an Atari DQN paper, for a traffic-intersection claim it does not make; El-Tantawy is network-level | Bind `@mnih2015` only to a general DQN/RL-success clause, or replace it with a traffic-signal RL citation (e.g. `wiering2000`, already registered) for the "single intersections" clause |
| IL-MINOR-2 | 2 | Citation context | §2.1 line 36 and §5.2 line 148 | Max Pressure is described as selecting on upstream/downstream/ incoming/outgoing lane **occupancies** `@varaiya2013`; Varaiya defines pressure from queue counts × turn ratios × saturation flow, not occupancy | Add one clause noting occupancy is this paper's detector-level proxy for Varaiya's queue/pressure variable |

### Advisories (non-issues, never gate)

| ID | Type | Detail |
|---|---|---|
| ADV-E5-1 | Novelty classification | §2.3 research-gap claim is bounded to the enumerated methods; PressLight and fairness-aware Li et al. (2020) are uncited. Wording is appropriately bounded; no absolute priority claim. Remains open by default. |
| ADV-NO-REGISTRY | Coverage | No `claim-registry/1.0`, E1.1 coverage report, evidence source folder, experiment provenance passport, or figure_table_trace[] was supplied in this dispatch → `E1-COVERAGE-UNRESOLVED`; see "What was NOT checked". |
| ADV-S2-UNAVAILABLE | Method | A0 Semantic Scholar batch not run (no S2 tooling exposed); A1/A2 executed via WebSearch + primary sources instead. No "difficult to verify" verdict was used. |

### Numbered correction list

1. **[U-1 / Mode 1 — BLOCKING]** Supply a saved execution log with machine-captured exit status and warning stream for the **main 2×2 training/evaluation run** that produced `results/eval.csv`, `train.csv`, `tables/means.csv` and `tables/welch_tests.csv` (the source of Tables 1–3 and the abstract numbers), and/or an independent re-execution of that run; additionally add targeted tests for the composite reward, λ-blending, Double-DQN target and Welch pipeline. The supplied tests/demo/smoke logs clear the demo and smoke-test portions only. No author action was possible in this round.
2. **[IL-MINOR-1]** Rebind or replace the `@mnih2015` citation in the §1 "single intersections" sentence (recommended at 2.5; mandatory at 4.5).
3. **[IL-MINOR-2]** Qualify the Varaiya "occupancy" phrasing in §2.1 and §5.2 as a detector-level proxy (recommended at 2.5; mandatory at 4.5).
4. **[Mode 4 — non-blocking flag]** Prepare an equal-information ablation/comparator for the Stage 3 devil's advocate: the current ablations show neighbour information matters (A1, p=0.059) but reward blending does not (A4), so the coordination mechanism is not yet isolated.

---

## Tool Limitation Disclaimer

> This verification report's originality check (Phase D) was **not performed** in this dispatch (out of scope). WebSearch-based heuristic comparison, where used, is not professional plagiarism detection software (Turnitin / iThenticate); coverage is limited to publicly searchable literature and carries a risk of missed detection. Citation verification used WebSearch plus direct fetches of primary/publisher pages; no claim of global bibliographic completeness is made. Any results here serve as bounded screening, not a certificate that the paper or the underlying research is 100% correct.

## What was NOT checked

- **Phase D (D1 originality, D2 self-plagiarism)**: not in the required protocol for this dispatch; no sampling, no grades, no self-plagiarism check (no author publication set supplied).
- **E1 registry / E1.1 mechanical coverage diff**: no `claim-registry/1.0`, no coverage report, no evidence source folder → status `E1-COVERAGE-UNRESOLVED`. The 14-claim surface above is bounded and manual; semantic extraction completeness is unknown.
- **C3 Figure/Table Caption Fidelity**: `results/figures/ablations.png` and `results_pair/phase_timeline.png` were confirmed to exist but were not rendered or compared against a `figure_table_trace[]` (none supplied). No VLM check.
- **C4 Experiment Provenance / claim alignment**: no passport with `experiment_intake_declaration` / `experiment_provenance[]` was supplied in this dispatch (only `state.json` with `experiment_intake: experiments_declared`). Not evaluated.
- **A0 Semantic Scholar batch, A0.5 cache-staleness, cross-model verification**: S2 tooling unavailable, no cache fields, `ARS_CROSS_MODEL` not set → not run.
- **E4 scope conformance / E5 novelty classification**: no RQ Brief scope or `search_strategy` sidecar supplied; only the informal bounded advisory ADV-E5-1 above. E6 claim-strength drift: no block-anchored prior draft hash or companion artifact supplied; not run (note that §7 added hedges this round, so an orchestrator requiring E6 should run it separately).
- **Full code audit / independent re-execution of the main experiment**: bounded code cross-checks only (config/reward/actuated/Webster/MP/obs_dim); see U-1.
- **PDF layout/pagination** and **network artifact geometry**: files confirmed to exist; `.net.xml` contents not parsed beyond the smoke log's obs_dim value.

## Verification Audit Trail (execution time: 2026-11-30)

- **References**: 13 new WebSearch queries (template `"author" "title keywords" year/DOI/venue`), each followed by a primary-source fetch/result (Crossref-indexed publisher pages, TRID, DSpace Utrecht, Nature, AAAI OJS, PMLR, MDPI, IEEE Xplore, SUMO DLR, GitHub); URLs and confirmed fields tabulated in Phase A. Three retry-verification searches were used for `lopez2018microscopic` (SUMO docs, DLR elib, IEEE Xplore) to confirm the 10-author sequence.
- **Citation contexts**: full text/abstract inspected for Webster (FHWA Eq. 6-1), Varaiya (ScienceDirect full text), Mnih (Nature full text), van Hasselt (AAAI PDF), Tan (ML Anthology), Chu (ar5iv Eq. 8/9, Table I, §VI-B3), Chen (AAAI-20 PDF/abstract), Zhang (PMLR abstract/slides), Kolat (MDPI full text). 18/18 instances adjudicated.
- **Data**: one fresh Python script (`verify_r3.py`, run outside the project tree) recomputed 320 `means.csv` cells, 36 Welch p-values/percentages, Table 1–3 values, SHA-256 of `coordination.csv`, `.npz` `steps`/shapes, and timeline `t_s` contiguity; no mismatch found.

---

**Terminal verdict: PASS WITH NOTES (gate-clearing binary PASS), with MANDATORY checkpoint BLOCKED on Mode 1 (U-1).**
