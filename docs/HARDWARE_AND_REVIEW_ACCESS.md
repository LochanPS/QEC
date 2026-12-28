# Remote hardware and external review path

Checked 28 December 2026. The user has no existing QEC-lab contact or device allocation. This is a route to obtain evidence; it does not imply that any QPU job, interview, or independent review has happened.

## Hardware access decision

**Start with IBM Quantum Open Plan.** It currently provides up to the resource-unit equivalent of **10 minutes of QPU compute per rolling 28 days**, free, with Open instances in `us-east`. IBM describes an optional promotion for eligible active Open users: another 180 minutes over 12 months. Eligibility and remaining balance must be checked in the user's account. [Plan details](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-platform/plans-overview) and [promotion terms](https://www.ibm.com/quantum/blog/open-plan-updates).

IBM's [repetition-code tutorial](https://quantum.cloud.ibm.com/docs/en/tutorials/repetition-codes) provides an actual remote-hardware starting circuit with repeated checks, mid-circuit measurement, reset, final logical readout, and a 1,000-shot Sampler job. Its stated usage estimate is under ten seconds on a Heron processor, but actual usage can vary. The example explicitly filters for backends that support `measure_2`; accessible backends and queue conditions must be checked after sign-in. IBM also documents [per-shot syndrome-history capture](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/custom-calibration) for an experimental `qec_experimental` repetition-code calibration; availability is backend-dependent and this feature may change. [Backend properties](https://eu-de.quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information) include calibration information and historical properties, but their timestamps do not replace the acquisition times of our jobs.

| Route | Current access and research fit | Decision |
| --- | --- | --- |
| [IBM Quantum Open](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-platform/plans-overview) | Free QPU allocation; official repetition-code dynamic-circuit workflow. Good for an access, data-format, and small chronological pilot. It cannot be assumed to supply the hundreds of thousands of independent shots and repeated sessions needed for a decisive low-error-rate surface-code comparison. | **First choice.** Begin with the official repetition-code tutorial. |
| [IBM Quantum Credits](https://www.ibm.com/quantum/quantum-credits) | Additional project-based time, but applications must be associated with an eligible research institution and submitted by faculty or a permanent research lead. IBM describes a preference for utility-scale questions and a clear plan for several QPU hours. | Pursue only after a convincing pilot and an academic sponsor. A student cannot assume individual eligibility. |
| [AWS Braket](https://aws.amazon.com/braket/pricing/) | Remote gate-based QPUs are available on demand with per-task and per-shot charges; the [free tier](https://aws.amazon.com/braket/getting-started/) concerns simulators, not free QPU shots. QEC-specific mid-circuit readout and raw-result capabilities must be checked per device before paying. [Research credits](https://aws.amazon.com/braket/quantum-computing-research/) are an academic application route. | Backup if a suitable device and budget are established. Do not pay based only on qubit count. |
| [Azure Quantum](https://learn.microsoft.com/en-us/azure/quantum/overview-azure-quantum) | Several hardware providers; availability and prices vary by region and plan. [Microsoft states](https://learn.microsoft.com/en-ca/azure/quantum/azure-quantum-common-issues) that ordinary 30-day Azure free-trial credits cannot pay for quantum hardware. Provider-specific credit offers need verification in the actual workspace. | No default hardware choice for this project. Verify provider credits and QEC circuit support first. |

## Minimal IBM experiment before the full study

1. Create an Open instance and inspect accessible backends for mid-circuit measurement and reset. Record the backend name and supported instructions. Do not assume the tutorial's example device list still matches the account.
2. Run the [official repetition-code tutorial](https://quantum.cloud.ibm.com/docs/en/tutorials/repetition-codes) at its small shot count. Keep per-shot syndrome registers and final data, not only histogram counts. Preserve the circuit after transpilation, physical layout, backend name, job ID, submission and completion times, shot count, and backend properties with their own timestamps. Do not commit credentials.
3. Repeat the **same** memory circuit in three or more separately timestamped batches and interleave a small, predeclared known-input memory probe only if the backend and budget permit. Preserve the actual job order. Do not treat calibration-property timestamps as shot acquisition order.
4. Decode all batches offline with fixed PyMatching weights and a simple updated-weight baseline. Keep earlier calibration data separate from later evaluation data. Report uncertainty and the total consumed QPU time, including probes.
5. If syndrome histories are unavailable, or the achievable logical failure count is too small for a useful interval, stop the hardware claim at **data-access feasibility**. Continue the decision-value study in simulation and public retrospective data. Do not represent this small repetition code as surface-code validation.

This sequence is a device-access pilot, not the main surface-code experiment. Running it requires the user's own IBM account; no account or credentials have been supplied to this repository.

## Researcher and community routes

These are public routes and relevant expertise, not confirmed collaborators. One informed response would help, but the independent-review gate requires someone to actually read the protocol and comment on its assumptions.

| Public route | Why this person or community is relevant | Suggested request |
| --- | --- | --- |
| [Devansh Bhardwaj and Kenneth Brown, PRX Quantum contact-author listing](https://journals.aps.org/prxquantum/abstract/10.1103/z1hc-nqw5) | Their published sliding-window method is a direct baseline for drift-aware syndrome learning. | Ask whether the proposed decision-relevant probe question is already covered by their method or a follow-on, and whether the engineered ambiguity is realistic. |
| [Nithin Raveendran's research and contact page](https://nithinitzme.github.io/) | Works on circuit-level noise, decoder failure modes, benchmark design, and hardware constraints. | Request a short critique of baseline fairness, statistical power, and whether an update decision would help a real decoder workflow. |
| [Qiskit Slack and support routes](https://quantum.cloud.ibm.com/docs/en/guides/support) | Practical platform questions can be answered publicly by users and IBM experts. | Ask which Open-access backends expose repeated syndrome bits, measurement/reset support, and reliable per-job metadata. Do not ask them to judge unpublished novelty. |

**Draft note for the user to send after reviewing the packet:**

> Subject: Short technical critique of a QEC decoder-calibration study
>
> I am preparing an open, reproducible study of when limited calibration data should trigger a decoder-weight update under changing noise. I have a short protocol and circuit-level preflights at [repository link](https://github.com/LochanPS/QEC). Could you tell me whether a published method already addresses the decision or probe-selection question, and which assumption or baseline you would challenge first? A brief reply would be valuable; I am not asking for device access or a commitment to collaborate.

Send individually and tailor the question to the recipient's work. The author of a baseline can offer important criticism, but that alone would not constitute an independent reproduction. No messages have been sent.
