# PUI89 AI Step-Through Scooter — Founder Concept and Engineering Workstream v0.1

**Status:** PRODUCT DIRECTION DOCUMENTED / VEHICLE PACKAGE AND COMPONENT SELECTION OPEN / NOT FOR MANUFACTURE.

## Product direction
- Practical two-wheel step-through scooter with rider-first ergonomics and skirt-compatible access.
- Petrol-primary, non-plug-in Mild Hybrid Electric Vehicle (MHEV) with electric assist; not BEV and not PHEV.
- Rider retains full control of steering, throttle and braking. PUI89 AI is advisory/read-only and must not command propulsion, braking, steering or OEM safety systems.
- A previously discussed 20 cm flood exposure target is not validated and must not be represented as safe wading capability or waterproof rating.
- Vehicle dimensions, wheelbase, seat height, ground clearance, mass, payload, engine, motor-generator, battery voltage/capacity and assist output remain TBD.

## Architecture
1. Step-through frame, floorboard, seat, rider/passenger package and service access.
2. Petrol engine and transmission as primary propulsion.
3. Mild-hybrid electric machine/starter-generator and energy recovery only if supported by selected topology.
4. Battery, BMS, power electronics and separate PUI89 auxiliary loads.
5. Steering, suspension, brakes, wheels/tyres and rider controls remain conventional, mechanically engineered vehicle systems.
6. Read-only vehicle signal gateway for engine, electric assist, battery, energy and fault telemetry.
7. Optional rider-assistance sensors and local compute; exact coverage, privacy and origin TBD.
8. Independent OEM safety systems; AI alerts never override rider or vehicle safety controls.

## CAD decision
No authoritative frame dimensions, wheelbase, tyre size, seat/floorboard geometry, engine package, fuel tank, battery, motor-generator or suspension hardpoints are frozen. Therefore no dimensioned 3D/2D vehicle CAD is fabricated in this workstream. The CAD input closure register lists the geometry and interface evidence needed before modeling.

## Engineering closure
Rider anthropometry and ingress/egress; frame load cases and fatigue; engine/motor torque and thermal duty; transmission; battery and BMS; fuel/exhaust heat separation; brakes and stability; suspension and tyres; electrical isolation/EMC; water exposure and drainage; sensor mounts; service access; road legality; noise/emissions; durability and supervised test plan.

## Safety boundary
The rider always controls the vehicle. No AI actuation of throttle, steering, braking, traction or engine start/stop. Flood-risk AI alerts are advisory; crossing water remains a rider decision under applicable safe operating instructions and validated vehicle limits.

## BOM policy
Every line needs exact manufacturer/MPN, datasheet, quote date/price, quantity, mass, material/chemistry, lifecycle, certification, country of origin, manufacturing site, ownership/control and evidence. ZCOR-6 applies; unknown = HOLD. No purchase or supplier outreach is authorized.

## Founder workstream
- Concept/architecture: DOCUMENTED.
- 3D/2D CAD: HOLD pending vehicle package and component interfaces.
- Engineering specifications: PARTIAL; vehicle-level numeric limits open.
- BOM/component selection: register created; all lines HOLD.

No roadworthiness, flood capability, certification or production readiness is claimed.