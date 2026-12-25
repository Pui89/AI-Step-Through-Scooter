# PUI89 AI Step-Through Scooter — 360° Engineering Implementation

**Date:** 26 December 2026 | **Status:** DOCUMENTED; production hardware NOT YET VERIFIED  
**Architecture:** two-wheel step-through scooter, petrol-primary mild-hybrid with electric assist. AI advisory only; rider controls steering, throttle and braking.  
**Research lock:** M01 rider-view floodwater depth/two-wheel hazard assessment; M02 physics-guided two-wheel stability anomaly detection under sensor faults.

## Sensor baseline (candidates)
Forward HDR camera; compact mmWave radar; IMU; wheel-speed sensors; brake-state sensors; steering angle only if architecture supports it; ambient light/rain; engine/motor/inverter temperature/current; BMS/battery voltage/current/temperature; GNSS if needed; optional TPMS if justified. Mechanical brakes and vehicle controls remain authoritative.

## Seven mandatory gates
1. **Component/datasheet:** exact models/datasheets for camera, radar, IMU, wheel speed, brake-state, engine/motor/inverter, BMS, temperature/current, rain/light, GNSS, optional TPMS, compute, connectors and power conditioning. Verify temperature/vibration/shock/ingress/EMC, lean/mounting behavior, latency, transients, voltage/current, interface, RF approvals and lifecycle. Confirm petrol-primary mild-hybrid compatibility.
2. **Origin/rights:** non-China sourcing applies to sensors, radar/camera, compute, electronics, battery/electric-assist components, models/weights, cloud, dependencies and platforms. Verify factory/country and supplier; unknown = HOLD. Verify commercial rights for firmware/software/models/maps/data. Real road data from any country requires per-file provenance, privacy, lawful collection and commercial/AI-training rights. SHA-256.
3. **Circuit/PCB:** protected 12 V vehicle, compute/sensor, electric-assist/BMS and high-noise ignition/motor domains. Assess load dump, cranking/brownout, reverse polarity, transients, EMC, grounding, shielding, heat and waterproof connectors. Do not interfere with engine/brake/rider-critical circuits; no safety-critical control modification without separate safety case. Schematic, PCB, BOM, power/thermal budget and DRC/ERC.
4. **CAD:** mount camera/radar for rider-view coverage without obstructing steering, lights, mirrors, instruments or rider. Check blind spots, vibration isolation, weather sealing, steering harness flex, engine/exhaust heat, battery service, centre of gravity, lean/ground clearance and crash exposure. Preserve two-wheel step-through architecture.
5. **Firmware:** synchronized sensing, calibration, IMU/wheel consistency, brake-state, BMS/thermal monitoring, watchdog, comms timeout, fault logs and advisory alerts. M01 abstains when geometry/calibration/visibility is insufficient. M02 separates road disturbance from sensor fault within declared model envelope; no steering/throttle/brake commands.
6. **Simulation/testing:** two-wheel dynamics with declared mass, tyre, suspension, rider and contact assumptions. Test lean/roll/yaw, braking/acceleration, rough/wet surfaces and faults. M01 GT from road profile/elevation, water surface and calibrated rider-view pose; no dangerous floodwater riding. M02 GT from simulator vehicle/rider state, contact, inputs and deterministic instability rules. Inject IMU bias, wheel dropout, timestamp skew, camera occlusion, radar multipath and power faults.
7. **Physical validation:** bench vibration/EMC/power tests then stationary integration. Closed-course low-speed tests with qualified riders and safety plan. Validate mounting, lean-dependent perception, brake-state accuracy, warning latency, false alerts, thermal/energy and fault response. Never test in dangerous floodwater or disable production safety systems. No roadworthiness/stability certification claim without approvals.

## Acceptance evidence
Rider-view perception; dynamics/fault-injection and physical correlation; vehicle power/EMC/thermal; mild-hybrid BMS/energy monitoring; advisory UX/latency; confirmation no unauthorized actuation.

## Initial status
G1–G7: **NOT YET VERIFIED**. No exact component, supplier, origin, licence, PCB, CAD, firmware, simulation, road test or physical validation is claimed.
