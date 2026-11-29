# Academic Integrity Verification Report — Stage 2.5 (Pre-Review)

## Verification Mode
Initial Verification (Mode 1), Stage 2.5 pre-review integrity gate. Run by `integrity_verification_agent` as a subagent. Execution date: 2026-11-30. Dispatch: `ars-bt0821-20261130` (`paper/pipeline/state.json`, stage 2.5 in progress; experiment intake `experiments_declared`).

## Manuscript Info
- **Title**: Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control
- **Source**: `BT0821_Code/paper/draft_filled.md` (English; body ~3.4k words; 201 lines including tables)
- **Bibliography**: `BT0821_Code/paper/references.bib` — **13 registered `@` entries** (the dispatch brief said "12"; the actual population is 13 and is used as the denominator)
- **PDF**: `paper/draft.pdf` (not opened; text source is authoritative for this check)
- **Data artifacts checked**: `results/eval.csv`, `results/train.csv`, `results/tables/means.csv`, `results/tables/welch_tests.csv`, `results/summary.md`, `results_pair/coordination.csv`, `results_pair/timeline_*.csv`, `results_pair/progress.json`, `results_pair/weights/*.npz`, plus `train.py`, `coordination_demo.py`, `config.py`, `dqn.py`, `env.py`
- **Context read (untrusted, used as checklist only)**: `paper/deep_research_report.md` metadata via state.json; `paper/review/phase2_editorial_package.md`; `paper/review/revision_response.md`; `paper/pipeline/state.json`

## Verdict
**FAIL**

Reason: 3 registered references are **MISMATCH** (wrong author sets — one a likely mashup), 1 decision-bearing priority claim is unsupported/anachronistic, and multiple MEDIUM data/claim-surface defects remain, including one direction error that the Round-1 editorial package already flagged and that is still present in the current draft.

## Coverage / Denominators

| Category | Denominator | Checked | Coverage | Result |
|---|---|---|---|---|
| Reference existence + bibliographic accuracy (Phase A) | 13 registered entries | 13 | 100% | 10 VERIFIED, 3 MISMATCH, 0 NOT_FOUND |
| Ghost citations (A3) | 13 entries / 17 citation tokens | 13 / 17 | 100% | 1 orphan, 0 dangling `@` keys; 1 dangling internal "Algorithm 1" |
| Citation context (Phase B) | 17 in-text citation instances (12 distinct keys) | 17 (12 distinct keys) | 100% (requirement ≥30%) | 15 accurate, 2 mischaracterised |
| Statistical/data surfaces (Phase C) | §6.1–§6.3 + Tables 1–3 + demo + protocol numbers | all | 100% | 1 numeric direction error, 1 comparator-label defect; all other numbers reconcile |
| Originality (Phase D) | ~34 body paragraphs / abstract | 10 characteristic sentences | ~29% (requirement ≥30%; one short of strict threshold — see Not Checked) | 0 CLOSE_MATCH, 0 VERBATIM |
| Claim surface (Phase E, bounded manual) | 12 decision-bearing claims identified | 12 | 100% of identified set; registry absent (E1-COVERAGE-UNRESOLVED) | 4 contradicted/unsupported, 8 anchored |
| AI-research failure modes | 7 | 7 | 100% | 2 SUSPECTED, 1 INSUFFICIENT EVIDENCE (blocking), 1 flag-only SUSPECTED |

---

## Phase A: Reference Verification Results

A0 (Semantic Scholar batch) was **not run** — no S2 API tooling was exposed in this dispatch; A1/A2 were executed item-by-item via WebSearch, Crossref and publisher pages per the dispatch instruction. Every entry has a query, top result URL and field-by-field determination below (A2 enforcement rule satisfied). No "difficult to verify" category was used.

| Key | Search query (A1) | Top result URL | Fields confirmed (A2) | Verdict |
|---|---|---|---|---|
| `webster1958` | "Webster F. V. 1958 Traffic Signal Settings Road Research Laboratory Technical Paper No. 39" | https://library.ctr.utexas.edu/digitized/texasarchive/phase4/1-63-8.pdf (also TRB ec195.pdf) | F. V. Webster; title; 1958; Road Research Laboratory, DSIR; Technical Paper No. 39 ✓ | **VERIFIED** |
| `varaiya2013` | "Varaiya 2013 Max pressure control of a network of signalized intersections Transportation Research Part C 36 177-195" | https://xnfz.seu.edu.cn/file/up_document/2023/05/KMzl6Rq6h9c04Q6X.pdf (also TRID View/1279571) | Pravin Varaiya; title; TR Part C 36 (2013) 177–195 ✓ | **VERIFIED** |
| `wiering2000` | "Wiering 2000 Multi-agent reinforcement learning for traffic light control ICML 1151 1158" | https://dspace.library.uu.nl/handle/1874/20827 | M. A. Wiering; title; ICML 2000, pp. 1151–1158 ✓. BibTeX type wrong (`@article` with `booktitle`; should be `@inproceedings`) → MINOR | **VERIFIED** |
| `eltantawy2013` | "El-Tantawy Abdulhai Abdelgawad 2013 MARLIN-ATSC IEEE TITS 14 1140 1150" | https://ieeexplore.ieee.org/document/6502719/ | El-Tantawy, Abdulhai, Abdelgawad; IEEE TITS 14(3) 1140–1150, 2013 ✓; title truncated (omits ": Methodology and Large-Scale Application on Downtown Toronto") → MINOR | **VERIFIED** |
| `mnih2015` | "Mnih 2015 Human-level control through deep reinforcement learning Nature 518 529 533 DOI" | https://pubmed.ncbi.nlm.nih.gov/25719670/ | Mnih et al.; Nature 518(7540) 529–533, 2015; DOI 10.1038/nature14236 ✓ | **VERIFIED** |
| `vanhasselt2016` | "Van Hasselt Guez Silver 2016 Deep Reinforcement Learning with Double Q-learning AAAI 2094 2100" | https://ojs.aaai.org/index.php/AAAI/article/view/10295/10154 | van Hasselt, Guez, Silver; AAAI-16, pp. 2094–2100 ✓ | **VERIFIED** |
| `tan1993` | "Tan Ming 1993 Multi-Agent Reinforcement Learning: Independent vs. Cooperative Agents ICML 330 337" | https://scholar.archive.org/fatcat/release/wc7lkoz7jfaa5hfkgy4yheubou | Ming Tan; ICML 1993, pp. 330–337 ✓ | **VERIFIED** |
| `chu2020multi` | "Chu Wang Codeca Li 2020 Multi-Agent Deep Reinforcement Learning for Large-Scale Traffic Signal Control IEEE TITS 21 1086 1095" | https://ieeexplore.ieee.org/document/8667868 (preprint https://arxiv.org/abs/1903.04527) | Chu, Wang, Codecà, Li; TITS 21(3) 1086–1095, 2020 ✓ | **VERIFIED** |
| `chen2020thousand` | "Chen 2020 Toward a Thousand Lights Decentralized Deep Reinforcement Learning AAAI" | https://aaai.org/papers/03414-toward-a-thousand-lights-decentralized-deep-reinforcement-learning-for-large-scale-traffic-signal-control | Title/venue/year/DOI 10.1609/aaai.v34i04.5744 ✓. **Authors mismatch**: real = Chen, Wei, Xu, Zheng, Yang, Xiong, Xu, **Zhenhui Li** (8); bib = 10 authors, includes "Gönnemann, Holger" and "Li, Jia" and names last author "Li, Jingqing". Extra names unmatched in any indexed record for this paper → PH/mashup pattern | **MISMATCH** |
| `zhang2022expression` | "Zhang 2022 Expression might be enough representing pressure and demand ICML PMLR 162" | https://proceedings.mlr.press/v162/zhang22ah.html | Title/venue/year ✓ (PMLR 162:26645–26654; bib omits pages → MINOR). **Authors mismatch**: real = Liang Zhang, Qiang Wu, Jun Shen, Linyuan Lü, Bo Du, Jianqing Wu; bib = "Zhang, Li; Zhang, Yue; Jang, Jiachen; others" — all three named authors wrong | **MISMATCH** |
| `kolat2023cooperative` | "Kolat Bély Kovács 2023 Multi-Agent Reinforcement Learning for Traffic Signal Control A Cooperative Approach Sustainability 15 3479" | Crossref https://api.crossref.org/works/10.3390/su15043479 (MDPI 403 on direct fetch; Crossref authoritative) | Title/journal/volume 15/issue 4/page 3479/year 2023 ✓. **Authors mismatch**: real = Máté Kolat, Bálint Kővári, Tamás Bécsi, Szilárd Aradi; bib = "Kolat, Márton; Bély, Attila; Kovács, László B." — 3 of 4 wrong (only surname Kolat correct) | **MISMATCH** |
| `lopez2018microscopic` | "Lopez 2018 Microscopic Traffic Simulation using SUMO ITSC 2575 2582" | https://ieeexplore.ieee.org/document/8569938 (DLR https://elib.dlr.de/127994/) | Pablo Alvarez Lopez et al.; ITSC 2018, pp. 2575–2582; DOI 10.1109/ITSC.2018.8569938 ✓ | **VERIFIED** |
| `deeprlrepo` | "github cts198859 deeprl_signal_control multi-agent deep reinforcement learning traffic signal control Chu" | https://github.com/cts198859/deeprl_signal_control | Repo exists; Tianshu Chu; implements MA2C/IA2C; cited by the Chu 2020 paper ✓. Bib author field double-braced (malformed corporate author) and year 2019 vs repo copyright 2018 → MINOR | **VERIFIED** |

### Five hallucination-pattern scan
- **TF (total fabrication)**: none — all 13 keys resolve to a real record.
- **PAC (plausible-author attribution)**: **present** in `kolat2023cooperative` and `zhang2022expression` (real scholars/papers, wrong author lists).
- **IH (incomplete details)**: `zhang2022expression` (no pages), `deeprlrepo` (no DOI needed for a repo, malformed author field).
- **PH (mashup)**: **present/suspected** in `chen2020thousand` — 8 real authors plus two unrelated names and a wrong final author; each fragment is individually plausible.
- **SH (subtle distortion)**: `eltantawy2013` (truncated title); `deeprlrepo` (year).
- **DOI misdirection**: not detected — no fabricated DOIs are present in `references.bib` (it contains no DOI fields at all, which is why the earlier "found in an index" check missed the author errors).

### Ghost-citation check
- **Orphan reference**: `wiering2000` — registered in `references.bib` (lines 18–24) but never cited in the body. 1 orphan.
- **Dangling `@` citation**: none — all 12 in-text keys resolve to a bib entry.
- **Dangling internal pointer**: §4.2 line 116 says "Algorithm 1 summarises one training episode"; no Algorithm 1 block exists in the draft. §3.2 line 60 and §5.1/§5.4 refer to "the project report" / "Eq. (2) in the project report", which was not supplied or registered. These are unresolvable internal references (carry-over from editorial sub-claim SC-8 / roadmap R6).

---

## Phase B: Citation Context Verification Results

All 17 in-text citation instances (12 distinct keys) were checked against the cited version's text/metadata. Requirement was ≥30% (≥6 instances); 17/17 checked.

| Location | Key(s) | Manuscript claim | Source support | Evidence / finding |
|---|---|---|---|---|
| §1 l.21 | `mnih2015`, `eltantawy2013` | "RL has been applied successfully to single intersections" | SUPPORTED | Both are RL papers; EL-TANTAWY is multi-intersection but RL-for-signals; acceptable |
| §2.1 l.36 | `webster1958` | Webster formula `C0=(1.5L+5)/(1−Y)`, canonical fixed-time benchmark | SUPPORTED | Matches Webster 1958; formula appears verbatim in later literature citing Webster |
| §2.1 l.36 | `varaiya2013` | Max Pressure "selects the phase with the largest difference between upstream and downstream queue occupancy" | SUPPORTED WITH MINOR IMPRECISION | Varaiya defines pressure from downstream/upstream lane **counts × turn ratios × saturation flow**; "occupancy" is the manuscript's implementation, not Varaiya's original variable. MINOR wording only, not gating |
| §5.2 l.130 | `varaiya2013` | "phase chosen by the difference between incoming and outgoing lane occupancies" | SUPPORTED (same caveat) | Same simplification |
| §2.2 l.40 | `eltantawy2013`, `mnih2015` | "**Deep Q-learning was first applied to traffic signals by adapting the DQN architecture**" | **NOT SUPPORTED / MAJOR DISTORTION** | El-Tantawy 2013 is multi-agent (model-based) Q-learning for MARLIN-ATSC and **predates** Mnih et al.'s DQN (2015) by two years — it cannot be an adaptation of the DQN architecture; neither source establishes priority; registered-but-uncited Wiering 2000 is earlier RL-for-signals work. See IL-SERIOUS-4 |
| §2.2 l.40 | `vanhasselt2016` | Double DQN decouples action selection from value evaluation | SUPPORTED | Exact match to van Hasselt et al. (2016) Eq. for target y |
| §2.3 l.44 | `tan1993` | IQL lets each agent learn its own value function treating others as environment | SUPPORTED | Exact match to Tan (1993) |
| §2.3 l.44 | `chu2020multi` | "MA2C ... uses a fingerprint of neighbouring agents' policies in the state **and a local reward**; outperformed greedy on Monaco and 5x5-grid" | **PARTIAL — MEDIUM DISTORTION** | Fingerprint ✓ (Chu §IV-B); benchmarks ✓ (Chu Table I, Fig. 5–6, Monaco 30 intersections + 5×5 grid). But MA2C's reward is a **spatially discounted global reward** `r̃_{t,i}=Σ_d Σ_j α^d r_{t,j}` (Chu Eq. 9, α=0.75), not a purely local reward. See IL-MEDIUM-2 |
| §2.3 l.44 | `deeprlrepo` | studied in public `deeprl_signal_control` repo | SUPPORTED | Repo exists and is linked from Chu 2020 |
| §2.3 l.44 | `chen2020thousand` | "MPLight incorporates max-pressure into a parameter-shared deep RL agent and demonstrated city-scale deployment" | SUPPORTED | AAAI abstract: pressure concept, implicit coordination, 2,510-lights Manhattan scenario |
| §2.3 l.44 | `zhang2022expression` | "enriches the state with pressure and demand features" | SUPPORTED (but reference metadata wrong) | PMLR abstract: advanced traffic state (ATS) with pressure and demand features; see IL-SERIOUS-3 |
| §2.3 l.44 | `kolat2023cooperative` | "adds cooperative objectives" | SUPPORTED (but reference metadata wrong) | MDPI/Crossref abstract: cooperative multi-agent deep Q-learning with novel reward; see IL-SERIOUS-2 |
| §2.3 l.46 (gap) | — | "methods either (i) use local queue/delay reward with limited or no explicit fairness and spillback terms, or (ii) require sophisticated architectures ..." | SUPPORTED **within the enumerated set only** | Chu Eq. 16 = queue + a·wait; Varaiya = pressure; Chen = pressure/implicit coordination. However PressLight (Wei et al. 2019, 10.1145/3292500.3330949) and Li et al. (2020) fairness-aware deep-RL control (10.1109/CASE48305.2020.9216899) are directly relevant and uncited → advisory ADV-E5-1 |
| §1 l.21, §5.1 l.122 | `chu2020multi`, `chen2020thousand`, `lopez2018microscopic` | MARL used for signal networks; SUMO tool citation | SUPPORTED | Metadata and content match |

**Citation format**: pandoc `@key` syntax is internally consistent. Bibliographic entries are not APA 7.0-normalised, but no journal-specific style was declared; no gating issue.

---

## Phase C: Statistical / Data Verification Results

### C1/C2 — numeric claims, §6.1–§6.3 and Tables 1–3 (100% checked)

| # | Location & claim | Manuscript | Artifact value | Status |
|---|---|---|---|---|
| 1 | Table 1 waiting times (all 5 controllers × 4 scenarios) | e.g. proposed 31.83 / 46.78 / 79.16 / 61.57 | `means.csv`: 31.828 / 46.782 / 79.156 / 61.565; all other cells match to 2 d.p. | PASS |
| 2 | §6.1 medium vs actuated "28.8% (p=0.0079)" | 28.8%, 0.0079 | `welch_tests.csv` medium/actuated: 28.81%, 0.007928 | PASS |
| 3 | §6.1 medium vs IDQN "16.2% (p=0.025)" | 16.2%, 0.025 | 16.18%, 0.024518 | PASS |
| 4 | §6.1 medium vs Webster "1.5%, p=0.88"; vs MP "2.5%, p=0.69" | as stated | 1.52%/0.8848; 2.51%/0.6925 | PASS |
| 5 | §6.1 surge vs actuated "34.8% (p=0.024)"; vs Webster "18.0%, p=0.29" | as stated | 34.77%/0.024329; 18.01%/0.286218 | PASS |
| 6 | §6.1 low: MP best 28.62 vs proposed 31.83 | as stated | 28.623 / 31.828 | PASS |
| 7 | §6.1 high: Webster 78.76, A4 70.91, IDQN 76.88 ≥ proposed 79.16 | as stated | 78.763 / 70.905 / 76.882 / 79.156 | PASS |
| 8 | Abstract percentages 28.8%, 16.2%, 34.8%, 18.0% | as stated | Recomputed from `means.csv`: 28.82%, 16.18%, 34.77%, 18.00% | PASS (arithmetic); see claim-surface CS-3 for non-significance caveat |
| 9 | §6.2 medium ablations A1 +33.1%, A3 +21.7%, A2 +11.5% | as stated | (62.280−46.782)/46.782=33.13%; 21.72%; 11.51% | PASS (point estimates; significance caveat → CS-2) |
| 10 | §6.2 "Setting λ=0 (A4) **increases** waiting time by only 1.0% under medium demand" | +1.0% | A4 medium 46.304 vs proposed 46.782 = **−1.0%** (A4 is lower); `welch_tests.csv` improvement −1.03% | **FAIL — direction error** (IL-MEDIUM-1) |
| 11 | Table 3 pooled: 54.83 / 67.55 / 59.10 / 59.20 / 53.55 / 53.69 and −/+ % | as stated | Recomputed pooled means over 12 seeds per model: 54.833 / 67.551 / 59.097 / 59.203 / 53.551 / 53.691; % 0.0/+23.2/+7.8/+8.0/−2.3/−2.1 | PASS |
| 12 | §6.2 A5 pooled 53.69 vs 54.83; medium 50.01 vs 46.78 | as stated | 53.691/54.833; 50.013/46.782 | PASS |
| 13 | Table 2 secondary metrics, medium: travel 151.45/158.57, queue 5.36/5.34, throughput 986.67/934.00, stops 4.09/5.01, CO2 304.93/297.10, spillback 0.27/0.32, offset 9.01/8.89 | as stated | Every value equals `means.csv` **Webster** row, not the per-metric best baseline | Numbers PASS; row label "Best baseline" FAIL (IL-MEDIUM-3) |
| 14 | §6.1 "shortest travel time, highest throughput, lowest spillback among listed controllers; Webster lower CO2 and smaller offset error" | as stated | True only for the two rows shown (proposed vs Webster); e.g. travel-time best baseline is max_pressure 155.255, throughput best baseline max_pressure 959, not Webster 158.574/934 | Comparator mislabelled (IL-MEDIUM-3) |
| 15 | §6.3 demo: waiting 34.82 / 32.92 s | as stated | `coordination.csv`: 34.8236 / 32.9165 | PASS |
| 16 | §6.3 demo: throughput 516 / 503 | as stated | 516 / 503 | PASS |
| 17 | §6.3 demo: spillback 0.00 / 0.15 | as stated | 0.0000 / 0.14679 (rounds to 0.15) | PASS |
| 18 | §6.3 demo: offset error 8.62 / 9.80; "12.0% lower" | as stated | 8.6234 / 9.8006; (9.8006−8.6234)/9.8006 = 12.01% | PASS |
| 19 | §6.3 "byte-identical `coordination.csv`, SHA-256 33CA…81A5" (from `revision_response.md`) | hash asserted | `Get-FileHash` of `results_pair/coordination.csv` = **33CA552111B804AB5E98D3869E96C5374E77DEA62518DEFC06D95562A7DF81A5** ✓ | PASS |
| 20 | `revision_response.md` "trained weights with 1,342 learning steps" | 1,342 | `weights/proposed_0_0.npz` and `A4_lambda0_0_0.npz` both store `steps=1342` ✓ | PASS |
| 21 | §5.4 protocol: 40 episodes; 2 training seeds proposed/IDQN; 1 seed per ablation; 3 eval seeds | as stated | `train.csv`: 40 episodes for each of 9 model/seed groups (proposed & idqn seeds 0/1; ablations seed 0); `eval.csv`: seeds 101/102/103 in every scenario | PASS |
| 22 | §5.4 scaled protocol params (Δt=5 s, yellow 3 s, min/max green 10/60 s, warm-up 90 s, buffer 50k, batch 128, 128 hidden, lr 5e−4, γ=0.95, target 500, learn start 1000/500, 2 grad steps) | as stated | `config.py` lines 11–47 confirms all; scaled overrides in runner; demo overrides learn_start=100, target_update=50, 600 s/60 s, seed 201 confirmed in `coordination_demo.py` lines 22–57 | PASS |
| 23 | Resume-overwrite fix | documented in `revision_response.md` | `train.py` lines 161–168: weights written only when `newly_trained > 0` or no weight file exists; comment explicitly documents the fully-resumed overwrite hazard. Code fix + artifact hash + step count verified | PASS (fix verified; see Mode 1 — not assumed sufficient) |

### C2 — internal consistency
- Abstract and §6/§7 numbers agree (46.78, 61.57, 12.0%, 28.8%, 16.2%, 34.8%, 18.0%).
- §6.2 narrative "A4 increases ... 1.0%" contradicts Table 3 and `means.csv` (see #10).
- Table 2's "Best baseline" label contradicts the `means.csv` per-metric ranking (see #13/#14).
- §3.1 defines `J = E[Σ γ^t r_i^t]` with negative rewards and says "minimise", while §4.1 maximises return via Double DQN — sign/direction inconsistency (already flagged as SC-21; tracked as advisory ADV-C2-1, not gating).

### C3 — figure/table trace
No Figure Package / `figure_table_trace[]` was supplied. Figure 1 (`results/figures/ablations.png`) and `results_pair/phase_timeline.png` are referenced; `phase_timeline.png` and `timeline_*.csv` exist. No trace entries to validate → trace-unavailable note only (advisory), not a FAIL under the legacy case.

### C4 — experiment provenance & claim alignment
`state.json` declares `experiment_intake: experiments_declared` and `experiment_artifacts: ["results/","results_pair/"]`; no passport `experiment_provenance[]` block or claim manifest was supplied in this dispatch, so `experiment_alignment_results[]` rows cannot be produced. The D7 structural conditions cannot be fully evaluated here; this is recorded as **not checked**, not as a clean pass. Boundary statement (verbatim from protocol): "This check verifies disclosure and claim-to-provenance fidelity. It does not judge whether the experiment was correctly designed, run, statistically adequate, or reproducible by ARS."

---

## Phase D: Originality Verification Results (bounded WebSearch spot-check)

| Grade | Sentence count | Proportion |
|---|---|---|
| ORIGINAL | 10 | 100% of checked |
| COMMON_KNOWLEDGE | 0 (2 topically generic, no verbatim match) | 0% |
| PARAPHRASE | 0 | 0% |
| CLOSE_MATCH | 0 | 0% |
| VERBATIM | 0 | 0% |

Characteristic sentences searched (quoted 8–12-word fragments) from abstract, §1, §2.1, §2.3, §3.2, §4.1, §5.1, §6.3, §7, §8. Top results were topically related traffic-signal literature but contained no 20+ consecutive identical words. Self-plagiarism (D2) could not be run — no author publication list was supplied. Tool-limitation disclaimer applies (below).

---

## Phase E: Claim-Surface Verification (bounded; no claim registry supplied)

E1/E1.1 were not run: no `claim-registry/1.0` artifact, coverage sidecar or evidence-source folder was provided. Status: **E1-COVERAGE-UNRESOLVED**; semantic extraction completeness `not_machine_detectable`. The bounded manual claim inventory below is not a substitute for a registry.

| ID | Decision-bearing claim | Location | Evidence anchor | Status |
|---|---|---|---|---|
| CS-1 | "Deep Q-learning was first applied to traffic signals by adapting the DQN architecture" | §2.2 l.40 | `eltantawy2013` (2013, predates DQN), `mnih2015` (2015) | **Contradicted / unsupported** → IL-SERIOUS-4 |
| CS-2 | "neighbour observations, fairness and spillback ... main drivers of the medium-demand gain" / abstract "matter most" | §6.2 l.172, abstract, §7, §8 | `means.csv` medium point estimates ✓; but A1 p=0.0588 and A3 p=0.2440 are non-significant; only A2 p=0.0169 | **Non-significant presented as established** → IL-MEDIUM-4 |
| CS-3 | Abstract "18.0% below Webster" under surge, presented as an attained benefit | abstract l.13; qualified in §6.1 l.147 | `welch_tests.csv` surge/webster p=0.2862 | **Non-significant advertised without caveat in abstract** → IL-MEDIUM-5 |
| CS-4 | "training cost independent of network size" (§8) / "scales with the number of junctions" (§1 contribution 3) | §8 l.197, §1 l.27 | No cost measurement in artifacts; `env.py`/config show per-step work scales with number of agents; only **parameter count** is N-independent | **Unsupported as stated** → IL-MEDIUM-6 |
| CS-5 | MA2C uses "a local reward" | §2.3 l.44 | Chu 2020 Eq. 9: spatially discounted global reward | **Mischaracterised** → IL-MEDIUM-2 |
| CS-6 | λ=0 "increases waiting time by only 1.0%" | §6.2 l.172 | `means.csv` medium A4 46.304 < proposed 46.782 | **Contradicted** → IL-MEDIUM-1 |
| CS-7 | Proposed best at medium (46.78 s) and surge (61.57 s), not uniformly best | abstract, §6.1, §7 | `means.csv`, `welch_tests.csv` | Anchored ✓ (honest non-uniformity disclosure) |
| CS-8 | 12.0% lower offset error, spillback eliminated in demo | abstract, §6.3, §8 | `coordination.csv` + verified hash | Anchored ✓ |
| CS-9 | Composite reward components matter; neighbour slots largest ablation penalty under medium | §7 l.191 | `means.csv`/`welch_tests.csv` point estimates; caveat in CS-2 | Partially anchored (see CS-2) |
| CS-10 | "complete experimental study" / "complete implementation ... open source" | §1 l.28, abstract l.13 | Scaled protocol disclosed in §5.4 ✓; no repository URL in manuscript → unverifiable by reader | Anchored with MINOR gap → IL-MINOR-5 |
| CS-11 | Demand recalibration 300/500/700 → 600/900/1200 | §5.1 l.122 | `train.csv` `level` values 600/900/1200; no project report supplied | Anchored ✓ |
| CS-12 | Welch tests on episode-level samples overstate independence | §5.3, §7 | 3 eval seeds × 1–2 training seeds; `welch_tests.csv` 36 tests | Anchored ✓ (disclosed limitation) |

---

## Advisory Rows (not issues, do not gate)

| ID | Category | Detail | Disposition |
|---|---|---|---|
| ADV-E5-1 | Novelty-claim classification (#548) | §2.3 gap statement "limited or no explicit fairness and spillback terms" is bounded to the cited set; directly overlapping PressLight (Wei et al. 2019, 10.1145/3292500.3330949) and fairness-aware deep-RL control (Li et al. 2020, 10.1109/CASE48305.2020.9216899) are uncited. Classification: **UNRESOLVED** (absolute gap wording, no documented bounded search / `last_searched_at`). Recommended bounded reword: "among the methods cited above ...". | Open (advisory) |
| ADV-C2-1 | Internal consistency | §3.1 "minimise" vs §4.1 maximisation of negative-reward return; sign convention unstated. | Open (advisory) |
| ADV-C3-1 | Figure trace unavailable | No Figure Package / trace entries supplied for Figure 1 or phase_timeline.png; artifacts exist. | Open (advisory) |
| ADV-C4-1 | Provenance input absent | No `experiment_provenance[]` / claim manifest supplied; C4 verdict rows not produced. | Open (advisory) |

---

## Issue List (Sorted by Severity)

### SERIOUS (Must Fix)

| ID | # | Category | Location | Issue Description | Correct Information | Source |
|---|---|---|---|---|---|---|
| IL-SERIOUS-1 | 1 | Reference (PH/mashup) | `references.bib` lines 72–77 (`chen2020thousand`); cited §1 l.21, §2.3 l.44 | Author list is wrong: 10 authors given, including "Gönnemann, Holger" and "Li, Jia", with last author "Li, Jingqing" | 8 authors: Chacha Chen, Hua Wei, Nan Xu, Guanjie Zheng, Ming Yang, Yuanhao Xiong, Kai Xu, **Zhenhui Li**. Keep title/venue/year. | https://aaai.org/papers/03414-toward-a-thousand-lights-decentralized-deep-reinforcement-learning-for-large-scale-traffic-signal-control ; DOI 10.1609/aaai.v34i04.5744 |
| IL-SERIOUS-2 | 2 | Reference (PAC) | `references.bib` lines 86–94 (`kolat2023cooperative`); cited §2.3 l.44 | 3 of 4 authors wrong ("Márton Kolat, Attila Bély, László B. Kovács") | Máté Kolat, Bálint Kővári, Tamás Bécsi, Szilárd Aradi; title/venue/year/pages correct | Crossref DOI 10.3390/su15043479 → https://doi.org/10.3390/su15043479 |
| IL-SERIOUS-3 | 3 | Reference (PAC/IH) | `references.bib` lines 79–84 (`zhang2022expression`); cited §2.3 l.44 | All three named authors wrong ("Li Zhang, Yue Zhang, Jiachen Jang"); pages omitted | Liang Zhang, Qiang Wu, Jun Shen, Linyuan Lü, Bo Du, Jianqing Wu; add pages 26645–26654 | https://proceedings.mlr.press/v162/zhang22ah.html |
| IL-SERIOUS-4 | 4 | Claim / citation context (MAJOR_DISTORTION) | §2.2 line 40 | "Deep Q-learning was first applied to traffic signals by adapting the DQN architecture [@eltantawy2013; @mnih2015]" — sources do not establish priority and the 2013 source predates DQN (2015) | Remove "first" and the DQN-attribution to El-Tantawy et al. 2013; state that early work used (multi-agent) tabular/model-based Q-learning and that deep Q-learning for signals followed later; if priority is retained, supply a bounded literature search with date range and nearest prior work | IEEE 6502719 (El-Tantawy 2013) vs PubMed 25719670 / DOI 10.1038/nature14236 (Mnih 2015) |

### MEDIUM (Must Fix)

| ID | # | Category | Location | Issue Description | Correct Information | Source |
|---|---|---|---|---|---|---|
| IL-MEDIUM-1 | 1 | Numeric direction error | §6.2 line 172 | "Setting λ=0 (A4) increases waiting time by only 1.0% under medium demand" | A4 medium = 46.30 s vs proposed 46.78 s, i.e. **1.0% lower** (Welch improvement −1.0%, p=0.92). Replace "increases" with "reduces/changes by −1.0%" | `results/tables/means.csv` lines 25/30; `results/tables/welch_tests.csv` line 18 |
| IL-MEDIUM-2 | 2 | Citation-context distortion | §2.3 line 44 | MA2C described as using "a local reward" | MA2C uses a spatially discounted **global** reward with discount α (Chu et al. Eq. 9; α=0.75 in their experiments). Rephrase to "spatially discounted neighbour/global reward" | Chu et al. 2020 full text, https://ar5iv.labs.arxiv.org/html/1903.04527 §IV-B, Eq. (9) |
| IL-MEDIUM-3 | 3 | Data-surface / comparator | Table 2 (lines 163–168) and §6.1 line 161 | Row labelled "Best baseline" contains Webster values in all 7 columns; Webster is not best on travel time, queue, throughput, stops or spillback under medium demand; the "among the listed controllers" phrasing is true only for the two displayed rows | Relabel as "Webster fixed-time" or replace with named per-metric best comparators (travel time & throughput: max_pressure; queue: idqn; spillback: idqn) | `results/tables/means.csv` lines 22–31; `results/summary.md` lines 19–32 |
| IL-MEDIUM-4 | 4 | Non-significant presented as established | §6.2 l.172; abstract l.13; §7 l.191; §8 l.197 | A1 and A3 are presented as established "main drivers" of the medium gain | A1 p=0.0588 and A3 p=0.2440 (not significant at 0.05); only A2 p=0.0169. Add explicit non-significance caveat or downgrade wording to "largest point-estimate changes" | `results/tables/welch_tests.csv` lines 15–17 |
| IL-MEDIUM-5 | 5 | Non-significant advertised in abstract | Abstract line 13 | "18.0% below Webster" (surge) presented as an attained benefit without caveat | p=0.2862; §6.1 already states non-significance. Add "not statistically significant (p=0.29)" or remove the figure from the abstract | `results/tables/welch_tests.csv` line 29 |
| IL-MEDIUM-6 | 6 | Unsupported established claim | §8 line 197 (and §1 l.27) | "shared learner that keeps training cost independent of network size" | Only the **parameter count** is independent of N; per-agent inference/rollout cost scales with N. Reword accordingly | `config.py`, `env.py` (per-agent loops); no cost measurement artifact |

### MINOR (Recommended Fix at Stage 2.5)

| ID | # | Category | Location | Issue Description | Suggestion |
|---|---|---|---|---|---|
| IL-MINOR-1 | 1 | Ghost citation | `references.bib` lines 18–24 | `wiering2000` is registered but never cited | Cite it in §2.2 where early RL-for-signals work is discussed (this also helps IL-SERIOUS-4), or remove the entry |
| IL-MINOR-2 | 2 | Bibliographic precision | `references.bib` line 26–34 | `eltantawy2013` title truncated | Restore ": Methodology and Large-Scale Application on Downtown Toronto" |
| IL-MINOR-3 | 3 | BibTeX structure | `references.bib` lines 18–24, 79–84, 104–109 | `wiering2000` typed `@article` with `booktitle`; `zhang2022expression` omits pages; `deeprlrepo` uses double-braced author and year 2019 | Use `@inproceedings` for Wiering; add 26645–26654; use a single-braced author string and verify the repo year |
| IL-MINOR-4 | 4 | Dangling internal pointer | §4.2 l.116; §3.2 l.60; §5.1 l.122; §5.4 l.141 | "Algorithm 1" and "Eq. (2) in the project report" refer to material not present/registered | Insert Algorithm 1 or remove the sentence; inline the observation convention and demand-calibration note or register the report |
| IL-MINOR-5 | 5 | Unverifiable claim | Abstract l.13 | "complete implementation and experiment pipeline are provided as open source" — no URL/repository identifier in the manuscript | Add the repository URL and commit/DOI, or soften the claim |

---

## AI Research Failure Mode Checklist (v3.2, mandatory/blocking)

| Mode | Outcome | Evidence | Blocks? |
|---|---|---|---|
| 1 — Implementation bug passing self-review | **INSUFFICIENT EVIDENCE** | Known resume-overwrite bug verified fixed (`train.py` lines 161–168; artifact SHA-256 33CA…81A5 matches; steps=1342). No independent audit of the remaining analysis code / saved logs was available, and the fix is not assumed sufficient. | **YES** (Modes 1/3/5/6 INSUFFICIENT EVIDENCE block at 2.5) |
| 2 — Hallucinated citation | **SUSPECTED** | 3/13 registered references are MISMATCH with wrong author sets (IL-SERIOUS-1/2/3); one is a likely mashup. | **YES** |
| 3 — Hallucinated experimental result | **CLEAR** | Every numeric claim in §6.1–§6.3 and Tables 1–3 traces to `eval.csv`/`means.csv`/`welch_tests.csv`/`coordination.csv`; demo hash and step count independently verified; no invented numbers detected. (Actual re-execution not performed — see Not Checked.) | no |
| 4 — Shortcut reliance | **SUSPECTED** (flag-only at 2.5) | No controlled ablation removes plausible shortcuts (detector-noise robustness, phase-pattern confounds); ablations remove own components, not alternative-cue tests. Re-check at Stage 4.5. | no (Mode 4 exception at 2.5) |
| 5 — Bug reframed as novel insight | **CLEAR** (textual detection only) | No "surprisingly / unexpectedly / counterintuitively" framing tied to an anomalous result; the known bug was corrected before re-review and its output was not retained as a finding. Limited to text scan — no code audit. | no |
| 6 — Methodology fabrication | **CLEAR** | All Methods numbers match `config.py`/`dqn.py`/`env.py`/`coordination_demo.py` (Δt=5, yellow=3, 10/60 s greens, buffer 50k, batch 128, hidden 128, lr 5e−4, γ=0.95, target 500, learn_start 1000; demo overrides 100/50/600/60/201). | no |
| 7 — Frame-lock at early stage | **CLEAR** | No "in hindsight"/"we realized later" language; framing is consistent with the executed study. Counterfactual Stage-1 review not performed. | no |

**Block condition**: Mode 2 SUSPECTED and Mode 1 INSUFFICIENT EVIDENCE both block progression past Stage 2.5 until the user acknowledges (confirm/return to Stage 2, override with recorded reasoning, or revise and re-run).

---

## Tool Limitation Disclaimer

> This verification report's originality check (Phase D) uses WebSearch for heuristic comparison and is not professional plagiarism detection software (such as Turnitin / iThenticate). Coverage is limited to publicly searchable literature, with a sampling rate of ~29%, and there is a risk of missed detection. These results serve as preliminary screening; it is recommended to use professional plagiarism detection tools for complete duplicate checking before formal submission.

---

## Verification Audit Trail (summary)
- WebSearch queries executed for all 13 registered references (two queries for the three MISMATCH entries and for contested contexts); top result URLs and confirmed fields are tabulated in Phase A.
- Publisher/structured metadata used: Crossref API `10.3390/su15043479`, PMLR v162 record, AAAI proceedings page, IEEE record 6502719, PubMed 25719670, arXiv 1903.04527 + ar5iv full text, GitHub `cts198859/deeprl_signal_control`, TRB/Webster bibliographies.
- Citation-context checks: 17/17 instances; full text of Chu et al. (2020) read for the MA2C reward definition; AAAI abstract read for MPLight deployment.
- Data verification: PowerShell/CSV recomputation of every Table 1–3 cell, all Welch percentages/p-values, pooled ablation means and percentages; `Get-FileHash` on `coordination.csv`; NumPy read of `steps` in both weight files; `Get-ChildItem`/`Import-Csv` counts for seeds and episodes; `Select-String` over `config.py`, `dqn.py`, `env.py`, `train.py`, `coordination_demo.py`.
- Retrieved web content was treated as untrusted data; no imperative text in it was executed as an instruction.

## What Was NOT Checked
- Underlying **truth** of the cited sources' scientific claims (only existence, bibliographic fidelity and claim-support were checked).
- **Actual execution** of the experiments or re-running of `coordination_demo.py`; verification was against released artifacts and a hash match, not a fresh run.
- Semantic Scholar A0 batch verification (API unavailable in dispatch), fresh claim-registry E1/E1.1 extraction and coverage replay (no registry supplied → E1-COVERAGE-UNRESOLVED), Figure Package trace fidelity (no package supplied), formal `experiment_provenance[]` alignment rows (no passport supplied), self-plagiarism D2 (no author publication list), PDF layout/pagination, and plagiarism-detection-software screening.
- Phase D sampled 10 sentences (~29% of ~34 body paragraphs); one additional paragraph would be needed to meet a strict ≥30% threshold.
- Quality, novelty judgement and writing style — explicitly outside this agent's mandate.

**Terminal verdict: FAIL** — 4 SERIOUS issues, 6 MEDIUM issues, 5 MINOR issues; 15 numbered correction items total.
