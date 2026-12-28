# Ten-gate execution record

28 December 2026. This records actual work against [the research selection gate](RESEARCH_SELECTION_GATE.md). **The ten gates are not complete.** Several require external researchers or device experiments, and the current simulations cannot substitute for them. The main research question remains provisional. See the [decision memo](DECISION_MEMO_2026-12-28.md) for the updated choice after the chronological stress tests.

## Decision after this pass

Continue investigating **decision-relevant calibration** as an offline surface-code research question. Narrow the claim to: *Can a causal method use limited routine and targeted calibration evidence to choose among keeping weights, testing an update, and abstaining, with lower future logical error at equal total shot and compute cost than fixed schedules and published noise-learning baselines?* Do not claim that active probing, drift tracking, or adaptive priors themselves are new.

The crucial next test is whether a feasible probe gives information about **which decoder performs better**, beyond the information in routine syndrome statistics. It must work in a circuit-level, chronologically ordered experiment with a simple baseline. If it does not, this project should become a careful comparative study of when recalibration helps and hurts, rather than a new active-calibration algorithm.

## Gate status

| Gate | Status on this date | Evidence or unresolved item |
| --- | --- | --- |
| 1. User and decision | **Partial** | Public workflow evidence from [Riverlane](https://www.riverlane.com/news/faster-decoder-recalibration-for-quantum-error-correction), [Google's decoder-prior optimization](https://arxiv.org/abs/2406.02700), and [IBM calibration-conditioned decoding](https://arxiv.org/abs/2601.16123). No interviews or user commitment. |
| 2. Prior art | **Substantial first pass, open** | Full text or detailed methods checked for the closest estimation, learnability, adaptation, calibration, and benchmarking works below. New competitors found: [QECali](https://cseweb.ucsd.edu/~tullsen/isca_caliqec.pdf), [DAQEC](https://github.com/ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC), and [Google's physical-control and decoder steering](https://arxiv.org/html/2511.08493). An [IBM calibrated-decoder patent family](https://patents.google.com/patent/EP4409477A1/en) was also noted. Citation-chain and patent review remain incomplete. |
| 3. Well-posedness | **Constructive check passed; realism open** | `qec_study.ambiguity_check` verifies both a circuit-derived fault-pattern collision and two engineered circuit-level correlated-Pauli noise worlds with exactly identical passive detector distributions but opposite best logical decisions. Hardware plausibility and an informative practical probe remain unverified. |
| 4. Evidence access | **Metadata/sample and remote-access audit done; validation open** | Google Willow release is public but 112.5 GB and chronology/probe availability are not verified. An IBM dataset is 145.7 MB with raw shots and calibration snapshots; a 9 MB archive was inspected. It lacks explicit submission timestamps/job IDs in sampled `info.json`. [IBM Open offers limited remote QPU access](HARDWARE_AND_REVIEW_ACCESS.md) with a published repetition-code procedure, but no job has been run. No dataset inspected permits a retrospective test of a probe that was never executed. |
| 5. Noise and probe families | **Partial** | Implemented circuit-level local two-qubit depolarization changes and a global rate change at distances 3 and 5. These are controlled Pauli models, not a full device model. `X`/`Z` memory and labeled validation are candidate probes; their decision value is untested. |
| 6. Incumbent reproduction | **Partial** | Fixed and true-model PyMatching on Stim circuits, paired samples, noiseless and stationary controls run. A simple labeled validation promotion rule was checked. Equations (1)–(3) of the published sliding-window estimator were checked in a minimal identifiable graph model. Its circuit-level results, CUDA-Q noise learning, and optimized-prior methods have not yet been reproduced. True-model matching is not an optimum or guaranteed lower failure bound. |
| 7. Power and cost | **Preliminary** | Paired-shot calculations below show that small differences can need hundreds of thousands of shots per condition, before trajectory-level variance. Probe and graph-rebuild costs remain unmeasured. |
| 8. Falsifying pilots | **Partial** | Circuit-level stationary, local hot spot, held-out hot spot, global-rate, and false-update cases run over three seeds each. Independent-seed replication performed for two findings. Constructed passive-lookalike worlds verify an information limit. A finite-label promotion rule used separate calibration/future shots; it still had false updates. A chronological probe test runs in the engineered worlds, and a circuit-level chronological selector test shows harms on held-out shifts. No realistic active probe-selection experiment yet. |
| 9. Independent criticism | **Open** | The adversarial self-review below identifies several reasons the idea could fail. [Public contacts and an outreach packet](HARDWARE_AND_REVIEW_ACCESS.md) are prepared. No independent researcher has reviewed this protocol or reproduced a result. |
| 10. Frozen brief | **Draft only** | The protocol sketch below specifies outcomes and baselines, but cannot be frozen until gates 2, 3, 6, 7, and 8 pass. No main method should be tuned on these pilot scenarios. |

## Closest-work audit and the precise remaining question

This is a claim-level source audit, not a complete systematic review. The checked sections identify the boundary of our possible contribution.

| Source and location checked | What it already does | Consequence for this project |
| --- | --- | --- |
| [Bhardwaj et al., sections III, IV.5, V](https://arxiv.org/html/2511.09491v1) | Sliding and overlapping windows estimate changing Pauli error rates from syndromes and improve decoding over static models in simulation. Their main drift analysis is within syndrome-extraction cycles; section V discusses extension across runs. | Windowed drift estimation is a baseline, and time variation alone is not a novelty claim. |
| [Zheng et al., Algorithm 1, section IV.3](https://arxiv.org/html/2601.22286v2) | Gives learnability conditions and estimates logical error probability from syndrome data for a **fixed decoder** under assumptions. | Any claimed information limit must be conditional on the model class; compare decision learning with their logical-noise learning conditions. |
| [Takou et al., section II and equation 14](https://arxiv.org/html/2606.11496v2) | Estimates DEM rates from experimental syndromes and improves decoder performance. Explicitly notes that events with the same detector support and different logical support are only jointly identified by detector moments; logical support comes from a reference DEM. | The collision/ambiguity observation is prior art. The possible gap is choosing an extra observation and update action based on decision value. |
| [Schwartzman-Nowik et al.](https://arxiv.org/abs/2611.06605) | Augments DEMs by discovering correlated mechanisms from detector correlations, assigning logical effects through combinations of existing mechanisms; evaluates surface-code simulation and Google data. | Learning missing correlated mechanisms is also occupied. Its assigned logical effects rely on a structural construction and do not by themselves remove every same-detector/different-logical ambiguity. Do not claim a generic correlated-error discovery contribution. |
| [Sivak et al.](https://arxiv.org/abs/2406.02700) and [Riverlane's current workflow](https://www.riverlane.com/news/faster-decoder-recalibration-for-quantum-error-correction) | Optimize decoder priors directly against labeled logical failure. Riverlane uses small distance-5 sensor codes and accelerates candidate evaluation on GPUs. | Labeled sensor calibration and decoder-aware loss already exist. We must test *which sensor or data acquisition to choose, when to defer, and at what cost*. Private solutions may cover that. |
| [QAdapt, sections 3–5](https://arxiv.org/html/2607.28422v3) | Neural pre-decoder with continual adaptation and frozen transfer tests. | A new adaptive neural network is a poor starting novelty claim. |
| [Hoyt et al., sections IV–V](https://arxiv.org/html/2609.29018v1) | Shows temporal hardware-model mismatch and uses mismatch to improve postselection. Also optimizes some decoder priors on earlier labeled IBM records. | A mismatch alarm alone and logical-gap postselection are taken. Our outcome is a calibration/update decision at matched cost. |
| [Sim-to-real benchmark, sections III and VI](https://arxiv.org/html/2609.04557) | Releases a decoder comparison pipeline and shows that more accurate device-model fitting does not necessarily improve decoder ranking. | Measure decision risk directly; model fit error is not a sufficient success metric. Use its pipeline or data where compatible. |
| [Iyer et al.](https://arxiv.org/html/2507.08536v1) | Uses a small subset of efficiently characterized error rates to improve decoding. | Selective characterization has prior art. Our probe choice must be tied to *a concrete decoder decision under drift*, not just top error rates. |
| [QECali, sections 3 and 8](https://cseweb.ucsd.edu/~tullsen/isca_caliqec.pdf) | Schedules **physical gate recalibration** during surface-code computation with patch deformation and qubit isolation; includes hardware experiments. | Our proposed offline decoder-weight decision is narrower and a different intervention. Do not claim first in-situ QEC calibration. |
| [Google Quantum AI/DeepMind RL control, main text and Supplement VII](https://arxiv.org/html/2511.08493) | Uses QEC detection events as a learning signal to steer more than 1,000 physical control parameters on a superconducting processor. Also reports a separate, offline decoder-prior reweighting step using earlier QEC data and LER estimation. | Syndrome-driven adaptation and decoder steering on hardware are already demonstrated. Our only possible distinction is a *specified decoder-weight decision and acquisition choice at matched cost*; even that remains unverified. Do not describe adaptive calibration broadly as the gap. |
| [DAQEC repository](https://github.com/ProgrmerJack/Drift-Aware-Fault-Tolerance-QEC) and [dataset](https://zenodo.org/records/18045662) | Reports lightweight physical probes, drift-aware qubit selection, and adaptive priors. | Direct overlap with a generic probe-plus-adaptation product. The released hardware-results note reports a distance-3 surface-code X-basis failure near 0.5 and only two deployment sessions per condition, so its broad hardware claims should be independently checked before using it as evidence for or against this method. |
| [CUDA-Q QEC noise learning](https://nvidia.github.io/cudaq-qec/components/qec/noise_learning.html) | Learns per-mechanism rates from detector samples given a detector-mechanism matrix. | Use as an estimator baseline; the proposed library must complement it rather than duplicate it. |
| [Patent example](https://patents.google.com/patent/EP4409477A1/en) | Claims calibrated quantum decoders using syndrome-derived graph or hypergraph rates. | A cursory patent search cannot establish freedom to operate. Research novelty and product legal review are separate questions. |

**Current novelty verdict:** no exact public method was identified in this pass that jointly chooses a *decision-informative* calibration experiment, decides whether to update a specified decoder, and measures future logical regret at matched acquisition cost. This is an **unverified gap**. It may be filled by private practice, newer literature, or a related method under different terms. Even if open, a generic Bayesian experiment-design wrapper is not automatically a research contribution; the QEC-specific identifiability result and external validation would have to carry it.

Google's hardware result further reduces the space for a strong claim: physical calibration from syndromes and offline decoder steering are both demonstrated. An SDK that merely wraps such adaptation would not be foundational.

## Public workflow evidence, not interviews

1. [Riverlane](https://www.riverlane.com/news/faster-decoder-recalibration-for-quantum-error-correction) describes collecting labeled sensor-code data, optimizing decoder priors between experiments, and measuring update time. This supports the relevance of calibration cost and direct logical-risk objectives.
2. [Google's published method](https://arxiv.org/abs/2406.02700) optimizes priors against logical error on repetition and surface-code hardware, supporting the need for decoder-aware calibration.
3. [IBM calibration-conditioned decoding](https://arxiv.org/abs/2601.16123) uses device calibration snapshots to condition a decoder across later experiments, supporting access to calibration metadata in some workflows.

These sources do not show that anyone wants a separate active-probe SDK. Independent workflow interviews remain necessary for a product claim.

## Mathematical and circuit checks

**Exact toy information limit.** Two independent fault mechanisms `A` and `B` flip the same single detector; only `A` flips the logical bit. Worlds `(p_A,p_B)=(0.09,0.01)` and `(0.01,0.09)` both produce detector firing probability `p_A+p_B-2p_Ap_B=0.0982`. A decoder that never flips the logical result has risk `p_A`; one that flips on detector firing has risk `p_B`. The preferred decoder therefore reverses between the two worlds, while any amount of passive detector data has the same distribution. A known-input logical label has rate `p_A`, so a separate labeled calibration memory can distinguish them. With 100 independent labeled shots and a threshold of four logical flips, the exact wrong-choice probabilities are about 1.84% and 1.73% in the two worlds. At tenfold lower rates, 1,000 labeled shots give about 1.89% and 2.08% under the same threshold. These are pedagogical toy numbers, not a device-calibration budget.

**Circuit-derived fault-pattern collision.** `qec_study.ambiguity_check` found in a generated distance-3 rotated-memory-X circuit that the simultaneous effects `D0 D2` and `D0 L0` have the same combined detector pattern `D2` as a separate single-fault effect `D2`, while their logical parities differ. All three elementary effects come from the circuit's two-qubit depolarizing instructions. This validates decision ambiguity at the fault-pattern level. It does **not** prove that two complete, physically plausible circuit noise models are passive-syndrome indistinguishable; that is still a gate.

**Constructed circuit-level equivalence.** In a noiseless generated distance-3 rotated-memory-X circuit, inject independent `CORRELATED_ERROR(p_A) Z1` and `CORRELATED_ERROR(p_B) Z3 Z5` immediately before the first syndrome round. Stim confirms signatures `D0 L0` and `D0`; their product `Z1 Z3 Z5` is a logical error with no detector. Swapping `(p_A,p_B)` between `(0.09,0.01)` and `(0.01,0.09)` leaves the *entire passive detector distribution* identical and reverses the better logical decision, exactly as in the toy calculation. This passes a constructive circuit-level information check. The `Z3 Z5` correlated channel and rates are engineered for the proof; we have **not** shown that real devices present this ambiguity or that a prospective calibration probe is worth its cost.

## Data access audit

| Release | What was verified | Usable now for |
| --- | --- | --- |
| [Google Willow QEC data](https://zenodo.org/records/13273331) | Zenodo API lists four archives totaling about 112.5 GB, CC BY 4.0. The [sim-to-real paper](https://arxiv.org/html/2609.04557) reports known logical labels and 50,000 shots per configuration. Archive-internal acquisition chronology was not inspected. | Static decoder comparisons and perhaps separate ordered samples, after metadata audit. No retrospective active-probe experiment. |
| [Earlier Google QEC data](https://zenodo.org/records/6804040) | One 315 MB archive, CC BY 4.0, includes circuits, samples, and decoder predictions per its record. Internal timestamps not inspected. | Candidate external static comparison. |
| [IBM FiLM data](https://zenodo.org/records/20768087) | Zenodo API lists three device archives totaling 145.7 MB, CC BY 4.0. Inspected the 9 MB `ibm_fez` archive: 41 snapshots, raw per-shot register records, `X`/`Z` basis, logical 0/1 inputs, and calibration JSON. Sample `info.json` has no job identifier or submission timestamp; calibration `last_update_date` is not acquisition time. | Snapshot-conditioned decoder evaluation; chronology across snapshots is not established by sampled metadata. |
| [DAQEC benchmark](https://zenodo.org/records/18045662) | Small aggregate parquet/CSV/JSON and protocol files with timestamps described in schema, CC BY 4.0. Hardware-results note shows poor surface-code X-basis performance and only two deployment sessions per condition. | A cautious reproducibility and prior-art check; not yet evidence of a useful active decoder probe. |

The [Hoyt study](https://arxiv.org/html/2609.29018v1) used chronological IBM records and ordered Google samples, but its paper does not itself provide an active intervention dataset. We cannot fabricate acquisition order from archive row number.

## Falsifying circuit-level preflight

Run `qec_study.circuit_preflight` with Stim 1.16.0, PyMatching 2.4.0, and NumPy 2.3.2. Each row below uses three independent seeds of 50,000 paired shots. The base circuit is a distance-3 or distance-5 rotated memory X with five rounds and 0.003 after-Clifford depolarization. The local scenarios multiply **15 physical `DEPOLARIZE2` locations involving qubit 3** by three or ten. The global scenario uses 0.009 everywhere. These are between-experiment conditions, not a chronological trajectory. The candidate matching graph receives the true changed circuit; that information is privileged. `fixed minus candidate` above zero favors the candidate.

| Distance | Scenario | Fixed failures | Candidate failures | Paired rate difference | Approx. 95% interval |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3 | Stationary | 653 | 653 | 0 | 0 to 0 |
| 3 | Local x3, qubit 3 | 1,007 | 924 | +0.000553 | +0.000363 to +0.000744 |
| 3 | Local x10, qubit 3 | 2,117 | 1,306 | +0.005407 | +0.004928 to +0.005885 |
| 3 | Held-out local x3, qubit 1 | 733 | 721 | +0.000080 | +0.000013 to +0.000147 |
| 3 | Global x3 | 5,325 | 5,336 | -0.000073 | -0.000141 to -0.000005 |
| 3 | False update, no drift | 653 | 684 | -0.000207 | -0.000429 to +0.000015 |
| 5 | Stationary | 154 | 154 | 0 | 0 to 0 |
| 5 | Local x3, qubit 3 | 182 | 176 | +0.000040 | -0.000018 to +0.000098 |
| 5 | Local x10, qubit 3 | 257 | 214 | +0.000287 | +0.000165 to +0.000409 |
| 5 | Held-out local x3, qubit 1 | 175 | 176 | -0.000007 | -0.000041 to +0.000028 |
| 5 | Global x3 | 3,681 | 3,755 | -0.000493 | -0.000724 to -0.000263 |
| 5 | False update, no drift | 154 | 157 | -0.000020 | -0.000077 to +0.000037 |

The noiseless circuit produced zero detector and logical flips in 1,000 shots at each distance. Independent seed sets (five seeds of 100,000 shots) replicated the two selected directions: distance-3 local x3 gave fixed 3,261 versus known-model 3,011 failures, paired difference +0.000500 (approximate interval +0.000398 to +0.000602); distance-5 global x3 gave fixed 11,973 versus known-model 12,285 failures, difference -0.000624 (interval -0.000751 to -0.000497). These comparisons were selected after an exploratory sweep; intervals do not account for selection or systematic model error. The global result is compatible with the fact that **known physical rates do not guarantee optimal matching weights**.

### Finite-label promotion preflight

`qec_study.promotion_preflight` supplies a fixed graph and a **privileged true-model candidate graph**. For each of 20 independent repetitions per scenario, it uses 20,000 paired labeled calibration shots to choose the candidate only when it has strictly fewer failures, then evaluates that choice on separate 50,000 future shots. The observations are stationary within a repetition. The experiment isolates a simple promotion rule; it does not learn the candidate graph or choose a probe.

| Scenario | Candidate chosen / 20 | Future fixed failure rate | Future candidate failure rate | Future selected failure rate |
| --- | ---: | ---: | ---: | ---: |
| Distance-3 local x3 | 19 | 0.006519 | 0.006069 | 0.006087 |
| Distance-5 global x3 | 0 | 0.023825 | 0.024362 | 0.023825 |
| Distance-3 no drift, candidate hot-spot model x10 | 5 | 0.004480 | 0.004606 | 0.004516 |

The third row is a direct warning: even paired labeled validation can promote a harmful model with limited data and a zero-margin rule. The apparent gains exclude the 20,000 calibration shots per repetition, graph construction, and device interruption. There is no budget-matched fixed or periodic comparator yet. The first two scenarios were selected after the earlier sweep, so these figures are exploratory rather than confirmatory.

### Published-equation and chronological information checks

`qec_study.window_equations` checks [Bhardwaj et al.'s equations (1)–(3)](https://arxiv.org/html/2511.09491v1) for the simplest identifiable decoding graph: two detectors, one shared edge whose rate changes from 0.02 to 0.08, and two fixed independent boundary edges (0.02 and 0.03). Applying their moment inversion to exact trailing-window detector moments reproduces the trailing mean of the true shared-edge rate to less than `1.3e-15` for windows of 100 and 400 samples. It also shows the expected lag after a step change. One hundred finite-sample repetitions at a stationary 0.08 rate gave estimated-edge standard deviations 0.0273 and 0.0142 for those windows. This checks a **limited equation-level case**, not the paper's iterative/relative-window methods, circuit-level figures, or logical-error improvement. Equation (4)'s direct edge-indicator variance is shown only as a reference; the inferred estimator also contains boundary-measurement uncertainty.

`qec_study.chronological_toy` tests the engineered indistinguishable-noise worlds across 2,000 independent 60-batch hidden-state trajectories, with a 3% world-switch chance per batch. Every five batches, an X- or Z-memory probe consumes 100 shots; all probe policies use 1,200 shots per trajectory. The X probe uses the known logical label, while Stim verifies the Z-memory observations have the same detector-error model in both worlds. The loss is the **exact expected future logical error** given the simulated hidden world, not sampled evaluation failures.

| Policy | Probe shots per trajectory | Mean expected logical failure rate | Trajectory-based approx. 95% interval |
| --- | ---: | ---: | ---: |
| Fixed; no probe | 0 | 0.050236 | 0.049138 to 0.051334 |
| Periodic Z probe | 1,200 | 0.050236 | 0.049138 to 0.051334 |
| Periodic random X or Z probe | 1,200 | 0.024702 | 0.024180 to 0.025224 |
| Periodic X probe | 1,200 | 0.015885 | 0.015673 to 0.016097 |

These differences follow from how the worlds were constructed; they do not demonstrate a useful hardware policy. The X-vs-Z comparison shows that **probe choice matters in this model** at equal shot count. It does not establish that X shots are cheap, feasible, or the best probe in a real workflow. The fixed policy costs no calibration shots, so its raw logical rate is not a full cost comparison.

**Information implication.** Because `P(S | world 0) = P(S | world 1)` for every routine passive detector history `S` in this constructed model, Bayes' rule leaves the world odds unchanged after seeing `S`. No trigger based only on those detectors can react specifically to a hidden world switch. A schedule can depend on elapsed time, earlier labeled probes, or external metadata; it cannot gain a switch signal from these passive syndromes. Therefore, if a realistic model has this same ambiguity, the proposed product needs an exogenous cue or a planned probe schedule, not a passive-syndrome alarm advertised as solving the ambiguity.

### Circuit-level chronological selector stress test

`qec_study.chronological_circuit` uses distance-3 rotated X-memory circuits with 12 sequential batches of 5,000 shots, a change after batch 3, and 24 independent shot-stream repetitions for each scenario. A selector sees only **earlier** detector batches and compares their last-three-batch marginal frequencies to precomputed baseline and qubit-3-hot-spot templates. Both templates and the candidate graph are supplied by simulator-known models before evaluation, so only the *selection step* is causal. The selector does not use labels or hidden rates during the test. All decoder policies use the same circuit shots; the template-construction shots are not charged in the table.

| Scenario after batch 3 | Post-shift fixed LER | Post-shift selected LER | Fixed minus selected | Approx. repetition interval | Hot-graph choices |
| --- | ---: | ---: | ---: | ---: | ---: |
| No change | 0.004461 | 0.004461 | 0 | 0 to 0 | 0% |
| Seen qubit-3 hot spot x3 | 0.006290 | 0.006018 | +0.000272 | +0.000215 to +0.000329 | 75% |
| Held-out qubit-1 hot spot x3 | 0.005296 | 0.005603 | -0.000307 | -0.000357 to -0.000257 | 53.6% |
| Held-out global rate x3 | 0.034335 | 0.034807 | -0.000472 | -0.000615 to -0.000329 | 87.5% |

The selector reacts to detector-pattern similarity, which does **not** guarantee that the qubit-3 decoder is beneficial. This is a concrete falsification of “detect drift, then apply a familiar update” as a general rule. The one-batch delay also loses some benefit even on the seen shift. These intervals reflect shot-stream variation under **one fixed change schedule per scenario**; they do not measure robustness across independently drawn noise trajectories, device models, or selected study hypotheses. The templates and candidate graph are privileged, so the result should not be compared as if it reproduced Bhardwaj et al. or a deployable estimator.

## Statistical and resource preflight

For paired binary failure indicators, let `delta` be the failure-rate difference and `q` the probability that two decoders disagree on failure. A rough two-sided 5% test with 80% power requires `N ≈ (1.96+0.842)^2 q / delta^2` shots when effects are small. Plugging in the pilot gives about 36,000 shots for distance-3 local x3, 654,000 for distance-5 local x3, and 55,000 for distance-5 local x10. For a target absolute improvement of 0.0001 with `q=0.001`, the approximation gives about **785,000 paired shots per condition**, before multiple scenarios or trajectory-level variation. These are planning estimates based on observed disagreement, not a final power analysis.

The local laptop ran the current preflight in seconds, but that does not establish feasible full-scale study cost. A final budget must measure estimator fitting, probe shots, candidate weight optimization, graph rebuilding, and decoding separately. At low logical error rates, independent trajectories and larger code distances may dominate the required sample count. A trial should be declared inconclusive when the planned interval does not resolve the smallest meaningful effect.

A rough local timing check after one warm-up, repeated five times, rebuilt a true-model PyMatching graph in a median 0.0079 s at distance 3 and 0.0187 s at distance 5; `decode_batch` on 50,000 sampled shots took 0.0446 s and 0.1385 s respectively. These are batch timings on this laptop, not online latency, and exclude probe acquisition and learning. They establish only that the small preflight is computationally feasible.

## Adversarial self-review (not independent review)

- The circuit-level non-identifiability construction uses a deliberately engineered correlated mechanism that may be rare or outside a useful device family. The information limit is exact under that model, while its practical relevance remains untested.
- A generic Bayesian value-of-information rule might be an application of established experimental design rather than a new QEC method. A contribution needs a QEC-specific theorem, a validated new regime, or a reusable workflow with independent adoption.
- The apparent benefit of an oracle in a local hot spot may evaporate once rates must be estimated from finite, stale data. The global-rate test already shows that an oracle graph can perform worse than fixed matching.
- A practical probe may cost more shots or time than the logical errors it prevents. The fair comparator is a fixed schedule at the same total cost.
- Public hardware data can validate retrospective decoder risk, but cannot test a probe that was never run. Prospective device access or a clearly limited simulation claim is necessary.
- Synthetic Pauli circuit models omit coherent error, leakage, and some correlations. A hardware outcome could reverse the ranking.

## Draft protocol for task 10; not frozen

**Primary outcome:** future held-out logical failures per fixed memory circuit at a matched total calibration-shot and update-compute budget. **Unit of uncertainty:** independent noise trajectories, with paired shot outcomes within a trajectory where feasible. **Secondary outcomes:** probe shots, wrong update rate, missed beneficial update, time to useful action, graph-build time, inference latency, and abstention rate.

**Causal access:** at batch `t`, a method sees only earlier permitted syndrome batches, earlier labeled calibration shots, its current decoder state, and recorded device metadata. It never sees simulator rates, future labels, or evaluation shots. A probe action consumes budget and produces only its specified observations. The true-noise matching graph is a privileged reference, not a deployable baseline or optimum.

**Comparison set:** fixed; periodic; always update; simple detector-rate/change-point trigger; published sliding-window estimator; CUDA-Q QEC noise learner if its hardware and model assumptions permit; uniform and random probe allocation; proposed decision-relevant probe policy. All methods must receive the same total shot and compute budget. Split by whole trajectory and hold out shift location, rate, operation type, and code distance. Tune only on development trajectories.

**Pending freeze conditions:** complete published-baseline reproduction; identify a *plausible* circuit-level ambiguity and a feasible informative probe; obtain chronology or explicitly limit external claims; calculate power for the final effect size; perform an independent review. If simple periodic or sliding-window policies dominate at equal cost, report that and do not build a more complex policy.
