# Research Report: Neighbour-Aware Multi-Agent Double DQN for Coordinated Traffic Signal Control — Evidence Landscape and Paper-Writing Roadmap

## Abstract

This report applies a structured deep-research workflow to the existing capstone problem: a decentralised traffic-signal controller in which each junction is an agent with a four-neighbour observation, a shared Double Deep Q-Network (Double DQN), and a composite reward combining queue, stops, fairness and downstream spillback with neighbour blending. A narrative evidence review of peer-reviewed and preprint sources established that (a) fixed-time control (Webster, 1958) and max-pressure control (Varaiya, 2013) remain the standard classical comparators, (b) Double DQN was introduced to reduce value overestimation (Van Hasselt et al., 2016) and has been applied to single-intersection signal control (Gu et al., 2020), (c) parameter-shared multi-agent methods such as MA2C (Chu et al., 2020), MPLight (Chen et al., 2020) and CoLight (Wei et al., 2019) already use neighbour information, and (d) fairness-aware and pressure-aware rewards have been studied independently (Fang et al., 2024; Zhang et al., 2022). The research gap is therefore *integration in a lightweight controller*, not a novel component. The report provides a FINER-scored research question, a claim–evidence map linking each intended paper claim to a specific experiment, and a critical-assessment section that identifies novelty, sample-size and baseline-fairness risks that must be disclosed. The recommended paper structure and writing checklist are given as an actionable roadmap.

**Keywords:** traffic signal control, multi-agent reinforcement learning, Double DQN, composite reward, coordination, SUMO.

---

## 1. Introduction

Traffic signals are coupled: the phase chosen at one junction changes the arrival pattern and the spillback risk at adjacent junctions (Varaiya, 2013). Optimal *network* control therefore cannot be obtained by optimising each junction in isolation, which is why max-pressure control explicitly uses downstream occupancy (Varaiya, 2013) and why recent deep reinforcement learning (DRL) work builds inter-agent communication (Wei et al., 2019; Chu et al., 2020). The present project implements a specific instantiation of this idea: one agent per signal, a 4-neighbour observation, a composite local reward (queue, stops, fairness, spillback) blended with neighbours' rewards, and a single shared Double DQN learner.

## 2. Research Question and Scope

**RQ (confirmed from the existing project material).** *Does a shared-parameter Double DQN agent with neighbour observations and a composite, neighbour-blended reward reduce network-wide vehicle waiting time and improve coordination compared with fixed-time, actuated, max-pressure and independent-DQN controllers under varying and surge demand?*

| FINER criterion | Assessment |
|---|---|
| Feasible | Yes — SUMO/libsumo implementation is complete and a scaled experiment is running. |
| Interesting | Yes — isolates whether simple messages and reward shaping produce coordination. |
| Novel | Conditional — the *combination* is the contribution; individual ingredients exist in the literature (§4). |
| Ethical | No human subjects; simulated traffic only. |
| Relevant | Congestion, delay and emissions are practical optimisation targets (Lopez et al., 2018). |

**In scope:** 2×2 grid (main results), 2-signal pair (coordination demo), Poisson demand with 1:1–3:1 directional ratios and a surge, four baselines, five ablations. **Out of scope:** real-world detector data, communication failures, pedestrian phases, 3×3/corridor headline results (generated and smoke-tested only), and claims of state-of-the-art performance.

## 3. Method of This Review

This is a **narrative review**, the form already used in the project draft; no systematic review or meta-analysis was registered. Searches (November 2026) covered ACM Digital Library, IEEE Xplore, SpringerLink, MDPI, arXiv and Crossref metadata using combinations of *traffic signal control*, *multi-agent reinforcement learning*, *Double DQN*, *max pressure*, *spillback*, *fairness*, *parameter sharing* and *coordination*. Inclusion required a peer-reviewed article or a well-established preprint with a retrievable abstract; references were checked against publisher or Crossref metadata before inclusion. Evidence was graded by design: peer-reviewed journal/conference articles (Tier 1) dominate; the software repository and preprints are treated as supporting material (Chu et al., 2019). The review is deliberately not exhaustive; the project's own survey of 18 references can be merged into it.

> **Review-form note (author decision, §Review-form note of the skill):** a narrative review was used because the existing draft already contains a narrative related-work section. A systematic review or PRISMA report would require a separate, author-confirmed protocol and was not chosen here.

## 4. Findings

### 4.1 Classical control and the coordination problem

Webster's fixed-time formula computes a cycle from lost time and critical flow ratios and remains the standard baseline (Webster, 1958). It assumes stationary demand, so a fixed plan cannot react to the surge scenario in this project. Max-pressure control selects the phase with the largest upstream-minus-downstream occupancy difference and is the classical controller that explicitly accounts for downstream storage (Varaiya, 2013). Our spillback reward term is a learned analogue of that idea: it penalises outgoing-lane occupancy above a threshold rather than computing a pressure difference.

### 4.2 Value-based deep RL and Double DQN

DQN established replay memory and target networks for stable value learning (Mnih et al., 2015); Double DQN decouples action selection from target evaluation to reduce overestimation (Van Hasselt et al., 2016). DDQN has been applied to a single four-phase intersection with a dual-agent design to stabilise the phase sequence (Gu et al., 2020). Our work extends that value-based choice to a network of junctions with one *shared* network rather than one network per intersection.

### 4.3 Multi-agent learning, parameter sharing and neighbour information

Independent Q-learning treats other agents as part of the environment and suffers from non-stationarity (Tan, 1993). MARLIN-ATSC demonstrated large-scale multi-agent RL on a real Toronto network (El-Tantawy et al., 2013). Parameter sharing with neighbouring-agent fingerprints (MA2C/IA2C) made decentralised control scalable (Chu et al., 2020); MPLight combined parameter sharing with pressure concepts and reported city-scale deployment (Chen et al., 2020); CoLight used graph attention to learn network-level cooperation (Wei et al., 2019). The `deeprl_signal_control` repository is the accessible reference implementation of the MA2C family (Chu et al., 2019). Our neighbour slots are a deliberately minimal version of this communication channel: four fixed slots rather than a learned graph attention.

### 4.4 Reward design: pressure, fairness and spillback

Reward design is a central determinant of signal-control performance. A consistent state/reward design has been shown to matter as much as the learner (Wei et al., 2021). Pressure-based representations improve RL signal control (Zhang et al., 2022), and fairness has been addressed explicitly through fairness-aware rewards in multi-agent settings (Fang et al., 2024) and in multi-intersection control (Cai et al., 2025). Our composite reward combines six of these ideas in one penalty: queue, stops, lane-level standard deviation (fairness), spillback, and neighbour blending. This is a *synthesis* of existing reward components rather than a new reward principle.

### 4.5 Gap and positioning

The literature supports three observations simultaneously: (i) neighbour information improves coordination (Chu et al., 2020; Wei et al., 2019), (ii) pressure/spillback awareness improves network throughput (Varaiya, 2013; Zhang et al., 2022), and (iii) fairness-aware rewards prevent starvation (Fang et al., 2024). Few lightweight controllers combine all three with a shared Double DQN and verify each component with ablations. The defensible contribution is therefore: **a minimal, reproducible integration with component-wise ablation evidence**, not a claim of algorithmic novelty.

## 5. Devil's Advocate Checkpoint (Critical Assessment)

| # | Challenge | Severity | Response required in the paper |
|---|---|---|---|
| 1 | Every component already exists elsewhere (Chu et al., 2020; Fang et al., 2024; Zhang et al., 2022); the "novelty" is assembly. | **Critical** for claims of novelty | State plainly that the contribution is integration + ablation evidence; do not use "first" or "novel algorithm". |
| 2 | A 2×2 grid, 40 episodes and 1–2 seeds cannot support strong generalisation. | **Critical** for broad claims | Restrict conclusions to this setup; disclose the scaled protocol and the full 3×3/3600 s protocol as future work. |
| 3 | Webster uses nominal demand and is intentionally blind to the surge; IDQN is not tuned. | Major | State this explicitly; do not interpret surge gains as proof of superiority over optimally tuned fixed plans. |
| 4 | Welch tests use episode-level samples (train seeds × evaluation seeds), overstating independence. | Major | Report p-values as indicative; keep effect sizes and confidence intervals in view. |
| 5 | SUMO demand is synthetic; no detector noise or communication failure is modelled. | Minor | Acknowledge in limitations. |

**Verdict:** PASS WITH REVISIONS — proceed with the paper, but narrow the claims and disclose all five points. No ethics concern was identified (simulated data, no human subjects); AI assistance must be disclosed in the acknowledgements.

## 6. How to Write the Paper on This Problem

### 6.1 Recommended structure and word budget

| Section | Content | Target words |
|---|---|---|
| 1. Introduction | Congestion + coupling problem, why local rewards fail, contribution list | 700 |
| 2. Related Work | Classical, single-agent DRL, MARL/coordination, reward design, gap | 1100 |
| 3. Problem Formulation | Decentralised POMDP, observation Eq. 2, action/timing, reward Eq. 3–5 | 1000 |
| 4. Method | Shared Double DQN, target update, training procedure, complexity | 800 |
| 5. Experimental Setup | Networks, demand calibration, baselines, ablations, metrics, statistics | 1000 |
| 6. Results | Main table, secondary metrics, learning curves, ablation, coordination demo | 1200 |
| 7. Discussion & Limitations | Mechanism, deviations, threats to validity | 700 |
| 8. Conclusion | Summary + full-protocol and robustness future work | 300 |

The existing draft at `BT0821_Code/paper/draft.md` already follows this structure; the work is to fill the numeric placeholders and sharpen the claim language.

### 6.2 Claim–evidence map

| Claim to make | Evidence needed | Source in this project | Status |
|---|---|---|---|
| Proposed reduces waiting time vs. baselines | Mean `avg_wait_s` for 11 models × 4 scenarios | `results/eval.csv` via `analyze.py` | pending (experiment running) |
| Gains are statistically meaningful | Welch t-tests, effect sizes | `results/tables/welch_tests.csv` | pending |
| Neighbour observation helps | A1 vs. proposed | `results/eval.csv` | pending |
| Spillback term helps | A2 vs. proposed | `results/eval.csv` | pending |
| Fairness term helps | A3 vs. proposed | `results/eval.csv` | pending |
| Reward blending coordinates signals | A4 vs. proposed; offset error | `results/eval.csv`, `results_pair/coordination.csv` | pending |
| Training across demand levels matters | A5 vs. proposed, surge scenario | `results/eval.csv` | pending |
| Method is scalable | Parameter count independent of N; 3×3 smoke test | architecture + `tests/test_basic.py` | available now |

### 6.3 Concrete next actions

1. Let the background experiment finish; run `python analyze.py --results results` to produce tables, Welch tests and figures.
2. Run `python coordination_demo.py --episodes 6 --results results_pair` for the linked/unlinked offset-error evidence.
3. Run `python paper/fill_results.py` to fill `[X]` placeholders, then manually rewrite the `[RESULT: ...]` narrative notes into short result paragraphs.
4. Rebuild `main.tex`, `draft.html` and `draft.pdf` with pandoc; verify every number in the PDF against `results/summary.md`.
5. Citation audit: confirm each reference in `references.bib` resolves (DOI or URL) and that the text does not attribute claims the source does not make (e.g., do not credit MA2C with our composite reward).
6. Apply the Devil's Advocate revisions from §5 before submission.

### 6.4 Writing-quality checklist

- Prefer precise verbs ("reduces waiting time by X% in this setup") over "significantly improves" without a statistic.
- Every quantitative claim must be traceable to a CSV cell or a cited source.
- Keep the deviations paragraph in the Discussion; transparency is preferable to an overstated contribution.
- Include an AI-assistance disclosure statement and retain the limitations section.
- Avoid throat-clearing openings and stack-ranking language ("best", "state-of-the-art") unless supported by the comparison actually run.

## 7. Limitations of This Report

This review is narrative rather than systematic; it did not preregister a protocol, did not compute inter-rater reliability for screening, and did not perform a meta-analysis. Source verification was limited to abstracts and metadata rather than full-text review of every cited article. The research reported here is simulation-based; the skill's integrity checks can verify that the manuscript reports methods and results consistently but cannot establish that the experiments were executed correctly or that the results reproduce.

**AI disclosure:** AI-assisted research and drafting tools were used to prepare this report and the accompanying paper draft; all research decisions, experimental design choices and final claims remain the authors' responsibility.

## 7.1 Post-experiment update (scaled run completed)

The scaled experiment finished (10 models, 4 scenarios, 3 evaluation seeds; `results/eval.csv`). The proposed controller is best only under medium (46.78 s) and surge (61.57 s) demand. It beats actuated control by 28.8% ($p=0.0079$) and IDQN by 16.2% ($p=0.025$) under medium demand, and actuated by 34.8% ($p=0.024$) under surge. At low demand Max Pressure is better (28.62 s vs 31.83 s), and at high demand Webster (78.76 s), A4 (70.91 s) and IDQN (76.88 s) are as good as or better than the proposed controller (79.16 s). In the repaired two-signal demo (learning started after 100 samples rather than 1,000), the linked variant reduces offset error by 12.0% (8.62 s vs 9.80 s), raises throughput (516 vs 503) and eliminates measured spillback, although its waiting time is slightly higher (34.82 s vs 32.92 s). These outcomes confirm the Devil's Advocate warning: the paper must claim scenario-specific gains, not general superiority.

## 8. Conclusion

The existing problem is well posed and the paper is feasible, but its contribution must be framed as a *lightweight integration validated by ablations* rather than a new algorithm. The evidence base supports each design choice (neighbour messages, pressure/spillback, fairness, Double DQN), and the remaining work is to complete the experiment, fill the results, and write narrowly scoped claims with full disclosure of the scaled protocol.

## References

- Cai, S., et al. (2025). FairSignal: A multiagent reinforcement learning approach considering fairness for multi-intersection traffic signal control. *IEEE Internet of Things Journal*. https://ui.adsabs.harvard.edu/abs/2025IITJ...1223835C/abstract
- Chen, C., Wei, H., Xu, N., Zheng, G., Yang, M., Xiong, Y., Xu, K., Li, J., Gönnemann, H., & Li, J. (2020). Toward a thousand lights: Decentralized deep reinforcement learning for large-scale traffic signal control. In *Proceedings of the 34th AAAI Conference on Artificial Intelligence* (pp. 3414–3421).
- Chu, T., Wang, J., Codecà, L., & Li, Z. (2020). Multi-agent deep reinforcement learning for large-scale traffic signal control. *IEEE Transactions on Intelligent Transportation Systems, 21*(3), 1086–1095.
- El-Tantawy, S., Abdulhai, B., & Abdelgawad, H. (2013). Multiagent reinforcement learning for integrated network of adaptive traffic signal controllers (MARLIN-ATSC). *IEEE Transactions on Intelligent Transportation Systems, 14*(3), 1140–1150.
- Fang, W., Zhao, X., & Zhang, C. (2024). Fairness-aware multi-agent reinforcement learning and visual perception for adaptive traffic signal control. *Optoelectronics Letters, 20*, 764–768. https://doi.org/10.1007/s11801-024-3267-2
- Gu, J., Fang, Y., Sheng, Z., & Wen, P. (2020). Double deep Q-network with a dual-agent for traffic signal control. *Applied Sciences, 10*(5), 1622. https://doi.org/10.3390/app10051622
- Lopez, P. A., Behrisch, M., Bieker-Walz, L., et al. (2018). Microscopic traffic simulation using SUMO. In *Proceedings of the 21st International Conference on Intelligent Transportation Systems (ITSC)* (pp. 2575–2582).
- Mnih, V., Kavukcuoglu, K., Silver, D., et al. (2015). Human-level control through deep reinforcement learning. *Nature, 518*(7540), 529–533.
- Tan, M. (1993). Multi-agent reinforcement learning: Independent vs. cooperative agents. In *Proceedings of the Tenth International Conference on Machine Learning* (pp. 330–337).
- Van Hasselt, H., Guez, A., & Silver, D. (2016). Deep reinforcement learning with double Q-learning. In *Proceedings of the Thirtieth AAAI Conference on Artificial Intelligence* (pp. 2094–2100).
- Varaiya, P. (2013). Max pressure control of a network of signalized intersections. *Transportation Research Part C: Emerging Technologies, 36*, 177–195.
- Wei, H., Xu, N., Zhang, H., Zheng, G., Zang, X., Chen, C., Zhang, W., Zhu, Y., Xu, K., & Li, Z. (2019). CoLight: Learning network-level cooperation for traffic signal control. In *Proceedings of the 28th ACM International Conference on Information and Knowledge Management (CIKM)* (pp. 1913–1922).
- Wei, H., Zheng, G., Gayah, V., et al. (2021). Recent advances in reinforcement learning for traffic signal control: A survey of models and evaluation. *ACM SIGKDD Explorations Newsletter, 22*(2), 12–18.
- Webster, F. V. (1958). *Traffic Signal Settings* (Road Research Technical Paper No. 39). Road Research Laboratory.
- Zhang, L., Zhang, Y., Jang, J., et al. (2022). Expression might be enough: Representing pressure and demand for reinforcement learning based traffic signal control. In *Proceedings of the 39th International Conference on Machine Learning, PMLR 162*.
- `{cts198859/deeprl_signal_control}`. (2019). Source code repository. https://github.com/cts198859/deeprl_signal_control
