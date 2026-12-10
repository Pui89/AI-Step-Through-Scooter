# PUI89 AI Step-Through Scooter — Gate A Decision Register v1.0

**Document status:** Decision-control template; OPEN. It records decisions required before architecture freeze. It is not a final vehicle specification, engineering approval, test report, certification or procurement authorisation.

**Product baseline already defined**
- Two-wheel, rider-first step-through scooter.
- Petrol-primary, non-plug-in Mild Hybrid Electric Vehicle (MHEV); not BEV and not PHEV.
- AI is read-only and advisory. It must not command throttle, engine start/stop, propulsion torque, braking, steering, traction control, vehicle motion or battery management.
- Product ambition includes global markets. No first-sale country or export sequence is selected in this register.
- Commercial-use rights, provenance and non-China origin/control screening remain mandatory for data, models, software, components, suppliers and cloud/services under current PUI89 policy.

## 1. Decision rules

1. No TBD item may be treated as selected by implication.
2. Founder owns product-direction decisions. Qualified engineers must provide signed technical assessments for safety-critical architecture and design decisions; applicable authorities retain legal approval authority.
3. Every decision must include alternatives considered, evidence, assumptions, risks, dependencies, accountable owner, date and approval record.
4. Numerical targets must be derived from the selected vehicle category, target market, applicable regulations, validated calculations and intended use. Do not invent values to fill gaps.
5. Supplier and component screening must include origin, ownership/control, export restrictions where relevant, cybersecurity, lifecycle support, serviceability, commercial-use rights and traceable documentation.
6. A decision marked “proposed” or “under study” is not an approved specification. Changes after Gate A freeze require documented change control.
7. This register authorises documentation and analysis only. It does not authorise purchasing, paid services, supplier commitments, prototype construction, unsafe testing, public-road testing, merging or deployment.

## 2. Gate A decision register

| ID | Decision required | Current state | Evidence required to close | Decision authority / notes |
|---|---|---|---|---|
| A-01 | First-sale country and launch sequence | OPEN — TBD | Market rationale; customer/use-case evidence; homologation route; service and parts feasibility; import/export constraints | Founder selects market direction; regulatory specialist confirms route |
| A-02 | Vehicle legal category/subcategory and design-speed class | OPEN — TBD | Written classification against current rules in each intended market; category implications for brakes, lighting, emissions, licensing and approval | Qualified regulatory specialist; authority confirmation where required |
| A-03 | Intended rider and passenger envelope | OPEN — TBD | Anthropometric coverage; rider/passenger mass assumptions; reach, mounting, visibility, control and foot-placement studies | Founder sets target users; human-factors/vehicle engineers validate |
| A-04 | Primary mission and operating envelope | OPEN — TBD | Prioritised urban/suburban, commuting, touring and/or rough-road use cases; gradient, altitude, ambient temperature, road roughness, dust, rain and duty-cycle definitions | Founder selects mission priorities; engineering validates limits |
| A-05 | Engine displacement, configuration, net power and emissions class | OPEN — TBD | Category-compliant powertrain trade study; emissions and noise requirements; thermal/gradeability calculations; service and lifecycle evidence | Founder approves product direction; powertrain engineer signs technical recommendation |
| A-06 | MHEV voltage class and electrical architecture | OPEN — TBD | Functional architecture; electrical hazard analysis; isolation/protection strategy; applicable voltage-class requirements; service and fault-response analysis | Qualified electrical/powertrain engineer; Founder approval of product direction |
| A-07 | Starter-generator / motor topology and assist strategy | OPEN — TBD | Comparative study of feasible topologies; packaging, mass, efficiency, thermal, transient, durability and failure-mode evidence | Powertrain engineer recommends; Founder selects programme direction |
| A-08 | Battery chemistry, capacity, location and protection | OPEN — TBD | Cell/module safety evidence; thermal propagation and environmental protection strategy; mass/packaging; serviceability; lifecycle and commercial sourcing evidence | Qualified battery/electrical engineer; no supplier selected here |
| A-09 | Target curb mass, GVW and axle-load budgets | OPEN — TBD | Component-level mass budget; centre-of-gravity estimate; front/rear axle-load analysis for all approved load cases; tyre/wheel/suspension compatibility | Vehicle dynamics/structural engineers; Founder approves product targets |
| A-10 | Payload allocation and rating strategy | OPEN — study values only | Rider/passenger/cargo allocation; seat, footrest, rack and restraint load paths; structural calculations and test plan | 180 kg combined payload is study target only; 200 kg is stretch feasibility only; neither is approved |
| A-11 | Frame, suspension and ground-clearance architecture | OPEN — TBD | Architecture comparison; load paths; fatigue and impact cases; suspension kinematics; clearance and service-access analysis | Qualified chassis/structural engineer; no architecture selected |
| A-12 | Wheel and tyre sizes, load/speed ratings and pressure envelope | OPEN — TBD | Legal category constraints; approved load/speed capacity; wet/dry grip; replacement availability; packaging and handling evidence | Chassis engineer and regulatory review |
| A-13 | Braking architecture and safety systems | OPEN — TBD | Applicable market requirements; braking performance and thermal duty analysis; failure modes; ABS/other system feasibility where applicable | Qualified braking engineer and regulatory specialist; no performance claim |
| A-14 | Mountain/desert/rough-road scope | OPEN — mission study only | Route and surface definitions; grade, heat, dust, braking, tyre and cooling limits; hazard controls and validation plan | Founder sets intended scope; engineering determines safe validated envelope; no flood-wading claim |
| A-15 | Sensor suite, placement and environmental protection | OPEN — TBD | Perception use-case mapping; field of view/occlusion; vibration, water, dust, glare and night analysis; privacy and cybersecurity review | Product Owner + perception/systems engineers |
| A-16 | AI functions, data interfaces and HMI | OPEN — advisory boundary fixed | Approved read-only signal list; dataset rights/provenance; offline evaluation protocol; uncertainty/abstention and false-alert criteria; low-distraction HMI study | Founder approves product scope; AI/safety engineers validate; no actuation authority |
| A-17 | Applicable standards and regulatory editions | OPEN — TBD | Market-by-market standards register with edition/date, applicability rationale, test method and competent test/approval body | Regulatory specialist; do not rely on undated summaries |
| A-18 | Service life, maintenance interval and warranty assumptions | OPEN — TBD | Duty-cycle model; component life evidence; service access; parts availability; cost and warranty risk analysis | Founder sets commercial targets; engineering/service teams substantiate |
| A-19 | Manufacturing quality and target unit-cost envelope | OPEN — TBD | Preliminary BOM structure; DFM/DFA review; quality controls; service/repair model; cost assumptions with traceable source and currency/date | Founder approves business targets; no supplier or purchase commitment |
| A-20 | Supplier, component and technology-origin eligibility | OPEN — mandatory screening | Origin and ownership/control evidence; commercial-use/IP terms; security review; support lifecycle; non-China policy screening; alternatives and single-source risks | Founder policy gate; reject non-compliant or unverifiable sources |
| A-21 | Cybersecurity, privacy and software update policy | OPEN — TBD | Threat model; secure boot/update and rollback plan; data minimisation; local/offline behaviour; vulnerability response; access-control design | Security/privacy engineering review; Founder approves product policy |
| A-22 | Prototype and validation release criteria | OPEN — TBD | Gate B calculations and hazard analysis; prototype safety case; controlled test plan; facility/insurance/legal permissions; stop criteria; independent review | Founder approval plus qualified engineering and legal/site approvals |

## 3. Required Gate A evidence package

Gate A cannot close until the programme has, at minimum:

- Approved product brief and prioritised mission/use-case list.
- Market and legal vehicle classification memo for the first target market.
- Applicable standards and regulatory-edition register.
- Rider/passenger anthropometric and payload assumptions with traceable rationale.
- Initial vehicle-level mass, centre-of-gravity and axle-load budget.
- Powertrain and MHEV architecture trade study with explicit alternatives and unresolved risks.
- Chassis, wheel/tyre and braking concept assessment.
- Preliminary hazard analysis covering mechanical, electrical, battery, thermal, braking, handling, human factors, AI/HMI and cybersecurity hazards.
- Sensor/AI requirements with read-only interfaces and explicit non-actuation boundary.
- Supplier/data/model/software screening register for origin, ownership/control, licence, provenance, security and lifecycle support.
- Preliminary BOM structure, service strategy and cost assumptions (no purchasing).
- Signed decision log, open-risk register and change-control baseline.

## 4. Gate A closure checklist

A decision is not closed merely because a value has been written into a document. Each item requires:
- Evidence reference and revision/date.
- Named accountable author and independent reviewer where safety-critical.
- Assumptions, exclusions, uncertainty and residual risks.
- Founder decision record for product/business direction.
- Qualified engineering sign-off for technical safety and feasibility.
- Regulatory/authority confirmation where required.

**Gate A status: OPEN.** All A-01 to A-22 items remain unresolved unless separately supported by an approved, traceable decision record. This template deliberately does not select a market, category, engine, motor, battery, supplier, mass rating or performance target.

## 5. Relationship to the verification matrix and next gate

- The [Engineering Verification & Production Readiness Matrix](PUI89_SCOOTER_ENGINEERING_VERIFICATION_MATRIX_V1.0.md) defines how requirements are to be verified.
- This register defines which product and engineering decisions must be made before those requirements can be frozen.
- After Gate A closure, Gate B evaluates architecture feasibility, mass budget, structural calculations, powertrain trade studies, hazard analysis, preliminary BOM and supplier-origin/commercial-rights screening.
- Gate C prototype work requires separate Founder approval, an approved safety case, a controlled test plan and all applicable permissions.

**Current evidence status:** DOCUMENTED TEMPLATE / NOT SCORED / GATE A OPEN / NOT YET VERIFIED.
