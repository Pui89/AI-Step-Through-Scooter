# PUI89 AI Factory Integration — Step-Through Scooter

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Mild-hybrid scooter: petrol primary with electric assist, step-through ergonomics and repairability. AI functions are advisory; do not imply electric-only propulsion or autonomous vehicle control.

## Required data contract
- Rider/handlebar or scooter-mounted RGB video; depth/range only where sensor and calibration are documented.
- Classes: motorcycles, scooters, cars, pedestrians, lanes, road hazards, potholes, debris and wet/standing-water regions.
- Record camera mount, rider viewpoint, speed, road type, weather, lighting, surface condition and recording session.
- Flood-risk work requires measured water-depth ground truth, measurement method, location and timestamp.

## AI Factory intake
Use PUI89-MOS factory/schemas/resource_manifest.schema.json and the central register at research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: origin/platform and rights review → pinned local acquisition → hashes → video integrity/temporal QA → motorcycle-specific annotation QA → route/day/rider grouped split → baseline → advisory product tests.

## Candidate model roles
Motorcycle/scooter and road-user detection/tracking; lane and wet-surface segmentation; calibrated range and flood-risk estimation; temporal prediction with uncertainty and abstention.

## Acceptance evidence
Per-class recall/AP; motorcycle/scooter confusion; tracking; wet-surface IoU; measured water-depth MAE; warning lead time; false alerts/hour; low-light/rain robustness; latency, power and offline operation.

## PUI89 gates
Non-Chinese origin/control; explicit commercial ML and derivative rights; free local access; privacy/consent review; pinned revisions and SHA-256. HOLD/REJECT cannot train. No paid services, Actions, deployment or vehicle-control claims.
