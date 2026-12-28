"""Causal probe-value check in the engineered indistinguishable-noise worlds.

The X-memory label is informative; the Z-memory observation is identical in
both worlds. This is a controlled information test, not hardware evidence.
Expected future logical risk is evaluated exactly given the hidden world.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


TRAJECTORIES = 2000
BATCHES = 60
SWITCH_PROBABILITY = 0.03
PROBE_PERIOD = 5
PROBE_SHOTS = 100
HIGH_RATE = 0.09
LOW_RATE = 0.01
DECISION_THRESHOLD = 4


def summary(risk: np.ndarray, shots: int) -> dict:
    by_trajectory = np.mean(risk, axis=1)
    mean = float(np.mean(by_trajectory))
    se = float(np.std(by_trajectory, ddof=1) / np.sqrt(TRAJECTORIES))
    return {
        "expected_logical_failure_rate": mean,
        "trajectory_normal_95_percent_interval": [mean - 1.96 * se, mean + 1.96 * se],
        "probe_shots_per_trajectory": shots,
    }


def main() -> None:
    rng = np.random.default_rng(314159)
    state = np.zeros((TRAJECTORIES, BATCHES), dtype=np.bool_)
    state[:, 0] = rng.random(TRAJECTORIES) < 0.5
    switches = rng.random((TRAJECTORIES, BATCHES - 1)) < SWITCH_PROBABILITY
    for batch in range(1, BATCHES):
        state[:, batch] = state[:, batch - 1] ^ switches[:, batch - 1]
    action_x = np.zeros(TRAJECTORIES, dtype=np.bool_)
    action_random = np.zeros(TRAJECTORIES, dtype=np.bool_)
    x_risk = np.empty_like(state, dtype=np.float64)
    random_risk = np.empty_like(state, dtype=np.float64)
    for batch in range(BATCHES):
        if batch % PROBE_PERIOD == 0:
            logical_rate = np.where(state[:, batch], HIGH_RATE, LOW_RATE)
            x_count = rng.binomial(PROBE_SHOTS, logical_rate)
            x_choice = x_count >= DECISION_THRESHOLD
            action_x = x_choice
            random_uses_x = rng.random(TRAJECTORIES) < 0.5
            action_random = np.where(random_uses_x, x_choice, action_random)
        x_risk[:, batch] = np.where(action_x == state[:, batch], LOW_RATE, HIGH_RATE)
        random_risk[:, batch] = np.where(action_random == state[:, batch], LOW_RATE, HIGH_RATE)
    # In the Z-memory circuit both injected Z-fault channels are unobservable.
    fixed_risk = np.where(state, HIGH_RATE, LOW_RATE)
    probe_total = ((BATCHES - 1) // PROBE_PERIOD + 1) * PROBE_SHOTS
    report = {
        "model": "Two engineered surface-code memory noise worlds with equal passive detector law",
        "parameters": {
            "trajectories": TRAJECTORIES,
            "batches": BATCHES,
            "hidden_world_switch_probability_per_batch": SWITCH_PROBABILITY,
            "probe_period_batches": PROBE_PERIOD,
            "probe_shots_at_each_probe_batch": PROBE_SHOTS,
            "logical_label_rate_high_low": [HIGH_RATE, LOW_RATE],
        },
        "policies": {
            "fixed_no_probe": summary(fixed_risk, 0),
            "periodic_z_probe": summary(fixed_risk, probe_total),
            "periodic_random_x_or_z_probe": summary(random_risk, probe_total),
            "periodic_x_probe": summary(x_risk, probe_total),
        },
        "passive_data_limit": "P(detectors | world 0) equals P(detectors | world 1), so passive detector data carry zero information about the current world in this model",
        "claim_limit": "Engineered noise and known probe signatures; no circuit-level finite-shot evaluation, physical cost equivalence, or hardware relevance",
    }
    destination = Path("results/chronological_toy.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
