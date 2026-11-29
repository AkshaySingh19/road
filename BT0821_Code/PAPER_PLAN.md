# Roadmap: from this code to the research paper

## Goal
Paper: *Multi-Intersection Traffic Signal Control System Using Deep Reinforcement Learning*
(working title in the code: *Neighbour-aware multi-agent Double DQN with a composite reward for coordinated traffic signal control*).

The guide's MTE note says the paper is **70% formulated**: literature survey, introduction, related work and problem formulation are outlined. What remains is (a) finishing the code so the experiments can actually run, (b) producing results tables/figures, and (c) writing the paper around them.

## What exists / what is missing
| File | Status |
|---|---|
| `config.py`, `env.py`, `controllers.py`, `README.md` | present |
| `networks.py`, `dqn.py`, `train.py`, `evaluate.py` | **to write** |
| `run_experiments.py`, `analyze.py`, `coordination_demo.py` | **to write** |
| `tests/test_basic.py`, `requirements.txt` | **to write** |
| `results/`, figures, paper source | **to produce** |

## Implementation steps (this session)
1. `networks.py` — netgenerate grids (2x2, 3x3, 1x5 corridor, 2-signal pair) + Poisson demand with directional ratio and surge.
2. `dqn.py` — shared Double DQN in NumPy (2x128 ReLU, Adam, Huber, hard target update).
3. `train.py` / `evaluate.py` — proposed controller, IDQN, A1–A5 ablations, rule-based baselines; scenario evaluation.
4. `run_experiments.py` — resumable pipeline with a wall-clock budget, writes `results/train.csv` and `results/eval.csv`.
5. `analyze.py` — aggregate tables, Welch t-tests, figures.
6. `coordination_demo.py` — linked vs unlinked two-signal demo and phase-timeline plot.
7. Smoke tests, short scaled run, then the full protocol if time permits.
8. Draft the paper (LaTeX source + compiled/rendered version) using the real numbers.

## Paper structure (what we want to achieve)
1. **Introduction** — congestion cost, limits of fixed-time/actuated control, motivation for multi-agent RL and coordination.
2. **Related work** — fixed-time (Webster), actuated, max-pressure; single-agent RL; multi-agent RL (IQL, IA2C, MA2C, cts198859/deeprl_signal_control); research gap.
3. **Problem formulation** — decentralised POMDP: agents = junctions; observation Eq. 2; action (NS/EW green, min/max green, yellow); composite reward Eq. 3–5 with neighbour blending; objectives and scope.
4. **Method** — shared Double DQN, target network, Huber loss, training procedure, neighbour message flow.
5. **Experimental setup** — SUMO networks, demand calibration (600/900/1200 veh/h, 1:1–3:1, surge 900→1350), baselines, ablations A1–A5, metrics, seeds, statistical tests.
6. **Results** — main comparison tables (waiting time, travel time, queue, throughput, stops, CO2, spillback, offset error), learning curves, ablation study, coordination demo.
7. **Discussion** — when/why coordination helps, limitations, the six deviations from the original report protocol (must be disclosed).
8. **Conclusion and future work**.

## Deviations to disclose in the paper (from README)
1. Demand recalibrated (original 300/500/700 left the 300 m grids lightly loaded).
2. Scaled-down run (2x2, 900 s, 40 episodes, fewer seeds) vs the full 3x3/3600 s/300-episode protocol.
3. NumPy instead of PyTorch (same algorithm).
4. Webster uses nominal demand; a fixed plan cannot see a surge.
5. 3x3 and corridor networks generated and smoke-tested; main results on 2x2 and the 2-signal pair.
6. Welch tests use episode-level samples, slightly overstating independence.
