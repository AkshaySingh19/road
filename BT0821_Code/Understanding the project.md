# Understanding the Project

**Project:** Neighbour-aware multi-agent Double DQN with a composite reward for coordinated traffic signal control (SUMO).

This document explains what the code does, file by file, so you can understand the system and explain it to someone else. For the exact commands to run, see [README_QUICKSTART.md](README_QUICKSTART.md).

---

## 1. The whole project in one diagram

```
config.py  ──> networks.py ──> env.py ──> dqn.py + train.py ──> run_experiments.py
 (settings)    (roads+cars)   (SUMO↔RL)   (learning)            (run everything)
                                                                     │
                                                                     ▼
paper/  <── analyze.py <── results/*.csv ── coordination_demo.py / visual_demo.py
(write-up)   (tables+tests)   (evidence)      (focused demo / GUI demo)
```

**One sentence:** *config* holds the rules, *networks* builds the city and cars, *env* turns SUMO into a reinforcement-learning environment, *dqn + train* learn the controller, *run_experiments* reproduces the study, *analyze* produces the evidence, and *paper* writes it up.

---

## 2. Each file in detail

### `config.py` — the settings sheet
Two dataclasses hold **every number in the project**:
- `EnvConfig`: decision interval 5 s, yellow 3 s, min green 10 s, max green 60 s, 300 m links, 2 lanes, 4 neighbour slots, reward weights (queue 1.0, stops 0.5, fairness 0.25, spillback 0.5), blend λ = 0.3, spillback threshold 0.6.
- `DQNConfig`: learning rate, γ = 0.95, two 128-unit layers, batch 128, target update every 500 steps.
- `LEVELS` = 600 / 900 / 1200 veh/h, `SURGE` = 900 → 1350 with 3:1 direction ratio, `ABLATIONS` = A1–A5.

> **Say:** "All parameters live in one file, so every experiment uses exactly the same settings as the report."

### `networks.py` — the city and the cars
- `generate_net()` calls SUMO's `netgenerate` to build `grid2x2`, `grid3x3`, `corridor5` and `pair` networks; interior junctions get traffic lights, fringe junctions stay uncontrolled so they can act as entry/exit points.
- `write_routes()` generates vehicles with **Poisson arrivals** (exponential gaps), a north–south/east–west flow ratio, no immediate U-turns, and a surge multiplier active between 35% and 60% of the episode.
- `corridor_route()` finds the west→east route used for the green-wave offset metric.
- `NETWORK_SHAPES`, `_boundary_edges`, `_compass` are helpers.

> **Say:** "This file builds the virtual city and the random traffic. Because demand is random, we evaluate on seeds the agent never saw during training."

### `env.py` — the heart: SUMO ↔ RL bridge
Two classes:

**`Node`** — static description of one intersection: incoming and outgoing lanes per compass direction, which neighbouring junctions exist, the two green-state strings (phase 0 = north–south, phase 1 = east–west), yellow states, lane capacities, and `phase_links` used by Max Pressure.

**`TrafficEnv`** — the gym-like environment:
- `reset()` writes a fresh route file, starts SUMO through `libsumo`, and returns the first observation.
- `step(actions)` applies the chosen phases with **yellow and min/max green enforced**, advances 5 s, and returns `(observation, reward, done)`.
- `_observe()` builds the observation (report Eq. 2): phase one-hot, elapsed green, lane halting ratios, densities, downstream occupancy, and **4 neighbour slots** `[present, phase, elapsed green, mean halting ratio]`.
- `_reward()` (Eq. 3–5): `r = −(wQ·Q + wS·S + wF·F + wB·B)` where Q = queue, S = stops, F = unfairness (std across lanes), B = spillback (downstream occupancy above threshold). Then `r = (1−λ)·own + λ·mean(neighbours)`. For IDQN it is just `−Q`.
- `pressure()` implements Max Pressure; `_accumulate_stats()` tracks queues/spillback; `episode_metrics()` reads SUMO's `tripinfo` for waiting time, travel time, throughput, stops, CO₂ and green-wave offset error.

> **Say:** "This is where the research contribution lives: the observation sees neighbours, and the reward makes one signal care about its neighbours. The file also enforces realistic signal timing so the learned policy can't cheat."

### `dqn.py` — the learning algorithm
Pure NumPy implementation of **Double DQN**:
- `ReplayBuffer` stores `(state, action, reward, next state, done)` transitions.
- `DoubleDQN` has an online network and a target network (both 2×128 ReLU), Adam optimiser, Huber loss, ε-greedy exploration, and a hard target update every N steps.
- **Double** trick: the online net picks the best next action, the target net evaluates it — reduces overestimation bias.
- `save()`/`load()` write the trained policy to `.npz` files.

> **Say:** "Same algorithm as PyTorch DQN, just written in NumPy — no deep-learning framework needed. One agent is shared by all four intersections."

### `train.py` — training and evaluation logic
- `MODEL_SPECS` defines all 10 controllers: proposed, IDQN, A1–A5, plus the three baselines handled elsewhere.
- `make_agents()` creates either **one shared network** (proposed/ablations) or **one network per junction** (IDQN).
- `rollout()` runs one episode and, if `learn=True`, stores transitions and takes gradient steps.
- `train_model()` trains over episodes, rotates demand across low/medium/high/surge, decays ε, logs `train.csv`, and saves weights. Crucially it only writes weights when this call actually trained — a fix for the earlier resume-overwrite bug.
- `evaluate_model()` loads the trained weights and runs the four scenarios on unseen seeds, writing `eval.csv`.

> **Say:** "Training deliberately cycles through all demand levels; testing uses different random seeds, so we measure generalisation rather than memorisation."

### `controllers.py` — the competitors
- `webster_plan()` — classical fixed-time formula `C₀ = (1.5L+5)/(1−Y)` with green split by flow ratio.
- `write_program()` — writes a SUMO `tlLogic` for fixed (Webster) or actuated control.
- `max_pressure_actions()` — picks the phase with larger arrival-minus-departure pressure.

> **Say:** "These are the standard controllers we must beat; without baselines, an improvement number means nothing."

### `run_experiments.py` — the orchestrator
Loops over all models, trains then evaluates them, writes checkpoints to `progress.json`, and respects `--budget`. Prints `ALL DONE` when finished or `NOT DONE YET — re-run the same command to resume`.

> **Say:** "One command reproduces the entire study. The time budget just means it stops safely and continues where it left off."

### `analyze.py` — turning data into evidence
Reads `eval.csv`, groups by scenario/model, writes:
- `results/tables/means.csv`, `results/summary.md`
- `results/tables/welch_tests.csv` — Welch t-tests of proposed vs every baseline and ablation
- `results/figures/waiting_by_scenario.png`, `ablations.png`, `learning_curves.png`

> **Say:** "This converts raw simulation rows into the tables, p-values and plots quoted in the paper."

### `coordination_demo.py` — the focused mechanism test
Trains the **linked** (proposed, λ = 0.3) and **unlinked** (A4, λ = 0) controllers on a 2-signal pair, then writes `results_pair/coordination.csv`, `timeline_*.csv` and `phase_timeline.png`.

> **Say:** "This isolates the single idea of neighbour blending: offset error 8.62 s vs 9.80 s, spillback 0.000 vs 0.147."

### `visual_demo.py` — the GUI showpiece
Builds the network/routes, loads trained weights (or uses a baseline), and opens **SUMO GUI** with TraCI controlling the lights; prints halted-vehicle counts every 50 s. Supports `--speed`, `--scenario`, `--model`.

> **Say:** "This is the visual proof — the trained policy drives real intersections in the simulator."

### `demo.py` + `demo.ps1` / `demo.cmd` — the presentation wrapper
Runs the environment check, the real tests, a live headless simulation, the results tables and the artifact list, then prints the correct walkthrough order. The `.ps1`/`.cmd` are launchers; PATH shortcuts (`demo`, `test_basic`, `experiments`, `analyze`, `coord`, `visual`) are installed in the Python Scripts folder.

> **Say:** "With one command the whole project tells its own story."

### `tests/`
- `tests/test_basic.py` — 5 checks: gradients decrease, observation/min-green, Webster + Max Pressure, network/routes, short SUMO rollout.
- `tests/test_method_components.py` — 3 targeted checks: composite reward + blending is applied, target network updates at the right step, and the Welch statistics recompute correctly.

> **Say:** "These tests protect against silently broken science — they verify the method, not just that the code runs."

### `results/` and `paper/`
- `results/` — `eval.csv`, `train.csv`, `progress.json`, `weights/`, `tables/`, `figures/`, `summary.md`. Every number in the paper traces back here.
- `results_pair/` — the two-signal demo outputs. `results_repro/`, `results_smoke/`, `results_try/` — reproducibility and smoke-test runs.
- `paper/` — `draft.md` → `fill_results.py` → `draft_filled.md` → `main.tex` / `draft.html` / `draft.pdf`, plus `references.bib`, `review/`, `pipeline/`, `final/`.

> **Say:** "The paper is generated from the same CSVs, so the numbers cannot drift away from the code."

---

## 3. What happens when you run each command

| Command | Files that execute | Files produced / shown |
|---|---|---|
| `demo` | `demo.py` → `tests/test_basic.py`, `networks.py`, `env.py`, `dqn.py`, `train.py`, reads CSVs | Terminal showcase only |
| `test_basic` | `tests/test_basic.py` → env, dqn, networks, controllers | Console: `ALL 5 CHECKS PASSED` |
| `test_components` | `tests/test_method_components.py` → env, dqn, analyze data | Console: `ALL THREE ... PASSED` |
| `experiments ...` | `run_experiments.py` → `train.py` → `env.py`, `dqn.py`, `networks.py`, `controllers.py` | `results/train.csv`, `eval.csv`, `weights/*.npz`, `progress.json` |
| `analyze --results results` | `analyze.py` | `results/tables/*.csv`, `results/figures/*.png`, `summary.md` |
| `coord --episodes 6` | `coordination_demo.py` → `train.py` on `pair` network | `results_pair/coordination.csv`, timelines, `phase_timeline.png` |
| `visual --model proposed ...` | `visual_demo.py` → SUMO GUI + TraCI + weights | GUI window; live metrics in terminal |

---

## 4. A simple way to explain it to anyone

> "Imagine four traffic police officers at four junctions. Each can see only their own queues — unless we give them a radio that tells them what the officers at the next junctions see. We train them with one shared rulebook: they get a score that punishes long queues, frequent stops, unfair lanes and blocking the next junction, and half of their neighbours' score is added to theirs so they cooperate. We put them in a virtual city (SUMO) with random rush-hour traffic, run this thousands of times, and compare them with ordinary fixed timers, car-actuated lights and 'smart' officers working alone. They cut waiting time by up to 35%, and in the two-junction test they keep a much cleaner green wave — and you can watch them work live in the demo."

**Suggested 60-second spoken walkthrough:** "We start by proving the code is correct — `test_basic`, `test_components`. Then `experiments` trains and tests all ten controllers under four traffic demands. `analyze` turns the raw results into the tables and significance tests. `coord` shows the neighbour-coordination benefit directly, and `visual` lets you watch the trained agent control the intersection. All of this is driven by `demo`."
