# AI Step-Through Scooter — Multi-Model Perception & Real-Media Integration (Wave 35)

## P11 — Flood/water-depth and road-surface hazard estimation
Candidate stack: SAM 2.1 / SegFormer masks; Grounding DINO / RT-DETR / D-FINE for potholes/debris; Depth Anything V2 Small relative-depth cue; FoundationStereo / RAFT-Stereo and calibrated geometry; RAFT/MMFlow motion.

## P12 — Action-conditioned temporal road-state prediction
Candidate stack: Perception Encoder PE-AV / VideoMAE / MMAction2 / InternVideo2 video features; RAFT / CoTracker / TAPIR motion; TCN / GRU / XGBoost temporal baselines; conformal uncertainty and abstention.

## Real media required
Capture permissioned scooter-mounted forward video and stills in real road/flood conditions, with synchronized speed/IMU/vehicle-state/action context, calibrated camera pose and independently measured water depth. Include rain, reflections, night, moving water, potholes and debris. Split by route/trip/vehicle/weather.

## Use boundary
Petrol-primary mild-hybrid scooter. AI is rider advisory only; no steering, throttle or braking control. Relative depth is not physical water depth. All model candidates remain HOLD/DISCOVERY_ONLY.