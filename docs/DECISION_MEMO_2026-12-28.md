# Research decision after ten-gate desk and simulation pass

28 December 2026. This memo is a decision about **starting the main research method**, not a claim that the ten selection gates have all passed. Supporting evidence and limits are in the [execution record](GATE_EXECUTION_2026-12-28.md).

## Decision

**Do not start a new neural decoder or an active-calibration SDK yet.** Keep one tightly specified research track alive:

> Given a current QEC decoder and a candidate weight update, can limited, chronologically available evidence determine whether to promote the candidate or abstain, under out-of-family noise changes, at a lower total logical-error and calibration cost than periodic or syndrome-only updating?

The possible scientific contribution is a validated **decision boundary**: when syndrome information identifies the better decoder, when it does not, and how much additional labeled evidence is required. This is narrower than “adaptive QEC.” It is conditional on demonstrating a physically plausible case and beating strong existing methods. A negative result that carefully maps harmful update regimes could also be useful.

The product hypothesis, if the research survives, is a small **calibration-decision replay and audit library**: record time-ordered detector batches, candidate decoders, probe actions, logical outcomes, shot/time budgets, and counterfactual decoder results; then compare policies without leakage. Its value would come from reproducible cross-lab evaluation and adoption. Stim, PyMatching, CUDA-Q QEC, and existing benchmarking tools already handle important parts of simulation or decoding. We have not demonstrated demand for a separate library.

## Why this decision

- [Takou et al.](https://arxiv.org/html/2606.11496v2) already identify the same-detector/different-logical ambiguity that underlies our engineered circuit witness. That witness establishes feasibility of a question, **not novelty** by itself.
- [Schwartzman-Nowik et al.](https://arxiv.org/abs/2611.06605) already discover and add correlated DEM mechanisms from detector correlations on simulated and experimental data. A generic missing-mechanism learner is not our gap either.
- [Bhardwaj et al.](https://arxiv.org/html/2511.09491v1) estimate changing noise with syndrome windows and improve decoding. Our limited equation check reproduces their simple moment/window relation, but not their full method or headline result.
- [Google's RL QEC control work](https://arxiv.org/html/2511.08493) already adapts physical controls from detection events and also reweights decoder priors using saved QEC data and LER estimation. [Riverlane](https://www.riverlane.com/news/faster-decoder-recalibration-for-quantum-error-correction) already optimizes decoder weights with labeled sensor-code data. Broad adaptation and labeled decoder calibration are occupied.
- Our finite-label preflight made harmful updates in 5 of 20 no-drift repetitions. The circuit-level chronological detector selector helped a shift it was templated for but increased logical failures under two held-out shifts. This shows a concrete failure mode for an update-decision study; it does **not** show a superior method yet.
- The only positive active-probe comparison uses deliberately engineered correlated-Pauli worlds and known X-vs-Z probe signatures. It cannot support hardware utility or a foundational-product claim.

## Explicit gate to begin the main method

1. Reproduce at least one **full** published syndrome-learning baseline on a comparable circuit and report deviations. The equation check alone is insufficient.
2. Find an operation-specific or experimentally observed noise pair in which routine data leave a **decision-relevant** ambiguity and an available probe resolves it. Document physical plausibility and probe cost.
3. Run a preregistered chronological comparison against fixed, periodic, sliding-window, detector-trigger, and labeled-validation policies at the **same total shot and compute budget**, with held-out shift families and enough independent trajectories to resolve a declared effect.
4. Obtain independent technical criticism of the model, novelty, and baseline fairness. An IBM Open repetition-code run can establish remote data capture, but it would not validate a surface-code claim or substitute for this review.

If condition 2 fails, drop the active-probe proposal and publish a carefully scoped study of **harmful decoder updates and abstention** instead. If a simple periodic or labeled-validation rule dominates at equal cost, stop algorithm development and release the comparative protocol/results. A reusable SDK is justified only after another group can run it on their own QEC data and finds the decision report useful.

## Work packages ready to execute

| Package | Concrete output | Completion check |
| --- | --- | --- |
| Published baseline | Versioned implementation or upstream code run of full windowed DEM estimation and PyMatching on a common circuit | Reproduce a published figure or metric within stated tolerance; document any mismatch |
| Plausible counterexample | Circuit, fault locations, two noise families, passive/probe distributions, risk ranking | Independent script and reviewer agree that the family is physically credible and probe is available |
| Chronological protocol | Frozen dataset schema, actions, splits, costs, uncertainty method | No future data in any action; equal budget; held-out family and independent trajectory seeds |
| Small remote pilot | IBM Open repetition-code jobs with raw syndrome records and actual timestamps | Able to reconstruct detector history and logical label from saved job outputs |
| External review | Two role-specific critiques plus one independent reproduction attempt | Issues and responses recorded; no reviewer listed as independent if involved in tuning |

No external review, user workflow interview, or QPU execution is recorded as completed.
