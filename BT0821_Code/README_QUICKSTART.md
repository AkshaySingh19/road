# README — How to Run the Project

Everything below is run from **PowerShell**. Shortcut commands are installed on your PATH, so they work from any folder. For what the code does, read [Understanding the project.md](Understanding%20the%20project.md).

---

## 1. Start here — one command

```powershell
demo
```

This runs the complete showcase in about 4 seconds: environment check → real self-checks → a live trained agent driving SUMO → results tables → generated artifacts.

Plain text version (no colours, useful for saving output):

```powershell
demo --no-color
```

Longer live simulation:

```powershell
demo --duration 300
```

Skip the live simulation (about 2 seconds):

```powershell
demo --quick
```

---

## 2. Full walkthrough — run in this order

```powershell
test_basic
test_components
experiments --net grid2x2 --episodes 40 --episode-len 900 --warmup 90 --budget 235 --seeds 0 1 --eval-seeds 101 102 103 --results results
analyze --results results
coord --episodes 6
visual --model proposed --scenario medium --speed 5
```

| Step | Command | Expected output | What it proves |
|---|---|---|---|
| 1 | `test_basic` | `ALL 5 CHECKS PASSED` | Gradients, observation, timing, baselines, SUMO rollout work |
| 2 | `test_components` | `ALL THREE TARGETED COMPONENT CHECKS PASSED` | Reward blending, target update and Welch tests are correct |
| 3 | `experiments ...` | `ALL DONE` (after several runs) | All 10 controllers trained and evaluated on 4 demand scenarios |
| 4 | `analyze --results results` | tables + figures regenerated | Evidence: means, Welch t-tests, plots |
| 5 | `coord --episodes 6` | `coordination.csv`, `phase_timeline.png` | Linked vs unlinked coordination benefit |
| 6 | `visual ...` | SUMO GUI opens | Trained agent controls signals live |

**Important:** step 3 stops after 235 seconds and prints `NOT DONE YET — re-run the same command to resume.` Keep re-running the **same** command until it prints `ALL DONE`. This is a checkpoint system, not a failure.

**Short on time?** Just run `demo` and then `visual --model proposed --scenario medium --speed 5`. Steps 1, 3 (results), 4 and 5 are already displayed by `demo`.

---

## 3. Shortcut commands

| Shortcut | Original command |
|---|---|
| `demo` | `python demo.py` |
| `test_basic` | `python tests\test_basic.py` |
| `test_components` | `python tests\test_method_components.py` |
| `experiments` | `python run_experiments.py` |
| `run_experiments` | `python run_experiments.py` (alias) |
| `analyze` | `python analyze.py` |
| `coord` | `python coordination_demo.py` |
| `coordination_demo` | `python coordination_demo.py` (alias) |
| `visual` | `python visual_demo.py` |
| `visual_demo` | `python visual_demo.py` (alias) |

All shortcuts `cd` into `D:\harshitaCapstone\BT0821_Code` first and forward your arguments. They live in `C:\Users\aksha\AppData\Local\Programs\Python\Python310\Scripts\`.

You can also use the original commands after `cd D:\harshitaCapstone\BT0821_Code`:

```powershell
python demo.py
python tests\test_basic.py
python run_experiments.py --net grid2x2 --episodes 40 --budget 235
```

---

## 4. Other options worth trying

```powershell
visual --model actuated --scenario surge --speed 5    # compare a baseline under surge demand
visual --model idqn --scenario medium --speed 5        # independent DQN (no neighbours)
coord --episodes 40                                    # longer coordination training
analyze --results results_repro                        # analyse the reproducibility run
```

In the SUMO GUI, press **Play (▶)** to start the simulation. Colours mean: green = go, yellow = transition, red = stop.

---

## 5. Where things are

- `results/eval.csv`, `results/train.csv` — raw experiment data
- `results/tables/`, `results/figures/`, `results/summary.md` — generated evidence
- `results/weights/` — trained policies (`.npz`)
- `results_pair/` — two-signal coordination demo outputs
- `paper/draft.pdf`, `paper/main.tex` — the write-up

---

## 6. Troubleshooting

- **"`test_basic.py` is not recognized"** — `.py` files cannot be run by bare name in PowerShell. Type `test_basic` (shortcut) or `python tests\test_basic.py`.
- **"`.\run_experiments.py` does nothing"** — Windows opens `.py` files through file association, detaching them from the terminal. Always call through `python` or use the shortcut.
- **"`NOT DONE YET`"** — normal; re-run the same `experiments` command until `ALL DONE`.
- **SUMO GUI does not open** — check that SUMO is installed (`sumo --version`) and use the `visual` shortcut.
- **No colours in output** — add `--no-color`, or use a modern Windows Terminal.
