# PUI89 AI Step-Through Scooter — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No tyre, seal, mount or scooter test is approved.

## Existing research-topic alignment
- **M01 — Rider-view floodwater depth:** tyre/contact properties and seals are contextual vehicle variables; they cannot provide water-depth ground truth.
- **M02 — Two-wheel stability anomaly under sensor faults:** tyre compliance and mount degradation can alter wheel/IMU signals and must be distinguished from genuine stability changes.

## Candidate applications
- Natural-rubber tyre/contact compound as a future separately qualified component.
- Vibration-isolating mounts for inertial and other sensors.
- Weather-protective seals and replaceable damping interfaces, subject to material qualification.

## Required experiments
- Use two-wheeler dynamics simulation with explicit tyre/contact assumptions and controlled parameter sweeps.
- Bench-test sensor mounts for transmissibility, phase, temperature and ageing.
- Independently measure road/water geometry for M01 labels; do not infer depth from tyre or vehicle signals.
- Inject IMU bias, dropout, mount shift, timestamp jitter and wheel-speed faults for M02.
- Split by material batch, simulator parameter set, test session and route.

## AI and rider-safety boundaries
M01 must abstain when the road reference or water surface is not observable. M02 must distinguish actual dynamics from sensor/mount faults and return UNKNOWN when attribution is ambiguous. AI is advisory only; the rider controls steering, throttle and braking. No dangerous flood riding or public-road test is authorized.

## Metrics
Water-depth MAE/RMSE and unknown coverage; stability-event precision/recall; fault-attribution accuracy; false-safe and missed-event rates; calibration; mount transmissibility; CPU latency on named hardware.

## Gates
Material/tyre specification → origin and safety screening → bench characterization → simulator baseline → fault-injection evaluation → controlled closed-course/qualified validation. No flood-wading or roadworthiness claim is made.
