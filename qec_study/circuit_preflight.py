"""Circuit-level checks before selecting a recalibration research problem.

Every noise change here modifies DEPOLARIZE2 instructions in a Stim circuit.
The known-model decoder still has privileged simulator information. This is
not a test of a deployable estimator or active calibration policy.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pymatching
import stim


BASE_RATE = 0.003
SHOTS_PER_SEED = 50_000
SEEDS = (801, 802, 803)


def memory_circuit(
    distance: int,
    hot_qubit: int | None = None,
    factor: float = 1.0,
    base_rate: float = BASE_RATE,
):
    source = stim.Circuit.generated(
        "surface_code:rotated_memory_x",
        distance=distance,
        rounds=5,
        after_clifford_depolarization=base_rate,
    ).flattened()
    result = stim.Circuit()
    edited_locations = 0
    for instruction in source:
        if instruction.name != "DEPOLARIZE2":
            result.append(instruction)
            continue
        targets = instruction.targets_copy()
        for position in range(0, len(targets), 2):
            pair = targets[position : position + 2]
            probability = instruction.gate_args_copy()[0]
            if hot_qubit is not None and any(target.value == hot_qubit for target in pair):
                probability *= factor
                edited_locations += 1
            result.append("DEPOLARIZE2", pair, probability)
    return result, edited_locations


def decoder(circuit: stim.Circuit) -> pymatching.Matching:
    return pymatching.Matching.from_detector_error_model(
        circuit.detector_error_model(decompose_errors=True)
    )


def compare(
    name: str,
    distance: int,
    data_circuit: stim.Circuit,
    fixed: pymatching.Matching,
    candidate: pymatching.Matching,
) -> dict:
    rows = []
    fixed_only_total = candidate_only_total = fixed_total = candidate_total = 0
    for seed in SEEDS:
        detectors, observables = data_circuit.compile_detector_sampler(seed=seed).sample(
            shots=SHOTS_PER_SEED, separate_observables=True
        )
        fixed_failed = np.any(fixed.decode_batch(detectors) != observables, axis=1)
        candidate_failed = np.any(candidate.decode_batch(detectors) != observables, axis=1)
        fixed_failures = int(np.count_nonzero(fixed_failed))
        candidate_failures = int(np.count_nonzero(candidate_failed))
        fixed_only = int(np.count_nonzero(fixed_failed & ~candidate_failed))
        candidate_only = int(np.count_nonzero(candidate_failed & ~fixed_failed))
        rows.append(
            {
                "seed": seed,
                "fixed_failures": fixed_failures,
                "candidate_failures": candidate_failures,
                "fixed_only_failures": fixed_only,
                "candidate_only_failures": candidate_only,
            }
        )
        fixed_total += fixed_failures
        candidate_total += candidate_failures
        fixed_only_total += fixed_only
        candidate_only_total += candidate_only
    shots = SHOTS_PER_SEED * len(SEEDS)
    difference = (fixed_only_total - candidate_only_total) / shots
    discordance = (fixed_only_total + candidate_only_total) / shots
    standard_error = math.sqrt((discordance - difference**2) / (shots - 1))
    return {
        "name": name,
        "distance": distance,
        "shots": shots,
        "fixed_failures": fixed_total,
        "candidate_failures": candidate_total,
        "fixed_only_failures": fixed_only_total,
        "candidate_only_failures": candidate_only_total,
        "fixed_minus_candidate_failure_rate": difference,
        "approximate_paired_95_percent_interval": [
            difference - 1.96 * standard_error,
            difference + 1.96 * standard_error,
        ],
        "per_seed": rows,
    }


def main() -> None:
    rows = []
    edits = {}
    noiseless_checks = {}
    for distance in (3, 5):
        noiseless, _ = memory_circuit(distance, base_rate=0.0)
        no_detectors, no_observables = noiseless.compile_detector_sampler(seed=9000 + distance).sample(
            shots=1000, separate_observables=True
        )
        assert not np.any(no_detectors)
        assert not np.any(no_observables)
        noiseless_checks[f"d{distance}"] = 1000
        base, _ = memory_circuit(distance)
        fixed = decoder(base)
        hot3, edits[f"d{distance}_qubit3"] = memory_circuit(distance, 3, 3)
        hot10, _ = memory_circuit(distance, 3, 10)
        holdout_hot1, _ = memory_circuit(distance, 1, 3)
        global3, _ = memory_circuit(distance, base_rate=BASE_RATE * 3)
        rows.append(compare("stationary_control", distance, base, fixed, fixed))
        rows.append(compare("hot_qubit_3_factor_3", distance, hot3, fixed, decoder(hot3)))
        rows.append(compare("hot_qubit_3_factor_10", distance, hot10, fixed, decoder(hot10)))
        rows.append(compare("holdout_hot_qubit_1_factor_3", distance, holdout_hot1, fixed, decoder(holdout_hot1)))
        rows.append(compare("global_rate_factor_3", distance, global3, fixed, decoder(global3)))
        rows.append(compare("false_update_to_hot_qubit_3_factor_10", distance, base, fixed, decoder(hot10)))
    report = {
        "stim_version": stim.__version__,
        "pymatching_version": pymatching.__version__,
        "base_after_clifford_depolarization": BASE_RATE,
        "shots_per_seed": SHOTS_PER_SEED,
        "seeds": SEEDS,
        "edited_two_qubit_noise_locations_per_circuit": edits,
        "noiseless_control_shots_passed": noiseless_checks,
        "results": rows,
    }
    destination = Path("results/circuit_preflight.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
