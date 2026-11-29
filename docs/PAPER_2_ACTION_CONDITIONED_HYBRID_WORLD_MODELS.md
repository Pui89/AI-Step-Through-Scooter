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
