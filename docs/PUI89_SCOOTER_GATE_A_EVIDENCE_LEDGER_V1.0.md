# PUI89 AI Step-Through Scooter — Gate A Evidence Ledger v1.0

**Status:** CONTROLLED WORKING TEMPLATE / GATE A OPEN / NO EVIDENCE PACKET ACCEPTED BY THIS DOCUMENT.

This ledger operationalises the 22 decisions in the [Gate A Decision Register](PUI89_SCOOTER_GATE_A_DECISION_REGISTER_V1.0.md). It is a tracking and evidence-control document, not a vehicle specification, engineering calculation, safety case, regulatory opinion, test report, certification or procurement authorisation.

## 1. Programme baseline and hard boundaries

- Product: two-wheel, rider-first step-through scooter.
- Powertrain direction: petrol-primary, non-plug-in mild hybrid electric vehicle (MHEV); not a BEV or PHEV.
- AI boundary: read-only and advisory. No control authority over propulsion, throttle, engine start/stop, braking, steering, traction control, vehicle motion or battery management.
- Commercial-use rights, traceable provenance, cybersecurity/lifecycle review and PUI89's non-China origin/ownership/control policy apply to data, models, code, components, suppliers and services.
- No engine, motor, voltage, battery chemistry/capacity, vehicle mass, payload rating, supplier, performance, flood-wading capability or certification is selected by this ledger.
- No paid service, purchase, supplier commitment, prototype construction, public-road test, merge or deployment is authorised by this document.

## 2. Evidence status vocabulary

| Status | Meaning |
|---|---|
| NOT STARTED | No evidence item has been entered. |
| REQUESTED | A source or qualified reviewer has been identified; evidence has not been received or verified. |
| RECEIVED — QUARANTINE | Material has been received but provenance, licence, origin, integrity or relevance is not cleared. |
| SCREENED — CONDITIONAL | Initial checks passed with named gaps or restrictions; not approved for design reliance. |
| ACCEPTED FOR REVIEW | Traceable evidence is complete enough for the assigned competent reviewer to assess. |
| REVIEWED — OPEN ACTIONS | Reviewer assessed it but listed unresolved actions; decision remains open. |
| ACCEPTED | Named reviewer accepted the evidence for the stated scope and revision. This does not itself approve the product decision. |
| REJECTED | Evidence is unsuitable, non-compliant, untraceable or contradicted. Record reason; do not silently reuse. |

**Important:** A source being public, downloadable, or published by a known organisation does not automatically grant commercial-use rights or establish engineering applicability. A model card, marketing page, news article or social-media video is not a substitute for a standard, test report, signed calculation or competent technical assessment.

## 3. Evidence ledger

All rows begin **NOT STARTED**. Populate only when an actual artefact exists. Use repository-relative links or stable source URLs, record access date and revision, and retain a copy/hash where legally permitted.

| Decision | Required evidence packet / artefacts | Accountable reviewer(s) | Status |
|---|---|---|---|
| A-01 Market and launch sequence | Market selection rationale; customer/use-case evidence; homologation pathway; service/parts feasibility; trade/import constraints; dated source register | Founder; market and regulatory specialist | NOT STARTED |
| A-02 Legal vehicle category | Written category/subcategory and design-speed classification for first market; applicable rule references and authority confirmation where needed | Regulatory specialist | NOT STARTED |
| A-03 Rider/passenger envelope | Target-user definition; anthropometric coverage; mounting/dismounting, reach, visibility, control and foot-placement assessment | Founder; human-factors and vehicle engineers | NOT STARTED |
| A-04 Mission and operating envelope | Prioritised use cases; road/surface classes; gradient, altitude, ambient temperature, rain/dust, duty-cycle and exclusion definitions | Founder; vehicle test/engineering lead | NOT STARTED |
| A-05 Engine selection basis | Candidate comparison; emissions/noise requirements; net-power and thermal/gradeability calculations; durability/service evidence | Powertrain engineer; regulatory specialist; Founder | NOT STARTED |
| A-06 MHEV electrical architecture | Functional block diagram; voltage-class rationale; electrical hazard analysis; protection, isolation, service and fault-response assessment | Qualified electrical/powertrain engineer | NOT STARTED |
| A-07 Motor/starter-generator topology | Feasible topology comparison; packaging, mass, efficiency, transient, thermal, durability and failure-mode analysis | Qualified powertrain engineer | NOT STARTED |
| A-08 Battery | Chemistry/capacity/location alternatives; cell/module safety evidence; thermal/environmental protection; lifecycle, service and sourcing evidence | Qualified battery/electrical engineer | NOT STARTED |
| A-09 Mass and axle loads | Versioned component mass budget; centre-of-gravity assumptions; front/rear axle-load cases; uncertainty and margin analysis | Vehicle dynamics and structural engineers | NOT STARTED |
| A-10 Payload and load paths | Rider/passenger/cargo allocation; seat/footrest/rack load paths; calculations and test plan; clear separation of study targets from approved ratings | Structural engineer; Founder | NOT STARTED |
| A-11 Frame/suspension/clearance | Architecture options; load paths; fatigue/impact cases; suspension kinematics; ground-clearance and service-access analysis | Qualified chassis/structural engineer | NOT STARTED |
| A-12 Wheels and tyres | Size/load/speed rating basis; legal constraints; wet/dry performance requirements; packaging, handling and replacement availability | Chassis engineer; regulatory specialist | NOT STARTED |
| A-13 Braking | Applicable rules; braking/thermal duty analysis; failure-mode assessment; ABS or other safety-system feasibility; test method | Qualified braking engineer; regulatory specialist | NOT STARTED |
| A-14 Rough-road/mountain/desert scope | Defined route/surface/grade/heat/dust cases; cooling, tyre, braking and handling limits; hazard controls and validation plan | Founder; chassis, powertrain and safety engineers | NOT STARTED |
| A-15 Sensors and placement | Use-case-to-sensor mapping; field of view/occlusion; vibration, water, dust, glare and night assessment; privacy/security review | Product Owner; perception and systems engineers | NOT STARTED |
| A-16 AI/HMI and data interfaces | Explicit read-only signal whitelist; AI requirements; uncertainty/abstention and false-alert criteria; low-distraction HMI; dataset/model rights and provenance | Product Owner; AI, HMI and functional-safety reviewers | NOT STARTED |
| A-17 Standards and regulations | Market-by-market register with exact title, issuing body, edition/date, applicability, required tests and competent approval body | Regulatory specialist | NOT STARTED |
| A-18 Service life and warranty | Duty-cycle assumptions; component-life evidence; maintenance/service access; parts availability; warranty risk and cost basis | Service lead; engineering; Founder | NOT STARTED |
| A-19 Manufacturing quality and cost | Preliminary BOM structure; DFM/DFA assessment; quality-control concept; repair/service model; dated cost assumptions and currency | Manufacturing/quality reviewer; Founder | NOT STARTED |
| A-20 Supplier and origin eligibility | Component/source register; country of origin; ownership/control; commercial-use/IP terms; security; lifecycle support; non-China screening evidence | Founder policy gate; sourcing and security reviewers | NOT STARTED |
| A-21 Cybersecurity and privacy | Threat model; data-flow map; data-minimisation policy; secure update/rollback; offline behaviour; access control and vulnerability response | Security/privacy engineer; Founder | NOT STARTED |
| A-22 Prototype/validation release | Gate B calculations and hazard analysis; prototype safety case; controlled test plan; facility, insurance and legal permissions; stop criteria; independent review | Founder; qualified engineering and legal/site authorities | NOT STARTED |

## 4. Source and evidence intake record

Create one record per source or artefact. Do not mark a source ACCEPTED until the applicable checks are complete.

| Field | Required entry |
|---|---|
| Evidence ID | Unique ID, e.g. E-A02-001 |
| Linked decision(s) | A-01 through A-22 |
| Title and issuing organisation | Exact title and publisher/author |
| Source location | Stable URL or repository-relative path |
| Publication/revision date | Exact date or explicitly UNKNOWN |
| Access date | Date retrieved |
| Source type | Regulation / standard / test report / peer-reviewed paper / dataset / model / supplier document / field observation / other |
| Origin and control | Country of origin, ownership/control and relevant dependencies |
| Licence and permitted use | Exact licence/terms; commercial use, modification, redistribution and training permissions separately assessed |
| Integrity/provenance | Original source, file hash where available, chain of custody and transformations |
| Technical scope | What the evidence actually supports and what it does not support |
| Reviewer and review date | Named person with relevant competence |
| Status and rationale | Use the controlled vocabulary in Section 2 |
| Decision impact | Which decision may be informed; no automatic decision closure |

### Mandatory intake gates

1. **Legality and licence:** confirm access rights and commercial-use permissions. Do not infer permission from public availability.
2. **Origin/control:** verify origin and ownership/control against PUI89 policy. China-origin or China-controlled resources are ineligible under the current programme rule.
3. **Integrity/provenance:** record original publisher, revision, retrieval date and file integrity; quarantine unverifiable material.
4. **Technical applicability:** confirm that the evidence matches the vehicle class, operating conditions, component configuration and intended claim.
5. **Safety and privacy:** assess hazards, personal data, cybersecurity and restrictions before use.
6. **Reviewer acceptance:** require a competent named reviewer for technical reliance. Founder approval is still required for product/business decisions.

## 5. Decision closure record

Copy this block for each decision proposed for closure:

- Decision ID:
- Proposed decision and scope:
- Alternatives considered:
- Evidence IDs and revisions:
- Assumptions and exclusions:
- Safety, legal, commercial and lifecycle risks:
- Uncertainty and remaining actions:
- Technical author:
- Independent reviewer (where required):
- Regulatory confirmation (where required):
- Founder decision: APPROVE / HOLD / REJECT
- Decision date and change-control reference:

A decision remains OPEN if evidence is missing, reviewer competence is unclear, material assumptions are unvalidated, required approvals are absent, or residual risk is not explicitly accepted by the proper authority.

## 6. Gate A exit review

Gate A remains OPEN until all 22 decisions have a documented disposition (approved, intentionally deferred with rationale, or rejected), all mandatory evidence packets are traceable, critical safety/regulatory questions have competent review, and the Founder signs the product-direction baseline. A deferral must include an owner, due condition and the downstream work it blocks.

**Current status: NOT SCORED / NO EVIDENCE PACKET ACCEPTED / GATE A OPEN.** This file creates a control process only; it does not state that any source has been collected, any engineering analysis has been performed, or any decision has been approved.

## 7. Next controlled stage

After Gate A closure, prepare a Gate B architecture-feasibility package: system architecture alternatives, mass and axle-load budget, structural and powertrain calculations, hazard analysis, preliminary BOM, supplier eligibility review and a verification plan. Gate B work remains analysis-only until separately authorised. Prototype activity requires its own Founder approval and safety/legal release.
