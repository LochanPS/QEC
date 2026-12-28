"""Construct syndrome-indistinguishable circuit-level noise worlds.

The worlds use explicitly injected correlated Pauli errors on a generated
distance-3 surface-code memory. This is an information-limit witness in a
controlled model, not evidence that those correlated rates occur on hardware.
"""

from __future__ import annotations

import json
from math import comb
from pathlib import Path

import stim


def world(p_logical: float, p_harmless: float, basis: str = "x") -> stim.Circuit:
    base = stim.Circuit.generated(
        f"surface_code:rotated_memory_{basis}", distance=3, rounds=5
    ).flattened()
    result = stim.Circuit()
    inserted = False
    for instruction in base:
        if instruction.name == "TICK" and not inserted:
            result.append(
                stim.Circuit(
                    f"CORRELATED_ERROR({p_logical}) Z1\n"
                    f"CORRELATED_ERROR({p_harmless}) Z3 Z5"
                )
            )
            inserted = True
        result.append(instruction)
    return result


def wrong_choice_probability(rate: float, shots: int, threshold: int, high_world: bool) -> float:
    tail = sum(
        comb(shots, count) * rate**count * (1 - rate) ** (shots - count)
        for count in range(threshold, shots + 1)
    )
    return 1 - tail if high_world else tail


def main() -> None:
    circuit = stim.Circuit.generated(
        "surface_code:rotated_memory_x",
        distance=3,
        rounds=5,
        after_clifford_depolarization=0.003,
    ).flattened()
    model = circuit.detector_error_model(decompose_errors=False).flattened()
    effects = []
    for instruction in model:
        if instruction.type != "error":
            continue
        detectors = 0
        logical = 0
        for target in instruction.targets_copy():
            if target.is_relative_detector_id():
                detectors ^= 1 << target.val
            elif target.is_logical_observable_id():
                logical ^= 1 << target.val
        effects.append((detectors, logical, str(instruction)))

    by_detectors = {}
    for position, effect in enumerate(effects):
        by_detectors.setdefault(effect[0], []).append(position)
    witness = None
    for first, effect_a in enumerate(effects):
        for second in range(first + 1, len(effects)):
            effect_b = effects[second]
            for third in by_detectors.get(effect_a[0] ^ effect_b[0], []):
                if third in (first, second):
                    continue
                effect_c = effects[third]
                if effect_a[1] ^ effect_b[1] != effect_c[1]:
                    witness = (first, second, third)
                    break
            if witness is not None:
                break
        if witness is not None:
            break
    if witness is None:
        raise AssertionError("No different-logical fault-pattern collision found")
    first, second, third = witness
    assert effects[first][0] ^ effects[second][0] == effects[third][0]
    assert effects[first][1] ^ effects[second][1] != effects[third][1]
    worlds = []
    for p_logical, p_harmless in ((0.09, 0.01), (0.01, 0.09)):
        constructed = world(p_logical, p_harmless)
        signatures = sorted(
            str(instruction)
            for instruction in constructed.detector_error_model().flattened()
            if instruction.type == "error"
        )
        assert any("D0 L0" in signature for signature in signatures)
        assert any(signature.endswith("D0") for signature in signatures)
        worlds.append(
            {
                "p_logical": p_logical,
                "p_harmless": p_harmless,
                "detector_firing_probability": p_logical + p_harmless - 2 * p_logical * p_harmless,
                "risk_never_flip": p_logical,
                "risk_flip_on_D0": p_harmless,
                "circuit_dem_errors": signatures,
            }
        )
    assert worlds[0]["detector_firing_probability"] == worlds[1]["detector_firing_probability"]
    assert worlds[0]["risk_never_flip"] > worlds[0]["risk_flip_on_D0"]
    assert worlds[1]["risk_never_flip"] < worlds[1]["risk_flip_on_D0"]
    z_probe_models = [
        str(world(p_logical, p_harmless, basis="z").detector_error_model().flattened())
        for p_logical, p_harmless in ((0.09, 0.01), (0.01, 0.09))
    ]
    assert z_probe_models[0] == z_probe_models[1]
    report = {
        "stim_version": stim.__version__,
        "fault_pattern_circuit": "rotated_memory_x, distance 3, five rounds, depolarization 0.003",
        "constructed_world_circuit": "rotated_memory_x, distance 3, five rounds, only two engineered correlated-Pauli fault channels",
        "fault_pattern_one": [effects[first][2], effects[second][2]],
        "fault_pattern_two": [effects[third][2]],
        "same_detector_history": True,
        "different_logical_outcome": True,
        "constructed_circuit_worlds": worlds,
        "z_memory_probe_same_dem_in_both_worlds": True,
        "labeled_probe": {
            "shots": 100,
            "choose_high_logical_rate_if_at_least_this_many_flips": 4,
            "wrong_choice_probability_high_world": wrong_choice_probability(0.09, 100, 4, True),
            "wrong_choice_probability_low_world": wrong_choice_probability(0.01, 100, 4, False),
        },
        "claim_limit": "Exact equality in an engineered correlated-Pauli circuit model; hardware plausibility remains untested",
    }
    destination = Path("results/ambiguity_check.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
