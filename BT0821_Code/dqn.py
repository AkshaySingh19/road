"""Double DQN in pure NumPy (report Eq. 6-7).

Two hidden layers of 128 ReLU units, Adam, Huber loss, epsilon-greedy
exploration and a hard target-network update. One instance is shared by all
junctions in the proposed controller; IDQN uses one instance per junction.
"""
import numpy as np

from config import DQNConfig


class ReplayBuffer:
    def __init__(self, capacity, obs_dim, seed=0):
        self.capacity = int(capacity)
        self.s = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.a = np.zeros(capacity, dtype=np.int64)
        self.r = np.zeros(capacity, dtype=np.float32)
        self.s2 = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.d = np.zeros(capacity, dtype=np.float32)
        self.n, self.i = 0, 0
        self.rng = np.random.default_rng(seed)

    def add(self, s, a, r, s2, done):
        k = self.i
        self.s[k] = s
        self.a[k] = a
        self.r[k] = r
        self.s2[k] = s2
        self.d[k] = float(done)
        self.i = (k + 1) % self.capacity
        self.n = min(self.n + 1, self.capacity)

    def sample(self, batch):
        idx = self.rng.integers(0, self.n, size=batch)
        return self.s[idx], self.a[idx], self.r[idx], self.s2[idx], self.d[idx]


def _relu(x):
    return np.maximum(x, 0.0)


class DoubleDQN:
    def __init__(self, obs_dim, n_actions=2, cfg: DQNConfig = None, seed=0):
        self.cfg = cfg or DQNConfig()
        self.rng = np.random.default_rng(seed)
        h = self.cfg.hidden
        self.online = self._init(obs_dim, h, n_actions, seed)
        self.target = {k: v.copy() for k, v in self.online.items()}
        self.m = {k: np.zeros_like(v) for k, v in self.online.items()}
        self.v = {k: np.zeros_like(v) for k, v in self.online.items()}
        self.buffer = ReplayBuffer(self.cfg.buffer_size, obs_dim, seed + 1)
        self.steps = 0
        self.losses = []

    @staticmethod
    def _init(d, h, n, seed):
        rng = np.random.default_rng(seed)
        # He initialisation for ReLU layers
        return {
            "W1": (rng.standard_normal((d, h)) * np.sqrt(2.0 / d)).astype(np.float32),
            "b1": np.zeros(h, dtype=np.float32),
            "W2": (rng.standard_normal((h, h)) * np.sqrt(2.0 / h)).astype(np.float32),
            "b2": np.zeros(h, dtype=np.float32),
            "W3": (rng.standard_normal((h, n)) * np.sqrt(2.0 / h)).astype(np.float32),
            "b3": np.zeros(n, dtype=np.float32),
        }

    @staticmethod
    def _forward(p, x):
        z1 = x @ p["W1"] + p["b1"]
        h1 = _relu(z1)
        z2 = h1 @ p["W2"] + p["b2"]
        h2 = _relu(z2)
        q = h2 @ p["W3"] + p["b3"]
        return q, (x, z1, h1, z2, h2)

    def q_values(self, obs):
        x = np.atleast_2d(np.asarray(obs, dtype=np.float32))
        return self._forward(self.online, x)[0]

    def act(self, obs, eps=0.0):
        if self.rng.random() < eps:
            return int(self.rng.integers(0, self.online["b3"].shape[0]))
        return int(np.argmax(self.q_values(obs)[0]))

    def store(self, s, a, r, s2, done):
        self.buffer.add(s, a, r, s2, done)

    def can_learn(self):
        return self.buffer.n >= self.cfg.learn_start

    def learn(self, gradient_steps=1):
        if not self.can_learn():
            return None
        for _ in range(gradient_steps):
            s, a, r, s2, d = self.buffer.sample(self.cfg.batch_size)
            q, (x, z1, h1, z2, h2) = self._forward(self.online, s)
            q2, _ = self._forward(self.online, s2)
            q2t, _ = self._forward(self.target, s2)
            best = np.argmax(q2, axis=1)
            y = r + self.cfg.gamma * (1.0 - d) * q2t[np.arange(len(r)), best]
            err = q[np.arange(len(a)), a] - y
            delta = self.cfg.huber_delta
            dq = np.zeros_like(q)
            dq[np.arange(len(a)), a] = np.clip(err, -delta, delta) / len(a)
            self.losses.append(float(np.mean(np.where(np.abs(err) <= delta,
                                                      0.5 * err ** 2,
                                                      delta * (np.abs(err) - 0.5 * delta)))))

            g = {}
            g["W3"] = h2.T @ dq
            g["b3"] = dq.sum(axis=0)
            dh2 = dq @ self.online["W3"].T
            dz2 = dh2 * (z2 > 0)
            g["W2"] = h1.T @ dz2
            g["b2"] = dz2.sum(axis=0)
            dh1 = dz2 @ self.online["W2"].T
            dz1 = dh1 * (z1 > 0)
            g["W1"] = x.T @ dz1
            g["b1"] = dz1.sum(axis=0)

            self.steps += 1
            self._adam(g)
            if self.steps % self.cfg.target_update == 0:
                self.target = {k: v.copy() for k, v in self.online.items()}
        return self.losses[-1] if self.losses else None

    def _adam(self, grads):
        b1, b2, eps = 0.9, 0.999, 1e-8
        t = self.steps
        for k, g in grads.items():
            self.m[k] = b1 * self.m[k] + (1 - b1) * g
            self.v[k] = b2 * self.v[k] + (1 - b2) * g * g
            mhat = self.m[k] / (1 - b1 ** t)
            vhat = self.v[k] / (1 - b2 ** t)
            self.online[k] -= (self.cfg.lr * mhat / (np.sqrt(vhat) + eps)).astype(np.float32)

    def save(self, path):
        np.savez_compressed(path, **self.online, steps=np.array(self.steps))

    def load(self, path):
        data = np.load(path)
        self.online = {k: data[k] for k in self.online}
        self.target = {k: v.copy() for k, v in self.online.items()}
        return self
