"""Finite-label promotion check with separate calibration and future shots.

Candidate graphs are constructed using the true simulated circuit. They are
privileged references, not deployable estimates. This isolates the statistical
question of whether a small paired validation batch can choose between two
already supplied decoders. It does not test active probes or drifting devices.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .circuit_preflight import BASE_RATE, decoder, memory_circuit


CALIBRATION_SHOTS = 20_000
FUTURE_SHOTS = 50_000
REPETITIONS = 20


def failures(circuit, fixed, candidate, shots: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    detectors, observables = circuit.compile_detector_sampler(seed=seed).sample(
        shots=shots, separate_observables=True
    )
    fixed_failed = np.any(fixed.decode_batch(detectors) != observables, axis=1)
    candidate_failed = np.any(candidate.decode_batch(detectors) != observables, axis=1)
    return fixed_failed, candidate_failed


def evaluate(name: str, distance: int, data, fixed, candidate, scenario_index: int) -> dict:
    rows = []
    for repetition in range(REPETITIONS):
        calibration_seed = 50_000 + 1_000 * scenario_index + 2 * repetition
        future_seed = calibration_seed + 1
        cal_fixed, cal_candidate = failures(data, fixed, candidate, CALIBRATION_SHOTS, calibration_seed)
        # A strict paired-win rule. Ties retain the current decoder.
        update = int(np.count_nonzero(cal_candidate)) < int(np.count_nonzero(cal_fixed))
        future_fixed, future_candidate = failures(data, fixed, candidate, FUTURE_SHOTS, future_seed)
        rows.append(
            {
                "repetition": repetition,
                "calibration_fixed_failures": int(np.count_nonzero(cal_fixed)),
                "calibration_candidate_failures": int(np.count_nonzero(cal_candidate)),
                "updated": bool(update),
                "future_fixed_failures": int(np.count_nonzero(future_fixed)),
                "future_candidate_failures": int(np.count_nonzero(future_candidate)),
                "future_selected_failures": int(np.count_nonzero(future_candidate if update else future_fixed)),
            }
        )
    count = REPETITIONS * FUTURE_SHOTS
    return {
        "scenario": name,
        "distance": distance,
        "calibration_shots_per_repetition": CALIBRATION_SHOTS,
        "future_shots_per_repetition": FUTURE_SHOTS,
        "repetitions": REPETITIONS,
        "updates": sum(row["updated"] for row in rows),
        "future_fixed_failure_rate": sum(row["future_fixed_failures"] for row in rows) / count,
        "future_candidate_failure_rate": sum(row["future_candidate_failures"] for row in rows) / count,
        "future_selected_failure_rate": sum(row["future_selected_failures"] for row in rows) / count,
        "rows": rows,
    }


def main() -> None:
    base3, _ = memory_circuit(3)
    hot3, _ = memory_circuit(3, hot_qubit=3, factor=3)
    hot10, _ = memory_circuit(3, hot_qubit=3, factor=10)
    base5, _ = memory_circuit(5)
    global5, _ = memory_circuit(5, base_rate=3 * BASE_RATE)
    cases = [
        ("local_d3_x3", 3, hot3, decoder(base3), decoder(hot3)),
        ("global_d5_x3", 5, global5, decoder(base5), decoder(global5)),
        ("no_drift_false_update_d3", 3, base3, decoder(base3), decoder(hot10)),
    ]
    report = {
        "purpose": "Finite-label promotion preflight with privileged true-model candidate graphs",
        "rule": "Update if candidate has strictly fewer failures on paired labeled calibration shots",
        "cases": [evaluate(*case, index) for index, case in enumerate(cases)],
        "claim_limit": "No active probe, no learned weights, no chronological drift, and no equal-cost policy comparison",
    }
    destination = Path("results/promotion_preflight.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"cases": [{key: value for key, value in case.items() if key != "rows"} for case in report["cases"]]}, indent=2))


if __name__ == "__main__":
    main()
