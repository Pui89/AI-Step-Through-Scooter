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
