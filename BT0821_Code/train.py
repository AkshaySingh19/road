"""Training and rollout logic for the proposed controller, IDQN and ablations."""
import csv
import json
import os
import time
from dataclasses import replace

import numpy as np

from config import DQNConfig, EnvConfig, LEVELS, SURGE
from controllers import max_pressure_actions, write_program
from dqn import DoubleDQN
from env import TrafficEnv

MODEL_SPECS = {
    "proposed":        dict(kind="shared", env={}),
    "idqn":            dict(kind="independent", env=dict(use_neighbors=False,
                                                         local_only_obs=True,
                                                         queue_only_reward=True)),
    "A1_no_neighbors": dict(kind="shared", env=dict(use_neighbors=False)),
    "A2_no_spillback": dict(kind="shared", env=dict(w_b=0.0)),
    "A3_no_fairness":  dict(kind="shared", env=dict(w_f=0.0)),
    "A4_lambda0":      dict(kind="shared", env=dict(blend_lambda=0.0)),
    "A5_single_demand": dict(kind="shared", env={}, single_demand=True),
}
BASELINES = ("webster", "actuated", "max_pressure")
TRAINABLE = tuple(MODEL_SPECS)
ALL_MODELS = TRAINABLE + BASELINES

SCENARIOS = {
    "low":    dict(level=LEVELS["low"], ratio=1.0, surge=False),
    "medium": dict(level=LEVELS["medium"], ratio=1.0, surge=False),
    "high":   dict(level=LEVELS["high"], ratio=1.0, surge=False),
    "surge":  dict(level=SURGE["base"], ratio=SURGE["ratio"], surge=True),
}
TRAIN_DEMAND = [dict(level=v, ratio=r, surge=False)
                for v in (LEVELS["low"], LEVELS["medium"], LEVELS["high"])
                for r in (1.0, 2.0, 3.0)] + \
               [dict(level=SURGE["base"], ratio=SURGE["ratio"], surge=True)]


def env_config(model, episode_len=None, warmup=None, corridor=False):
    spec = MODEL_SPECS[model]
    kw = dict(spec["env"])
    if episode_len is not None:
        kw["episode_len"] = episode_len
    if warmup is not None:
        kw["warmup"] = warmup
    return replace(EnvConfig(), **kw)


def make_agents(model, obs_dim, n_agents, seed, dqn_cfg=None):
    spec = MODEL_SPECS[model]
    cfg = dqn_cfg or DQNConfig()
    if spec["kind"] == "shared":
        a = DoubleDQN(obs_dim, cfg=cfg, seed=seed)
        return [a] * n_agents, [a]
    nets = [DoubleDQN(obs_dim, cfg=cfg, seed=seed + i) for i in range(n_agents)]
    return nets, nets


def eps_schedule(episode, total, cfg=None):
    cfg = cfg or DQNConfig()
    frac = max(1.0, cfg.eps_decay_frac * total)
    return float(max(cfg.eps_end, cfg.eps_start - (cfg.eps_start - cfg.eps_end) * episode / frac))


def _append_csv(path, row):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    exists = os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if not exists:
            w.writeheader()
        w.writerow(row)


def load_progress(path):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def save_progress(path, done):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(sorted(done), f)


def rollout(env, controllers, seed, demand, program=None, eps=0.0,
            learn=False, gradient_steps=2, tag="roll", corridor=False,
            max_pressure=False):
    """Run one episode and return (metrics, info). controllers are per-agent DQNs."""
    obs = env.reset(seed=seed, level=demand["level"], ratio=demand["ratio"],
                    surge=demand["surge"], program=program, tag=tag)
    losses = []
    while True:
        if max_pressure:
            actions = max_pressure_actions(env)
        elif program is not None:
            actions = None
        else:
            actions = [c.act(obs[i], eps) for i, c in enumerate(controllers)]
        obs2, rewards, done = env.step(actions)
        if learn and actions is not None:
            for i, c in enumerate(controllers):
                c.store(obs[i], int(actions[i]), float(rewards[i]), obs2[i], done)
            if all(c.can_learn() for c in controllers):
                for c in {id(x): x for x in controllers}.values():
                    loss = c.learn(gradient_steps=gradient_steps)
                    if loss is not None:
                        losses.append(loss)
        obs = obs2
        if done:
            break
    metrics = env.episode_metrics()  # closes SUMO
    return metrics, {"episode_loss": float(np.mean(losses)) if losses else float("nan")}


def train_model(net_file, model, episodes, seed, results_dir="results",
                episode_len=None, warmup=None, budget=None, start_time=None,
                corridor=False, gradient_steps=2, progress=None, dqn_cfg=None):
    """Train one model/seed; resumable via `progress` (set of done keys)."""
    t0 = start_time or time.monotonic()
    progress_path = os.path.join(results_dir, "progress.json")
    done = load_progress(progress_path) if progress is None else progress
    env = TrafficEnv(net_file, env_config(model, episode_len, warmup, corridor),
                     work_dir=os.path.join(results_dir, "tmp"), corridor=corridor)
    controllers, unique = make_agents(model, env.obs_dim, env.n_agents, seed, dqn_cfg)
    spec = MODEL_SPECS[model]
    weights_dir = os.path.join(results_dir, "weights")
    os.makedirs(weights_dir, exist_ok=True)
    completed = 0
    newly_trained = 0
    for ep in range(episodes):
        key = f"train|{model}|{seed}|{ep}"
        if key in done:
            completed += 1
            continue
        demand = (TRAIN_DEMAND[0] if spec.get("single_demand")
                  else TRAIN_DEMAND[(ep + 7 * seed) % len(TRAIN_DEMAND)])
        eps = eps_schedule(ep, episodes)
        metrics, info = rollout(env, controllers, seed * 10000 + ep, demand,
                                eps=eps, learn=True, gradient_steps=gradient_steps,
                                tag=f"train_{model}_{seed}_{ep}", corridor=corridor)
        _append_csv(os.path.join(results_dir, "train.csv"), {
            "model": model, "seed": seed, "episode": ep,
            "level": demand["level"], "ratio": demand["ratio"], "surge": demand["surge"],
            "epsilon": eps, "loss": info["episode_loss"],
            **{k: metrics[k] for k in ("avg_wait_s", "avg_travel_s", "avg_queue",
                                       "throughput", "stops_per_veh", "spillback_frac")},
        })
        done.add(key)
        save_progress(progress_path, done)
        completed += 1
        newly_trained += 1
        if budget is not None and time.monotonic() - t0 >= budget:
            env.close()
            return False, completed
    # Only write weights when this call actually trained (or no weights exist yet).
    # On a fully resumed run the fresh agents are untrained; saving them would
    # silently destroy the trained policy and invalidate the published results.
    expected = [os.path.join(weights_dir, f"{model}_{seed}_{k}.npz")
                for k in range(len(unique))]
    if newly_trained > 0 or not all(os.path.exists(p) for p in expected):
        for k, agent in enumerate(unique):
            agent.save(expected[k])
    env.close()
    return True, completed


def evaluate_model(net_file, model, seeds, scenarios, results_dir="results",
                   episode_len=None, warmup=None, budget=None, start_time=None,
                   corridor=False, progress=None):
    """Evaluate a model (trained or baseline) on every scenario/seed."""
    t0 = start_time or time.monotonic()
    progress_path = os.path.join(results_dir, "progress.json")
    done = load_progress(progress_path) if progress is None else progress
    trained = model in TRAINABLE
    env = TrafficEnv(net_file, env_config(model if trained else "proposed",
                                          episode_len, warmup, corridor),
                     work_dir=os.path.join(results_dir, "tmp"), corridor=corridor)
    controllers = []
    if trained:
        for k in range(env.n_agents):
            path = os.path.join(results_dir, "weights", f"{model}_{seeds[0]}_{k if MODEL_SPECS[model]['kind'] == 'independent' else 0}.npz")
            if not os.path.exists(path):
                # fall back to any available seed
                cands = [f for f in os.listdir(os.path.dirname(path))
                         if f.startswith(f"{model}_") and f.endswith(f"_{k}.npz" if MODEL_SPECS[model]['kind'] == 'independent' else "_0.npz")]
                if cands:
                    path = os.path.join(os.path.dirname(path), sorted(cands)[0])
            controllers.append(DoubleDQN(env.obs_dim).load(path) if os.path.exists(path) else DoubleDQN(env.obs_dim))
    program_file = os.path.join(results_dir, "tmp", f"program_{model}.add.xml")
    os.makedirs(os.path.dirname(program_file), exist_ok=True)
    n_done = 0
    for scenario_name in scenarios:
        demand = SCENARIOS[scenario_name]
        for seed in seeds:
            key = f"eval|{model}|{scenario_name}|{seed}"
            if key in done:
                n_done += 1
                continue
            program = None
            if model in ("webster", "actuated"):
                program = write_program(env, "fixed" if model == "webster" else "actuated",
                                        program_file, level=demand["level"],
                                        ratio=demand["ratio"])
            metrics, _ = rollout(env, controllers, seed, demand, program=program,
                                 max_pressure=(model == "max_pressure"),
                                 tag=f"eval_{model}_{scenario_name}_{seed}",
                                 corridor=corridor)
            _append_csv(os.path.join(results_dir, "eval.csv"), {
                "model": model, "scenario": scenario_name, "seed": seed,
                **metrics,
            })
            done.add(key)
            save_progress(progress_path, done)
            n_done += 1
            if budget is not None and time.monotonic() - t0 >= budget:
                env.close()
                return False, n_done
    env.close()
    return True, n_done
