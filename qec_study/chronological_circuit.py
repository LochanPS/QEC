"""Chronological circuit-level falsification of a simple syndrome trigger.

Two candidate decoder graphs and their detector templates are built from
simulator-known circuits before the test. Only the selection among them is
causal. It is therefore a diagnostic pilot, not a deployable recalibration
method or a reproduction of a published estimator.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .circuit_preflight import BASE_RATE, decoder, memory_circuit


DISTANCE = 3
BATCHES = 12
SHOTS_PER_BATCH = 5_000
REPETITIONS = 24
WINDOW_BATCHES = 3
SHIFT_BATCH = 4
TEMPLATE_SHOTS = 100_000


def detector_template(circuit, seed: int) -> np.ndarray:
    detectors = circuit.compile_detector_sampler(seed=seed).sample(shots=TEMPLATE_SHOTS)
    return np.clip(np.mean(detectors, axis=0), 1e-6, 1 - 1e-6)


def log_likelihood_ratio(history: list[np.ndarray], base: np.ndarray, hot: np.ndarray) -> float:
    if not history:
        return float("-inf")
    fired = np.sum(history[-WINDOW_BATCHES:], axis=0)
    trials = SHOTS_PER_BATCH * min(len(history), WINDOW_BATCHES)
    return float(np.sum(fired * np.log(hot / base) + (trials - fired) * np.log((1 - hot) / (1 - base))))


def evaluate(name: str, scenario_index: int, before, after, fixed, hot, base_template, hot_template) -> dict:
    rows = []
    for repetition in range(REPETITIONS):
        history = []
        totals = {"fixed": 0, "hot": 0, "selected": 0, "hot_choices": 0}
        post = {"fixed": 0, "hot": 0, "selected": 0, "hot_choices": 0}
        for batch in range(BATCHES):
            # Decision uses only earlier batches. The current circuit is not
            # visible to the selector until its detector data are appended.
            choose_hot = log_likelihood_ratio(history, base_template, hot_template) > 0
            circuit = before if batch < SHIFT_BATCH else after
            seed = 900_000 + 100_000 * scenario_index + 1_000 * repetition + batch
            detectors, observables = circuit.compile_detector_sampler(seed=seed).sample(
                shots=SHOTS_PER_BATCH, separate_observables=True
            )
            fixed_failed = np.any(fixed.decode_batch(detectors) != observables, axis=1)
            hot_failed = np.any(hot.decode_batch(detectors) != observables, axis=1)
            counts = {
                "fixed": int(np.count_nonzero(fixed_failed)),
                "hot": int(np.count_nonzero(hot_failed)),
                "selected": int(np.count_nonzero(hot_failed if choose_hot else fixed_failed)),
                "hot_choices": int(choose_hot),
            }
            for key, value in counts.items():
                totals[key] += value
                if batch >= SHIFT_BATCH:
                    post[key] += value
            history.append(np.sum(detectors, axis=0))
        rows.append({"repetition": repetition, "all": totals, "post_shift": post})
    all_shots = REPETITIONS * BATCHES * SHOTS_PER_BATCH
    post_shots = REPETITIONS * (BATCHES - SHIFT_BATCH) * SHOTS_PER_BATCH
    post_shots_per_repetition = (BATCHES - SHIFT_BATCH) * SHOTS_PER_BATCH
    paired_differences = np.array([
        (row["post_shift"]["fixed"] - row["post_shift"]["selected"]) / post_shots_per_repetition
        for row in rows
    ])
    paired_mean = float(np.mean(paired_differences))
    paired_se = float(np.std(paired_differences, ddof=1) / np.sqrt(REPETITIONS))
    return {
        "scenario": name,
        "all_failure_rates": {key: sum(row["all"][key] for row in rows) / all_shots for key in ("fixed", "hot", "selected")},
        "post_shift_failure_rates": {key: sum(row["post_shift"][key] for row in rows) / post_shots for key in ("fixed", "hot", "selected")},
        "post_shift_hot_choice_fraction": sum(row["post_shift"]["hot_choices"] for row in rows) / (REPETITIONS * (BATCHES - SHIFT_BATCH)),
        "post_shift_paired_fixed_minus_selected_rate": paired_mean,
        "post_shift_repetition_normal_95_percent_interval": [paired_mean - 1.96 * paired_se, paired_mean + 1.96 * paired_se],
        "rows": rows,
    }


def main() -> None:
    base, _ = memory_circuit(DISTANCE)
    hot, _ = memory_circuit(DISTANCE, hot_qubit=3, factor=3)
    holdout, _ = memory_circuit(DISTANCE, hot_qubit=1, factor=3)
    global_shift, _ = memory_circuit(DISTANCE, base_rate=BASE_RATE * 3)
    fixed_decoder, hot_decoder = decoder(base), decoder(hot)
    base_template = detector_template(base, 290_001)
    hot_template = detector_template(hot, 290_002)
    cases = [
        ("no_drift", base, base),
        ("seen_local_hotspot", base, hot),
        ("heldout_local_hotspot", base, holdout),
        ("heldout_global_rate", base, global_shift),
    ]
    report = {
        "design": {
            "distance": DISTANCE,
            "batches": BATCHES,
            "shots_per_batch": SHOTS_PER_BATCH,
            "independent_shot_stream_repetitions_per_scenario": REPETITIONS,
            "window_batches": WINDOW_BATCHES,
            "shift_batch": SHIFT_BATCH,
            "template_shots_per_known_model": TEMPLATE_SHOTS,
            "selector": "Independent-detector pseudolikelihood; classify prior window as baseline or qubit-3 hotspot",
        },
        "cases": [
            evaluate(name, index, before, after, fixed_decoder, hot_decoder, base_template, hot_template)
            for index, (name, before, after) in enumerate(cases)
        ],
        "claim_limit": "Candidate graph and templates precomputed from known simulator worlds; one fixed shift schedule per scenario, only independent shot streams; not published-baseline reproduction, full drift learning, active probing, or hardware evidence",
    }
    destination = Path("results/chronological_circuit.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"design": report["design"], "cases": [{key: value for key, value in case.items() if key != "rows"} for case in report["cases"]]}, indent=2))


if __name__ == "__main__":
    main()
