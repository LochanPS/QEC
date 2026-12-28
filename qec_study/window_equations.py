"""Equation-level check of a published syndrome sliding-window estimator.

This checks equations (1)-(3) of Bhardwaj et al. (PRX Quantum 2026) in
their simplest identifiable two-detector, three-independent-edge case. It is
not a reproduction of their circuit-level figures or decoder improvements.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


SOURCE = "https://arxiv.org/html/2511.09491v1"
BOUNDARY_A = 0.02
BOUNDARY_B = 0.03
SAMPLES = 2000
STEP_AT = 1000
WINDOWS = (100, 400)
REPEATS = 100


def moments(edge_rate: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    a, b = BOUNDARY_A, BOUNDARY_B
    v1 = a + edge_rate * (1 - 2 * a)
    v2 = b + edge_rate * (1 - 2 * b)
    both = (1 - edge_rate) * a * b + edge_rate * (1 - a) * (1 - b)
    return v1, v2, both


def infer_edge(v1: np.ndarray, v2: np.ndarray, both: np.ndarray) -> np.ndarray:
    denominator = 1 - 2 * (v1 + v2) + 4 * both
    radicand = 0.25 - (both - v1 * v2) / denominator
    if np.any(denominator <= 0) or np.any(radicand < 0):
        raise ValueError("Moments outside this identifiable three-edge model")
    return 0.5 - np.sqrt(radicand)


def trailing_mean(values: np.ndarray, window: int) -> np.ndarray:
    totals = np.cumsum(np.r_[0.0, values])
    return (totals[window:] - totals[:-window]) / window


def main() -> None:
    rate = np.r_[np.full(STEP_AT, 0.02), np.full(SAMPLES - STEP_AT, 0.08)]
    exact_v1, exact_v2, exact_both = moments(rate)
    report = {"source": SOURCE, "edge_model": "e, a, b independent; e drifts, a and b fixed", "windows": {}}
    rng = np.random.default_rng(271828)
    for window in WINDOWS:
        target = trailing_mean(rate, window)
        estimated = infer_edge(
            trailing_mean(exact_v1, window),
            trailing_mean(exact_v2, window),
            trailing_mean(exact_both, window),
        )
        assert np.max(np.abs(estimated - target)) < 1e-12
        # Finite-sample check at a stationary point after the transition.
        t = STEP_AT + window
        observed = []
        for _ in range(REPEATS):
            e = rng.random(window) < rate[t - window : t]
            a = rng.random(window) < BOUNDARY_A
            b = rng.random(window) < BOUNDARY_B
            d1, d2 = e ^ a, e ^ b
            try:
                observed.append(float(infer_edge(np.mean(d1), np.mean(d2), np.mean(d1 & d2))))
            except ValueError:
                # Small samples can leave the model's moment domain.
                pass
        report["windows"][str(window)] = {
            "exact_moment_max_absolute_error": float(np.max(np.abs(estimated - target))),
            "estimated_rate_at_step_before_new_sample": float(estimated[STEP_AT - window]),
            "estimated_rate_after_full_window": float(estimated[STEP_AT]),
            "finite_sample_valid_repetitions": len(observed),
            "finite_sample_mean_at_stationary_high_rate": float(np.mean(observed)),
            "finite_sample_standard_deviation": float(np.std(observed, ddof=1)),
            "formula_4_latent_edge_standard_deviation": float(np.sqrt(0.08 * 0.92 / window)),
        }
    destination = Path("results/window_equations.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
