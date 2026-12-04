# Neighbour-aware multi-agent Double DQN for traffic signal control (SUMO)

Working implementation of the capstone report *"Neighbour-aware multi-agent Double DQN with a composite reward
for coordinated traffic signal control"*. Every intersection is an agent that picks its next green (north-south or
east-west) every 5 s, receives a message from its adjacent signals, and is trained with one shared Double DQN.

## Project demo (one command)
```bash
python demo.py                           # full showcase: environment, live tests, live SUMO run, results, artifacts
demo                                     # same, via the installed shortcut (works from any folder)
powershell -ExecutionPolicy Bypass -File demo.ps1     # same, via PowerShell launcher
python demo.py --quick                   # skip the live SUMO simulation (~2 s)
python demo.py --duration 300            # longer live simulation
```
Shortcut commands installed on PATH (all work from any folder, and forward arguments):
`demo`, `test_basic`, `test_components`, `experiments` (alias `run_experiments`),
`analyze`, `coord` (alias `coordination_demo`), `visual` (alias `visual_demo`).
The demo is self-contained: it runs the real self-checks, drives a trained Double DQN agent through a live
headless 2x2 SUMO simulation, and prints the experimental results and generated artifacts. Add `--no-color`
for plain text (useful when redirecting output to a file).

## Documentation
- [README_QUICKSTART.md](README_QUICKSTART.md) — how to run everything (commands, order, troubleshooting).
- [Understanding the project.md](Understanding%20the%20project.md) — file-by-file explanation of what the code does and what to say about each part.

## Install and quick start
```bash
pip install -r requirements.txt          # SUMO is installed from PyPI (eclipse-sumo), no separate install needed
python tests/test_basic.py               # 5 self-checks (gradients, DQN toy task, env, min-green, baselines)

# scaled experiment used for the MTE results (about 25 min on one CPU)
python run_experiments.py --net grid2x2 --episodes 40 --budget 235     # re-run until it prints ALL DONE (resumable)
python analyze.py --results results                                   # tables, Welch t-tests, figures

# two connected signals (coordination demo)
python coordination_demo.py --episodes 40 --budget 200                # re-run until all 6 models exist

# full-scale protocol from the report
python run_experiments.py --net grid3x3 --episodes 300 --episode-len 3600 --warmup 300 \
       --seeds 0 1 2 3 4 --eval-seeds 101 102 103 104 105 106 107 108 109 110 --ablation-seeds 0 1 2 3 4
```

## Files
| File | Purpose |
|---|---|
| `config.py` | all settings (report Table IV), demand levels, ablation definitions |
| `networks.py` | netgenerate-based 2x2 / 3x3 / 1x5 corridor / 2-signal "pair" networks and Poisson demand with direction ratio and surge |
| `env.py` | SUMO (libsumo) multi-agent environment: observation with 4 neighbour slots, min/max green, yellow, composite reward with lambda blending, tripinfo metrics, green-wave offset error |
| `dqn.py` | Double DQN in pure NumPy (2x128 ReLU, Adam, Huber loss, hard target update) |
| `controllers.py` | Webster fixed-time, SUMO actuated, Max Pressure |
| `train.py` | proposed controller, independent DQN, ablations A1-A5, `linked` / `unlinked` demo variants |
| `evaluate.py` | evaluation scenarios low / medium / high / surge |
| `run_experiments.py`, `analyze.py` | experiment pipeline, tables, Welch tests, figures |
| `coordination_demo.py` | two connected signals A0-B0, coordination metrics and phase timeline |
| `results/`, `results_pair/` | CSVs, tables, figures and trained weights from the runs described below |

## What is implemented (report section -> code)
* Observation (Eq. 2): phase one-hot, elapsed green, lane halting ratio, lane density, outgoing-lane occupancy,
  4 neighbour slots [present, phase, elapsed green, mean halting ratio] with mask -> `env._observe`
* Reward (Eq. 3-5): queue, stops, fairness (std of lane halting ratios), spillback; blended with neighbours by lambda -> `env._reward`
* Double DQN with shared parameters, hard target update, Huber loss (Eq. 6-7) -> `dqn.py`, `train.py`
* Baselines: Webster, actuated (SUMO built-in, same min/max green), Max Pressure, independent DQN (local obs, local queue reward, one network per intersection)
* Ablations: A1 no neighbours, A2 no spillback term, A3 no fairness term, A4 lambda = 0, A5 trained on one demand level
* Metrics: waiting time, travel time, queue, throughput, stops per vehicle, corridor travel time, CO2 (SUMO HBEFA4), spillback fraction, offset error

## Deviations from the report (please state them in your report)
1. **Demand recalibrated.** The report's 300/500/700 veh/h per entry leaves the 300 m two-lane grids lightly loaded
   (queues < 1 vehicle/lane), and the report asks for calibration. Used: low 600, medium 900, high 1200; surge 900 -> 1350 veh/h with a 3:1 ratio.
2. **Scaled-down experiment** (single CPU, 300 s per tool call): 2x2 grid, 900 s episodes with 90 s warm-up, 40 training episodes,
   2 training seeds for proposed / IDQN, 1 seed per ablation, 3 unseen evaluation seeds per scenario.
   Report protocol: 3x3, 3600 s, 300 episodes, 5 seeds, 10 evaluation seeds. DQN settings changed for the short run:
   target update every 250 learning steps (report 500), 2 gradient steps per environment step, learning starts after 500 samples.
3. **NumPy instead of PyTorch** (same algorithm, no framework dependency).
4. Webster plans use the nominal demand of the scenario (a fixed plan cannot see a surge).
5. 3x3 and 1x5 corridor networks are generated and smoke-tested; the experiments reported here were run on 2x2 and on the 2-signal pair.
6. Welch tests use episode-level samples (train seeds x evaluation seeds), which slightly overstates independence.

## Writing the paper
The paper draft lives in `paper/`:
* `paper/draft.md` — full draft (introduction, related work, formulation, method, setup, results skeleton, discussion, conclusion). Numeric placeholders are marked `[RESULT: ...]` or `[X]`.
* `paper/references.bib` — bibliography used by the related-work section.
* `paper/main.tex` — LaTeX source generated from the Markdown draft with pandoc.
* `paper/draft.html` and `paper/draft.pdf` — readable versions (Chrome headless was used for the PDF).

Rebuild the paper after changing the draft:
```bash
cd paper
pandoc draft.md -f markdown -t latex --standalone --citeproc --bibliography=references.bib -o main.tex
pandoc draft.md -f markdown -t html5 --standalone --citeproc --bibliography=references.bib --embed-resources -o draft.html
python fill_results.py                       # fill placeholders from results/ and results_pair/
```

## Relation to the GitHub repository (cts198859/deeprl_signal_control)
The repository (MA2C, IA2C, IQL on 5x5 grid and Monaco, Python 3.5 / TensorFlow 1.12 / SUMO 1.1.0) was used as a design
reference (neighbour map, per-intersection phase handling, evaluation logging). Its code was not run here because its software stack is
obsolete; this project is a fresh implementation of the report's method on a current SUMO.
