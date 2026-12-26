# AI Step-Through Scooter — CAD input closure v0.1

**Architecture:** Petrol-primary, non-plug-in mild-hybrid with electric assist; rider retains steering, throttle and braking authority.

## Controlled subsystem breakdown
- SCO-100 Frame, step-through structure and floorboard
- SCO-200 Steering, fork and front suspension
- SCO-300 Rear swingarm, suspension and wheel interfaces
- SCO-400 Petrol engine, transmission, intake and exhaust
- SCO-500 Electric assist motor, inverter and battery/BMS
- SCO-600 Fuel, cooling, braking and thermal safety
- SCO-700 Sensors, rider interface, harness and guards

## Input closure
See `CAD_INPUT_CLOSURE_REGISTER.csv`. Each row remains HOLD until approved requirements, source datasheets, controlled drawings, calculations or test evidence are attached and reviewed. Run `python validate_cad_inputs.py` to audit closure status.

## Mandatory CAD authority and release controls
- Native FreeCAD `.FCStd` master; STEP AP242 is a derivative from the same approved revision.
- CadQuery may support repeatable parametric parts and geometry checks; KiCad owns PCB/schematic outputs where relevant; ROS 2/URDF/Gazebo only where supported by evidenced mass, inertia, joints and limits. Blender is visualization only.
- Every unique part definition has a stable Part ID; every installed occurrence has a unique instance ID. Reconcile CAD, BOM, assembly register, drawings, wiring and work instructions.
- Record exact manufacturer/MPN, material grade, process, tolerance, finish, mass source, country of origin, manufacturing site, ownership/control screen and evidence for every purchased/manufactured item.
- Exclude China-origin hardware, sensors, compute, components, equipment and manufacturing inputs under PUI89 policy. Unknown origin or ownership = HOLD.
- No dimensions, loads, part quantities, ratings, supplier origins or compliance claims may be invented. Missing values stay TBD/HOLD.
- Gate sequence: requirements/ODD → interfaces/datums → part geometry → assembly/BOM → materials/origin → analysis/safety → drawings/work instructions → prototype → verification/validation → production release.

## Product-specific guardrail
No plug-in charging; petrol remains primary. AI is advisory; rider retains steering/throttle/braking. Do not invent frame geometry, power ratings or compliance.

## Status
This increment adds a structured input-closure register and a deterministic gate script only. It does not create or validate product geometry, component selection, a complete BOM, manufacturing drawings, physical prototype or production readiness. Current release decision: **STOP / HOLD**.
