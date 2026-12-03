# PUI89 AI STEP-THROUGH SCOOTER — PAPER 2
## Proposed Research Focus and Study Framework

**Title:** Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers  
**Researcher:** Nuanmanee Phromnil  
**Target period:** 2027–2028  
**Publication ambition:** International Q1 journal (subject to completed evidence and peer review)

### 1. Research direction

This study proposes an action-conditioned hybrid world model for short-horizon mobility prediction in two-wheelers. It will investigate how multimodal observations, rider-action inputs and physics-informed vehicle dynamics can be combined to estimate plausible future mobility states in changing road environments.

The product concept follows a petrol-primary Mild Hybrid direction. The research contribution is predictive AI, not a claim to invent a hybrid powertrain.

### 2. Five connected research areas

1. **Action-Conditioned Hybrid World Models** — learn latent state transitions conditioned on alternative rider actions, with physics-informed constraints for two-wheeler motion.
2. **Predictive Mobility for Two-Wheelers** — predict short-term position, velocity, heading and trajectory changes.
3. **Multimodal Perception and Vehicle Dynamics** — temporally align road-scene imagery, IMU signals, available vehicle-state measurements and environmental context.
4. **Uncertainty-Aware Future-State Prediction** — quantify uncertainty, detect missing or out-of-distribution observations, and support calibrated abstention.
5. **AI-Based Predictive Rider Assistance for Two-Wheelers** — translate predictions into concise advisory information that supports, but does not replace, rider judgement.

### 3. Objectives

- Design a hybrid architecture combining learned multimodal state representations and physics-informed dynamics.
- Measure the effect of alternative rider-action inputs on future-state predictions.
- Evaluate uncertainty calibration, robustness and generalisation.
- Compare the proposed approach with physics-based, learning-based and non-action-conditioned baselines.
- Establish a reproducible, commercially permissible research foundation for future PUI89 development.

### 4. Scope and safety boundary

Candidate inputs include RGB road imagery, timestamped IMU measurements, available vehicle speed/motion signals, observational rider-control signals and environmental context. Candidate outputs include short-horizon position, velocity, heading, trajectory and uncertainty estimates.

The first study should use controlled or appropriately licensed datasets and clearly bounded prediction horizons. AI outputs are advisory only. Autonomous steering, throttle, braking, balance actuation and vehicle control are outside scope. Simulation results must not be presented as proof of real-world safety.

### 5. Method and experimental evaluation

1. Review current literature and formulate testable hypotheses.
2. Define the vehicle-motion state, action representation, prediction horizons and data-synchronisation protocol.
3. Build a multimodal encoder and action-conditioned latent transition model, with a physics-informed dynamics component.
4. Evaluate against physics-only, learning-only and hybrid models without action conditioning.
5. Conduct ablation studies for action conditioning, physics constraints, modality fusion and uncertainty estimation.
6. Test controlled variations including road surface, illumination, rain/context, sensor dropout and unseen scenarios.

**Metrics:** position/trajectory error, velocity and heading error, horizon-wise error, uncertainty calibration, prediction-interval coverage, out-of-distribution detection, false-alert/abstention behaviour, inference latency and memory use. Report repeated trials, confidence intervals and appropriate statistical comparisons.

### 5A. Proposed AI model architecture and model roles

The following is a focused research architecture for the real-world information available from a two-wheel step-through scooter. It is a proposed design, not an implemented or validated scooter capability.

| Component / candidate | Research role | Selection |
|---|---|---|
| DINOv2 visual encoder | Extract road-scene and surface features from RGB frames | Reuse the existing candidate; verify exact checkpoint provenance and commercial rights before use |
| MLP sensor-fusion head | Combine visual features with synchronised IMU, vehicle-state and rider-action features | Core candidate; train from scratch if appropriate |
| GRU action-conditioned temporal model | Predict future latent/vehicle states from observation history and rider-action inputs | **Primary temporal model candidate** |
| Physics-based two-wheeler dynamics | Apply a documented vehicle-motion model and physical consistency constraints to predictions | Required hybrid component; parameters must be measured or explicitly treated as assumptions |
| Deep Ensembles | Estimate predictive variability across independently trained models | Uncertainty comparison candidate |
| Conformal Prediction | Calibrate prediction intervals using a separate calibration set | Calibration method; not a standalone predictive model |
| LSTM, TCN and Transformer Encoder | Compare alternative temporal sequence models against the GRU | Optional comparison baselines; do not deploy all by default |

**Proposed data flow:** RGB frames → DINOv2 features; timestamped IMU and available vehicle signals → normalised sensor features; rider-control observations → action vector; MLP → fused representation; GRU → action-conditioned future-state prediction; physics component → consistency check or hybrid correction; uncertainty methods → calibrated confidence/interval and abstention decision; advisory layer → concise rider information.

**Action representation:** define only signals that can be lawfully and safely observed and synchronised on the selected test platform. Candidate channels may include throttle input, brake input and handlebar/steering angle where instrumented and available. Do not assume these signals are exposed by a production scooter or write to vehicle-control networks. Missing channels must be explicitly masked and reported.

**Prediction targets:** select measurable short-horizon quantities, such as planar position/displacement, longitudinal and lateral velocity, heading/yaw rate and, where a suitable IMU/reference system exists, roll/lean state. Do not infer unmeasured road-water depth, tyre friction or safe crossing capability.

**Minimum comparison matrix:**
- Physics-only baseline.
- GRU sequence model without action conditioning.
- GRU with action conditioning.
- Hybrid physics + GRU without action conditioning.
- Proposed action-conditioned hybrid physics + GRU.
- Optional LSTM, TCN and Transformer replacements under the same data split and compute budget.

**Ablations:** remove visual features; remove IMU/vehicle-state inputs; remove rider-action inputs; remove physics constraints; remove uncertainty estimation. Keep route/session-level train/validation/test separation to reduce leakage. Report performance by prediction horizon and operating condition, not only a pooled average.

**Implementation sequence:** (1) define signal schema, units, timestamps and data-quality rules; (2) establish a physics-only baseline; (3) train and evaluate a GRU baseline; (4) add action conditioning; (5) integrate and validate the physics component; (6) evaluate uncertainty calibration and abstention; (7) profile latency, memory, energy and thermal behaviour on available local hardware. Do not download or use a pretrained checkpoint, dataset or dependency until its exact provenance and commercial-use rights pass the project review.

**Research boundary:** these model names identify candidate methods, not approved pretrained weights or proof of compatibility. GRU/MLP and comparison models may be developed from scratch using reviewed tools. Deep Ensembles and Conformal Prediction are evaluation/uncertainty methods, not substitutes for the predictive model. No model should be described as running on the scooter until integration and on-device tests are evidenced.

### 6. Commercial-Use-Only resource policy

No software, model, pretrained weight, dataset, image, benchmark asset or dependency may be used until its exact version and rights have been reviewed.

- Require explicit commercial-use permission for code, model weights/checkpoints, datasets and images.
- Audit dependencies, redistribution obligations, attribution, patents where relevant, privacy and identifiable-person restrictions.
- Record source URL, owner, version, licence text, access date, model/checkpoint identifier and checksum.
- Exclude Chinese-origin AI models, tools and resources, and exclude resources with unclear provenance, non-commercial/research-only terms or ambiguous permissions.
- Prefer no-cost resources, but never treat “free”, “open access” or “open source” as sufficient proof of commercial rights.
- A candidate is **not approved for actual use** until the complete resource chain passes review. If any condition is uncertain, do not use it.

### 7. Expected outputs and publication plan

Expected outputs are a documented research architecture, reproducible evaluation protocol, comparative and ablation results, uncertainty analysis, and a manuscript suitable for submission to an appropriate international journal. Q1 publication is an objective, not a guarantee; novelty and journal fit must be established through literature review and completed experiments.

### 8. Evidence status

This document defines a proposed research direction. It does not claim that the model has been implemented, integrated into a scooter, tested on public roads, or shown to improve safety. All performance claims must be supported by reproducible evidence.

**Researcher:** Nuanmanee Phromnil
