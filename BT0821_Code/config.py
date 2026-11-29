"""Default settings for the neighbour-aware multi-agent Double DQN traffic signal project.

Values follow Table IV and Section IV/V of the capstone report.
"""
from dataclasses import dataclass, field, replace


@dataclass
class EnvConfig:
    # signal timing (report Sec. IV-B)
    delta_t: int = 5          # decision interval (s)
    yellow: int = 3           # yellow time (s)
    min_green: int = 10
    max_green: int = 60
    # episode (report Sec. V-A uses 3600 s with 300 s warm-up)
    episode_len: int = 3600
    warmup: int = 300
    # network
    link_length: float = 300.0
    speed_limit: float = 13.89
    veh_space: float = 7.5    # vehicle length + min gap, used for lane capacity
    # observation (report Eq. 2)
    n_neighbors: int = 4
    use_neighbors: bool = True
    # reward (report Eq. 3-5): weights w_Q, w_S, w_F, w_B
    w_q: float = 1.0
    w_s: float = 0.5
    w_f: float = 0.25
    w_b: float = 0.5
    theta_b: float = 0.6      # spillback threshold
    blend_lambda: float = 0.3  # neighbour reward blending (Eq. 5)
    local_only_obs: bool = False   # IDQN: no downstream occupancy, no neighbours
    queue_only_reward: bool = False  # IDQN: reward = -Q


@dataclass
class DQNConfig:
    lr: float = 5e-4
    gamma: float = 0.95
    hidden: int = 128
    batch_size: int = 128
    buffer_size: int = 50000
    target_update: int = 500
    eps_start: float = 1.0
    eps_end: float = 0.05
    eps_decay_frac: float = 0.6   # fraction of training steps for linear decay
    learn_start: int = 1000
    huber_delta: float = 1.0


# demand scenarios (report Table III): flow per entry edge (veh/h)
# Report Table III gives 300/500/700 veh/h as initial values to be calibrated; on the 300 m two-lane grids they
# leave the network lightly loaded, so they are re-calibrated to low / moderate / near-saturation.
LEVELS = {"low": 600, "medium": 900, "high": 1200}
RATIOS = [1.0, 2.0, 3.0]
SURGE = {"base": 900, "peak": 1350, "ratio": 3.0, "start_frac": 0.35, "end_frac": 0.60}

# ablations (report Sec. V-B)
ABLATIONS = {
    "A1_no_neighbors": dict(env=dict(use_neighbors=False)),
    "A2_no_spillback": dict(env=dict(w_b=0.0)),
    "A3_no_fairness": dict(env=dict(w_f=0.0)),
    "A4_lambda0": dict(env=dict(blend_lambda=0.0)),
    "A5_single_demand": dict(train_single_demand=True),
}
