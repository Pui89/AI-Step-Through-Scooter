# PUI89 AI Step-Through Scooter — Engineering Verification & Production Readiness Matrix v1.0

**Document status:** Engineering planning baseline; not a test report, final design, certification or release approval.
**Product identity:** Two-wheel step-through scooter; petrol-primary Mild Hybrid (MHEV), not BEV/PHEV.
**Payload study target:** 180 kg combined rider + passenger + cargo. 200 kg is stretch feasibility only. Neither is an approved rating.
**Terrain scope for evaluation:** selected paved mountain roads, graded rough roads and firm desert tracks only after validation.

## 1. Rules for converting requirements into pass/fail tests

1. Freeze vehicle category/subcategory, design speed, engine displacement/power, target markets and applicable legal editions before setting regulatory test limits.
2. Every test must identify the vehicle build/configuration, mass, axle loads, tyre make/size/pressure, suspension settings, rider/load fixture, ambient conditions, route/surface, instruments, calibration status and software/firmware version.
3. Numerical acceptance limits must come from applicable regulations, approved component specifications, validated design calculations and signed engineering safety analysis. Do not invent values to fill blanks.
4. Record raw data, video where lawful, calibration certificates, deviations, failures, corrective actions and retest results. A test without traceable evidence is not a pass.
5. A supplier datasheet, simulation, CAD model or concept image does not replace required whole-vehicle physical validation or type approval.
6. Stop a test for loss of control, brake fade, structural damage, tyre/wheel damage, overheating, fluid leak, electrical fault, unsafe visibility, route hazard or any exceeded safety limit.

## 2. Requirements-to-verification matrix

| ID | System / requirement | Verification method | Required configurations / conditions | Acceptance basis / evidence |
|---|---|---|---|---|
| V-001 | Step-through identity and ingress/egress | Ergonomic mock-up and user trials | Representative adult rider anthropometry; protective clothing; repeated mounting/dismounting | Approved ergonomic envelope; no foot/leg interference; recorded trial protocol and findings |
| V-002 | Frame and load path | FEA followed by strain-gauged static, fatigue and impact tests | Unladen, rider-only, two-up, distributed cargo, proposed 180 kg combined payload | Approved load cases, material allowables, fatigue life target and safety factors signed by structural engineer; no crack/permanent deformation outside approved limits |
| V-003 | Gross mass and axle loads | Weighing on calibrated scales | All payload distributions; accessories and luggage | GVW and front/rear axle loads within approved design, tyre, wheel, suspension and legal limits |
| V-004 | Suspension and ground clearance | Kinematics, travel measurement, loaded road/rig tests | Full load, bumps, potholes, braking, cornering and uneven surfaces | No bottoming or interference in defined envelope; travel, damping and clearance meet approved requirements |
| V-005 | Wheels, hubs and bearings | Load, fatigue, impact and thermal tests | Maximum approved axle load, speed and duty cycle | Applicable component/vehicle standards and approved design margins; no cracks, looseness or unacceptable deformation |
| V-006 | Tyres | Load/speed compliance, wet grip, puncture/impact and heat tests | Approved pressure and maximum axle loads; dry/wet surfaces | Applicable tyre regulations and manufacturer operating envelope; traceable tyre approval and test evidence |
| V-007 | Braking | Type-approval tests and instrumented whole-vehicle tests | Unladen and laden; dry/wet; repeated stops; downhill thermal duty; applicable failure modes | Applicable current UN R78 and destination-market requirements; recorded stopping performance, stability and thermal behaviour |
| V-008 | Handling and stability | Controlled proving-ground tests | Unladen, rider-only, passenger/cargo and maximum proposed payload; crosswind where test facility supports it | Approved handling criteria; no weave/wobble, unsafe steering response, ground contact or cargo movement |
| V-009 | Powertrain gradeability | Dynamometer and controlled hill tests | Maximum proposed load; hot ambient; altitude-representative conditions; repeated climbs | Approved grade/speed/duty-cycle requirement; no unsafe thermal derating, stall or loss of predictable response |
| V-010 | MHEV electrical safety | Architecture review, HARA, electrical tests and fault injection | Normal, service, crash-relevant and single-fault conditions as applicable | Applicable electrical safety rules for selected voltage class; documented isolation, protection, diagnostics and safe-state behaviour |
| V-011 | Engine/electronics thermal management | Heat soak and sustained-load testing | Hot climate, low-speed airflow, high load, repeated climbs | All components remain within supplier-approved and engineering-approved temperature limits |
| V-012 | Dust protection | Controlled dust chamber/track test and inspections | Desert dust profile, loaded filters, repeated service intervals | Defined ingress/contamination limits; no hazardous degradation; documented filter service interval |
| V-013 | Water/spray exposure | Spray, splash and controlled ingress tests | Defined water flow, duration, speed and load; post-exposure checks | Component-specific ingress criteria; no unsafe electrical, braking, intake or bearing degradation; no implied flood-crossing approval |
| V-014 | Corrosion and materials | Humidity, salt and UV ageing | Tropical/coastal exposure and representative material coupons/components | Approved corrosion/coating/material acceptance criteria; functional inspection after exposure |
| V-015 | Mountain-road mission SMP-08 | Controlled route tests | Defined gradient, altitude, hairpins, roughness, ambient, load and descent braking | Gradeability, cooling, braking, clearance and handling limits approved before test; complete instrumentation |
| V-016 | Desert mission SMP-09 | Controlled hard-packed track and dust/heat tests | Defined ambient heat, dust, track firmness, load, speed and tyre state | No overheating, unsafe dust ingress, wheel/tyre damage or loss of control; acceptance thresholds pre-approved |
| V-017 | Cargo/passenger restraints | Static strength and dynamic retention tests | Rack, top-box, tie-down, grab rail and footrest load cases | Separate rated limits supported by calculations and tests; no interference with rider or vehicle control |
| V-018 | Stand and parking | Static strength, stability and repeated cycle tests | Approved maximum load, level ground and defined slope conditions | No collapse, permanent deformation or unsafe tip-over within declared conditions |
| V-019 | Lighting, visibility and controls | Photometric, EMC and human-factors tests | Day/night, rain, vibration and electrical operating modes | Applicable market regulations; controls and tell-tales legible and unambiguous |
| V-020 | EMC and electronic robustness | Laboratory EMC tests and electrical transient tests | Vehicle operating modes and representative accessories | Applicable destination-market EMC requirements; no safety-relevant interference |
| V-021 | AI advisory functions | Dataset audit, offline evaluation, scenario tests and HMI trials | Rain, glare, dust, occlusion, night, stale sensors, out-of-distribution and unknown conditions | Predeclared precision/recall, false-alert/missed-hazard, calibration and abstention thresholds; AI never actuates vehicle controls |
| V-022 | Serviceability and production quality | DFM/DFA review, service trials and end-of-line pilot | Representative assembly and maintenance tasks | Approved BOM, torque/inspection plan, diagnostics, service procedures, traceability and end-of-line acceptance checklist |

## 3. Minimum test load cases

- LC-01: vehicle unladen, all fluids and production-intent equipment installed.
- LC-02: rider-only at the declared design rider mass.
- LC-03: rider plus passenger at the declared design occupant masses.
- LC-04: rider plus distributed cargo with approved rack/top-box mounting.
- LC-05: combined payload at the proposed 180 kg study target, distributed across permitted seating and cargo locations.
- LC-06: adverse permitted distribution that maximises front or rear axle loading without exceeding the proposed total payload.
- LC-07: 200 kg stretch case may be used for feasibility analysis only; it is not a design release or public rating.

Mass values and distribution fixtures must be defined in the approved vehicle-level load case specification. Do not infer GVW by adding catalogue component ratings.

## 4. Gate A — requirements freeze checklist

The following decisions remain open and must be signed before architecture freeze:
- Intended first-sale country and export-market sequence.
- Final legal vehicle category/subcategory and design-speed class.
- Engine displacement, maximum net power and emissions class.
- MHEV voltage class, motor/starter-generator topology and battery chemistry/location.
- Target curb mass, 180 kg study payload allocation, GVW and front/rear axle-load budgets.
- Rider/passenger anthropometric envelope, seat height and floorboard/step-through geometry.
- Wheel/tyre size, load/speed rating and approved operating pressures.
- Target gradient, altitude, ambient temperature, dust and road-roughness envelopes for SMP-08/SMP-09.
- Service interval, design life, warranty assumptions, target manufacturing cost and parts strategy.
- Applicable regulation editions and competent approval/test bodies for each market.

**Gate A status: OPEN — not frozen.** Missing decisions must not be silently assumed.

## 5. Gate progression and release authority

- Gate A: requirements and market/category freeze.
- Gate B: architecture feasibility, mass budget, structural calculations, powertrain trade study, HARA/FMEA, preliminary BOM and supplier-origin/commercial-rights screening.
- Gate C: engineering prototype and component/vehicle verification.
- Gate D: design validation across payload, weather, mountain/desert, durability and AI safety.
- Gate E: type approval, production conformity, service and quality readiness.
- Gate F: controlled launch after approvals and evidence review.

A gate closes only with named accountable engineering owners, signed evidence and documented disposition of all failures. Founder approval is required for PUI89 project decisions; legal approvals remain with the competent authorities.

## 6. Current maturity statement

**DOCUMENTED:** product intent, operating-envelope boundaries, proposed payload study target, standards strategy, verification matrix and release gates.

**NOT YET VERIFIED:** final category, final architecture, calculations, BOM, suppliers, physical vehicle, 180 kg payload, 200 kg stretch case, mountain/desert performance, braking, EMC, electrical safety, durability, type approval and production readiness.

This document authorises documentation and planning only. It does not authorise procurement, paid services, unsafe public-road tests, merging, deployment or any claim that the scooter is roadworthy or certified.
