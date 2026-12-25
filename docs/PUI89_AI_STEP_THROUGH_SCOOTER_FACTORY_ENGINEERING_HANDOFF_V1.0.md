# PUI89 AI Step-Through Scooter — Factory Engineering Feasibility & Handoff

**ID:** PUI89-SCOOTER-FACTORY-001 | **Version:** 1.0 | **Status:** PRELIMINARY — QUALIFIED MOTORCYCLE OEM FEASIBILITY ONLY

## 1. Factory request
Assess a rider-first two-wheel step-through scooter with petrol-primary non-plug-in Mild Hybrid Electric Vehicle (MHEV) and advisory AI. Return architecture options, engineering questions, non-binding NRE/prototype/tooling/test quotation and schedule. Not a production specification or order.

## 2. Product identity and control boundary
- Two wheels, step-through frame/floorboard and easy mounting.
- Petrol engine is the primary propulsion source.
- Non-plug-in mild-hybrid electric assist; not a BEV or PHEV.
- No external plug-in charging or electric-only range in current definition.
- Engine, motor/starter-generator topology, voltage, battery chemistry/capacity, transmission and regenerative strategy are TBD.
- AI is advisory/read-only; it must not command steering, throttle, braking, propulsion torque, traction control or balance.

## 3. Engineering architecture
- Step-through structural frame, rider/passenger load paths, powertrain mounts, fatigue and corrosion.
- Front/rear suspension, steering head, swingarm, wheels, tyres and bearings.
- Braking system; evaluate ABS/CBS and applicable legal requirements by vehicle class and target market.
- Petrol engine, transmission/final drive, starter-generator or selected assist machine, inverter/controller and 12 V architecture; compare topologies before selection.
- Non-plug-in battery, BMS, protection, enclosure, mounting, vibration/crash/thermal exposure and service isolation.
- Engine, exhaust, inverter, motor and battery thermal protection; rider-contact heat shielding.
- Step-through access, floorboard, seat, handlebar, controls, lighting, mirrors, storage and weather protection.
- AI sensor/compute module on verified read-only interfaces, isolated from safety-critical vehicle controls.
- Manufacturing: weld/join process, frame alignment, coating, corrosion protection, torque control and end-of-line inspection.

## 4. Inputs to freeze before design
Define vehicle class/markets, rider anthropometry, passenger/cargo use, gross mass/payload, wheelbase, seat height, ground clearance, turning circle, speed/acceleration, braking, tyres, suspension travel, range/fuel use, duty cycle, climate, water exposure and service life. Powertrain selection requires a drive cycle, engine output, assist output, voltage, battery energy/power, thermal limits, regeneration conditions, fuel/emissions/noise and service strategy. No component or supplier is selected by this brief.

## 5. Factory deliverables
1. Vehicle classification and market compliance matrix.
2. Full native CAD, STEP, dimensioned PDF/DXF drawings and tolerances.
3. Frame/chassis load cases, structural/fatigue analysis and weld/joint specifications.
4. Suspension, steering, braking and dynamics calculations.
5. Engine/MHEV topology trade study, package drawings, energy-flow and control interface.
6. Battery/BMS, electrical schematics, harness, fuse, isolation and thermal safety documentation.
7. Exhaust, fuel, emissions, noise and heat-protection design.
8. Rider ergonomics and step-through human-factors assessment.
9. AI sensor/compute layout, read-only interface and cybersecurity/privacy design.
10. Draft BOM with exact manufacturer/MPN, grade/material, origin, manufacturing site and sub-tier traceability.
11. Prototype build, assembly instructions, torque schedule, quality and end-of-line test.
12. Bench/road verification and homologation plan; staged NRE, prototype, tooling and test quotation.

## 6. Verification and regulatory gates
Component bench → frame/subsystem tests → powertrain dyno → electrical/battery/thermal tests → brake/suspension tests → controlled closed-course handling/braking/durability tests → legally required laboratory/authority tests → homologation → production validation. Acceptance criteria must be agreed before tests; simulation alone does not prove roadworthiness.

## 7. China-free procurement
No China-origin raw materials, frame stock, castings, engine/hybrid components, battery cells, electronics, sensors, tyres, brakes, fasteners, tooling, machinery or production inputs. Verify actual manufacturer, manufacturing site, origin and sub-tier sources for every BOM line. Unknown origin = HOLD / NOT VERIFIED. No unapproved substitutions.

## 8. RFQ response and release
Return OEM capability, classification assumptions, architecture options, open questions, design/validation scope, NRE, prototype price/quantity, tooling, testing/homologation, schedule, warranty/service and origin-evidence plan. **Allowed now:** qualified OEM feasibility and engineering RFQ. **Not allowed:** production order, roadworthiness/certification claim or AI actuator control. Prototype gate requires approved market/classification, frozen requirements, selected MHEV topology, reviewed safety design, BOM evidence and test programme.

**Thai:** สกู๊ตเตอร์เป็นรถ 2 ล้อแบบ Step-Through ใช้เครื่องยนต์เบนซินเป็นกำลังหลักและ Mild Hybrid ช่วยเสริม ไม่ใช่รถไฟฟ้าล้วนหรือ Plug-in Hybrid ต้องให้ OEM วิเคราะห์โครงรถ เครื่องยนต์ ระบบช่วยขับเคลื่อน แบตเตอรี่ เบรก ช่วงล่าง ความร้อน และกฎหมายก่อน AI ห้ามสั่งคันเร่ง เบรก หรือพวงมาลัย

**STOP — DO NOT GUESS:** raise a Technical Query for every missing or conflicting value.