"""Targeted tests for the four components named in integrity unresolved item U-1:
composite reward, neighbour blending, Double-DQN target update, Welch pipeline.
Run: python tests/test_method_components.py
"""
import os
import sys
import tempfile

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import DQNConfig, EnvConfig
from dqn import DoubleDQN
from env import COMPASS, TrafficEnv
from networks import generate_net


def check(name, fn):
    fn()
    print("PASS:", name)


def test_composite_reward_and_blending():
    cfg = EnvConfig(episode_len=40, warmup=0, blend_lambda=0.3)
    net = generate_net("grid2x2", directory=tempfile.mkdtemp())
    env = TrafficEnv(net, cfg)
    env.reset(seed=0, level=600)
    # Deterministic detector state: junction 0 congested, the rest light.
    for i, node in enumerate(env.nodes):
        x = np.full(node.n_in, 0.8 if i == 0 else 0.2)
        d = np.full(node.n_in, 0.3)
        u = np.full(node.n_out, 0.7)
        env._cache[i] = (x, d, u)
    env.stops[:] = 2.0

    local = []
    for i, node in enumerate(env.nodes):
        x = env._cache[i][0]
        Q = x.mean()
        S = min(env.stops[i] / node.cap_in.sum(), 1.0)
        F = x.std()
        B = np.mean(np.maximum(0.0, env._cache[i][2] - cfg.theta_b) / (1.0 - cfg.theta_b))
        local.append(-(cfg.w_q * Q + cfg.w_s * S + cfg.w_f * F + cfg.w_b * B))
    local = np.array(local)
    expected = np.array([
        (1 - cfg.blend_lambda) * local[i] + cfg.blend_lambda *
        np.mean([local[env.index[node.neighbor[c]]]
                 for c in COMPASS if node.neighbor[c] is not None])
        for i, node in enumerate(env.nodes)
    ])
    got = env._reward()
    assert np.allclose(got, expected), (got, expected)
    assert not np.allclose(got, local), "blending had no effect"
    env.close()


def test_double_dqn_target_update():
    cfg = DQNConfig(hidden=8, batch_size=8, learn_start=4, target_update=3)
    agent = DoubleDQN(4, 2, cfg=cfg, seed=0)
    rng = np.random.default_rng(1)
    for _ in range(40):
        s = rng.random(4).astype(np.float32)
        agent.store(s, int(rng.integers(2)), float(rng.normal()),
                    rng.random(4).astype(np.float32), False)
    assert agent.can_learn()
    for step in range(1, 7):
        agent.learn()
        if step % cfg.target_update == 0:
            assert np.allclose(agent.target["W1"], agent.online["W1"]), f"target not synced at {step}"
        elif step > 1:
            assert not np.allclose(agent.target["W1"], agent.online["W1"]), f"target synced too early at {step}"
    assert np.isfinite(agent.losses).all()


def test_welch_pipeline():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ev = pd.read_csv(os.path.join(base, "results", "eval.csv"))
    wt = pd.read_csv(os.path.join(base, "results", "tables", "welch_tests.csv"))
    assert len(wt) == 36
    for _, row in wt.iterrows():
        sub = ev[ev.scenario == row.scenario]
        a = sub[sub.model == "proposed"]["avg_wait_s"].values
        b = sub[sub.model == row.comparator]["avg_wait_s"].values
        assert len(a) == len(b) == 3
        t, p = stats.ttest_ind(a, b, equal_var=False)
        improvement = 100.0 * (b.mean() - a.mean()) / b.mean()
        assert abs(p - row.p_value) < 1e-6, (row.scenario, row.comparator, p, row.p_value)
        assert abs(improvement - row.improvement_pct) < 1e-3


if __name__ == "__main__":
    check("composite reward + neighbour blending", test_composite_reward_and_blending)
    check("Double-DQN target update", test_double_dqn_target_update)
    check("Welch pipeline recomputation", test_welch_pipeline)
    print("\nALL THREE TARGETED COMPONENT CHECKS PASSED")
