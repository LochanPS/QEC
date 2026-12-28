# QEC

Research on when changing noise justifies recalibrating a quantum error correction decoder. The first milestone compares fixed matching weights with weights built from a known changed noise model. The known model has privileged information and provides a feasibility reference.

This repository currently contains a small simulation experiment, not a trained decoder or a hardware result. It uses a rotated surface-code memory circuit, converts it to a Stim detector error model, and raises the probabilities of a selected group of error mechanisms. This models a controlled change in relative fault rates at the detector-model level. It does not establish that a physical device produces that change.

Run with Python 3.11 and [uv](https://docs.astral.sh/uv/)

```powershell
uv run --isolated --with stim==1.16.0 --with pymatching==2.4.0 --with numpy==2.3.2 python -m qec_study.pilot
```

The command writes `results/pilot.json`, including versions, settings, failure counts, and paired uncertainty estimates. See [research design](docs/RESEARCH_DESIGN.md) for the question, related work, next experiments, and limits.

The [research selection gate](docs/RESEARCH_SELECTION_GATE.md) compares candidate contributions against current work and defines ten evidence tasks to complete before committing to the main research question.

The [remote hardware and review access plan](docs/HARDWARE_AND_REVIEW_ACCESS.md) identifies the first feasible IBM Open experiment, other access routes, and public researchers to contact for criticism.

The [research decision memo](docs/DECISION_MEMO_2026-12-28.md) states the current go/no-go judgment and the conditions for starting the main method.

The [ten-gate execution record](docs/GATE_EXECUTION_2026-12-28.md) tracks what has actually been completed, including a circuit-level preflight, finite-label promotion check, and data-access audit. Reproduce its checks with:

```powershell
uv run --isolated --with stim==1.16.0 python -m qec_study.ambiguity_check
uv run --isolated --with stim==1.16.0 --with pymatching==2.4.0 --with numpy==2.3.2 python -m qec_study.circuit_preflight
uv run --isolated --with stim==1.16.0 --with pymatching==2.4.0 --with numpy==2.3.2 python -m qec_study.promotion_preflight
uv run --isolated --with numpy==2.3.2 python -m qec_study.window_equations
uv run --isolated --with numpy==2.3.2 python -m qec_study.chronological_toy
uv run --isolated --with stim==1.16.0 --with pymatching==2.4.0 --with numpy==2.3.2 python -m qec_study.chronological_circuit
```
