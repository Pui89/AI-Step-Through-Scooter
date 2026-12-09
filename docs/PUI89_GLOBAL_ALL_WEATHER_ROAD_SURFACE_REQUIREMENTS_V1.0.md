# PUI89 AI Step-Through Scooter — Global All-Weather & Road-Surface Engineering Requirements v1.0

**Status:** Product requirements for research and feasibility; not a validated vehicle specification.
**Powertrain:** Petrol-primary Mild Hybrid (MHEV), electric assist; not BEV or PHEV.
**Vehicle class:** Two-wheel step-through scooter. Its stability and terrain limits differ fundamentally from a four-wheel SUV.

## 1. Product intent and realistic operating envelope

Develop a durable, serviceable, rider-first scooter for daily mobility across varied global climates and road conditions. “All-weather” means weather resilience within a defined operating envelope; it does **not** mean safe operation in every storm, flood, snowfield, desert dune, mountain trail or off-road environment.

The scooter is intended to prioritise:
- Urban and suburban paved roads in dry and wet conditions.
- Rural paved roads, repaired/unrepaired surfaces and moderate corrugations within validated speed limits.
- Selected firm gravel or compacted dirt roads only after tyre, suspension, ground-clearance and stability validation.
- Tropical heat, humidity, heavy rain, dust and coastal corrosion resistance.
- High-altitude road use only after engine/MHEV thermal, power and drivability validation.

A two-wheel scooter is not an SUV or adventure motorcycle. Deep sand, loose rock, boulder fields, steep technical trails, deep mud, snow and ice are **outside the assumed operating envelope** unless a separate engineering programme demonstrates safe handling. The product must not encourage riders to enter hazardous terrain.

## 2. Global weather and road-surface mission matrix

| Environment | Design / research requirements | Verification before any capability claim |
|---|---|---|
| Nepal / high-altitude paved mountain roads | Engine breathing and power loss; MHEV assist availability; sustained uphill thermal loads; downhill braking; cooling at low speed; altitude effects on rider comfort; safe low-speed manoeuvring | Controlled altitude or representative high-altitude tests; loaded gradeability; repeated climb/descent; brake fade and thermal tests |
| Rocky / rough rural roads | Tyre puncture/cut resistance; wheel impact strength; suspension travel; ground clearance; frame, stand, exhaust and underbody protection; vibration isolation | Instrumented impact/vibration durability, wheel/tyre inspections, loaded clearance and handling tests |
| Desert / hot dry regions | High ambient temperature; dust filtration; airbox and intake sealing; radiator/oil cooling as applicable; battery and electronics thermal limits; UV ageing; rider heat exposure | Heat soak, dust-ingress, filter-loading, thermal derating and post-test inspections |
| Snow / ice / freezing rain | Cold start; cold battery output; tyre compound; brake and control response; condensation; visibility | Cold-chamber and controlled low-friction testing. Public-road riding in snow/ice is not assumed safe for this scooter |
| Monsoon / heavy rain | Wet grip; aquaplaning resistance; drainage; visibility; headlamp/tail lamp performance; wipers are not applicable, visor/fog management; connector sealing; corrosion; brake performance after water exposure | Wet braking/handling, spray, water-ingress, visibility, electrical isolation and corrosion tests |
| Mud / wet grass / soft soil | Slippery-surface stability; tyre tread; clogging; ground clearance; safe rider dismount/recovery | Controlled low-speed testing only. Deep mud and soft soil remain outside the assumed operating envelope |
| Tropical heat / coastal salt | Cooling; battery/electronics temperature; humidity; salt corrosion; UV and material ageing; condensation | Heat/humidity cycling, salt-corrosion, UV and electrical durability tests |
| Long-distance touring | Seat and posture comfort; vibration; fuel/energy use; luggage mounting; lighting; braking endurance; service intervals | Ergonomic trials, loaded durability, fuel/thermal validation and maintenance studies |

## 3. High-altitude mountain roads

Study Nepal and Himalayan road use as **road mobility**, not technical mountain trail capability. Evaluate sustained climbs, repeated hairpins, loaded starts, downhill brake temperature, engine cooling, MHEV assist limits, battery state and reduced naturally aspirated engine output at altitude. If a turbocharged engine is ever considered, assess thermal, durability, emissions and service complexity; no turbo architecture is selected.

The rider must retain predictable throttle and braking response. The AI may provide route/weather/grade context and vehicle-health warnings through verified read-only interfaces. It must not advise continuing when route closure, landslide, rockfall, avalanche, flood or severe weather risk is known or uncertain.

## 4. Two-wheel traction and stability boundaries

- Define tyre size, construction, load/speed rating, wet-grip performance and approved pressures for the final mass and payload.
- Define suspension travel, damping, steering geometry, wheel strength, frame fatigue and ground clearance.
- Validate braking, ABS/CBS requirements where applicable, traction-control feasibility and stability only for the selected market class and homologation route.
- Evaluate rider/passenger/cargo mass distribution and luggage mounting; high or rearward loads can materially affect handling.
- Do not use AI to command steering, throttle, braking, balance, ABS, traction control or engine torque.
- A camera-based terrain label is not proof that a two-wheel path is safe.

## 5. Water and flood exposure

The previously discussed **200 mm water depth is an engineering study target only**, not a safe wading rating. A two-wheel scooter can lose stability or traction in shallow moving water, conceal potholes and debris, and expose the rider to electrical, braking and engine-intake hazards.

Separate splash, spray, standing-water exposure and immersion tests. Evaluate intake height, exhaust, electrical connectors, battery enclosure, sensors, brakes, wheel bearings, corrosion and post-exposure inspection. Define depth, flow, surface, duration, speed and load for any controlled test. Unknown depth/current/roadbed: **DO NOT ENTER**. AI warnings do not certify passability.

## 6. AI Rider & Weather Intelligence

Candidate advisory features:
- Road-surface and pothole context with uncertainty.
- Rain, visibility, temperature and weather-risk alerts.
- Flood/water-on-road detection with explicit “unknown” abstention.
- High-altitude route and sustained-grade context where reliable data exists.
- Vehicle health, MHEV status, temperature and maintenance alerts from authorised read-only interfaces.
- Local alerts that remain available without an internet connection.

AI must show uncertainty, detect stale/obscured sensors, avoid distracting alerts and abstain outside validated conditions. Rider controls the handlebar, throttle and brakes at all times.

## 7. Global Mission Profiles and acceptance criteria

Create measurable test profiles before design freeze:
- **SMP-01 City / Highway:** dry and wet paved roads, braking, handling, comfort and efficiency.
- **SMP-02 Monsoon:** rain, spray, wet grip, visibility, electrical sealing and corrosion.
- **SMP-03 Rough Rural Road:** potholes, corrugations, firm gravel and vibration durability.
- **SMP-04 Hot / Dusty Region:** heat soak, dust filtration, cooling and service interval.
- **SMP-05 High-Altitude Paved Road:** loaded climbing, descent braking, thermal and drivability.
- **SMP-06 Cold Weather:** cold start and controlled low-friction evaluation; no general snow/ice capability claim.
- **SMP-07 Long-Distance Touring:** rider ergonomics, luggage, fatigue, lighting, serviceability and MHEV thermal behaviour.

Each profile must define vehicle configuration, rider/passenger/cargo mass, tyre, speed, ambient conditions, route/surface, instrumentation, pass/fail thresholds, failure handling and retest rules.

## 8. Safety, legal and product boundaries

- Never market the scooter as capable of every terrain or every weather condition.
- No deep-water, dune, boulder, deep-mud, snowfield or ice-road capability is established.
- No 200 mm wading claim, waterproof rating, roadworthiness, braking result, range, fuel economy or durability result is established.
- AI remains advisory; no autonomous riding or physical control.
- Verify applicable motorcycle/scooter type approval, lighting, braking, emissions, noise, electrical safety, tyres, mirrors, rider/passenger and helmet rules in each target market.
- No China-origin or China-controlled technology, components, models, data or suppliers may be adopted under the PUI89 resource policy; commercial-use rights and provenance must be verified.

## 9. Maturity and evidence

**DOCUMENTED:** global weather/road mission matrix, two-wheel limitations, MHEV and AI authority boundaries, water-exposure cautions and proposed verification gates.

**NOT YET VERIFIED:** scooter hardware, tyre/suspension configuration, high-altitude operation, wet grip, braking, ABS/CBS, dust/water sealing, 200 mm water exposure, corrosion, thermal performance, rider comfort, durability, model performance and regulatory compliance.

No prototype build, procurement, supplier selection, road testing, merge or deployment is authorized by this document.


## 10. High-Payload / Heavy-Duty Step-Through Design

**Product objective:** retain the conventional two-wheel step-through scooter identity while engineering a stronger-than-basic-duty load-carrying platform. A high payload target must not be achieved by simply fitting stiffer springs; the complete vehicle load path and dynamic handling must be engineered together.

### Preliminary payload target for engineering study

- **Combined payload design target: 180 kg**, including rider, passenger and all carried cargo/accessories. This is a proposed engineering target, **not an approved load rating**.
- **Stretch study: 200 kg combined payload** only if frame, wheel/tyre, suspension, braking, thermal, stability and market homologation analyses show a credible path. Do not publish or label 200 kg as a capability unless fully validated.
- The earlier 150 kg combined payload figure is superseded as the preferred study target, but remains an earlier unverified baseline for comparison.
- Define curb mass, gross vehicle mass (GVW), front/rear axle loads, rider/passenger distribution and luggage limits after the architecture is selected. GVW = measured curb mass + approved payload; no numeric GVW is selected yet.

### Required engineering provisions

1. **Step-through frame:** preserve the open step-through access and floorboard. Study a reinforced underbone/backbone structure, high-strength material options, cross-members and fatigue-resistant joints. Do not compromise ground clearance, ingress/egress or service access.
2. **Suspension:** size fork, swingarm, pivots, bearings and rear suspension for full-load operation and repeated bumps. Evaluate progressive-rate springs and adjustable preload; damping must control rebound and bottoming without making the unloaded ride harsh.
3. **Wheels and tyres:** select load-rated rims, spokes/cast structure, hubs, bearings and tyres with suitable load and speed ratings. Validate heat build-up, impact resistance, puncture resistance and wet grip at maximum approved load.
4. **Brakes:** calculate loaded stopping energy and thermal capacity; validate repeated stops, downhill braking, wet braking and fade. Evaluate market-appropriate ABS/CBS requirements and ensure the system is matched to loaded axle distribution.
5. **Stability and handling:** assess steering geometry, centre of gravity, side-wind response, cornering clearance, low-speed balance, passenger movement and cargo shift at empty, nominal and maximum test loads.
6. **Luggage and passenger interfaces:** engineered grab rails, passenger footrests, rack/top-box mounts and tie-down points must have separately declared limits. No improvised frame-mounted cargo or excessive high/rearward loading.
7. **Powertrain and thermal:** verify petrol engine and MHEV assist performance, clutch/transmission, cooling and sustained gradeability under maximum test load, including hot-weather and high-altitude profiles.
8. **Stand and parking:** validate side/centre stand strength, parking stability and safe loading/unloading on level ground; never imply the stand is a lifting jack.
9. **Human factors:** retain easy step-through access, adequate footboard area, seat comfort, safe passenger posture and manageable loaded seat height/centre of gravity.

### Required load validation

Test multiple configurations: unladen, rider-only, rider plus passenger, distributed cargo, and maximum proposed payload. Instrument frame strain, suspension travel, wheel/tyre temperature, brake temperature, axle loads and handling. Include fatigue cycles, pothole/impact events, repeated braking, grade climbs/descents, wet surfaces and post-test inspections. Establish pass/fail limits and retest rules before any rating is assigned.

**Do not rate the vehicle by summing component catalogue limits alone.** The approved payload is limited by the weakest validated system and by applicable vehicle regulations.

**Maturity:** 180 kg is a proposed combined-payload design target for engineering study; 200 kg is a stretch study only. Neither is tested, approved or certified. All frame, suspension, wheel, tyre, brake, GVW and axle-load values remain NOT YET VERIFIED.


## 11. Mountain & Desert Mobility — Defined Two-Wheel Operating Envelope

The product may be engineered for selected mountain and desert **roads and firm tracks**, while retaining its two-wheel step-through scooter identity and petrol-primary MHEV powertrain. This is not a claim of unrestricted off-road capability.

### Mountain mission
- Paved mountain roads, switchbacks and sustained gradients within validated gradeability, cooling, braking and tyre limits.
- Selected rough rural roads and compacted gravel only after loaded clearance, suspension, wheel-impact, frame-fatigue and handling tests.
- Validate loaded starts on gradients, repeated uphill thermal performance, downhill brake fade, low-speed manoeuvring, cornering clearance and safe stopping on wet/loose surfaces.
- Exclude exposed cliff tracks, severe rock steps, landslide zones, unstable scree, deep ruts and routes requiring motorcycle trials techniques.

### Desert mission
- Prioritise paved desert roads, maintained tracks, hard-packed sand and compacted gravel after validation.
- Engineer dust filtration and sealing for intake, cooling system, electrical connectors, bearings, brakes and sensors; validate filter loading, heat soak, cooling and service intervals.
- Validate tyre construction/pressure guidance, wheel impact, suspension travel, underbody protection, thermal limits and rider heat exposure.
- Loose/deep sand, dunes, soft shoulders and dune climbing are outside the assumed operating envelope. Do not advise entering them.

### Two-wheel configuration studies
Evaluate (without preselecting): durable long-travel scooter-appropriate suspension; stronger frame and swingarm; protected underbody and vulnerable components; suitable high-load tyres and wheels; ground clearance compatible with step-through ergonomics; sealed serviceable intake/electrical systems; and a stable luggage/load arrangement. Any tyre, wheel or suspension change must be assessed as a complete vehicle for steering, braking, stability and legal compliance.

### Mission profiles and gates
Add:
- **SMP-08 Mountain Road & Firm Track:** define gradient, altitude, surface roughness, load, speed, ambient temperature, braking duty and pass/fail thresholds.
- **SMP-09 Desert Road & Hard-Packed Track:** define ambient heat, dust concentration, track firmness, load, speed, tyre condition, cooling and filtration acceptance thresholds.

For both profiles test unladen, rider-only and proposed maximum-payload configurations. Require instrumented braking, thermal, vibration, wheel/tyre, frame-fatigue, handling and post-test inspections. Abort criteria must cover loss of traction, overheating, brake fade, structural damage, visibility loss and route hazards.

**Capability statement:** “Designed for evaluation on selected mountain roads and firm desert tracks” is acceptable as a research direction. “Can ride anywhere,” “desert dune capable,” “extreme off-road” and “all-terrain proven” are not supported.

**Maturity:** DOCUMENTED design direction only. No prototype, terrain test, tyre selection, gradeability result, heat/dust test, payload rating or regulatory approval is verified.


## 12. Production-Grade Engineering, Usability & Compliance Gate

### Product objective
Develop the best technically credible, manufacturable and serviceable version of this product: a premium, high-payload, two-wheel **step-through scooter** with petrol-primary Mild Hybrid Electric Vehicle (MHEV) propulsion. Do not change it into an adventure motorcycle, dirt bike, three-wheeler or SUV to achieve the target. Design excellence means balanced whole-vehicle performance, not maximising one specification at the expense of safety, cost, usability or reliability.

### Design principles
- **Safety first:** predictable handling, braking and rider ergonomics at every approved load; fail-safe mechanical design; clear warnings; no AI actuation of steering, throttle or brakes.
- **High payload without overstating capacity:** retain 180 kg combined rider/passenger/cargo as an engineering-study target; 200 kg remains a stretch feasibility study only. Final payload and GVW must be determined by the weakest validated system, axle loads, tyre ratings and applicable law.
- **Real-world usability:** easy step-through entry, comfortable seating, passenger accommodation, secure practical storage, manageable parked and low-speed handling, weather protection, readable instruments and low distraction.
- **All-weather durability:** tropical heat/humidity, monsoon rain, dust, salt corrosion and cold-weather exposure within defined limits, with maintainable seals, connectors, filters and service intervals.
- **Terrain capability with honest boundaries:** selected paved mountain roads, graded rough roads and firm desert tracks only after validation. No claim of deep sand, dunes, boulder fields, deep mud, snow/ice or flood-crossing capability.
- **Manufacturability and serviceability:** design for assembly, inspection, repair, replaceable modules, standard tools, parts availability, diagnostic access, corrosion protection and lifecycle cost.
- **Commercial and supply-chain controls:** commercial-use rights and provenance for all adopted software/data/models; no China-origin or China-controlled resources or suppliers under the PUI89 policy; supplier and component origin must be auditable.

### Whole-vehicle architecture work packages
1. Frame and load path: underbone/step-through structure, steering head, joints, swingarm pivots, fatigue, impact and corrosion.
2. Suspension and chassis: front fork, rear shock(s), swingarm, wheel travel, damping, ground clearance, steering geometry and loaded stability.
3. Wheels and tyres: approved load/speed ratings, wet grip, puncture/impact resistance, heat, wheel/hub/bearing fatigue and correct pressure/load instructions.
4. Braking: front/rear system sizing, thermal capacity, wet performance, repeated stops, fade, partial failure and ABS/CBS selection appropriate to vehicle category and market.
5. Petrol-primary MHEV: select engine and electrical architecture only after duty-cycle, gradeability, thermal, durability, emissions, serviceability and cost studies. Define safe isolation, electrical protection and diagnostics for the chosen voltage class.
6. Thermal and environmental protection: engine/electronics cooling, dust filtration, water-splash protection, drainage, connector sealing, condensation and salt/UV ageing.
7. Human factors: rider reach, step-through clearance, footboard, seat height, passenger footrests/grab rails, visibility, mirrors, lighting, controls, vibration, noise and fatigue.
8. Cargo and passenger systems: engineered rack/top-box/anchor points with individual load limits; centre-of-gravity and axle-load limits; prevent cargo movement and interference with rider/passenger.
9. AI and electronics: advisory-only road/weather/vehicle-health intelligence; sensor health monitoring, uncertainty display, local alerts, privacy, cybersecurity and safe degraded modes.
10. Service and production: modular replacement, diagnostic codes, maintenance schedule, corrosion/fastener strategy, assembly process, quality controls and end-of-line tests.

### Standards and market approval strategy
Create a market-by-market compliance matrix before design freeze. Confirm the final vehicle category/subcategory from engine capacity, power, design speed and construction; do not assume one regulation set applies to every market.

- Use the applicable current version and amendments of **UN Regulation No. 78** as the principal international reference for Category L braking/type approval, including relevant wet-braking, high-speed, fade, failure and ABS tests as applicable to the final category and destination market.
- Assess tyre and wheel approval requirements, including applicable UN regulations and national requirements for the selected tyre/wheel type.
- Assess electromagnetic compatibility, lighting/signalling, controls/tell-tales, mirrors, noise, emissions, electrical safety, functional safety and production conformity requirements for each destination market.
- Use **ISO/TR 5340:2023** as motorcycle-specific guidance for applying hazard analysis and risk assessment concepts to electrical/electronic safety-related systems. It is guidance, not a vehicle type approval or proof of compliance.
- Include Thai type approval/registration requirements and separately map requirements for each intended export market. UNECE regulations are not automatically law in every country; local adoption and amendments must be checked.
- Obtain assessment and testing from competent accredited laboratories/technical services and approval authorities as required. Maintain a traceable requirements-to-test evidence matrix.

### Design verification and release gates
- **Gate A — Requirements freeze:** user needs, intended markets, vehicle category, operating envelope, load cases, safety goals and measurable acceptance criteria approved.
- **Gate B — Architecture feasibility:** frame/load-path calculations, mass and axle-load budget, powertrain and thermal trade-offs, suspension/braking/tyre selection rationale, FMEA/HARA and preliminary BOM.
- **Gate C — Engineering prototype:** design review, component verification, instrumented whole-vehicle tests and failure analysis. No road release before safety review.
- **Gate D — Design validation:** maximum-load durability, braking, wet grip, mountain grade/climb/descent, desert heat/dust, vibration, water ingress, corrosion, electrical/EMC, emissions/noise and human-factors tests.
- **Gate E — Homologation and production readiness:** type approval for each market, production conformity, supplier quality, end-of-line tests, service manuals, parts and warranty support.
- **Gate F — Controlled launch:** only after approvals and evidence are complete; monitor field reliability and corrective actions.

### Required evidence and status discipline
Every requirement must have an owner, rationale, verification method, acceptance threshold, result, evidence file, date, configuration and approval. Use DOCUMENTED / ANALYSED / IMPLEMENTED / TESTED / VALIDATED / APPROVED labels precisely. A design target, simulation, supplier brochure or concept image is not a passed physical test.

**Current maturity:** this section defines the product-quality and compliance strategy only. No final design, prototype, accredited test, payload rating, type approval, production readiness or commercial road-use approval is claimed.
