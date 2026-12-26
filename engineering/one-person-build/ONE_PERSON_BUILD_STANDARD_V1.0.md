# PUI89 AI Step-Through Scooter — One-Person Build Package Standard

**Version:** 1.0 | **Date:** 26 December 2026 | **Status:** Controlled engineering template only; not a vehicle build release.

## Build objective and scope
A competent builder must be able to identify every approved component, exact quantity, position, orientation, interface, tool, assembly order, inspection and safety hold point. One-person buildability applies only to safe prototype assembly with appropriate fixtures/lifting aids; it does not mean one person manufactures all specialist components. Product concept: step-through scooter, petrol-primary, non-plug-in mild-hybrid with electric assist. AI remains advisory/read-only.

## Required connected records
1. FreeCAD native master CAD with frame, package volumes, datums, coordinate frames, revision and linked dependencies.
2. STEP AP242 export and exploded assembly with unique balloons for each instance.
3. Master BOM and assembly-instance register covering frame, petrol engine/transmission interfaces, electric assist, battery/BMS, fuel system, brakes, wheels, suspension, electronics, sensors, wiring, fasteners, guards and service items.
4. Dimensioned PDF/DXF drawings with units, datums, tolerances, material/process/finish and inspection requirements.
5. KiCad electrical source where defined, schematic, PCB, ERC/DRC, wiring/harness, connector pinout, fusing, isolation and power-protection schedules.
6. Powertrain/vehicle dynamics model inputs and simulation reports where justified; simulation is not physical validation or homologation.
7. Numbered build instructions, tooling, safe handling, isolation, inspection and test records.
8. SHA-256 manifest and controlled revision alignment across CAD, STEP, drawings, BOM, harness and instructions.

## Design boundary
Frame geometry, engine model, motor, transmission, battery chemistry/capacity, brakes, wheels, suspension, vehicle mass, performance, class and regulatory pathway remain TBD until authoritative OEM/engineering inputs are available. Do not invent part numbers, torque values, dimensions, power ratings or quantities. AI may not command throttle, steering or braking; keep AI advisory/read-only. Any future actuation proposal requires separate safety case, cybersecurity and regulatory approval.

## Part and quantity control
Give every unique physical part a stable ID. Distinguish unique part definitions from repeated assembly instances; reconcile exact BOM quantities to the assembly register. Fully specify fasteners, washers, nuts, bearings, seals, adhesives, cable gauge/length/endpoints, connector cavities, fuses, guards and labels. Bought-out parts need exact manufacturer/MPN. Material grade, manufacturing process, tolerances, finish, mass source, commercial-use rights, actual origin, manufacturing site and ownership screening are required. Unknown = TBD/HOLD; CAD body count and render appearance are not quantity evidence.

## One-builder safety
Assess fuel vapour/fire, hot exhaust, stored electrical energy, battery isolation, rotating drivetrain, pinch/crush, lifting/support, brake integrity and accidental movement. Fuel/high-voltage/brake/structural work and road testing require qualified personnel, suitable facilities and controlled procedures. Define tool access, safe support, service removal, cable/line routing and mistake-proof assembly. Do not specify torque without verified source/calculation. An observed build walkthrough is mandatory before claiming one-person buildability.

## Release gates
| Gate | Required evidence | Missing status |
|---|---|---|
| Requirements | Controlled vehicle class, envelope, hazards and interfaces | HOLD |
| CAD | Native source, dependencies, datums and revision | NOT VERIFIED |
| Geometry | Recompute, validity, interference, clearance and tolerance report | NOT TESTED |
| BOM | Every part and exact quantity, MPN/material/process/origin | HOLD |
| Electrical/fuel/safety | Schematics, harness, fuel/thermal protection, isolation and fault response | NOT TESTED |
| Drawings/work instructions | Approved drawings, safe sequence and inspection criteria | NOT VERIFIED |
| One-person walkthrough | Observed assembly, tooling, rework and safety record | NOT TESTED |
| Prototype/validation | Controlled build, calibrated tests and review | NOT BUILT / NOT VALIDATED |
| Manufacturing release | Complete technical file, QC, traceability and regulatory approvals | NOT FOR MANUFACTURE |

## Current boundary
The companion CSVs contain subsystem placeholders only; they are not selected components or quantities. This implementation does not create complete scooter CAD, select parts, authorize purchase/manufacture or prove safety/compliance. Status remains NOT VERIFIED / HOLD.
