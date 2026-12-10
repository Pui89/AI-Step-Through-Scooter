# PUI89 AI Step-Through Scooter — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** SCOOT  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Two-wheel step-through hybrid commuter with continuous floorboard and rider-centred road awareness.  
**Preliminary envelope:** 1,950–2,050 × 700–760 × 1,150–1,250 mm (L × handlebar W × H).

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SCOOT-SYS-001 | Preliminary scooter envelope | Concept package shall state L 1,950–2,050 mm, handlebar width 700–760 mm, H 1,150–1,250 mm and define mirror/accessory conventions. | CAD dimensional audit; later physical measurement. | CAD, controlled drawing, dimension inspection record. | Specified target; no physical scooter verified. |
| SCOOT-ERG-001 | Step-through continuous floorboard | Package design shall preserve a continuous step-through floorboard and assess rider mounting, foot placement, ground clearance and turning clearance across defined rider size ranges. | Digital human factors review and later physical buck/rider assessment. | Ergonomic package, rider range assumptions, buck evaluation. | Specified concept; rider validation not performed. |
| SCOOT-HYB-001 | Hybrid powertrain study | Hybrid remains a design direction; engineering study shall define candidate engine/motor/battery/energy recovery topologies, thermal and service constraints before selection. | Architecture trade study, energy-flow model and component-level bench tests after selection. | Powertrain trade matrix, model assumptions, bench test reports. | Proposed; topology not selected or validated. |
| SCOOT-AI-001 | Rider-centred road awareness | AI shall provide advisory road-context alerts with evidence and uncertainty; rider retains physical riding control and AI shall not command steering, throttle, brakes or propulsion. | Recorded-scene and closed-course evaluation with alert timing, false/missed alerts and rider workload review. | Scenario set, evaluation metrics, HMI/rider review. | Specified boundary; no scooter integration verified. |
| SCOOT-SAFE-001 | Independent riding control | AI subsystem shall be isolated from actuator-level riding controls; rider controls and independent vehicle safety mechanisms remain authoritative. | Architecture/interface audit, fault injection and HIL tests before road trials. | Control boundary, API audit, fault test and HIL report. | Specified principle; hardware not established. |
| SCOOT-VAL-001 | Vehicle and rider validation | Braking, handling, stability, lighting, electrical safety, thermal safety, durability, water ingress, emissions and applicable market compliance require dedicated validation. | Controlled component, closed-course and standards-based tests by qualified facilities. | Test plan, instrumented results, incident records, compliance evidence. | Not yet verified; no road validation/certification. |
| SCOOT-OFF-001 | Local alert availability | Core alerting and rider-facing status shall not depend on cloud availability; network loss must not impair basic rider control and reconnect must not change vehicle control state. | Network-isolation and reconnect tests on bench/HIL; ensure no actuator control dependency. | Offline test logs, interface audit, HIL evidence. | Specified; execution pending. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SCOOT-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| SCOOT-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| SCOOT-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| SCOOT-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| SCOOT-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
