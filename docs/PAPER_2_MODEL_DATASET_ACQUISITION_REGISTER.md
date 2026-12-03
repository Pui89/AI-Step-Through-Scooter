# PUI89 AI STEP-THROUGH SCOOTER — PAPER 2
## Model & Dataset Acquisition Register
**Research title:** *Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers*  
**Register version:** 1.0 — 2026-12-04  
**Repository:** `Pui89/AI-Step-Through-Scooter`  
**Research period:** 2027–2028  
**Policy:** Commercial-Use-Only; no China-origin/control models, tools, datasets, cloud, hardware or suppliers  
**Overall status:** SCREENING REGISTER — NO RESOURCE APPROVED FOR ACTUAL USE

> This register records candidates and evidence gaps. A public repository, permissive code licence, free download, or commercial-use model licence does not automatically approve its weights, training data, dependencies, source-country provenance, or downstream use. Do not download, execute, train on, integrate, redistribute, purchase, or deploy a candidate until its complete review is recorded as PASS.

## 1. Decision vocabulary

| Status | Meaning |
|---|---|
| SCREENING | Candidate identified; review incomplete |
| CONDITIONAL | Some primary evidence supports consideration, but one or more required checks remain |
| HOLD | Do not download or use; material evidence is missing or a gate is unresolved |
| REJECT | Fails a PUI89 requirement, including non-commercial restrictions |
| APPROVED FOR CONTROLLED EVALUATION | All required rights/provenance/dependency checks pass; limited research evaluation only |
| APPROVED FOR PRODUCT USE | Separate product, safety, security, hardware and validation approvals completed |

**Current register decision:** No model checkpoint, dataset, simulator package, or third-party dependency is approved for actual use. Candidate source-code licences below are preliminary evidence, not complete clearance.

## 2. Research architecture and acquisition priority

The study should not depend on one large generative model. The primary contribution is a reproducible two-wheeler-specific action-conditioned hybrid dynamics model.

| Priority | Component | Proposed role | Acquisition approach |
|---|---|---|---|
| P0 | Original two-wheeler physics model | Physically interpretable state transition and constraints | Develop and document in-house; parameters require evidence |
| P0 | GRU + MLP | Main action-conditioned temporal predictor and multimodal fusion | Develop from scratch using an approved framework |
| P0 | Uncertainty estimation | Deep ensembles, calibration and abstention | Implement and evaluate in-house |
| P1 | DINOv2 standard model | Optional RGB road-scene feature encoder | Exact standard checkpoint only; provenance and licence review |
| P1 | TD-MPC2 | Optional world-model/method baseline | Code may be MIT; inspect every dependency and exact checkpoint separately |
| P2 | NVIDIA Cosmos Predict2 2B Action-Conditioned | Optional visual future-generation comparator, not the core vehicle-state predictor | Gated access, licence obligations, dataset provenance and domain fit review |
| P2 | ResNet-18/50 | Lightweight visual baseline | Compare against simpler self-trained or approved weights |

**Recommended first implementation:** physics-only baseline → GRU without action conditioning → GRU with action conditioning → hybrid physics + GRU → hybrid + action conditioning → calibrated uncertainty and abstention. Keep image generation optional until it demonstrates measurable value over lower-cost baselines.

## 3. Model and software candidate register

| ID | Candidate | Exact source / evidence | Licence evidence | PUI89 review | Decision |
|---|---|---|---|---|---|
| M-001 | GRU / MLP developed by PUI89 | Original implementation to be created for this study | No third-party model weights; framework and dependency licences still require review | Best route to a controllable, scooter-specific baseline. Define data schema, action vector, units and reproducible training first | SCREENING — preferred build path |
| M-002 | Physics-based two-wheeler dynamics | Original equations, parameter record and implementation to be authored | Original PUI89 implementation; numerical libraries require separate review | Required hybrid component. Do not invent mass, wheelbase, centre of gravity, tyre, steering or inertia values; mark unknown parameters TBD and run sensitivity analysis | SCREENING — preferred build path |
| M-003 | DINOv2 standard pretrained models | https://github.com/facebookresearch/dinov2 and https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md | Official repository states DINOv2 code and standard model weights are Apache-2.0. This does not apply to separately named Cell-DINO or XRay-DINO variants | Restrict consideration to standard DINOv2 model identifiers. Verify exact checkpoint file, checksum, model card, training-data provenance, all dependencies and country-of-origin requirements. Exclude Cell-DINO and XRay-DINO variants with non-commercial terms | CONDITIONAL — no download/use |
| M-004 | TD-MPC2 | https://github.com/nicklashansen/tdmpc2 | Repository states MIT; it also warns that third-party code has separate licences | Repository licence does not independently clear pretrained checkpoints, training datasets, environment packages or dependencies. Benchmark relevance to two-wheel dynamics must be demonstrated | CONDITIONAL — code review only |
| M-005 | NVIDIA Cosmos Predict2 2B Action-Conditioned Sample | https://huggingface.co/nvidia/Cosmos-Predict2-2B-Sample-Action-Conditioned | Model card identifies NVIDIA Open Model License and states commercial use is permitted subject to its terms | Gated access asks users to share contact information. Agreement includes attribution on redistribution and a “Built on NVIDIA Cosmos” notice in specified product/service/documentation circumstances. Review exact checkpoint, licence version, training-data provenance, supplier/origin policy, access/privacy implications, dependencies, compute cost and two-wheeler domain gap. The model predicts future video frames from an initial image and action sequence; it is not automatically a calibrated scooter-state predictor | HOLD — optional visual comparator only |
| M-006 | ResNet-18 / ResNet-50 via torchvision | https://github.com/pytorch/vision | torchvision source repository licence is BSD-3-Clause | Review exact pretrained weight metadata, training-data rights/provenance, dependencies and target-device cost. Source-code licence alone does not clear every weight or dataset | CONDITIONAL — baseline candidate |
| M-007 | Deep Ensembles | Original PUI89 evaluation implementation | Method, not a pretrained model; implementation dependencies require review | Train independently initialised models; report ensemble size, seeds, calibration and compute cost | SCREENING — preferred method |
| M-008 | Conformal Prediction | Original PUI89 evaluation implementation | Method, not a pretrained model; implementation dependencies require review | Keep calibration data separate from train/test; report coverage and interval width under distribution shift | SCREENING — preferred method |
| M-009 | LSTM / TCN / Transformer Encoder | PUI89 implementations using approved framework components | Framework and dependency licences require review | Optional sequence-model baselines only; compare under identical data splits and compute budget | SCREENING — optional |

### Important licence correction

DINOv2 must be evaluated by exact variant. The official DINOv2 README states that the standard DINOv2 code and model weights are Apache 2.0. The same repository separately lists Cell-DINO and XRay-DINO materials under non-commercial research licences. Do not treat every model under the DINOv2 repository as having the same licence.

TD-MPC2's MIT repository licence is not a blanket licence for all datasets, checkpoints, simulators or dependencies.

Cosmos Predict2's model card states commercial usability under NVIDIA Open Model License, but the PUI89 decision remains HOLD until the full PUI89 provenance, access, dependency and use-case checks are complete.

## 4. Dataset and data-generation register

No external dataset is approved at this time. Begin with a data specification and a plan for original, permissioned observations; do not download candidate datasets before their exact terms and provenance are cleared.

| ID | Dataset / source route | Intended use | Required evidence | Decision |
|---|---|---|---|---|
| D-001 | Original PUI89 scooter/rider-view recordings | Primary real-world evaluation; RGB, timestamped IMU and lawful read-only vehicle signals | Written recording/participant permissions; commercial-use rights; privacy notices; consent/retention plan; camera/IMU synchronisation; sensor calibration; route/session split; annotation protocol; no unsafe rider interaction | HOLD — not collected/approved |
| D-002 | PUI89-generated synthetic data from an original physics simulator | Controlled action/state coverage, rare-event stress tests and ablations | Original simulator source; equations and parameter provenance; approved simulator/dependencies; scenario manifest; random seeds; ground-truth definitions; documented simulation-to-real limitations | SCREENING — preferred initial dataset route |
| D-003 | Public motorcycle/two-wheeler trajectory or video datasets | External comparison and generalisation | Exact dataset owner, licence text permitting commercial use, download terms, contributor rights, geographic/source provenance, privacy and redistribution rights | HOLD — no dataset selected |
| D-004 | Public road-scene / road-surface datasets | Optional visual pretraining or external benchmark | Exact dataset version, commercial-use and derivative rights, image/video rights, annotation rights, country/source provenance, privacy and terms of access | HOLD — no dataset selected |
| D-005 | Simulation-generated weather/road-condition variants | Controlled robustness testing | Approved simulator and asset licences; physically defensible parameters; separate labels for simulated versus observed conditions | SCREENING — only after simulator review |

**Data integrity rules**
- Store source URL, owner, exact version, licence file/text, access date, geographic provenance, permitted purposes, redistribution conditions and SHA-256 for each acquired file.
- Maintain a dataset manifest linking every sample to its source, recording session or simulation seed, labels, consent/rights record and transformation history.
- Split by rider/session/route/environment as appropriate. Do not randomly split adjacent frames from the same recording across train and test.
- Record missing channels, timestamp drift, calibration status, sensor faults and uncertain labels. Do not silently interpolate or fabricate ground truth.
- Treat simulated and real-world results separately. Simulation does not establish road safety or field performance.
- Do not infer water depth, tyre friction, safe wading depth or vehicle stability without independent ground truth.

## 5. Required licence, provenance and technical evidence

Complete one evidence packet per exact resource/version.

| Gate | Evidence required | Pass condition |
|---|---|---|
| L1 — Identity | Exact name, owner/developer, version, model ID or dataset release | Unambiguous, traceable identity |
| L2 — Code licence | Full licence text and repository revision | Commercial use permitted; obligations understood |
| L3 — Weights/assets licence | Exact checkpoint or asset terms | Commercial use and intended modification/distribution rights explicit |
| L4 — Dataset rights | Dataset terms, source and contributor/annotation rights | Commercial use, training and evaluation rights explicit |
| L5 — Provenance/origin | Developer/controller, source institutions, data geography and supply chain where disclosed | No prohibited China-origin/control source; unresolved material origin means HOLD |
| L6 — Dependencies | Full lockfile/SBOM, transitive licence list and source URLs | No prohibited or incompatible dependency; all obligations recorded |
| L7 — Privacy and safety | Personal-data, image/person, location, consent, retention and safety review | Lawful and consistent with PUI89 policy |
| L8 — Technical suitability | Input/output contract, compute, memory, latency, reproducibility and domain fit | Meets the predeclared research protocol |
| L9 — Cost and access | Download, storage, compute, account, API and maintenance requirements | No paid API/subscription/cloud GPU or unapproved purchase |
| L10 — Decision | Reviewer, date, evidence links, exceptions and approval scope | Explicit PASS; no implied approval |

**Reject immediately** if the exact terms prohibit commercial use, restrict use to non-commercial/research-only, or leave intended use materially ambiguous. If provenance or country of origin cannot be established sufficiently for PUI89, keep the resource on HOLD; do not infer that it is acceptable.

## 6. Minimum research experiment plan

1. Define a two-wheeler state vector and units, for example planar position/displacement, longitudinal/lateral velocity, heading/yaw rate and roll/lean only where measurable.
2. Define observed action inputs. Candidate signals include throttle, brake and steering/handlebar angle only if lawfully instrumented and synchronised. Do not assume production vehicle access or write to vehicle-control networks.
3. Establish a physics-only baseline with parameters measured from a selected test platform or explicitly labelled assumptions.
4. Train a GRU temporal baseline without action conditioning.
5. Add action conditioning and compare under identical data splits.
6. Add the physics-informed component and evaluate physical consistency as well as prediction error.
7. Add Deep Ensembles and Conformal Prediction; report calibration, coverage, interval width and abstention under missing/OOD inputs.
8. Evaluate horizon-wise position, velocity, heading and trajectory errors; latency, RAM, energy and thermal behaviour on available local hardware.
9. Run ablations: remove image, IMU/vehicle signals, action inputs, physics constraints and uncertainty layer one at a time.
10. Keep simulation, offline recorded-data and any future controlled physical-test results clearly separated.

**Minimum baselines:** physics-only; GRU without action; GRU with action; physics + GRU without action; physics + action-conditioned GRU. Optional LSTM, TCN, Transformer, DINOv2, ResNet, TD-MPC2 and Cosmos comparisons must justify additional complexity.

## 7. Evidence log template

Add one row for every resource and every exact version. Never mark a gate PASS based only on a search snippet.

| Field | Required entry |
|---|---|
| Resource ID / name | |
| Resource type | Code / weight / dataset / simulator / image / dependency |
| Exact version / revision / checkpoint | |
| Owner / developer / controller | |
| Official source URL | |
| Licence URL and archived licence text | |
| Commercial use permitted? | Yes / No / Unclear |
| Training / fine-tuning permitted? | Yes / No / Unclear / N/A |
| Redistribution / derivative obligations | |
| Dataset/training-data provenance | |
| Country/source-origin review | |
| Dependencies / SBOM | |
| Privacy / consent review | |
| SHA-256 | |
| Cost / access conditions | |
| Gate results L1–L10 | |
| Reviewer / date | |
| Decision and approved scope | |

## 8. Current findings from official primary sources

The following are preliminary source checks, not approvals:

1. **DINOv2 standard models:** official repository and model card describe Apache 2.0 for standard code and weights. Separate Cell-DINO and XRay-DINO variants have non-commercial research restrictions.  
   - https://github.com/facebookresearch/dinov2  
   - https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md  
   - https://github.com/facebookresearch/dinov2/blob/main/LICENSE_CELL_DINO_MODELS  
   - https://github.com/facebookresearch/dinov2/blob/main/LICENSE_XRAY_DINO_MODEL
2. **TD-MPC2:** official repository says MIT and notes third-party dependencies have separate licences.  
   - https://github.com/nicklashansen/tdmpc2
3. **Cosmos Predict2 Action-Conditioned:** official model card says the 2B sample takes an initial image and 12 actions to predict 12 future frames, and identifies NVIDIA Open Model License. The model is gated and the licence has conditions, including attribution/“Built on NVIDIA Cosmos” requirements in specified circumstances.  
   - https://huggingface.co/nvidia/Cosmos-Predict2-2B-Sample-Action-Conditioned
4. **torchvision:** official source repository uses BSD-3-Clause; exact pretrained weight and data provenance still require separate review.  
   - https://github.com/pytorch/vision/blob/main/LICENSE

## 9. No-go and approval rules

- No download, install, execution, training, fine-tuning, integration, publication of third-party weights or redistribution while status is SCREENING, CONDITIONAL or HOLD.
- No paid APIs, subscriptions, cloud GPUs, purchases or unapproved services.
- No China-origin/control AI models, tools, datasets, clouds, hardware or suppliers.
- No non-commercial, research-only, personal-use-only or unclear-rights resources.
- No assumption that code licence covers weights, datasets, images, training data or dependencies.
- No model or dataset is approved merely because it is free, popular, hosted on Hugging Face, or described as open.
- Any approved research candidate is not automatically approved for product integration or safety-critical use.
- PUI89 AI remains advisory only. It must not command steering, throttle, braking or balance actuation.

## 10. Immediate next actions

1. Freeze candidate scope to the P0 in-house physics + GRU/MLP + uncertainty baseline.
2. Define the state/action/sensor schema and data dictionary before collecting or acquiring data.
3. Create an original simulator/data-generation specification and audit simulator dependencies before implementation.
4. Review DINOv2 standard checkpoints, TD-MPC2 dependencies/checkpoints, Cosmos access/licence/provenance and torchvision weights as separate decisions.
5. Obtain permission and prepare a safe, privacy-preserving protocol before any rider-view recording.
6. Update this register only when source evidence is captured; no candidate is auto-promoted.

**Register status:** DOCUMENTED — candidate screening and review workflow only.  
**Not yet verified:** any resource's complete PUI89 clearance, model download, dataset acquisition, training, experiment, scooter integration or product validation.
