# PUI89 AI Step-Through Scooter — Technical Configuration Decision Matrix v1.0

**Status:** FOUNDER DECISION SUPPORT / OPTIONS NOT SCORED / NO CONFIGURATION SELECTED / GATE A OPEN.

## 1. Purpose and decision boundary

This matrix structures the technical choices that follow the A-01/A-02 market and vehicle-classification comparison. It compares petrol-engine and mild-hybrid architectures, electric-assist power, maximum design-speed scenarios, vehicle-mass strategies and their cross-market consequences.

It is a preliminary engineering decision aid, not a vehicle specification, design release, legal classification, performance prediction, homologation assessment or supplier selection. The option bands below are **study scenarios only**. They are not approved targets, regulatory safe harbours or evidence that any configuration is feasible.

**Current product direction:** two-wheel step-through scooter; petrol-primary, non-plug-in Mild Hybrid Electric Vehicle (MHEV); electric assist is supplemental; AI remains read-only/advisory and cannot command vehicle motion. No engine, motor, voltage, battery, speed, curb mass, payload rating or market has been selected.

**Governance:** no purchase, supplier contact/commitment, prototype build, public-road test, certification, merge or deployment is authorised by this document.

## 2. Decision sequence

1. Founder shortlists a first-sale market (A-01).
2. Regulatory reviewer confirms the applicable vehicle category and legal power/speed measurement method (A-02/A-17).
3. Product Owner confirms rider/passenger mission and required load envelope (A-03/A-04/A-09/A-10).
4. Engineering evaluates the powertrain, electric-assist and packaging options below using traceable calculations.
5. Qualified reviewers assess hazards, emissions, braking, thermal, electrical, durability and service implications.
6. Founder approves a configuration baseline before any Gate B hardware procurement or prototype release.

Do not reverse this order by selecting attractive component ratings first and trying to fit the legal category afterwards.

## 3. Powertrain architecture options

All options retain a petrol-primary, non-plug-in product direction. The architecture names are descriptive study labels; final topology and terminology must be confirmed by the engineering team.

| Option | Architecture concept | Potential advantages to investigate | Main trade-offs / risks | Current status |
|---|---|---|---|---|
| PT-1 | Conventional petrol engine + belt- or crank-driven integrated starter-generator (ISG), with limited assist where the system supports it | Compact packaging; start-stop and energy recovery may be possible; potentially fewer separate drive components | Assist path and torque contribution depend on topology; belt/crank thermal and durability; electrical power may be limited; legal combined-power treatment must be checked | Study only |
| PT-2 | Petrol engine + crankshaft-integrated motor-generator (P1-style) | Direct engine coupling; potential torque-fill and regeneration; no separate wheel motor | Packaging around crankcase/transmission; engine and motor speed coupling; heat, sealing, serviceability and control complexity | Study only |
| PT-3 | Petrol engine + transmission-input/intermediate-shaft motor (P2-style) | Potentially more flexible assist and regeneration; may allow engine-off decoupling depending on clutch layout | More complex transmission/clutch, controls, packaging, thermal management and failure modes | Study only |
| PT-4 | Petrol engine + downstream/rear-wheel electric assist (P3-style or separate drive path) | Independent assist path may support low-speed manoeuvring or torque-fill; potential packaging flexibility | Added mass, unsprung-mass risk if hub-mounted, traction interaction, sealing, braking/regen coordination and safety complexity | Study only |
| PT-5 | Petrol engine with starter/stop and energy recovery only; no propulsion assist | Simplest electrification study baseline; potentially lower cost and mass | May not meet the intended meaning or customer value of an electric-assist MHEV; must not be marketed as propulsion assist if no torque reaches the wheel | Comparator only |

**Screening rule:** a topology is not preferred merely because it is common in passenger cars. Scooter packaging, CVT/gearbox arrangement, cooling, service access, mass distribution, rider feel, wet-weather protection and cost must be demonstrated for this product.

## 4. Electric-assist power study bands

The following are analytical bins for comparing packaging, energy storage, thermal behaviour, mass and legal power measurement. They are not a recommendation or a legal classification.

| Study ID | Motor output band | Questions to resolve | Potential implications |
|---|---:|---|---|
| EM-1 | Below 0.5 kW | Is this sufficient for the intended assist function, or only starter/alternator duties? | Lower electrical and thermal burden may be possible; customer-visible propulsion benefit may be limited |
| EM-2 | 0.5 to below 1 kW | Can useful assist be delivered without excessive battery, inverter or cooling mass? | Candidate for modest assist study; verify continuous vs peak rating and duty cycle |
| EM-3 | 1 to below 2 kW | What changes in battery size, current, wiring, cooling, braking/regen and vehicle balance? | Greater assist potential but likely greater integration and thermal burden |
| EM-4 | 2 to 4 kW | Does the added performance justify mass, cost, safety and approval complexity? | May cross or interact with jurisdiction-specific legal thresholds; evaluate exact statutory power definition |
| EM-5 | Above 4 kW | Is this still appropriate for the intended scooter segment and launch-market category? | High priority legal reclassification review; may materially change licence, approval and product positioning |

**Mandatory measurement fields:** motor peak output; continuous rated output; duration and conditions for peak rating; engine rated/net power; combined/system power under each jurisdiction's legal method; motor torque curve; battery voltage/current; thermal derating; and the test standard/method used. Never assume engine power plus motor peak power is the legally recognised combined output.

### Important Japan-specific note

Japan's MLIT describes a first-class motorised-bicycle category for certain internal-combustion engines over 50cc and up to 125cc when maximum output is controlled to 4.0kW or less. This is a specific legal category with associated rules; it is **not** a general 4kW MHEV design target. Confirm the exact statutory measurement and treatment of hybrid propulsion before using it in a PUI89 classification decision.

## 5. Maximum design-speed study scenarios

These bands are scenario groupings for trade studies only. They do not assert that any speed is legal in a candidate market or appropriate for the final vehicle.

| Study ID | Maximum design-speed scenario | Key questions |
|---|---:|---|
| SP-1 | Up to 45 km/h | Does this support the intended mission? Which legal low-speed category criteria apply in each market? |
| SP-2 | Above 45 to 80 km/h | What category transition, braking, tyre, stability, power and licensing implications arise? |
| SP-3 | Above 80 to 110 km/h | Can chassis, tyres, brakes, thermal capacity, rider ergonomics and stability support the duty cycle? |
| SP-4 | Above 110 km/h | Is this necessary for the target customer and mission, and can it be justified against added mass, cost, risk and approval burden? |

**Required evidence:** measured/validated speed capability on an approved test programme; speedometer accuracy; acceleration and gradeability; braking performance; tyre speed/load ratings; stability; thermal endurance; noise/emissions; and legal classification for each market. No road test is authorised by this matrix.

## 6. Vehicle mass and load strategy

Curb mass and payload must be kept separate. Do not add rider/passenger/cargo to a published curb-mass figure and call the result gross vehicle mass unless the applicable definition and measurement conditions support that calculation.

| Study ID | Curb-mass strategy | Design intent | Trade-offs to quantify |
|---|---|---|---|
| MS-1 | Mass-minimised | Prioritise manageable low-speed handling, efficiency and ease of parking | Structural margin, durability, vibration, battery protection, comfort and payload reserve |
| MS-2 | Balanced | Balance rider comfort, two-person seating, storage, serviceability and reasonable mass | Frame and suspension sizing, braking, tyre capacity, centre of gravity and cost |
| MS-3 | Comfort / equipment-rich | More allowance for bodywork, storage, weather protection, battery and sensors | Higher mass, reduced payload reserve, higher energy use and greater braking/thermal demands |
| MS-4 | Reinforced / rough-road study | Investigate added durability margin for the defined graded-road mission | Increased mass and cost; no implied off-road, desert, flood or impact capability |

**Load-study references:** a combined rider + passenger + cargo value of 180kg has been used as a preliminary study target; 200kg is a stretch feasibility case only. Neither is an approved payload rating, gross vehicle mass, axle-load rating or legal carrying capacity. Validate occupant assumptions, luggage, accessories, fuel, battery, axle distribution, suspension travel, tyres, brakes and frame strength before setting any rating.

**Required mass budget:** frame/body; engine and transmission; ISG/motor; battery; inverter/DC-DC; wiring and cooling; fuel system; wheels/tyres; brakes; suspension; seat/floorboard; storage; sensors/HMI; fasteners/fluids; accessories; and manufacturing tolerance. Record measured mass and centre-of-gravity/axle-load data only when a real prototype exists.

## 7. Cross-market compatibility screen

This is a preliminary screening map, not a legal opinion. The final category depends on complete statutory definitions, exact measurement methods, vehicle configuration and date of sale.

| Candidate market | Inputs with high classification sensitivity | Configuration decision caution | Current status |
|---|---|---|---|
| Thailand | Engine capacity, maximum/design speed, power, construction, equipment and DLT approval requirements | Obtain controlling Act, amendments and current DLT technical/approval notices; do not infer Thai class from EU or Japanese class | Primary-law review pending |
| European Union | L-category criteria; engine capacity; maximum design speed; maximum continuous rated/net power; power-to-weight ratio; mass and hybrid power measurement | Check Regulation (EU) 168/2013 Annex I and applicable delegated/implementing acts against the complete final configuration | Detailed category mapping pending |
| United Kingdom | Vehicle category and approval route; GB vs Northern Ireland; emissions and registration requirements | Treat GB and NI separately; re-check current VCA guidance and law at intended approval date | Current authority confirmation pending |
| United States | Federal motorcycle/motor-driven-cycle definitions; FMVSS; EPA emissions; state registration/licensing/use | Federal and state analyses are separate; do not use a marketing label to infer compliance | Federal + state review pending |
| Japan | Engine displacement and maximum output; vehicle-law category; separate road-traffic licence category | The 125cc / 4.0kW rule is conditional and category-specific; assess hybrid power measurement and all associated restrictions | Detailed classification pending |

### Official starting sources

- Japan MLIT, general motorised bicycle classification: https://www.mlit.go.jp/jidosha/jidosha_fr7_000092.html
- Japan National Police Agency, category revision: https://www.npa.go.jp/bureau/traffic/menkyo/menkyo_nirinsha.html
- EU Regulation (EU) No 168/2013: https://eur-lex.europa.eu/eli/reg/2013/168/oj/eng
- UK Vehicle Certification Agency, motorcycle type approval: https://www.vehicle-certification-agency.gov.uk/vehicle-type-approval/motorcycles/
- US NHTSA, importation and certification FAQs: https://www.nhtsa.gov/importing-vehicle/importation-and-certification-faqs
- Thailand DLT legal portal: https://legal.dlt.go.th/

Links are source starting points, not a complete legal register. Check current consolidated law, amendments, effective dates and applicability before making a decision.

## 8. Weighted decision matrix — blank until evidence and Founder weights exist

Use a 1–5 score only after attaching evidence. Record confidence separately. Unknown must remain TBD, not zero. The Founder approves criterion weights and any market-specific priorities.

| Criterion | PT-1 | PT-2 | PT-3 | PT-4 | PT-5 | Evidence required |
|---|---|---|---|---|---|---|
| Packaging / step-through space | TBD | TBD | TBD | TBD | TBD | Layout and envelope study |
| Added mass / centre of gravity | TBD | TBD | TBD | TBD | TBD | Component mass budget and packaging |
| Fuel and energy efficiency | TBD | TBD | TBD | TBD | TBD | Defined duty-cycle simulation/test |
| Low-speed smoothness | TBD | TBD | TBD | TBD | TBD | Drivability criteria and controlled test |
| Thermal robustness | TBD | TBD | TBD | TBD | TBD | Thermal model and test plan |
| Serviceability / repair cost | TBD | TBD | TBD | TBD | TBD | Service access and lifecycle analysis |
| Electrical safety / cybersecurity | TBD | TBD | TBD | TBD | TBD | Hazard analysis and architecture review |
| Regulatory classification risk | TBD | TBD | TBD | TBD | TBD | Market-specific legal assessment |
| Commercial cost / customer value | TBD | TBD | TBD | TBD | TBD | Verified cost and customer evidence |
| Non-China origin / control eligibility | TBD | TBD | TBD | TBD | TBD | Component, supplier and ownership provenance |

Do not score the speed, motor-power or mass bands until their relevant option-specific evidence and market constraints have been recorded. Run sensitivity analysis after Founder weights are approved.

## 9. Required engineering calculations and evidence

Before a configuration recommendation can be presented:

- Powertrain block diagram with mechanical/electrical power paths and operating modes.
- Engine and motor torque/power curves, with peak and continuous ratings clearly separated.
- Legal power calculation for each shortlisted jurisdiction, with cited definitions and measurement procedure.
- Battery energy, voltage, current, thermal limits, protection, isolation and fault-response calculations.
- Vehicle mass budget, centre of gravity, axle loads and payload reserve.
- Structural load cases, frame fatigue assumptions, suspension/brake/tyre capacity and stability analysis.
- Fuel consumption and energy-use model on a defined, reproducible duty cycle.
- Emissions, evaporative emissions, noise and thermal compliance plan.
- Hazard analysis for loss of assist, unintended torque, electrical fault, battery damage, water ingress and sensor/HMI distraction.
- Serviceability, parts availability, repairability and lifecycle cost assessment.
- Component origin, commercial rights, software licence, cybersecurity and supply-chain provenance records.

Simulation and desk calculations must be labelled as such; they are not physical validation.

## 10. P0/P1/P2 work plan

| Priority | Action | Output | Gate / owner |
|---|---|---|---|
| P0 | Founder selects first-sale market shortlist | Written A-01 decision | Founder |
| P0 | Regulatory reviewer maps legal class and power/speed definitions | Market-specific A-02/A-17 legal matrix | Qualified reviewer |
| P0 | Product Owner defines rider/passenger/cargo mission | Approved use-case and load assumptions | Founder / Product Owner |
| P1 | Engineering creates PT-1 to PT-5 packaging/block diagrams | Comparable architecture layouts | Technology Leader |
| P1 | Engineering prepares motor-power, speed and mass sensitivity models | Reproducible calculations with assumptions | Engineering reviewer |
| P1 | Build a component-level mass and cost model | Preliminary mass budget and cost envelope | Engineering / Founder |
| P2 | Complete hazard, serviceability and regulatory reviews | Review records and resolved actions | Qualified reviewers |
| P2 | Present scored options with evidence and uncertainty | Decision pack; no automatic winner | Founder |
| P3 | Prepare prototype verification plan only after approval | Test protocol and release criteria | Separate Founder approval required |

## 11. Stop conditions

Pause the decision if market/category is unresolved; power measurement differs between jurisdictions; the motor rating is stated without peak/continuous conditions; mass and load definitions are mixed; the design-speed target lacks a customer/mission basis; a safety-critical calculation lacks a qualified reviewer; or any component/data/tool/supplier fails PUI89 commercial-use, provenance, security or non-China origin/ownership/control screening.

## 12. PUI89 governance and maturity status

- Product direction: **DOCUMENTED** — petrol-primary, non-plug-in MHEV; rider-first step-through scooter.
- Architecture options: **DOCUMENTED FOR STUDY** — no topology selected.
- Motor-power, speed and mass bands: **PROPOSED STUDY SCENARIOS** — not approved requirements.
- Legal classification: **NOT YET VERIFIED** for a final configuration in any market.
- Engineering calculations: **NOT YET COMPLETED**.
- Simulation: **NOT YET VERIFIED**.
- Hardware integration / prototype: **NOT IMPLEMENTED**.
- Physical testing / validation: **NOT PERFORMED**.
- Supplier, procurement, certification and production: **NOT APPROVED**.
- A-01 / A-02 / Gate A: **OPEN**.

---

# ภาษาไทย

# PUI89 AI Step-Through Scooter — ตารางตัดสินใจเลือกการกำหนดค่าทางเทคนิค v1.0

**สถานะ:** เอกสารประกอบการตัดสินใจของ Founder / ยังไม่ให้คะแนนตัวเลือก / ยังไม่เลือกการกำหนดค่ารถ / GATE A ยังเปิดอยู่

## 1. วัตถุประสงค์และขอบเขตการตัดสินใจ

เอกสารนี้จัดระบบทางเลือกทางเทคนิคต่อจากการเปรียบเทียบตลาดและประเภทรถ A-01/A-02 โดยเปรียบเทียบสถาปัตยกรรมเครื่องยนต์เบนซินและระบบ Mild Hybrid กำลังมอเตอร์ช่วยขับ ความเร็วสูงสุดตามการออกแบบ แนวทางควบคุมน้ำหนัก และผลกระทบต่อข้อกำหนดของตลาดต่างประเทศ

เอกสารนี้เป็นเครื่องมือช่วยตัดสินใจเบื้องต้น ไม่ใช่ข้อกำหนดรถที่อนุมัติแล้ว แบบวิศวกรรมที่ปล่อยผลิต การจัดประเภทรถตามกฎหมาย ผลทดสอบสมรรถนะ หรือการเลือกผู้ขาย ตัวเลข/ช่วงทางเลือกทั้งหมดเป็น **สถานการณ์สำหรับศึกษาเท่านั้น** ไม่ใช่เป้าหมายที่อนุมัติหรือข้อยืนยันว่าเป็นไปได้จริง

**ทิศทางผลิตภัณฑ์ปัจจุบัน:** สกู๊ตเตอร์สองล้อแบบ Step-Through ใช้เครื่องยนต์เบนซินเป็นระบบขับเคลื่อนหลัก เป็น Mild Hybrid แบบไม่เสียบปลั๊ก มีมอเตอร์ช่วยเสริมตามสถาปัตยกรรมที่ผ่านการออกแบบ AI อ่านข้อมูลและให้คำแนะนำเท่านั้น ห้ามสั่งการให้รถเคลื่อนที่ ยังไม่มีการเลือกเครื่องยนต์ มอเตอร์ แรงดันไฟฟ้า แบตเตอรี่ ความเร็ว น้ำหนักรถ พิกัดบรรทุก หรือตลาดจำหน่าย

เอกสารนี้ไม่อนุมัติการซื้อ การติดต่อผูกพันผู้ขาย การสร้างต้นแบบ การทดสอบบนถนนสาธารณะ การรับรอง การ Merge หรือการ Deploy

## 2. ลำดับการตัดสินใจ

1. Founder กำหนดตลาดแรกที่จะจำหน่าย (A-01)
2. ผู้เชี่ยวชาญด้านกฎระเบียบตรวจสอบประเภทรถและวิธีวัดกำลัง/ความเร็วตามกฎหมาย (A-02/A-17)
3. Product Owner กำหนดภารกิจผู้ขับขี่ ผู้โดยสาร และน้ำหนักบรรทุก (A-03/A-04/A-09/A-10)
4. ทีมวิศวกรรมประเมินสถาปัตยกรรมระบบขับเคลื่อน มอเตอร์ช่วย และการจัดวางอุปกรณ์ด้วยการคำนวณที่ตรวจสอบย้อนกลับได้
5. ผู้ตรวจสอบที่มีคุณสมบัติเหมาะสมประเมินอันตราย มลพิษ เบรก ความร้อน ระบบไฟฟ้า ความทนทาน และการซ่อมบำรุง
6. Founder อนุมัติข้อกำหนดพื้นฐานก่อนจัดซื้อฮาร์ดแวร์หรือปล่อยสร้างต้นแบบใน Gate B

ห้ามเลือกชิ้นส่วนหรือกำลังมอเตอร์ก่อน แล้วจึงพยายามปรับประเภทรถตามกฎหมายภายหลัง

## 3. ทางเลือกสถาปัตยกรรมระบบขับเคลื่อน

ทุกทางเลือกยังคงทิศทางเครื่องยนต์เบนซินเป็นหลักและไม่เสียบปลั๊ก ชื่อสถาปัตยกรรมเป็นคำอธิบายเพื่อการศึกษา ต้องให้ทีมวิศวกรรมยืนยันโครงสร้างและคำจำกัดความสุดท้าย

| ตัวเลือก | แนวคิด | ประเด็นที่ควรศึกษา | ข้อแลกเปลี่ยน/ความเสี่ยง | สถานะ |
|---|---|---|---|---|
| PT-1 | เครื่องยนต์เบนซินร่วมกับ Integrated Starter-Generator ขับด้วยสายพานหรือเพลาข้อเหวี่ยง และช่วยขับได้เมื่อระบบรองรับ | การจัดวางกะทัดรัด ระบบสตาร์ต-ดับเครื่องและการนำพลังงานกลับมาใช้ | เส้นทางส่งแรงบิด ความร้อนและความทนทานของสายพาน/เพลา กำลังไฟฟ้าที่จำกัด และวิธีวัดกำลังตามกฎหมาย | ศึกษาเท่านั้น |
| PT-2 | มอเตอร์-เจเนอเรเตอร์ติดตั้งร่วมกับเพลาข้อเหวี่ยง (แนวทาง P1) | การเชื่อมต่อกับเครื่องยนต์โดยตรง การเติมแรงบิดและการนำพลังงานกลับ | พื้นที่ติดตั้ง การสัมพันธ์ของรอบเครื่อง ความร้อน การซีล และการซ่อมบำรุง | ศึกษาเท่านั้น |
| PT-3 | มอเตอร์ติดตั้งด้านอินพุตชุดส่งกำลังหรือเพลากลาง (แนวทาง P2) | ความยืดหยุ่นในการช่วยขับและการนำพลังงานกลับ อาจแยกเครื่องยนต์ได้หากมีคลัตช์รองรับ | ชุดส่งกำลัง/คลัตช์ ระบบควบคุม พื้นที่ติดตั้ง ความร้อน และความซับซ้อน | ศึกษาเท่านั้น |
| PT-4 | มอเตอร์ช่วยขับด้านปลายชุดส่งกำลังหรือล้อหลัง (แนวทาง P3 หรือเส้นทางขับแยก) | เส้นทางช่วยขับอิสระ อาจช่วยช่วงความเร็วต่ำหรือเติมแรงบิด | น้ำหนักส่วนที่ไม่รองรับด้วยสปริงหากเป็น Hub Motor การยึดเกาะ การซีล และการประสานกับระบบเบรก | ศึกษาเท่านั้น |
| PT-5 | เครื่องยนต์เบนซินพร้อมระบบสตาร์ต/ดับเครื่องและนำพลังงานกลับ แต่ไม่มีมอเตอร์ช่วยขับ | ใช้เป็นตัวเปรียบเทียบระบบไฟฟ้าที่เรียบง่าย | อาจไม่ตรงความหมายหรือคุณค่าของ MHEV ที่มีระบบช่วยขับ ห้ามโฆษณาว่าช่วยขับหากไม่มีแรงบิดส่งถึงล้อ | ตัวเปรียบเทียบเท่านั้น |

**หลักการคัดกรอง:** ห้ามเลือกสถาปัตยกรรมเพียงเพราะนิยมใช้ในรถยนต์นั่ง ต้องพิสูจน์การติดตั้งในสกู๊ตเตอร์ พื้นที่ Step-Through ระบบ CVT/เกียร์ การระบายความร้อน การซ่อมบำรุง การกระจายน้ำหนัก ความรู้สึกผู้ขับขี่ การป้องกันน้ำ และต้นทุน

## 4. ช่วงกำลังมอเตอร์ช่วยขับสำหรับการศึกษา

ช่วงต่อไปนี้เป็นกรอบวิเคราะห์เพื่อเปรียบเทียบพื้นที่ติดตั้ง แบตเตอรี่ ความร้อน น้ำหนัก และวิธีวัดกำลังตามกฎหมาย ไม่ใช่คำแนะนำหรือการจัดประเภทรถ

| รหัส | ช่วงกำลังมอเตอร์ | คำถามที่ต้องตอบ | ผลกระทบที่ต้องศึกษา |
|---|---:|---|---|
| EM-1 | ต่ำกว่า 0.5 kW | เพียงพอต่อการช่วยขับหรือเป็นเพียงระบบสตาร์ต/กำเนิดไฟฟ้า | ภาระระบบไฟฟ้าและความร้อนอาจต่ำ แต่ประโยชน์ด้านแรงขับอาจจำกัด |
| EM-2 | 0.5 ถึงต่ำกว่า 1 kW | ช่วยขับได้จริงโดยไม่เพิ่มน้ำหนักแบตเตอรี่ อินเวอร์เตอร์ หรือระบบระบายความร้อนมากเกินไปหรือไม่ | ศึกษาการช่วยขับระดับเบา แยกกำลังต่อเนื่องกับกำลังสูงสุด |
| EM-3 | 1 ถึงต่ำกว่า 2 kW | ต้องเพิ่มแบตเตอรี่ กระแสไฟ สายไฟ ระบบระบายความร้อน และการจัดการเบรก/พลังงานกลับเพียงใด | มีโอกาสช่วยขับมากขึ้น แต่ภาระการบูรณาการและความร้อนสูงขึ้น |
| EM-4 | 2 ถึง 4 kW | สมรรถนะที่เพิ่มขึ้นคุ้มกับน้ำหนัก ต้นทุน ความปลอดภัย และความซับซ้อนทางกฎหมายหรือไม่ | อาจเกี่ยวข้องกับเกณฑ์กฎหมายเฉพาะประเทศ ต้องตรวจวิธีวัดกำลัง |
| EM-5 | มากกว่า 4 kW | เหมาะกับกลุ่มตลาดและภารกิจของสกู๊ตเตอร์หรือไม่ | ต้องทบทวนการจัดประเภทรถตามกฎหมายเป็นลำดับแรก อาจกระทบใบอนุญาตและตำแหน่งผลิตภัณฑ์ |

**ข้อมูลกำลังที่ต้องบันทึก:** กำลังสูงสุดของมอเตอร์ กำลังต่อเนื่อง ระยะเวลาที่ให้กำลังสูงสุดและเงื่อนไขทดสอบ กำลังเครื่องยนต์ตามวิธีวัดที่กฎหมายกำหนด กำลังรวมของระบบตามวิธีวัดของแต่ละประเทศ เส้นโค้งแรงบิด แรงดัน/กระแสแบตเตอรี่ การลดกำลังเมื่อร้อน และมาตรฐานการทดสอบ ห้ามนำกำลังสูงสุดของเครื่องยนต์บวกกำลังสูงสุดของมอเตอร์แล้วถือว่าเป็นกำลังรวมตามกฎหมายโดยอัตโนมัติ

### หมายเหตุเฉพาะประเทศญี่ปุ่น

กระทรวง MLIT ของญี่ปุ่นระบุประเภทรถจักรยานยนต์ขนาดเล็กชั้นหนึ่งสำหรับเครื่องยนต์สันดาปที่มีความจุมากกว่า 50cc แต่ไม่เกิน 125cc เมื่อควบคุมกำลังสูงสุดไม่เกิน 4.0kW เกณฑ์นี้เป็นประเภทตามกฎหมายเฉพาะพร้อมข้อจำกัดที่เกี่ยวข้อง **ไม่ใช่เป้าหมายกำลังมอเตอร์ MHEV สากลของ PUI89** ต้องตรวจวิธีวัดกำลังและการตีความระบบไฮบริดก่อนใช้ประกอบการตัดสินใจ

## 5. สถานการณ์ความเร็วสูงสุดตามการออกแบบ

ช่วงต่อไปนี้เป็นกลุ่มสถานการณ์เพื่อศึกษา ไม่ได้ยืนยันว่าความเร็วใดถูกกฎหมายหรือเหมาะสมกับรถจริง

| รหัส | สถานการณ์ความเร็วสูงสุด | ประเด็นที่ต้องตรวจสอบ |
|---|---:|---|
| SP-1 | ไม่เกิน 45 km/h | รองรับภารกิจหรือไม่ และเข้าเกณฑ์รถความเร็วต่ำของประเทศใดบ้าง |
| SP-2 | มากกว่า 45 ถึง 80 km/h | การเปลี่ยนประเภทรถตามกฎหมาย เบรก ยาง เสถียรภาพ กำลัง และใบอนุญาต |
| SP-3 | มากกว่า 80 ถึง 110 km/h | โครงรถ ยาง เบรก การควบคุม ความร้อน และท่านั่งรองรับภารกิจได้หรือไม่ |
| SP-4 | มากกว่า 110 km/h | จำเป็นต่อลูกค้าและภารกิจหรือไม่ และคุ้มกับน้ำหนัก ต้นทุน ความเสี่ยง และภาระรับรองหรือไม่ |

**หลักฐานที่ต้องมี:** การวัดความเร็วในแผนทดสอบที่ได้รับอนุมัติ ความแม่นยำมาตรวัด อัตราเร่ง ความสามารถขึ้นทางลาด สมรรถนะเบรก พิกัดความเร็ว/น้ำหนักยาง เสถียรภาพ ความทนทานต่อความร้อน มลพิษ/เสียง และการจัดประเภทรถตามกฎหมายของแต่ละตลาด เอกสารนี้ไม่อนุมัติการทดสอบบนถนน

## 6. แนวทางน้ำหนักรถและน้ำหนักบรรทุก

ต้องแยกน้ำหนักรถเปล่าออกจากน้ำหนักบรรทุก ห้ามนำน้ำหนักผู้ขับขี่ ผู้โดยสาร และสัมภาระไปรวมกับน้ำหนักรถเปล่าแล้วเรียกว่า Gross Vehicle Mass หากวิธีคำนวณและนิยามตามกฎหมายไม่รองรับ

| รหัส | แนวทางน้ำหนักรถเปล่า | เป้าหมายการออกแบบ | ข้อแลกเปลี่ยนที่ต้องคำนวณ |
|---|---|---|---|
| MS-1 | ลดน้ำหนักให้มากที่สุดเท่าที่เหมาะสม | ควบคุมง่ายเมื่อความเร็วต่ำ ประหยัดพลังงาน จอดง่าย | ความแข็งแรง ความทนทาน การสั่นสะเทือน การป้องกันแบตเตอรี่ ความสบาย และน้ำหนักบรรทุกสำรอง |
| MS-2 | สมดุล | สมดุลระหว่างความสบาย เบาะสองคน พื้นที่เก็บของ การซ่อมบำรุง และน้ำหนัก | โครงรถ ช่วงล่าง เบรก ยาง จุดศูนย์ถ่วง และต้นทุน |
| MS-3 | เน้นความสบายและอุปกรณ์ | เพิ่มพื้นที่สำหรับตัวถัง ช่องเก็บของ การป้องกันสภาพอากาศ แบตเตอรี่ และเซนเซอร์ | น้ำหนักสูงขึ้น น้ำหนักบรรทุกสำรองลดลง ใช้พลังงานมากขึ้น และภาระเบรก/ความร้อนเพิ่มขึ้น |
| MS-4 | เสริมความทนทานเพื่อศึกษาเส้นทางขรุขระ | ศึกษาความทนทานสำหรับภารกิจถนนที่กำหนด | น้ำหนักและต้นทุนเพิ่มขึ้น ไม่ได้หมายความว่าผ่านการทดสอบออฟโรด ทะเลทราย น้ำท่วม หรือแรงกระแทก |

**ข้อมูลอ้างอิงการศึกษาน้ำหนักบรรทุก:** เคยใช้ค่า 180kg สำหรับน้ำหนักรวมผู้ขับขี่ + ผู้โดยสาร + สัมภาระเป็นเป้าหมายศึกษาเบื้องต้น และ 200kg เป็นกรณีศึกษาความเป็นไปได้แบบ Stretch เท่านั้น ทั้งสองค่าไม่ใช่พิกัดบรรทุกที่อนุมัติ ไม่ใช่น้ำหนักรวมรถตามกฎหมาย และไม่ใช่พิกัดเพลา ต้องตรวจจำนวนผู้โดยสาร สัมภาระ อุปกรณ์เสริม น้ำมัน แบตเตอรี่ การกระจายน้ำหนักเพลา ระยะยุบช่วงล่าง ยาง เบรก และความแข็งแรงของโครงรถก่อนกำหนดพิกัด

**รายการคำนวณน้ำหนัก:** โครงรถ/ตัวถัง เครื่องยนต์และชุดส่งกำลัง ISG/มอเตอร์ แบตเตอรี่ อินเวอร์เตอร์/DC-DC สายไฟและระบบระบายความร้อน ระบบเชื้อเพลิง ล้อ/ยาง เบรก ช่วงล่าง เบาะ/พื้นวางเท้า ช่องเก็บของ เซนเซอร์/HMI อุปกรณ์ยึด ของเหลว อุปกรณ์เสริม และค่าคลาดเคลื่อนการผลิต ให้บันทึกน้ำหนักที่วัดจริง จุดศูนย์ถ่วง และน้ำหนักลงเพลาเมื่อมีต้นแบบจริงเท่านั้น

## 7. การคัดกรองความเข้ากันได้กับตลาดต่างประเทศ

ตารางนี้เป็นการคัดกรองเบื้องต้น ไม่ใช่ความเห็นทางกฎหมาย ประเภทรถสุดท้ายขึ้นอยู่กับบทนิยาม วิธีวัด การกำหนดค่ารถจริง และวันที่จำหน่าย

| ตลาด | ข้อมูลที่มีผลต่อการจัดประเภท | ข้อควรระวัง | สถานะ |
|---|---|---|---|
| ไทย | ความจุเครื่องยนต์ ความเร็วสูงสุด กำลัง โครงสร้าง อุปกรณ์ และข้อกำหนด DLT | ต้องรวบรวม พ.ร.บ. ฉบับควบคุมและฉบับแก้ไข รวมถึงประกาศทางเทคนิค/การอนุมัติของ DLT ห้ามอนุมานจากประเภทรถ EU หรือญี่ปุ่น | รอตรวจตัวบทหลัก |
| สหภาพยุโรป | เกณฑ์ L-category ความจุเครื่องยนต์ ความเร็วสูงสุด กำลังต่อเนื่องสุทธิ อัตราส่วนกำลังต่อน้ำหนัก น้ำหนัก และวิธีวัดกำลังไฮบริด | ตรวจ Regulation (EU) 168/2013 Annex I และกฎหมายลำดับรองกับการกำหนดค่ารถจริงทั้งหมด | รอวิเคราะห์ประเภทรถ |
| สหราชอาณาจักร | ประเภทรถและเส้นทางรับรอง GB/ไอร์แลนด์เหนือ มลพิษและการจดทะเบียน | แยก GB กับ NI และตรวจแนวทาง VCA/กฎหมายล่าสุด ณ วันที่ขออนุมัติ | รอหน่วยงานยืนยัน |
| สหรัฐอเมริกา | นิยาม Motorcycle/Motor-driven cycle ของรัฐบาลกลาง FMVSS มลพิษ EPA และกฎระดับรัฐ | ต้องแยกการวิเคราะห์ระดับรัฐบาลกลางและระดับรัฐ ห้ามใช้ชื่อทางการตลาดแทนการจัดประเภทตามกฎหมาย | รอตรวจรัฐบาลกลางและรัฐ |
| ญี่ปุ่น | ความจุเครื่องยนต์ กำลังสูงสุด ประเภทรถตามกฎหมายยานพาหนะ และประเภทใบอนุญาตตามกฎหมายจราจร | เกณฑ์ 125cc / 4.0kW เป็นเงื่อนไขเฉพาะ ต้องตรวจวิธีวัดกำลังระบบไฮบริดและข้อจำกัดที่เกี่ยวข้อง | รอวิเคราะห์รายละเอียด |

### แหล่งข้อมูลทางการเริ่มต้น

- Japan MLIT: https://www.mlit.go.jp/jidosha/jidosha_fr7_000092.html
- Japan National Police Agency: https://www.npa.go.jp/bureau/traffic/menkyo/menkyo_nirinsha.html
- EU Regulation (EU) No 168/2013: https://eur-lex.europa.eu/eli/reg/2013/168/oj/eng
- UK Vehicle Certification Agency: https://www.vehicle-certification-agency.gov.uk/vehicle-type-approval/motorcycles/
- US NHTSA: https://www.nhtsa.gov/importing-vehicle/importation-and-certification-faqs
- Thailand DLT legal portal: https://legal.dlt.go.th/

ลิงก์เป็นจุดเริ่มต้นในการค้นคว้า ไม่ใช่ทะเบียนกฎหมายที่ครบถ้วน ต้องตรวจตัวบทฉบับรวม การแก้ไข วันที่มีผล และการใช้บังคับก่อนตัดสินใจ

## 8. ตารางให้คะแนน — เว้นว่างจนกว่าจะมีหลักฐานและน้ำหนักที่ Founder อนุมัติ

ให้คะแนน 1–5 เมื่อแนบหลักฐานแล้วเท่านั้น ระบุระดับความเชื่อมั่นแยกต่างหาก ข้อมูลที่ไม่ทราบให้คงเป็น TBD ไม่ใช่ศูนย์ Founder เป็นผู้อนุมัติน้ำหนักของเกณฑ์และความสำคัญเฉพาะตลาด

| เกณฑ์ | PT-1 | PT-2 | PT-3 | PT-4 | PT-5 | หลักฐานที่ต้องมี |
|---|---|---|---|---|---|---|
| พื้นที่ติดตั้ง/พื้นที่ Step-Through | TBD | TBD | TBD | TBD | TBD | แบบจัดวางและพื้นที่ติดตั้ง |
| น้ำหนักเพิ่ม/จุดศูนย์ถ่วง | TBD | TBD | TBD | TBD | TBD | รายการน้ำหนักและการจัดวาง |
| ประสิทธิภาพเชื้อเพลิง/พลังงาน | TBD | TBD | TBD | TBD | TBD | แบบจำลอง/ทดสอบตามวงจรใช้งาน |
| ความนุ่มนวลความเร็วต่ำ | TBD | TBD | TBD | TBD | TBD | เกณฑ์การขับขี่และการทดสอบควบคุม |
| ความทนทานด้านความร้อน | TBD | TBD | TBD | TBD | TBD | แบบจำลองและแผนทดสอบความร้อน |
| การซ่อมบำรุง/ค่าซ่อม | TBD | TBD | TBD | TBD | TBD | การเข้าถึงจุดซ่อมและต้นทุนตลอดอายุ |
| ความปลอดภัยไฟฟ้า/ไซเบอร์ | TBD | TBD | TBD | TBD | TBD | วิเคราะห์อันตรายและทบทวนสถาปัตยกรรม |
| ความเสี่ยงด้านประเภทรถตามกฎหมาย | TBD | TBD | TBD | TBD | TBD | การประเมินกฎหมายเฉพาะตลาด |
| ต้นทุนเชิงพาณิชย์/คุณค่าลูกค้า | TBD | TBD | TBD | TBD | TBD | ต้นทุนที่ตรวจสอบได้และหลักฐานลูกค้า |
| คุณสมบัติแหล่งกำเนิด/การควบคุมที่ไม่ใช่จีน | TBD | TBD | TBD | TBD | TBD | แหล่งกำเนิดชิ้นส่วน ผู้ขาย และโครงสร้างเจ้าของ |

ห้ามให้คะแนนช่วงความเร็ว กำลังมอเตอร์ หรือน้ำหนักจนกว่าจะมีหลักฐานเฉพาะทางเลือกและข้อจำกัดของตลาด และต้องวิเคราะห์ความไวของคะแนนหลัง Founder อนุมัติน้ำหนักแล้ว

## 9. การคำนวณและหลักฐานทางวิศวกรรมที่ต้องมี

ก่อนนำเสนอคำแนะนำการกำหนดค่ารถ ต้องจัดทำ:

- Block diagram เส้นทางกำลังกล/ไฟฟ้าและโหมดทำงาน
- เส้นโค้งแรงบิด/กำลังของเครื่องยนต์และมอเตอร์ แยกกำลังสูงสุดกับกำลังต่อเนื่อง
- การคำนวณกำลังตามกฎหมายของแต่ละตลาด พร้อมนิยามและวิธีวัดที่อ้างอิงได้
- การคำนวณพลังงานแบตเตอรี่ แรงดัน กระแส ขีดจำกัดความร้อน ระบบป้องกัน และการตอบสนองต่อความขัดข้อง
- งบประมาณน้ำหนัก จุดศูนย์ถ่วง น้ำหนักลงเพลา และน้ำหนักบรรทุกสำรอง
- กรณีแรงโครงสร้าง สมมติฐานความล้า ความสามารถช่วงล่าง/เบรก/ยาง และการวิเคราะห์เสถียรภาพ
- แบบจำลองอัตราสิ้นเปลืองและการใช้พลังงานบนวงจรใช้งานที่กำหนดชัดเจน
- แผนตรวจสอบมลพิษ การระเหยของเชื้อเพลิง เสียง และข้อกำหนดความทนทาน
- วิเคราะห์อันตรายกรณีระบบช่วยขับขัดข้อง แรงบิดไม่พึงประสงค์ ระบบไฟฟ้าขัดข้อง แบตเตอรี่เสียหาย น้ำเข้า และการรบกวนสมาธิจาก HMI
- การซ่อมบำรุง อะไหล่ ความสามารถในการซ่อม และต้นทุนตลอดอายุ
- บันทึกแหล่งกำเนิดชิ้นส่วน สิทธิการใช้งานเชิงพาณิชย์ ใบอนุญาตซอฟต์แวร์ ไซเบอร์ และที่มาของห่วงโซ่อุปทาน

การจำลองและการคำนวณบนเอกสารต้องระบุว่าเป็นการจำลอง/การคำนวณ ไม่ใช่ผลทดสอบจริง

## 10. แผนงาน P0/P1/P2

| ลำดับ | งาน | ผลลัพธ์ | Gate/ผู้รับผิดชอบ |
|---|---|---|---|
| P0 | Founder เลือกตลาดแรกและตลาดสำรอง | บันทึกการตัดสินใจ A-01 | Founder |
| P0 | ผู้เชี่ยวชาญยืนยันประเภทรถและนิยามการวัดกำลัง/ความเร็ว | ตารางกฎหมายเฉพาะตลาด A-02/A-17 | ผู้เชี่ยวชาญ |
| P0 | Product Owner กำหนดภารกิจผู้ขับขี่/ผู้โดยสาร/สัมภาระ | ข้อกำหนดการใช้งานและสมมติฐานน้ำหนักที่อนุมัติ | Founder / Product Owner |
| P1 | วิศวกรรมจัดทำ Block Diagram และแบบจัดวาง PT-1 ถึง PT-5 | แบบสถาปัตยกรรมที่เปรียบเทียบกันได้ | Technology Leader |
| P1 | จัดทำแบบจำลองความไวด้านกำลังมอเตอร์ ความเร็ว และน้ำหนัก | การคำนวณซ้ำได้พร้อมสมมติฐาน | ผู้ตรวจสอบวิศวกรรม |
| P1 | จัดทำรายการน้ำหนักและต้นทุนรายชิ้นส่วน | งบประมาณน้ำหนักและกรอบต้นทุนเบื้องต้น | วิศวกรรม / Founder |
| P2 | ตรวจสอบอันตราย การซ่อมบำรุง และกฎหมาย | บันทึกการตรวจสอบและประเด็นที่ปิดแล้ว | ผู้เชี่ยวชาญ |
| P2 | เสนอทางเลือกพร้อมหลักฐานและความไม่แน่นอน | เอกสารประกอบการตัดสินใจ ไม่มีผู้ชนะอัตโนมัติ | Founder |
| P3 | จัดทำแผนตรวจสอบต้นแบบหลังได้รับอนุมัติเท่านั้น | ระเบียบวิธีทดสอบและเกณฑ์ปล่อยงาน ต้องอนุมัติแยกต่างหาก | ต้องได้รับอนุมัติจาก Founder |

## 11. เงื่อนไขหยุดการตัดสินใจ

ให้หยุดเมื่อยังไม่ชัดเจนเรื่องตลาด/ประเภทรถ วิธีวัดกำลังแตกต่างกันระหว่างประเทศ ระบุกำลังมอเตอร์โดยไม่แยกกำลังสูงสุดและต่อเนื่อง ปะปนนิยามน้ำหนักรถกับน้ำหนักบรรทุก เป้าหมายความเร็วไม่มีเหตุผลจากลูกค้าหรือภารกิจ การคำนวณด้านความปลอดภัยไม่มีผู้เชี่ยวชาญตรวจสอบ หรือชิ้นส่วน/ข้อมูล/เครื่องมือ/ผู้ขายไม่ผ่านนโยบาย PUI89 ด้านสิทธิใช้เชิงพาณิชย์ แหล่งที่มา ความปลอดภัย และการไม่ใช้แหล่งกำเนิด/การควบคุมจากจีน

## 12. สถานะการพัฒนาและธรรมาภิบาล PUI89

- ทิศทางผลิตภัณฑ์: **DOCUMENTED** — เครื่องยนต์เบนซินเป็นหลัก MHEV แบบไม่เสียบปลั๊ก และสกู๊ตเตอร์ Step-Through ที่เน้นผู้ขับขี่
- ทางเลือกสถาปัตยกรรม: **DOCUMENTED FOR STUDY** — ยังไม่เลือกโครงสร้างใด
- ช่วงกำลังมอเตอร์ ความเร็ว และน้ำหนัก: **PROPOSED STUDY SCENARIOS** — ยังไม่ใช่ข้อกำหนดที่อนุมัติ
- การจัดประเภทรถตามกฎหมาย: **NOT YET VERIFIED** สำหรับการกำหนดค่ารถจริงในทุกตลาด
- การคำนวณวิศวกรรม: **NOT YET COMPLETED**
- การจำลอง: **NOT YET VERIFIED**
- การบูรณาการฮาร์ดแวร์/ต้นแบบ: **NOT IMPLEMENTED**
- การทดสอบจริง/การตรวจสอบความถูกต้อง: **NOT PERFORMED**
- ผู้ขาย การจัดซื้อ การรับรอง และการผลิต: **NOT APPROVED**
- A-01 / A-02 / Gate A: **OPEN**
