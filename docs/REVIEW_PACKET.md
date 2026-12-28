# External workflow and technical review packet

Prepared 28 December 2026. No outreach or independent review has occurred. This packet makes gates 1 and 9 reviewable without representing public papers as interviews.

See the [remote hardware and public contact plan](HARDWARE_AND_REVIEW_ACCESS.md) for concrete access and outreach routes.

## Proposed question in one paragraph

We are studying whether the right amount and kind of calibration evidence can be chosen by its expected effect on a QEC **decoder decision**. A circuit-level pilot shows that true updated matching weights can help under a local change and hurt under a global change. A constructed correlated-Pauli surface-code circuit shows two noise worlds with identical passive detector distributions but opposite best logical decisions. We want to determine whether a realistic, affordable labeled memory or other probe can distinguish decision-relevant cases, and whether choosing it beats fixed calibration schedules at equal total cost. We are not proposing a replacement decoder.

## Questions for an experimental QEC researcher

1. In a repeated memory experiment, what data are actually retained with reliable acquisition order and calibration provenance?
2. Can a known-input labeled memory or small sensor code be run between production batches? Which bases, durations, patches, and shot counts are practical?
3. Which noise changes make your existing decoder weights stale, and how is that established rather than inferred from a detector-rate change?
4. What are the actual costs of a probe, weight refresh, and a wrong update in shots, elapsed time, and device interruption?
5. Would an abstention or targeted-probe recommendation change your workflow? What decision would you make from its output?

## Questions for a decoder and statistics reviewer

1. Does the constructed `Z1` versus `Z3 Z5` correlated-fault ambiguity represent a useful noise family, or only a pathological counterexample?
2. Which learnability theorem or published algorithm already covers the proposed decision-relevant distinction?
3. Which fixed, periodic, windowed, change-point, decoder-prior optimization, or active experiment-design baseline is essential for a fair test?
4. Can logical risk improvement be estimated without labeled validation shots under the relevant model assumptions? If so, when?
5. What minimum effect, trajectory count, and uncertainty calculation would make a claimed benefit convincing?
6. Which expected result would falsify the research thesis most directly?

## Review acceptance record to fill after contact

Record each reviewer's role and affiliation, date, consent to quote or summarize, the exact materials they saw, objections, and resulting changes. A reviewer of this work should not be called independent if they helped design the method or tune the evaluation. Preserve a separate, untouched reproduction configuration for an independent check.
