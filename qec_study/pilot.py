"""Check that a changed relative fault rate can change matching performance.

The known-model decoder uses the simulation's hidden probabilities. It is an
oracle reference, not a deployable adaptive method. This experiment samples
independent memory shots, not a time-ordered drift process.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pymatching
import stim


def base_model() -> stim.DetectorErrorModel:
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_x",
        distance=3,
        rounds=5,
        after_clifford_depolarization=0.003,
    )
    return circuit.detector_error_model(decompose_errors=True).flattened()


def changed_model(
    model: stim.DetectorErrorModel, factor: float, detector_limit: int = 8
) -> tuple[stim.DetectorErrorModel, int]:
    """Scale mechanisms incident to early detector IDs while retaining topology."""
    result = stim.DetectorErrorModel()
    selected_count = 0
    for instruction in model:
        targets = instruction.targets_copy()
        arguments = instruction.args_copy()
        if instruction.type == "error":
            selected = any(
                target.is_relative_detector_id() and target.val < detector_limit
                for target in targets
            )
            if selected:
                arguments[0] = min(0.49, arguments[0] * factor)
                selected_count += 1
        result.append(instruction.type, arguments, targets)
    return result, selected_count


def evaluate(
    data: stim.DetectorErrorModel,
    fixed: pymatching.Matching,
    oracle: pymatching.Matching,
    shots: int,
    seed: int,
) -> dict:
    detectors, observables, _ = data.compile_sampler(seed=seed).sample(shots)
    result = {"shots": shots}
    failures_by_decoder = {}
    for name, decoder in (("fixed", fixed), ("known_model_oracle", oracle)):
        predicted = decoder.decode_batch(detectors)
        failed = np.any(predicted != observables, axis=1)
        failures_by_decoder[name] = failed
        failures = int(np.count_nonzero(failed))
        result[name] = {"failures": failures, "failure_rate": failures / shots}
    fixed_only = int(np.count_nonzero(
        failures_by_decoder["fixed"] & ~failures_by_decoder["known_model_oracle"]
    ))
    oracle_only = int(np.count_nonzero(
        failures_by_decoder["known_model_oracle"] & ~failures_by_decoder["fixed"]
    ))
    difference = (fixed_only - oracle_only) / shots
    standard_error = np.sqrt(
        ((fixed_only + oracle_only) / shots - difference**2) / (shots - 1)
    )
    result["paired_comparison"] = {
        "fixed_only_failures": fixed_only,
        "oracle_only_failures": oracle_only,
        "fixed_minus_oracle_failure_rate": difference,
        "approximate_95_percent_interval": [
            difference - 1.96 * standard_error,
            difference + 1.96 * standard_error,
        ],
    }
    return result


def main() -> None:
    base = base_model()
    fixed = pymatching.Matching.from_detector_error_model(base)
    settings = [1.0, 3.0, 10.0]
    rows = []
    for index, factor in enumerate(settings):
        model, selected_count = changed_model(base, factor)
        oracle = pymatching.Matching.from_detector_error_model(model)
        row = {"factor": factor, "selected_mechanisms": selected_count}
        row.update(evaluate(model, fixed, oracle, shots=100_000, seed=120 + index))
        rows.append(row)
    report = {
        "stim_version": stim.__version__,
        "pymatching_version": pymatching.__version__,
        "circuit": "rotated_memory_x",
        "distance": 3,
        "rounds": 5,
        "base_after_clifford_depolarization": 0.003,
        "selection": "error mechanisms incident to detector IDs 0 through 7",
        "results": rows,
    }
    destination = Path("results/pilot.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
