# PUI89 AI Step-Through Scooter — 60-Capability Intelligence Matrix v1.0

**Product direction:** two-wheel, easy-mount step-through scooter; petrol-primary Mild Hybrid with electric assist (not electric-only).  
**Status:** proposed capability architecture and implementation backlog.  
**Safety authority:** rider-first and advisory-only. No autonomous steering, throttle, braking, balance actuation, propulsion control, ECU write or vehicle-bus write.  
**Vehicle evidence boundary:** no functioning scooter, selected production platform, rider trial, road validation or certification is claimed. The previously discussed 20 cm water-exposure target is unvalidated and is not a safe-wading rating.

## 1. Counting and implementation rule

The 60 entries are **capabilities**, not 60 independent trained models. Reuse PUI89 Shared AI Core components where task-specific evidence supports reuse. Each capability still needs its own requirements, input/output contract, evidence, test cases, acceptance criteria and maturity status.

## A. Road-scene and near-field perception

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-001 | Road-user detection | Detect nearby vehicles, motorcycles, cyclists and pedestrians; advisory only. |
| SCOOTER-AI-002 | Object classification | Classify observed road users and obstacles; unknown class permitted. |
| SCOOTER-AI-003 | Object tracking | Track short-term motion from timestamped detections; no identity recognition. |
| SCOOTER-AI-004 | Near-field obstacle detection | Detect nearby static and moving obstacles within validated sensor coverage. |
| SCOOTER-AI-005 | Road/free-space segmentation | Estimate visible drivable region; blind or occluded areas remain unknown. |
| SCOOTER-AI-006 | Lane and road-edge perception | Detect lane markings and road boundaries with visibility/confidence. |
| SCOOTER-AI-007 | Traffic-sign recognition | Recognise supported signs with jurisdiction and uncertainty metadata. |
| SCOOTER-AI-008 | Traffic-signal recognition | Estimate visible signal state; abstain when obscured or ambiguous. |
| SCOOTER-AI-009 | Pothole and road-defect cues | Detect candidate potholes, cracks and surface defects; no guarantee. |
| SCOOTER-AI-010 | Low-light perception | Assess low-light scene cues and degrade confidence when visibility is poor. |

## B. Rider awareness and human factors

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-011 | Blind-zone awareness | Provide coverage-limited warnings where sensor placement is validated. |
| SCOOTER-AI-012 | Rear-approach awareness | Estimate fast-approaching rear traffic using approved sensors. |
| SCOOTER-AI-013 | Side-approach awareness | Detect vehicles approaching from adjacent directions within coverage. |
| SCOOTER-AI-014 | Rider attention cues | Optional privacy-reviewed sensing; no identity inference. |
| SCOOTER-AI-015 | Drowsiness cues | Optional conservative rest prompts; no medical diagnosis. |
| SCOOTER-AI-016 | Helmet-use status cue | Only if a lawful, validated sensor can determine status; otherwise unavailable. |
| SCOOTER-AI-017 | Passenger presence/status | Use approved seat/occupancy signals; no face recognition. |
| SCOOTER-AI-018 | Alert prioritisation | Rank warnings by urgency while limiting distraction and alert fatigue. |
| SCOOTER-AI-019 | Voice-intent understanding | Driver-initiated local Thai/English non-control commands only. |
| SCOOTER-AI-020 | Rider information explanation | Explain warnings with evidence, uncertainty and concise language. |

## C. Road surface, weather and visibility

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-021 | Wet-road detection | Detect visual cues of wet surfaces; do not infer tyre grip certainty. |
| SCOOTER-AI-022 | Standing-water detection | Detect visible water on road and report uncertainty. |
| SCOOTER-AI-023 | Flooded-road boundary cues | Identify possible submerged road edges; unknown means avoid entry. |
| SCOOTER-AI-024 | Water-depth research estimation | Research-only estimate requiring calibrated independent ground truth; never certifies safe crossing. |
| SCOOTER-AI-025 | Water-flow cue analysis | Describe visible flow cues; no passability decision. |
| SCOOTER-AI-026 | Rain intensity cues | Estimate visible rain conditions and sensor limitations. |
| SCOOTER-AI-027 | Fog/visibility estimation | Estimate visibility band with uncertainty. |
| SCOOTER-AI-028 | Glare and backlight assessment | Detect image degradation from glare/backlight and reduce confidence. |
| SCOOTER-AI-029 | Road-surface classification | Classify candidate asphalt, concrete, gravel, sand or mud surfaces. |
| SCOOTER-AI-030 | Road-condition risk summary | Combine observations into conservative rider advisory, not a route guarantee. |

## D. Two-wheeler dynamics and predictive mobility

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-031 | Longitudinal motion estimation | Estimate acceleration/deceleration from validated IMU and vehicle signals. |
| SCOOTER-AI-032 | Lean-angle context monitoring | Read approved IMU-derived lean context; no balance actuation. |
| SCOOTER-AI-033 | Cornering-risk context | Provide conservative context from speed, curvature and validated dynamics. |
| SCOOTER-AI-034 | Braking-event analysis | Analyse historical/real-time approved braking signals; never command brakes. |
| SCOOTER-AI-035 | Traction-anomaly cues | Detect possible wheel-slip or unexpected motion from validated signals. |
| SCOOTER-AI-036 | Vibration anomaly analysis | Identify unusual vibration patterns with operating-context labels. |
| SCOOTER-AI-037 | Rough-road exposure estimation | Estimate rough-road exposure and uncertainty. |
| SCOOTER-AI-038 | Short-horizon motion prediction | Predict near-term observed motion for warning prioritisation only. |
| SCOOTER-AI-039 | Near-miss pattern analysis | Analyse privacy-reviewed event records retrospectively. |
| SCOOTER-AI-040 | Rider-action-conditioned world model | Research alternative future-state predictions; never prescribe or actuate rider controls. |

## E. Petrol-primary Mild Hybrid and vehicle health

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-041 | Engine-health anomaly analysis | Read-only diagnostic trend analysis; no ECU write. |
| SCOOTER-AI-042 | Motor-assist system health | Read-only electric-assist subsystem status where interfaces are approved. |
| SCOOTER-AI-043 | Battery state monitoring | Read-only BMS status and uncertainty; no BMS control. |
| SCOOTER-AI-044 | Battery thermal anomaly | Flag validated temperature anomalies using engineering-approved limits. |
| SCOOTER-AI-045 | Charging/energy-flow analysis | Explain observed energy flow; no powertrain command. |
| SCOOTER-AI-046 | Fuel-use and efficiency analysis | Retrospective consumption analysis; no mileage guarantee. |
| SCOOTER-AI-047 | Transmission/CVT anomaly cues | Read-only diagnostic analysis; no shift command. |
| SCOOTER-AI-048 | Brake-system health monitoring | Read-only brake/ABS diagnostic status; no braking command. |
| SCOOTER-AI-049 | Tyre pressure and temperature | Use validated TPMS readings with freshness checks. |
| SCOOTER-AI-050 | Predictive maintenance advisory | Estimate inspection needs from approved service/diagnostic history. |

## F. Safety, cybersecurity, connectivity and operations

| ID | Capability | Intended scope and boundary |
|---|---|---|
| SCOOTER-AI-051 | Crash/event cue recognition | Use validated event signals and user confirmation; no guarantee. |
| SCOOTER-AI-052 | Post-event assistance prompt | Offer locally available emergency guidance; user confirms actions. |
| SCOOTER-AI-053 | Sensor health monitoring | Detect blocked, misaligned, stale or failed sensors and abstain. |
| SCOOTER-AI-054 | System self-test and diagnostics | Run bounded software checks and report faults. |
| SCOOTER-AI-055 | Software/model integrity verification | Verify signed manifests, hashes and versions; no automatic install. |
| SCOOTER-AI-056 | Cybersecurity anomaly monitoring | Read-only monitoring of approved logs; no automatic network blocking. |
| SCOOTER-AI-057 | Privacy and data minimisation | Enforce local-first processing, minimised retention and permission checks. |
| SCOOTER-AI-058 | Offline alert availability | Keep essential warnings local; explicitly report unavailable online services. |
| SCOOTER-AI-059 | Navigation hazard context | Compare route context with verified hazard feeds; rider chooses route. |
| SCOOTER-AI-060 | Multilingual advisory and localisation | Provide validated local-language warnings and jurisdiction-specific context. |

## 8. Shared AI Core integration contract

Every capability must record stable capability ID, product/module mapping, model/software/schema version, input source, lawful-use basis, modality, timestamp, units, calibration, sensor health, quality and provenance. Outputs include evidence references, confidence/calibration where applicable, uncertainty, freshness and explicit UNKNOWN, CONFLICT, STALE or UNAVAILABLE states. Errors create traceable FailureReport records.

- AI output is advisory; the rider controls handlebar/steering, throttle and braking.
- No autonomous steering, throttle, braking, balance actuation, riding or propulsion control.
- No ECU, BMS, vehicle-bus or actuator writes. Read-only interfaces only after platform-specific review.
- VLM text is not primary evidence; it may describe only supplied observations and must cite their evidence references.
- Missing, stale, conflicting, out-of-distribution or degraded sensor evidence requires abstention or UNKNOWN.
- Alerts must be concise, rate-limited, glove/helmet-compatible where appropriate and designed to minimise distraction.

## 9. Mild Hybrid architecture constraints

The product remains petrol-primary Mild Hybrid with electric assist. AI may monitor and explain approved read-only engine, motor-assist, battery, temperature, fuel-use and diagnostic information. It must not control power split, torque, throttle, regenerative braking, starter-generator, battery charging or propulsion. Candidate sensor and compute selection must account for vibration, rain, dust, heat, mounting, electrical noise, weight, packaging, serviceability and low-power operation.

## 10. Flood and weather safety boundary

The 20 cm water-exposure figure is a **design research target only**, not a validated capability or permission to ride through floodwater. Camera-based depth estimation cannot certify safe water depth, road condition, current, hidden potholes or electrical/water ingress safety. If water depth, flow, road boundary or passability is unknown, the system must say **UNKNOWN — DO NOT ENTER**. Any future water-exposure claim requires qualified vehicle engineering, ingress testing, electrical safety assessment and controlled validation.

## 11. Data, licensing and sourcing gates

1. Record source owner, canonical URL, exact asset/file identifier, acquisition date and provenance.
2. Verify explicit commercial machine-learning/training rights; free-to-view or research access alone is insufficient.
3. Verify non-China origin/control under PUI89 sourcing rules; unknown origin/control is HOLD.
4. Review privacy, consent, faces, plates, location traces and retention.
5. Keep quarantine/intake separate from training-approved data; no training before rights and approval gates.
6. Preserve hashes, immutable manifests, split definitions and annotation/reviewer records.
7. Prevent leakage by rider/session, route, geography, vehicle, time or capture session as appropriate.

No Kaggle, paid API, paid cloud GPU, paid dataset or unapproved workflow is authorised by this document.

## 12. Evaluation requirements

Define task-specific acceptance criteria before experiments. Depending on capability, report detection precision/recall, false alerts and missed hazards; tracking continuity; road segmentation IoU; visibility/depth error and calibration; water/flood abstention performance; motion-prediction error; anomaly-detection precision/recall; maintenance false-alert rate; VLM evidence-grounding and unsupported-claim rate; sensor fault detection; privacy/security tests; and edge CPU/RAM, model size, latency, power, thermal and offline behaviour.

Use held-out rider/session, route, geography, weather, vehicle and time splits. Include night, rain, glare, occlusion, vibration and sensor-fault conditions. Retain failed runs. A passing software benchmark does not establish vehicle stability, braking performance, roadworthiness or rider safety.

## 13. Implementation gates

| Gate | Scope | Required evidence | Status |
|---|---|---|---|
| G0 | Specify all 60 capabilities | Reviewed requirements, hazards, dependencies and acceptance criteria | DOCUMENTED by this matrix; review pending |
| G1 | Deterministic software baseline | Reproducible contract/unit tests and UNKNOWN/STALE/CONFLICT handling | NOT VERIFIED by this matrix |
| G2 | Data readiness | Exact-file provenance, commercial rights, origin, privacy and leakage-safe splits | NOT VERIFIED |
| G3 | Offline model evaluation | Reproducible task metrics, calibration, failure analysis and resource use | NOT STARTED / NOT VERIFIED |
| G4 | Bench/edge feasibility | Qualified sensor/compute review, vibration, ingress, power and thermal tests | NOT STARTED |
| G5 | Controlled vehicle research | Risk assessment, qualified supervision, closed-course approval and read-only isolation | NOT STARTED |
| G6 | Product/regulatory readiness | Independent vehicle safety, cybersecurity, privacy and regulatory evidence | NOT STARTED |

## 14. Maturity labels

- **DOCUMENTED:** requirements/design written.
- **IMPLEMENTED:** code exists and is linked to a version/commit.
- **TESTED:** named tests ran and results are retained.
- **VALIDATED:** held-out or independent evidence supports the declared use and limits.
- **APPROVED:** authorised product decision after all required gates.

Do not mark a capability trained, tested, validated or approved based only on inclusion in this matrix. This document establishes no new trained model, acquired dataset, sensor installation, vehicle integration, rider trial or validation result.

## 15. Shared architecture and related documents

- [PUI89 Shared AI Core](https://github.com/Pui89/PUI89-Shared-AI-Core)
- [Scooter README](../README.md)
- [Predictive mobility research proposal](PAPER_2_ACTION_CONDITIONED_HYBRID_WORLD_MODELS.md)
- [Model and dataset acquisition register](PAPER_2_MODEL_DATASET_ACQUISITION_REGISTER.md)

**Next deliverable:** capability-to-test traceability register and machine-readable schemas, followed by deterministic synthetic tests. Real-data intake, model training and vehicle testing remain separate gated activities.
