"""Apply Round-2 reviewer repairs to the final manuscript and write the v3 source + bib."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "paper/final/paper.md"
BIB = ROOT / "paper/final/paper.bib"
OUT_DIR = Path(__file__).resolve().parent / "revised"
OUT_MD = OUT_DIR / "paper_v3_source.md"
OUT_BIB = OUT_DIR / "paper_v3.bib"

text = SRC.read_text(encoding="utf-8")
failures: list[str] = []


def rep(old: str, new: str) -> None:
    global text
    n = text.count(old)
    if n != 1:
        failures.append(f"expected 1 match, found {n}: {old[:80]!r}")
        return
    text = text.replace(old, new)


def rep_between(start: str, end: str, new: str) -> None:
    global text
    i = text.find(start)
    j = text.find(end, i + len(start)) if i >= 0 else -1
    if i < 0 or j < 0:
        failures.append(f"markers not found: {start[:60]!r} / {end[:60]!r}")
        return
    text = text[:i] + new + text[j:]


# --- Abstract ---------------------------------------------------------------
rep(
    "Under medium demand the controller attains 46.78 s average waiting time (28.8% below actuated control, $p=0.0079$; 16.2% below IDQN, $p=0.025$), and under surge demand 61.57 s (34.8% below actuated control, $p=0.024$; 18.0% below a nominal-demand Webster plan, a difference that is **not statistically significant**, $p=0.29$).",
    "Under medium demand the controller attains 46.78 s average waiting time, an 18.93 s (28.8%) point-estimate reduction versus actuated control (raw $p=0.0079$, Bonferroni-adjusted $p=0.063$) and a 9.03 s (16.2%) reduction versus IDQN (raw $p=0.025$, adjusted $p=0.196$); under surge demand it attains 61.57 s, a 32.82 s (34.8%) reduction versus actuated control (raw $p=0.024$, adjusted $p=0.195$) and a non-significant 13.52 s (18.0%) reduction versus a nominal-demand Webster plan ($p=0.2862$). These are exploratory point estimates: no comparison in the eight-comparison family survives correction, and the tests use three evaluation seeds of essentially one trained policy per cell.",
)
rep(
    "The advantage is not uniform: Max Pressure is better at low demand, and several controllers are statistically indistinguishable at high demand.",
    "The advantage is not uniform: the occupancy-difference pressure proxy is better at low demand, and several controllers are statistically indistinguishable at high demand.",
)
rep(
    "In a two-signal demonstration the blended variant lowers green-wave offset error by 12.0% (9.80 s to 8.62 s), raises throughput (503 to 516 vehicles), and records no measured spillback (0.00 versus 0.15), although its mean waiting time is slightly higher (34.82 s versus 32.92 s).",
    "In a single-seed two-signal demonstration the blended variant lowers green-wave offset error by 12.0% (9.80 s to 8.62 s), raises throughput (503 to 516 vehicles), and records no measured spillback (0.00 versus 0.15), although its mean waiting time is slightly higher (34.82 s versus 32.92 s); this is an existence demonstration of progression-related metrics, not evidence of a delay benefit or of a causal coordination mechanism.",
)
rep(
    "Under medium demand the largest point-estimate ablation changes are for neighbour observations, fairness and spillback, but only the spillback comparison reaches conventional significance ($p=0.017$); removing reward blending ($\\lambda=0$) *reduces* waiting time by 1.0%.",
    "Under medium demand the largest point-estimate ablation changes are for neighbour observations, lane balance and spillback; the spillback comparison has the smallest exploratory $p$-value ($p=0.017$), but ablations were declared exploratory and use one training seed, so this is not a confirmatory significance claim; removing reward blending ($\\lambda=0$) *reduces* waiting time by 1.0%.",
)
rep(
    "With three evaluation seeds per controller, a pre-specified family of eight primary comparisons, and Bonferroni adjustment, none of the headline differences remains significant at the 0.05 level; standardised effect sizes are large but unstable at this sample size.",
    "With three evaluation seeds per controller, an outcome-selected family of eight primary comparisons, and Bonferroni adjustment, none of the headline differences remains significant at the 0.05 level (smallest adjusted $p=0.063$); an outcome-independent 16-comparison family is also reported. Effect sizes are unstable at $n=3$ (Hedges' $g$ is given alongside Cohen's $d$). Waiting time counts completed trips only and completion counts were not retained, so a censoring explanation cannot be excluded.",
)

# --- Introduction -----------------------------------------------------------
rep(
    "This paper asks whether a *simple* shared Double DQN with a carefully composed local penalty and a small one-hop neighbour message can reproduce coordination-related behaviour on a small grid.",
    "This paper asks whether a *simple* shared Double DQN with a carefully composed local penalty and a small one-hop neighbour message exhibits progression- and spillback-related differences on a small grid. We do **not** establish a causal coordination mechanism: the neighbour and lane-balance ablations are not significant, the no-blending variant is marginally better pooled, and the two-signal demonstration is a single-seed existence test.",
)
rep("4. A **scaled systematic experimental study** in SUMO", "4. A **systematic experimental study under a scaled protocol** in SUMO")

# --- Related work -----------------------------------------------------------
rep(
    "**in our implementation, detector lane occupancy is used as a detector-level proxy for this queue/pressure variable**, which is why the baseline and the reward are described in occupancy terms below.",
    "**in our implementation, detector lane occupancy is used as a detector-level proxy for this queue/pressure variable**, without turn-ratio or saturation-flow weighting and without a calibrated occupancy-to-count mapping. The baseline is therefore an occupancy-difference rule rather than a verified implementation of Varaiya's algorithm, and every comparison against it is a comparison against that proxy.",
)
rep(
    "More recent work enriches the state with pressure and demand features [@zhang2022expression], adds cooperative objectives [@kolat2023cooperative], or learns pressure-aware rewards [@wei2019presslight].",
    "More recent work enriches the state with pressure and demand features [@zhang2022expression], adds cooperative objectives [@kolat2023cooperative], or learns pressure-aware rewards [@wei2019presslight]. Graph-based cooperation such as CoLight [@colight2019] learns network-level policies with attention over neighbouring signals, and fairness-aware multi-agent rewards have been studied in adjacent settings [@fang2024fairness]; both belong to categories (ii) and (iii) of the gap statement below and are not reproduced by the lightweight four-slot observation used here.",
)

# --- Problem formulation ----------------------------------------------------
rep("which is a surrogate for network-wide traveller delay.", "which is a surrogate for network-wide motor-vehicle delay only.")
rep(
    "We assume zero latency and no message loss in the main experiments; this assumption is revisited in Section 7, where the no-neighbour ablation A1 serves as the local-only fallback.",
    "We assume zero latency and no message loss in the main experiments; no latency or packet-loss sensitivity study was run. Section 7 revisits this assumption, and the no-neighbour ablation A1 serves as the local-only fallback, but its medium-demand comparison is not significant ($p=0.059$), so the value of the neighbour message is not established independently of the ideal-communication premise.",
)
rep(
    "| Neighbour phase / elapsed green / mean halting | $m_{ij}$ | Short-range message from adjacent controller, or upstream detector proxy | 5 s; assumed noiseless, zero-latency |",
    "| Neighbour phase / elapsed green / mean halting | $m_{ij}$ | Short-range message from adjacent controller; the upstream-detector proxy is asserted but not derived or validated | 5 s; assumed noiseless, zero-latency |\n| Queue / density reward terms | $Q_i, d_i$ | Stop-line detector occupancy and speed (same streams as observation) | 5 s aggregate |\n| Stops reward term | $n^{\\mathrm{m\\to h}}_{i}$ | Simulator state; a physical detector source would require vehicle tracking or dual-loop speed classification | 5 s aggregate; deployment source unresolved |\n| Fairness and spillback terms | $F_i, B_i$ | Derived from lane-level halting/occupancy streams; no dedicated hardware | 5 s aggregate |\n| Neighbour penalty (training only) | $r_j$ | Centralised learner; not available at execution time | training only |",
)
rep(
    "We did **not** run a weight-sensitivity sweep, and the weights are not claimed to be optimal.",
    "We did **not** run a weight-sensitivity sweep: the composition is one tested configuration, not a validated optimum, and the weights are not claimed to be optimal.",
)
rep(
    "fairness is deliberately smaller because it is a distributional rather than an efficiency objective",
    "lane balance is deliberately smaller because it is a secondary regularity rather than an efficiency objective",
)
rep(
    "it is therefore a detector-level proxy for approach-level equity, and a true movement-level fairness definition (e.g., per-turning-movement waiting time) was not evaluated.",
    "it is a **lane-balance regulariser** and a detector-level proxy, not a demonstrated equity outcome; a true movement-level fairness definition (e.g., per-turning-movement waiting time) was not evaluated, and no distributional benefit for any road-user group is claimed.",
)
rep(
    "They are different quantities by design, not a contradiction.",
    "They are different quantities by design, not a contradiction. If occupancy were interpreted as a space fraction, the 300 m two-lane links and an assumed 5 m effective vehicle length give roughly 36 and 54 stored vehicles per lane at 0.6 and 0.9 respectively; this is an order-of-magnitude illustration only, not a validated occupancy-to-count calibration.",
)
rep(
    "with $\\lambda = 0.3$. Setting $\\lambda=0$ recovers the purely local objective (ablation A4).",
    "with $\\lambda = 0.3$, fixed without a sensitivity sweep. Setting $\\lambda=0$ recovers the purely local objective (ablation A4); its medium-demand and pooled waiting-time point estimates are marginally better, so the value of blending is scenario-dependent.",
)

# --- Methodology ------------------------------------------------------------
rep(
    "**A separate tuning budget for IDQN was not recorded, and no tuning sweep for IDQN is reported**; we therefore cannot claim that IDQN was tuned to its best attainable performance. This is listed as a limitation in Section 7.",
    "**A separate tuning budget for IDQN was not recorded, and no tuning sweep for IDQN is reported**; we therefore cannot claim that IDQN was tuned to its best attainable performance. IDQN also differs in observation width (19 versus 47 dimensions), penalty (queue-only versus composite) and parameter sharing, so the IDQN comparison does not isolate the penalty composition. We treat the medium-demand IDQN gap as descriptive and make no causal attribution of it to any single component.",
)

# --- Experimental setup -----------------------------------------------------
rep("a 3x3 grid and a 1x5 corridor for scale checks", "a 3x3 grid and a 1x5 corridor generated and smoke-tested only")
rep(
    "our detector-level proxy [@varaiya2013] for Varaiya's queue-count pressure (Section 2.1)",
    "an occupancy-difference rule inspired by [@varaiya2013] but not a verified implementation of queue-count pressure (Section 2.1)",
)
rep(
    "**Independent unit.** The sample units in the reported tests are the three evaluation-seed runs (seeds 101, 102, 103) for each scenario and controller. Training seeds do not enter the tests. This makes the tests evaluate variability across evaluation seeds of essentially the same trained policy; it does **not** provide replication at the level of the training run. We therefore treat the evaluation seed as the unit actually analysed while flagging the resulting pseudoreplication as a limitation (Section 7).",
    "**Independent unit.** The sample units are the three evaluation-seed runs (seeds 101, 102, 103) for each scenario and controller, i.e. repeated evaluations of essentially one trained policy. Training seeds do not enter the tests: the proposed controller and IDQN have two training seeds and each ablation has one, but these are not replicated at the level of the test. The tests therefore describe within-policy run variability only and do **not** support generalisation to the training procedure. We use descriptive language throughout and make no confirmatory controller-comparison claim.",
)
rep(
    "**Primary family.** We pre-specify the eight comparisons of the proposed controller against the four baselines (Webster, actuated, Max Pressure, IDQN) under the two regimes where a benefit was claimed, medium and surge demand. Bonferroni adjustment is applied within this family of eight ($\\alpha_{\\text{adj}} = 0.05/8 = 0.00625$). All remaining comparisons — including the other two demand regimes, the ablations, and the secondary metrics — are labelled **exploratory** and are not used to support significance claims. Welch's unequal-variance $t$-test is used throughout; effect sizes are standardised mean differences (Cohen's $d$) and 95% confidence intervals are computed for the mean reduction from the reported per-seed means and standard deviations with $n=3$ per group (Table C).",
    "**Multiplicity families.** We report two Bonferroni families. The eight-comparison family covers the proposed controller against Webster, actuated control, Max Pressure and IDQN under medium and surge demand; we acknowledge that it was selected with reference to where a benefit was claimed and is therefore not outcome-independent. The 16-comparison family covers the primary metric across all four scenarios and four baselines with $\\alpha_{\\text{adj}}=0.05/16=0.003125$. Under the eight-comparison family the smallest adjusted $p$ is 0.063; under the 16-comparison family it is 0.0126 (high demand versus actuated control), but at high demand the proposed controller's point estimate is worse than Webster, A4 and IDQN, so that result does not establish superiority. Both adjustments are reported in Table C. All other comparisons, including the ablations and secondary metrics, are **exploratory** and are not used for significance claims. Welch's unequal-variance $t$-test is used throughout; its estimated degrees of freedom lie between 2.08 and 3.91 for the eight primary comparisons. With three observations per group an exact two-sided permutation test has a resolution floor of $2/\\binom{6}{3}=0.10$, so the $p$-values are reported as parametric and approximate at $n=3$, together with leave-one-evaluation-seed-out values. Effect sizes are Cohen's $d$ with a small-sample-corrected Hedges' $g$, and 95% confidence intervals use sample SDs (ddof = 1) and Welch critical values.",
)
rep_between(
    "### Table C — Pre-specified primary comparisons (recomputed from reported per-seed data)",
    "## 5.4 Protocols",
    """### Table C — Primary comparisons under both multiplicity families (recomputed from per-seed data)

| Regime | Comparator | Reduction (s) | 95% CI, ddof=1 (s) | Cohen's $d$ | Hedges' $g$ | Welch df | Raw $p$ | Adj. $p$ (8) | Adj. $p$ (16) | LOO $p$ range |
|---|---|---|---|---|---|---|---|---|---|---|
| Medium | Webster | 0.72 | [-17.29, 18.73] | 0.16 | 0.11 | 2.12 | 0.8848 | 1.000 | 1.000 | [0.278, 0.998] |
| Medium | Actuated | 18.93 | [10.42, 27.44] | 8.03 | 5.24 | 2.47 | 0.0079 | 0.063 | 0.127 | [0.014, 0.130] |
| Medium | Max Pressure | 1.21 | [-8.88, 11.29] | 0.45 | 0.29 | 2.35 | 0.6925 | 1.000 | 1.000 | [0.130, 0.998] |
| Medium | IDQN | 9.03 | [2.34, 15.72] | 4.59 | 3.00 | 2.69 | 0.0245 | 0.196 | 0.392 | [0.034, 0.172] |
| Surge | Webster | 13.52 | [-17.17, 44.21] | 1.23 | 0.81 | 3.91 | 0.2862 | 1.000 | 1.000 | [0.233, 0.503] |
| Surge | Actuated | 32.82 | [7.24, 58.40] | 3.68 | 2.41 | 3.69 | 0.0243 | 0.195 | 0.389 | [0.087, 0.213] |
| Surge | Max Pressure | 9.56 | [-20.41, 39.54] | 1.32 | 0.86 | 2.08 | 0.3124 | 1.000 | 1.000 | [0.220, 0.682] |
| Surge | IDQN | 6.05 | [-19.73, 31.83] | 0.67 | 0.44 | 3.77 | 0.5430 | 1.000 | 1.000 | [0.416, 0.771] |

*Table C: Reductions are comparator minus proposed, so positive values favour the proposed controller. CIs use ddof=1 SDs and Welch critical values; Cohen's $d$ uses the ddof=0 convention of the published summary table and Hedges' $g$ applies the small-sample correction. LOO is the range of $p$-values over the three leave-one-evaluation-seed-out subsets. All values are recomputed from `results/summary.md` per-seed means/SDs and `results/eval.csv`.*

The intervals are substantially wider under the sample-SD convention (for example, medium versus actuated: $[10.42, 27.44]$ rather than $[12.00, 25.87]$), and effect sizes of this magnitude at $n=3$ are numerically unstable rather than population estimates. **No comparison in the eight-comparison family remains significant at the 0.05 level; in the outcome-independent 16-comparison family the only comparison that does is high demand versus actuated control (adjusted $p=0.0126$), a regime in which the proposed controller is worse than Webster, A4 and IDQN.** The leave-one-seed-out values show that some comparisons are sensitive to a single evaluation seed. The secondary metrics are not tested for significance.

""",
)
rep(
    "| NumPy implementation instead of PyTorch | Algorithm is identical; no separate numerical-validation study was run for this implementation. |",
    "| NumPy implementation instead of PyTorch | The algorithm is implemented as specified; no separate numerical-validation or cross-implementation study was run, so equivalence to a PyTorch reference is not verified. |",
)

# --- Results ----------------------------------------------------------------
rep_between(
    "## 6.1 Main comparison",
    "| Model | Low | Medium | High | Surge |",
    """## 6.1 Main comparison

Table 1 reports the mean waiting time per vehicle for all controllers on each demand scenario. Among the five main controllers, the proposed controller has the lowest waiting-time point estimate under medium (46.78 s) and surge (61.57 s) demand. Under medium demand it improves on actuated control by 28.8% (18.93 s; raw $p=0.0079$, adjusted $p=0.063$) and on IDQN by 16.2% (9.03 s; raw $p=0.025$, adjusted $p=0.196$); neither survives correction. Under surge demand it improves on actuated control by 34.8% (32.82 s; raw $p=0.024$, adjusted $p=0.195$) but not significantly on Webster (18.0%, $p=0.2862$), whose plan is deliberately nominal-demand. At low demand the occupancy-difference pressure proxy is best (28.62 s versus 31.83 s for the proposed method), and at high demand Webster (78.76 s), A4 (70.91 s) and IDQN (76.88 s) are at least as good in point estimate as the proposed controller (79.16 s). The evidence therefore does not support a claim of uniform superiority, and no corrected primary comparison is significant.

""",
)
rep(
    "At unadjusted $\\alpha=0.05$ the significant reductions are against the actuated controller at medium, high and surge demand and against IDQN at medium demand; differences against Webster and Max Pressure are generally small and non-significant given three evaluation seeds. Under the pre-specified Bonferroni family of eight primary comparisons (Table C), however, **no headline difference remains significant** (smallest adjusted $p=0.063$, for medium demand versus actuated control).",
    "At unadjusted $\\alpha=0.05$ the reductions against the actuated controller at medium, high and surge demand and against IDQN at medium demand are nominally significant; differences against Webster and Max Pressure are generally small and non-significant given three evaluation seeds. Under the eight-comparison family (Table C), **no headline difference remains significant** (smallest adjusted $p=0.063$). Under the outcome-independent 16-comparison family, high demand versus actuated control reaches adjusted $p=0.0126$, but that is a regime where the proposed controller is worse than Webster, A4 and IDQN, and the comparison is based on three evaluation seeds of one trained policy.",
)
rep(
    "These are the largest point-estimate changes, but only the spillback comparison reaches conventional significance ($p=0.017$); the neighbour and fairness comparisons do not ($p=0.059$ and $p=0.244$).",
    "These are the largest point-estimate changes, but the spillback comparison only has the smallest exploratory $p$-value ($p=0.017$); the neighbour and lane-balance comparisons do not ($p=0.059$ and $p=0.244$). Because ablations were declared exploratory and use one training seed, none of these $p$-values is confirmatory.",
)
rep(
    "We therefore read this demo as evidence of better progression and lower measured spillback in this single run, **not** as evidence of lower per-vehicle delay.",
    "We therefore read this demo as evidence of better progression and lower measured spillback in this single run, **not** as evidence of lower per-vehicle delay and **not** as evidence of a causal coordination mechanism; with one evaluation seed and an abbreviated learner it is an existence demonstration only.",
)

# --- Discussion -------------------------------------------------------------
rep(
    "it is the only ablation component whose removal reaches significance under medium demand ($p=0.017$), and in the two-signal demo the linked controller records zero measured spillback.",
    "it has the smallest exploratory ablation $p$-value under medium demand ($p=0.017$), which is not confirmatory under the declared analysis plan, and in the two-signal demo the linked controller records zero measured spillback.",
)
rep(
    "Optimising an unstated vehicle-only objective while describing the result as network-wide benefit would be a normative choice; we state it explicitly here rather than imply a multi-modal benefit.",
    "Optimising an unstated vehicle-only objective while describing the result as network-wide benefit would be a normative choice; we state it explicitly here rather than imply a multi-modal benefit. We do not claim an equity benefit: the fairness term is a lane-balance regulariser rather than a movement- or group-level equity measure, and no non-vehicle metric was recorded.",
)
rep(
    "No latency or packet-loss sensitivity study was run.",
    "No latency or packet-loss sensitivity study was run, so the value of the neighbour message under impaired communication is unknown.",
)
rep(
    "The implementation uses NumPy rather than PyTorch, although the algorithm is identical.",
    "The implementation uses NumPy rather than PyTorch; the algorithm is implemented as specified, but no cross-implementation validation was run, so numerical equivalence to a PyTorch reference is not verified.",
)
rep(
    "Waiting time is computed from completed trips only; generated, arrived and unresolved vehicle counts were not retained in the released artifacts, and throughput differs by up to about 9% across controllers, so a censoring-robust sensitivity check could not be performed.",
    "Waiting time is computed from completed trips only; generated, arrived and unresolved vehicle counts were not retained in the released artifacts, and throughput differs by up to about 9% across controllers, so a censoring-robust sensitivity check could not be performed and a completion-rate explanation of the medium and surge delay gaps cannot be excluded.",
)
rep_between(
    "# 8. Conclusion and Future Work",
    "Future work will run the full protocol",
    """# 8. Conclusion and Future Work

We presented a neighbour-aware multi-agent Double DQN for coordinated traffic signal control, framed as a lightweight integration of established components with a particular composite local penalty. Each junction is an autonomous agent with a compact four-neighbour observation, a penalty combining queue, stops, lane balance and spillback, and a shared learner that keeps the **parameter count** independent of network size (per-step inference and rollout computation still scale with the number of junctions). In this SUMO study the controller shows lower waiting-time point estimates than actuated control under medium demand (46.78 s versus 65.72 s; raw $p=0.0079$, adjusted $p=0.063$) and under surge demand (61.57 s versus 94.39 s; raw $p=0.024$, adjusted $p=0.195$), and a 12.0% lower green-wave offset error in a single-seed two-signal demonstration whose mean waiting time is higher. Its medium-demand point estimate also beats IDQN (raw $p=0.025$, adjusted $p=0.196$). No primary comparison in the eight-comparison family survives correction; under an outcome-independent 16-comparison family only high demand versus actuated control does (adjusted $p=0.0126$), a regime in which the proposed controller is not better than Webster, A4 or IDQN. The medium-demand ablation point estimates for neighbour observations, lane balance and spillback are exploratory, with the spillback comparison having the smallest unadjusted $p=0.017$; no causal coordination mechanism is established, reward blending is scenario-dependent, and a censoring explanation of the delay gaps cannot be excluded.

""",
)

if failures:
    print("REPLACEMENT FAILURES:")
    for f in failures:
        print(" -", f)
    raise SystemExit(1)

OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_MD.write_text(text, encoding="utf-8")

bib = BIB.read_text(encoding="utf-8")
bib += """

% ---- Round-2 additions (nearest composite-reward and neighbour/graph coordination work) ----

@inproceedings{colight2019,
  author = {Wei, Hua and Xu, Nan and Zhang, Hai and Zheng, Guanjie and Zang, Xin and Chen, Chacha and Zhang, Wenlong and Zhu, Yi and Xu, Kai and Li, Zhenhui},
  title = {{CoLight}: Learning Network-Level Cooperation for Traffic Signal Control},
  booktitle = {Proceedings of the 28th ACM International Conference on Information and Knowledge Management (CIKM)},
  pages = {1913--1922},
  year = {2019}
}

@article{fang2024fairness,
  author = {Fang, Wen and Zhao, Xinyu and Zhang, Chen},
  title = {Fairness-aware multi-agent reinforcement learning and visual perception for adaptive traffic signal control},
  journal = {Optoelectronics Letters},
  volume = {20},
  pages = {764--768},
  year = {2024},
  doi = {10.1007/s11801-024-3267-2}
}
"""
OUT_BIB.write_text(bib, encoding="utf-8")
print(f"wrote {OUT_MD}")
print(f"wrote {OUT_BIB}")
