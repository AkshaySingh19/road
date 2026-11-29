"""Five self-checks: run with `python tests/test_basic.py`."""
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import DQNConfig, EnvConfig
from controllers import max_pressure_actions, webster_plan
from dqn import DoubleDQN
from env import TrafficEnv
from networks import generate_net, write_routes


def check(name, fn):
    fn()
    print(f"PASS: {name}")


def test_dqn_gradients():
    rng = np.random.default_rng(0)
    a = DoubleDQN(8, 2, DQNConfig(batch_size=32, learn_start=10, hidden=16, target_update=5), seed=0)
    x = rng.normal(size=(300, 8)).astype(np.float32)
    y = (x[:, 0] > 0).astype(np.int64)
    for _ in range(300):
        i = rng.integers(300)
        a.store(x[i], y[i], 1.0 if a.q_values(x[i])[0, y[i]] < 0 else 0.0, x[i], False)
        a.learn()
    assert np.all(np.isfinite(a.online["W1"])), "non-finite DQN weights"
    assert a.losses[-1] < a.losses[0], "DQN loss did not decrease"
    check("DQN gradients and loss decrease", lambda: None)


def test_env_observation_and_min_green():
    net = generate_net("grid2x2", directory=tempfile.mkdtemp())
    env = TrafficEnv(net, EnvConfig(episode_len=60, warmup=0))
    obs = env.reset(seed=0, level=600)
    assert obs.shape[0] == env.n_agents == 4
    assert obs.shape[1] == env.obs_dim
    assert np.all(np.isfinite(obs))
    # before min green the requested phase must be ignored
    want = 1 - env.phase[0]
    env.step([want] * env.n_agents)
    assert env.phase[0] == 0, "min-green constraint violated"
    env.close()
    check("environment observation shape and min-green", lambda: None)


def test_baselines():
    g_ns, g_ew, c = webster_plan(900, 2.0)
    assert g_ns > 0 and g_ew > 0 and c >= 30
    net = generate_net("grid2x2", directory=tempfile.mkdtemp())
    env = TrafficEnv(net, EnvConfig(episode_len=60, warmup=0))
    env.reset(seed=0, level=600)
    acts = max_pressure_actions(env)
    assert len(acts) == env.n_agents and all(a in (0, 1) for a in acts)
    env.close()
    check("Webster plan and Max Pressure actions", lambda: None)


def test_networks_and_routes():
    net = generate_net("grid3x3", directory=tempfile.mkdtemp())
    route = os.path.join(tempfile.mkdtemp(), "r.rou.xml")
    n = write_routes(net, route, seed=3, duration=900, level=900, ratio=2.0, surge=True)
    assert n > 0 and os.path.getsize(route) > 100
    check("network generation and Poisson routes", lambda: None)


def test_short_rollout():
    net = generate_net("pair", directory=tempfile.mkdtemp())
    env = TrafficEnv(net, EnvConfig(episode_len=90, warmup=0))
    env.reset(seed=1, level=600)
    while True:
        _, _, done = env.step(max_pressure_actions(env))
        if done:
            break
    m = env.episode_metrics()
    assert np.isfinite(m["avg_wait_s"]) and m["throughput"] > 0
    check("short SUMO rollout and metrics", lambda: None)


if __name__ == "__main__":
    test_dqn_gradients()
    test_env_observation_and_min_green()
    test_baselines()
    test_networks_and_routes()
    test_short_rollout()
    print("\nALL 5 CHECKS PASSED")
