"""Evaluation helpers (thin wrapper around the rollout logic in train.py)."""
from train import SCENARIOS, evaluate_model, rollout

__all__ = ["SCENARIOS", "evaluate_model", "rollout"]
