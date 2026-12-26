# AI Step-Through Scooter — CAD Implementation Track

**Status:** ARCHITECTURE BASELINE DOCUMENTED; component geometry and manufacturing release NOT YET VERIFIED.

## Powertrain boundary
Petrol-primary mild-hybrid with electric assist. Not a plug-in electric scooter. Do not model it as a battery-only vehicle or assume charging architecture beyond approved requirements.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design and protected low-voltage assist circuits.
- CadQuery: scripted geometry checks and STEP exchange validation.
- OpenSCAD: optional parametric fixtures and guards.
- Blender: visualization only.

## Product-specific CAD breakdown
1. Step-through frame, steering head, swingarm and structural interfaces.
2. Front/rear wheel, tyre, brake and suspension interfaces.
3. Petrol engine, transmission, exhaust and heat-shield envelope — source dimensions TBD.
4. Electric assist motor/generator and mechanical coupling — topology TBD.
5. Battery, BMS, inverter/controller, fusing and protected wiring.
6. Fuel tank, fuel routing, ventilation and fire protection.
7. Cooling, thermal isolation, vibration and noise-control interfaces.
8. Rider ergonomics, controls, lighting, guards and service access.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- Preserve petrol-primary mild-hybrid + electric-assist architecture; no plug-in assumption.
- No invented engine/motor ratings, battery voltage/capacity, fuel capacity, geometry, range, speed or homologation status.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require frame/fatigue, braking, handling, thermal/fire, fuel-system, electrical isolation, EMC, vibration, rider ergonomics and serviceability reviews.
- Applicable motorcycle/scooter safety and homologation requirements must be assessed before road use or production.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, electrical package and SHA-256 manifest from one controlled revision.

## Current implementation boundary
This track documents the correct hybrid architecture and model breakdown. It does not claim complete powertrain geometry, selected hardware, verified performance, physical prototype or manufacturing-ready drawings. Geometry starts only from approved dimensions and evidence.
