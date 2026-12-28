# Research design

## Question

When does changing device noise justify collecting calibration evidence and updating a quantum error correction decoder? Study logical failure, measurement cost, update time, and cases where available syndromes cannot identify the change.

The first experiment establishes whether a change in **relative** fault probabilities can make fixed matching weights worse than weights built from the changed model. A true-noise model is known only to the simulator. Later experiments must estimate it using past observations without seeing future shots or hidden rates.

## First pilot result

Run on 28 December 2026 with Stim 1.16.0 and PyMatching 2.4.0. Each setting used 100,000 paired simulated shots at distance 3 and five syndrome rounds. The changed model scaled the probabilities of the 135 error mechanisms incident to detector IDs 0–7. The oracle matching graph was built from that changed model; the fixed graph used the original model.

| Probability factor | Fixed failures | Known-model failures | Fixed minus known-model failure rate | Approximate paired 95% interval |
| --- | ---: | ---: | ---: | ---: |
| 1 | 447 | 447 | 0 | 0 to 0 |
| 3 | 1,028 | 1,010 | 0.00018 | 0.000026 to 0.000334 |
| 10 | 5,274 | 5,335 | -0.00061 | -0.001227 to 0.000007 |

These are exploratory results from one circuit, one perturbation region, and one seed per setting. The interval accounts for paired shot outcomes but not selection of the settings or noise scenario. A known-model graph can still lose: minimum-weight matching is an approximation to optimal decoding, and graph weights alone do not guarantee monotonic logical performance. This first detector-model perturbation is superseded by the [circuit-level preflights](GATE_EXECUTION_2026-12-28.md). It supports testing update decisions, not a general claim that recalibration helps.

## Closest work

- [Adaptive estimation of drifting noise](https://arxiv.org/abs/2511.09491) studies sliding-window estimation from syndrome statistics. This is a baseline for update policies.
- [NVIDIA Ising](https://github.com/NVIDIA/Ising-Decoding) supplies a neural pre-decoder and training framework. Its [Fast checkpoint](https://huggingface.co/nvidia/Ising-Decoder-SurfaceCode-1-Fast) has a defined training distribution and validated geometry. It should be compared within that scope.
- [QAdapt](https://arxiv.org/abs/2607.28422) studies neural adaptation to changing noise. A new neural architecture must be differentiated from this work.
- [Riverlane](https://www.riverlane.com/news/faster-decoder-recalibration-for-quantum-error-correction) describes the cost of refreshing decoder weights as hardware drifts.
- [Noise identifiability research](https://arxiv.org/abs/2010.02243) shows why syndrome-only estimation requires assumptions. An update policy must be able to declare insufficient evidence.

## Next experiments

1. Replace the detector-model perturbation with explicit spatial and operation-specific circuit noise. Verify that changed matching weights alter decisions on paired shots.
2. Generate chronological acquisition batches with gradual and sudden noise changes. Keep within-shot syndrome rounds separate from changes across batches.
3. Compare fixed, periodic, always-update, sliding-window and change-triggered policies. Use the same data and calibration budgets. Keep evaluation shots separate from weight-estimation shots.
4. Measure logical failure uncertainty, shots used, false triggers, update overhead, decoding latency and memory. Use multiple independent trajectories.
5. Compare Ising plus its downstream matching decoder on a model-card-supported configuration. The available 4 GB GPU may restrict this step. State any limit explicitly.
6. Inspect public hardware records for acquisition order and calibration context before drawing claims about physical drift.

The decision to build a learned policy depends on finding a repeatable problem that simple policies cannot solve. The decision to present this as a product depends on independent researchers finding the replay and recalibration workflow useful.
