# PUI89 AI STEP-THROUGH SCOOTER — บทความวิจัยที่ 2
## ทะเบียนตรวจสอบโมเดลและชุดข้อมูลก่อนจัดหา (Model & Dataset Acquisition Register)
**ชื่อเรื่องวิจัย:** *Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers*  
**เวอร์ชันทะเบียน:** 1.0 — 4 ธันวาคม 2026  
**Repository:** `Pui89/AI-Step-Through-Scooter`  
**ช่วงเวลาวิจัย:** 2027–2028  
**นโยบาย:** Commercial-Use-Only; ไม่ใช้โมเดล เครื่องมือ ชุดข้อมูล คลาวด์ ฮาร์ดแวร์ หรือผู้จัดหาที่มีต้นกำเนิดหรือการควบคุมจากประเทศจีน  
**สถานะรวม:** ทะเบียนคัดกรอง — ยังไม่มีทรัพยากรใดได้รับอนุมัติให้ใช้งานจริง

> เอกสารนี้บันทึกผู้สมัครและหลักฐานที่ยังขาด การมี Repository สาธารณะ ใบอนุญาตซอฟต์แวร์ที่อนุญาตอย่างกว้างขวาง การดาวน์โหลดฟรี หรือใบอนุญาตโมเดลที่อนุญาตเชิงพาณิชย์ ไม่ได้หมายความว่าน้ำหนักโมเดล ข้อมูลฝึก Dependencies แหล่งกำเนิด หรือการใช้งานต่อเนื่องผ่านเกณฑ์โดยอัตโนมัติ ห้ามดาวน์โหลด ติดตั้ง รัน ฝึก ผสานระบบ แจกจ่าย ซื้อ หรือ Deploy จนกว่าการตรวจสอบครบถ้วนจะมีผล PASS

## 1. ความหมายของสถานะ

| สถานะ | ความหมาย |
|---|---|
| SCREENING | พบผู้สมัครแล้ว แต่ตรวจสอบยังไม่ครบ |
| CONDITIONAL | มีหลักฐานเบื้องต้นบางส่วน แต่ยังมีเงื่อนไขที่ต้องตรวจสอบ |
| HOLD | ห้ามดาวน์โหลดหรือใช้งาน เนื่องจากยังขาดหลักฐานหรือมีเงื่อนไขที่ยังไม่ผ่าน |
| REJECT | ไม่ผ่านข้อกำหนด PUI89 เช่น จำกัดเฉพาะ Non-commercial |
| APPROVED FOR CONTROLLED EVALUATION | ผ่านการตรวจสอบสิทธิ์ แหล่งกำเนิด และ Dependencies แล้ว อนุญาตเฉพาะการประเมินวิจัยที่กำหนด |
| APPROVED FOR PRODUCT USE | ผ่านการอนุมัติผลิตภัณฑ์ ความปลอดภัย ความมั่นคงปลอดภัย ฮาร์ดแวร์ และการตรวจสอบความถูกต้องแยกต่างหาก |

**ผลการตัดสินปัจจุบัน:** ยังไม่มี Checkpoint โมเดล ชุดข้อมูล แพ็กเกจ Simulator หรือ Third-party Dependency ใดได้รับอนุมัติให้ใช้งานจริง ใบอนุญาต Source Code ที่ระบุด้านล่างเป็นเพียงหลักฐานเบื้องต้น ไม่ใช่การอนุมัติครบวงจร

## 2. สถาปัตยกรรมวิจัยและลำดับความสำคัญ

งานวิจัยไม่ควรพึ่งพา Generative Model ขนาดใหญ่เพียงตัวเดียว ผลงานหลักควรเป็น Hybrid Dynamics Model ที่มีเงื่อนไขตามการกระทำ ออกแบบเฉพาะรถสองล้อ และประเมินผลซ้ำได้

| ลำดับ | องค์ประกอบ | หน้าที่ | วิธีจัดหา/พัฒนา |
|---|---|---|---|
| P0 | Original Two-Wheeler Physics Model | แบบจำลองการเปลี่ยนสถานะและข้อจำกัดที่อธิบายด้วยฟิสิกส์ได้ | พัฒนาและจัดทำเอกสารเอง พารามิเตอร์ต้องมีหลักฐาน |
| P0 | GRU + MLP | โมเดลพยากรณ์ตามเวลาและผสานข้อมูลหลายรูปแบบที่มี Action Conditioning | พัฒนาจากต้นทางด้วย Framework ที่ผ่านการตรวจสอบ |
| P0 | Uncertainty Estimation | Deep Ensembles, Calibration และ Abstention | พัฒนาและประเมินผลเอง |
| P1 | DINOv2 รุ่นมาตรฐาน | ตัวเข้ารหัสคุณลักษณะภาพถนน RGB ซึ่งเป็นทางเลือก | พิจารณาเฉพาะ Checkpoint รุ่นมาตรฐานและตรวจสอบสิทธิ์/แหล่งกำเนิด |
| P1 | TD-MPC2 | โมเดลเปรียบเทียบด้าน World Model/Method | โค้ดอาจเป็น MIT แต่ต้องตรวจ Checkpoint และ Dependencies ทุกตัวแยกกัน |
| P2 | NVIDIA Cosmos Predict2 2B Action-Conditioned | โมเดลเปรียบเทียบการสร้างภาพอนาคต ไม่ใช่ตัวพยากรณ์สถานะรถหลัก | ตรวจสอบการเข้าถึง ใบอนุญาต แหล่งข้อมูลฝึก และความเหมาะสมกับโดเมน |
| P2 | ResNet-18/50 | โมเดลภาพพื้นฐานขนาดเบา | เปรียบเทียบกับโมเดลที่ฝึกเองหรือ Weight ที่ได้รับอนุมัติ |

**ลำดับพัฒนาแรกที่แนะนำ:** Physics-only baseline → GRU ที่ไม่มี Action Conditioning → GRU ที่มี Action Conditioning → Hybrid Physics + GRU → Hybrid ที่มี Action Conditioning → Uncertainty Calibration และ Abstention ควรให้โมเดลสร้างภาพอนาคตเป็นทางเลือก จนกว่าจะพิสูจน์ว่ามีคุณค่ามากกว่า Baseline ที่ง่ายและประหยัดกว่า

## 3. ทะเบียนผู้สมัครโมเดลและซอฟต์แวร์

| ID | ผู้สมัคร | แหล่งข้อมูล/หลักฐาน | หลักฐานใบอนุญาต | ผลตรวจ PUI89 | สถานะ |
|---|---|---|---|---|---|
| M-001 | GRU / MLP ที่ PUI89 พัฒนาเอง | จะสร้าง Implementation สำหรับงานนี้ | ไม่มี Pretrained Weights จากบุคคลที่สาม แต่ต้องตรวจ Framework และ Dependencies | เป็นแนวทางที่ควบคุมและปรับให้เหมาะกับสกู๊ตเตอร์ได้ กำหนด Data Schema, Action Vector, หน่วย และการฝึกซ้ำได้ก่อน | SCREENING — แนวทางพัฒนาที่แนะนำ |
| M-002 | Physics-Based Two-Wheeler Dynamics | สมการ พารามิเตอร์ และ Implementation ที่ PUI89 จัดทำ | พัฒนาเอง แต่ต้องตรวจ Numerical Libraries แยกต่างหาก | เป็นองค์ประกอบหลักของ Hybrid Model ห้ามเดาค่ามวล ระยะฐานล้อ จุดศูนย์ถ่วง ยาง พวงมาลัย หรือโมเมนต์ความเฉื่อย หากไม่ทราบให้ระบุ TBD และทำ Sensitivity Analysis | SCREENING — แนวทางพัฒนาที่แนะนำ |
| M-003 | DINOv2 รุ่นมาตรฐาน | https://github.com/facebookresearch/dinov2 และ https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md | Repository ทางการระบุว่าโค้ดและ Weight ของ DINOv2 รุ่นมาตรฐานใช้ Apache 2.0 แต่ไม่ครอบคลุม Cell-DINO หรือ XRay-DINO ซึ่งเป็นรุ่นแยก | พิจารณาเฉพาะรหัสโมเดล DINOv2 มาตรฐาน ตรวจ Checkpoint, Checksum, Model Card, แหล่งข้อมูลฝึก Dependencies และข้อกำหนดประเทศต้นกำเนิดให้ครบ ห้ามใช้ Cell-DINO และ XRay-DINO ที่มีเงื่อนไข Non-commercial | CONDITIONAL — ห้ามดาวน์โหลด/ใช้งาน |
| M-004 | TD-MPC2 | https://github.com/nicklashansen/tdmpc2 | Repository ระบุ MIT และแจ้งว่า Third-party Code มีใบอนุญาตแยก | ใบอนุญาต Repository ไม่ได้อนุมัติ Checkpoint ชุดข้อมูลฝึก Environment Package หรือ Dependencies โดยอัตโนมัติ ต้องพิสูจน์ความเหมาะสมกับพลวัตของรถสองล้อ | CONDITIONAL — ตรวจโค้ดเท่านั้น |
| M-005 | NVIDIA Cosmos Predict2 2B Action-Conditioned Sample | https://huggingface.co/nvidia/Cosmos-Predict2-2B-Sample-Action-Conditioned | Model Card ระบุ NVIDIA Open Model License และอนุญาตการใช้เชิงพาณิชย์ภายใต้เงื่อนไข | ต้องแชร์ข้อมูลติดต่อเพื่อขอเข้าถึง มีข้อกำหนดการให้เครดิตเมื่อแจกจ่าย และข้อความ “Built on NVIDIA Cosmos” ในกรณีผลิตภัณฑ์/บริการ/เอกสารที่ระบุ ตรวจ Checkpoint, License Version, แหล่งข้อมูลฝึก นโยบายแหล่งกำเนิด การเข้าถึง/ความเป็นส่วนตัว Dependencies ต้นทุน Compute และความแตกต่างของโดเมนรถสองล้อ โมเดลนี้สร้างเฟรมวิดีโออนาคตจากภาพเริ่มต้นและชุด Action ไม่ใช่โมเดลพยากรณ์สถานะสกู๊ตเตอร์ที่ผ่านการสอบเทียบโดยอัตโนมัติ | HOLD — ใช้เป็นโมเดลภาพเปรียบเทียบได้ในอนาคตเท่านั้น |
| M-006 | ResNet-18 / ResNet-50 ผ่าน torchvision | https://github.com/pytorch/vision | Source Repository ใช้ BSD-3-Clause | ตรวจ Weight Metadata, สิทธิ์และแหล่งกำเนิด Dataset ที่ใช้ฝึก Dependencies และต้นทุนบนอุปกรณ์จริง ใบอนุญาตโค้ดไม่ใช่การอนุมัติ Weight หรือ Dataset ทุกตัว | CONDITIONAL — ผู้สมัคร Baseline |
| M-007 | Deep Ensembles | Implementation สำหรับประเมินผลที่ PUI89 พัฒนา | เป็นวิธีการ ไม่ใช่ Pretrained Model แต่ต้องตรวจ Dependencies | ฝึกโมเดลหลายชุดโดยแยกการเริ่มต้น รายงานจำนวนโมเดล Seed, Calibration และต้นทุน Compute | SCREENING — วิธีที่แนะนำ |
| M-008 | Conformal Prediction | Implementation สำหรับประเมินผลที่ PUI89 พัฒนา | เป็นวิธีการ ไม่ใช่ Pretrained Model แต่ต้องตรวจ Dependencies | แยก Calibration Set จาก Train/Test และรายงาน Coverage กับ Interval Width ภายใต้ Distribution Shift | SCREENING — วิธีที่แนะนำ |
| M-009 | LSTM / TCN / Transformer Encoder | Implementation ของ PUI89 ผ่าน Framework ที่ได้รับอนุมัติ | ต้องตรวจ Framework และ Dependencies | เป็นโมเดลเปรียบเทียบเสริม ไม่จำเป็นต้องติดตั้งทั้งหมด เปรียบเทียบด้วยการแบ่งข้อมูลและ Compute Budget เดียวกัน | SCREENING — ทางเลือก |

### การแก้ไขความเข้าใจเรื่องใบอนุญาตที่สำคัญ

DINOv2 ต้องตรวจสอบแยกตามรุ่น Repository ทางการระบุว่าโค้ดและ Weight ของ DINOv2 รุ่นมาตรฐานใช้ Apache 2.0 แต่ Cell-DINO และ XRay-DINO แยกออกไปและมีเงื่อนไข Non-commercial Research จึงห้ามถือว่าทุกรุ่นภายใน Repository เดียวกันมีใบอนุญาตเหมือนกัน

ใบอนุญาต MIT ของ TD-MPC2 ไม่ได้ครอบคลุมชุดข้อมูล Checkpoint, Simulator หรือ Dependencies ทุกตัว

Model Card ของ Cosmos Predict2 ระบุการใช้เชิงพาณิชย์ภายใต้ NVIDIA Open Model License แต่สถานะ PUI89 ยังคงเป็น HOLD จนกว่าจะตรวจสอบแหล่งกำเนิด การเข้าถึง Dependencies และความเหมาะสมครบถ้วน

## 4. ทะเบียนชุดข้อมูลและแนวทางสร้างข้อมูล

ขณะนี้ยังไม่มีชุดข้อมูลภายนอกได้รับอนุมัติ ควรเริ่มจาก Data Specification และแผนเก็บข้อมูลต้นฉบับที่ได้รับอนุญาต ห้ามดาวน์โหลด Dataset ที่เป็นผู้สมัครก่อนตรวจสอบเงื่อนไขและแหล่งกำเนิดที่แน่นอน

| ID | แหล่งชุดข้อมูล/แนวทาง | วัตถุประสงค์ | หลักฐานที่ต้องมี | สถานะ |
|---|---|---|---|---|
| D-001 | ภาพบันทึกมุมมองผู้ขับขี่/สกู๊ตเตอร์ที่ PUI89 เก็บเอง | การประเมินโลกจริงหลัก ได้แก่ RGB, IMU ที่มีเวลา และสัญญาณรถแบบ Read-only ที่ได้รับอนุญาต | หนังสืออนุญาตบันทึกภาพ/ผู้เข้าร่วม สิทธิ์เชิงพาณิชย์ ประกาศความเป็นส่วนตัว แผน Consent/Retention การซิงโครไนซ์กล้อง/IMU การสอบเทียบเซนเซอร์ การแบ่ง Route/Session วิธี Label และมาตรการไม่ให้ผู้ขับขี่ใช้งานหน้าจอขณะขับขี่ | HOLD — ยังไม่ได้เก็บ/อนุมัติ |
| D-002 | ข้อมูลสังเคราะห์จาก Physics Simulator ที่ PUI89 พัฒนาเอง | ครอบคลุม Action/State ที่ควบคุมได้ ทดสอบสถานการณ์หายาก และทำ Ablation | Source Simulator ต้นฉบับ สมการและแหล่งที่มาพารามิเตอร์ Dependencies ที่อนุมัติ Scenario Manifest, Random Seed, Ground Truth และข้อจำกัด Simulation-to-Real | SCREENING — แนวทางเริ่มต้นที่แนะนำ |
| D-003 | Dataset สาธารณะด้าน Trajectory หรือ Video ของรถจักรยานยนต์/รถสองล้อ | เปรียบเทียบภายนอกและทดสอบการ Generalise | เจ้าของ Dataset ใบอนุญาตฉบับจริงที่อนุญาต Commercial Use สิทธิ์ผู้ให้ข้อมูล/ผู้ทำ Annotation แหล่งกำเนิดทางภูมิศาสตร์ สิทธิ์ความเป็นส่วนตัว และเงื่อนไขการเข้าถึง | HOLD — ยังไม่เลือก Dataset |
| D-004 | Dataset สาธารณะด้าน Road Scene / Road Surface | Pretraining หรือ Benchmark ภาพทางเลือก | Dataset Version ที่แน่นอน สิทธิ์ Commercial Use และ Derivative Rights สิทธิ์ภาพ/วิดีโอ/Annotation แหล่งกำเนิด ประเทศ และเงื่อนไขการเข้าถึง | HOLD — ยังไม่เลือก Dataset |
| D-005 | ข้อมูลจำลองสภาพอากาศและพื้นผิวถนน | ทดสอบความทนทานในสถานการณ์ควบคุม | ใบอนุญาต Simulator และ Asset ที่ผ่านการตรวจสอบ พารามิเตอร์ที่มีเหตุผลทางฟิสิกส์ และการแยกป้ายกำกับข้อมูลจำลองออกจากข้อมูลที่สังเกตจริง | SCREENING — หลังตรวจสอบ Simulator |

**กฎความถูกต้องของข้อมูล**
- บันทึก URL เจ้าของ Version ข้อความใบอนุญาต วันที่เข้าถึง แหล่งกำเนิดทางภูมิศาสตร์ วัตถุประสงค์ที่อนุญาต เงื่อนไขการแจกจ่ายซ้ำ และ SHA-256 ของทุกไฟล์ที่ได้มา
- จัดทำ Dataset Manifest เชื่อมโยงทุกตัวอย่างกับแหล่งข้อมูล Session หรือ Simulation Seed ป้ายกำกับ หลักฐานสิทธิ์ และประวัติการแปลงข้อมูล
- แบ่ง Train/Validation/Test ตามผู้ขับขี่ Session เส้นทาง หรือสภาพแวดล้อมตามความเหมาะสม ห้ามแบ่งเฟรมที่อยู่ติดกันจากคลิปเดียวกันกระจายไปทั้ง Train และ Test
- บันทึกช่องสัญญาณที่ขาดหาย Timestamp Drift สถานะ Calibration ความผิดปกติของ Sensor และป้ายกำกับที่ไม่แน่นอน ห้ามเติมหรือสร้าง Ground Truth โดยไม่ระบุ
- แยกผล Simulation ออกจากผลข้อมูลจริงเสมอ ผลจำลองไม่ใช่หลักฐานความปลอดภัยบนถนน
- ห้ามอนุมานความลึกน้ำ แรงเสียดทานยาง ระยะลุยน้ำปลอดภัย หรือเสถียรภาพรถ หากไม่มี Ground Truth ที่วัดได้อย่างอิสระ

## 5. หลักฐานใบอนุญาต แหล่งกำเนิด และเทคนิคที่ต้องตรวจสอบ

ต้องจัดทำ Evidence Packet สำหรับทรัพยากรและ Version ที่แน่นอนทุกรายการ

| Gate | หลักฐานที่ต้องมี | เงื่อนไขผ่าน |
|---|---|---|
| L1 — Identity | ชื่อ เจ้าของ/ผู้พัฒนา Version รหัส Model หรือ Dataset Release | ระบุตัวตนได้ชัดเจนและตรวจสอบย้อนกลับได้ |
| L2 — Code Licence | ข้อความใบอนุญาตฉบับเต็มและ Repository Revision | อนุญาต Commercial Use และเข้าใจภาระหน้าที่ |
| L3 — Weights/Assets Licence | เงื่อนไขของ Checkpoint หรือ Asset ที่แน่นอน | ระบุสิทธิ์ Commercial Use การแก้ไข และการแจกจ่ายอย่างชัดเจน |
| L4 — Dataset Rights | เงื่อนไข Dataset แหล่งข้อมูล และสิทธิ์ผู้ให้ข้อมูล/ผู้ทำ Annotation | อนุญาตการใช้เชิงพาณิชย์ การฝึก และการประเมินอย่างชัดเจน |
| L5 — Provenance/Origin | ผู้พัฒนา/ผู้ควบคุม สถาบันต้นทาง ภูมิศาสตร์ของข้อมูล และ Supply Chain เท่าที่เปิดเผย | ไม่มีแหล่งกำเนิด/ควบคุมจากจีนที่ PUI89 ห้าม หากยังไม่ทราบสาระสำคัญให้ HOLD |
| L6 — Dependencies | Lockfile/SBOM รายการใบอนุญาต Transitive และ Source URL | ไม่มี Dependency ที่ห้ามหรือขัดแย้ง และบันทึกภาระหน้าที่ครบ |
| L7 — Privacy and Safety | ข้อมูลส่วนบุคคล ภาพบุคคล สถานที่ Consent การเก็บรักษา และการทบทวนความปลอดภัย | ถูกต้องตามกฎหมายและนโยบาย PUI89 |
| L8 — Technical Suitability | Input/Output Contract, Compute, Memory, Latency, Reproducibility และ Domain Fit | ผ่าน Protocol วิจัยที่กำหนดไว้ล่วงหน้า |
| L9 — Cost and Access | ค่า Download, Storage, Compute, Account, API และ Maintenance | ไม่มี API/Subscription/Cloud GPU แบบเสียเงิน หรือการซื้อที่ไม่ได้อนุมัติ |
| L10 — Decision | ผู้ตรวจสอบ วันที่ ลิงก์หลักฐาน ข้อยกเว้น และขอบเขตการอนุมัติ | มีผล PASS อย่างชัดเจน ไม่มีการอนุมัติโดยนัย |

**ปฏิเสธทันที** หากเงื่อนไขที่แน่นอนห้ามใช้เชิงพาณิชย์ จำกัดเฉพาะ Non-commercial/Research-only หรือมีความกำกวมในวัตถุประสงค์ใช้งาน หากไม่สามารถยืนยันแหล่งกำเนิดหรือประเทศต้นทางได้เพียงพอตามกฎ PUI89 ให้ HOLD ห้ามสันนิษฐานว่าใช้ได้

## 6. แผนการทดลองวิจัยขั้นต่ำ

1. กำหนด State Vector และหน่วยของรถสองล้อ เช่น ตำแหน่ง/ระยะกระจัดบนระนาบ ความเร็วตามยาว/แนวขวาง ทิศทาง/อัตราการหมุน และการเอียงเฉพาะเมื่อวัดได้
2. กำหนด Action Input สัญญาณที่อาจใช้ ได้แก่ คันเร่ง เบรก และมุมแฮนด์ เฉพาะเมื่อมีการติดตั้งเครื่องมือวัดและซิงโครไนซ์อย่างถูกต้อง ห้ามสมมติว่ารถที่จำหน่ายจริงเปิดให้เข้าถึงข้อมูลหรือเขียนคำสั่งได้
3. สร้าง Physics-only Baseline โดยใช้พารามิเตอร์จากการวัดบนแพลตฟอร์มทดลองที่เลือก หรือระบุชัดว่าเป็นสมมติฐาน
4. ฝึก GRU Temporal Baseline ที่ไม่มี Action Conditioning
5. เพิ่ม Action Conditioning และเปรียบเทียบด้วย Data Split เดียวกัน
6. เพิ่ม Physics-Informed Component และประเมินทั้ง Prediction Error และ Physical Consistency
7. เพิ่ม Deep Ensembles และ Conformal Prediction รายงาน Calibration, Coverage, Interval Width และ Abstention เมื่อข้อมูลขาดหรือเป็น OOD
8. ประเมิน Position, Velocity, Heading และ Trajectory Error แยกตาม Prediction Horizon รวมทั้ง Latency, RAM, Energy และ Thermal บนอุปกรณ์ภายในที่มีอยู่
9. ทำ Ablation โดยตัดภาพ IMU/สัญญาณรถ Action Input Physics Constraint และ Uncertainty Layer ทีละองค์ประกอบ
10. แยกผล Simulation ข้อมูลบันทึกแบบ Offline และผลการทดลองทางกายภาพในอนาคตออกจากกันอย่างชัดเจน

**Baseline ขั้นต่ำ:** Physics-only; GRU ไม่มี Action; GRU มี Action; Physics + GRU ไม่มี Action; Physics + Action-Conditioned GRU ส่วน LSTM, TCN, Transformer, DINOv2, ResNet, TD-MPC2 และ Cosmos เป็นตัวเลือกเสริม ต้องพิสูจน์ความคุ้มค่าของความซับซ้อนเพิ่มเติม

## 7. แบบฟอร์มบันทึกหลักฐาน

เพิ่มหนึ่งแถวสำหรับทรัพยากรและ Version ที่แน่นอนทุกรายการ ห้ามเปลี่ยน Gate เป็น PASS จาก Search Snippet เพียงอย่างเดียว

| ช่องข้อมูล | รายการที่ต้องกรอก |
|---|---|
| Resource ID / Name | |
| Resource Type | Code / Weight / Dataset / Simulator / Image / Dependency |
| Exact Version / Revision / Checkpoint | |
| Owner / Developer / Controller | |
| Official Source URL | |
| Licence URL และข้อความใบอนุญาตที่เก็บสำเนา | |
| อนุญาต Commercial Use หรือไม่ | Yes / No / Unclear |
| อนุญาต Training / Fine-tuning หรือไม่ | Yes / No / Unclear / N/A |
| เงื่อนไข Redistribution / Derivative | |
| Dataset/Training-data Provenance | |
| Country/Source-origin Review | |
| Dependencies / SBOM | |
| Privacy / Consent Review | |
| SHA-256 | |
| Cost / Access Conditions | |
| ผล Gate L1–L10 | |
| Reviewer / Date | |
| Decision และขอบเขตการอนุมัติ | |

## 8. ผลตรวจสอบเบื้องต้นจากแหล่งข้อมูลทางการ

ผลต่อไปนี้เป็นการตรวจสอบแหล่งข้อมูลเบื้องต้น ไม่ใช่การอนุมัติ:

1. **DINOv2 รุ่นมาตรฐาน:** Repository และ Model Card ทางการระบุ Apache 2.0 สำหรับโค้ดและ Weight รุ่นมาตรฐาน ส่วน Cell-DINO และ XRay-DINO มีข้อจำกัด Non-commercial Research  
   - https://github.com/facebookresearch/dinov2  
   - https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md  
   - https://github.com/facebookresearch/dinov2/blob/main/LICENSE_CELL_DINO_MODELS  
   - https://github.com/facebookresearch/dinov2/blob/main/LICENSE_XRAY_DINO_MODEL
2. **TD-MPC2:** Repository ทางการระบุ MIT และแจ้งว่า Third-party Dependencies มีใบอนุญาตแยกต่างหาก  
   - https://github.com/nicklashansen/tdmpc2
3. **Cosmos Predict2 Action-Conditioned:** Model Card ทางการระบุว่า 2B Sample ใช้ภาพเริ่มต้นและ Action 12 รายการเพื่อทำนาย 12 เฟรมอนาคต และใช้ NVIDIA Open Model License โมเดลมีการจำกัดการเข้าถึงและมีเงื่อนไข เช่น การให้เครดิต/ข้อความ “Built on NVIDIA Cosmos” ในกรณีที่กำหนด  
   - https://huggingface.co/nvidia/Cosmos-Predict2-2B-Sample-Action-Conditioned
4. **torchvision:** Source Repository ทางการใช้ BSD-3-Clause แต่ต้องตรวจสอบ Pretrained Weight และแหล่งข้อมูลฝึกที่แน่นอนแยกต่างหาก  
   - https://github.com/pytorch/vision/blob/main/LICENSE

## 9. กฎห้ามดำเนินการและการอนุมัติ

- ห้ามดาวน์โหลด ติดตั้ง รัน ฝึก Fine-tune ผสานระบบ เผยแพร่ Weight ของบุคคลที่สาม หรือแจกจ่าย ขณะที่สถานะเป็น SCREENING, CONDITIONAL หรือ HOLD
- ห้ามใช้ Paid API, Subscription, Cloud GPU, ซื้อสินค้า หรือบริการที่ไม่ได้รับอนุมัติ
- ห้ามใช้ AI Model, Tool, Dataset, Cloud, Hardware หรือ Supplier ที่มีต้นกำเนิดหรือการควบคุมจากประเทศจีน
- ห้ามใช้ทรัพยากร Non-commercial, Research-only, Personal-use-only หรือมีสิทธิ์ไม่ชัดเจน
- ห้ามสมมติว่าใบอนุญาตโค้ดครอบคลุม Weight, Dataset, Image, Training Data หรือ Dependencies
- ห้ามอนุมัติทรัพยากรเพียงเพราะใช้ฟรี ได้รับความนิยม อยู่บน Hugging Face หรือเรียกว่า Open
- การอนุมัติผู้สมัครสำหรับงานวิจัยไม่เท่ากับการอนุมัติให้ผสานเข้าผลิตภัณฑ์หรือใช้งานที่มีผลต่อความปลอดภัย
- AI ของ PUI89 ให้ข้อมูลและคำแนะนำเท่านั้น ห้ามสั่งงานแฮนด์ คันเร่ง เบรก หรือระบบทรงตัว

## 10. งานถัดไปทันที

1. กำหนดขอบเขตผู้สมัครให้เริ่มจาก Physics + GRU/MLP + Uncertainty ที่พัฒนาเอง
2. กำหนด State/Action/Sensor Schema และ Data Dictionary ก่อนเก็บหรือจัดหาข้อมูล
3. จัดทำข้อกำหนด Original Simulator/Data Generation และตรวจสอบ Dependencies ของ Simulator ก่อนพัฒนา
4. ตรวจ DINOv2 Standard Checkpoint, TD-MPC2 Dependencies/Checkpoint, Cosmos Access/Licence/Provenance และ torchvision Weights แยกเป็นรายรายการ
5. ขออนุญาตและจัดทำ Protocol ที่ปลอดภัยและคุ้มครองความเป็นส่วนตัวก่อนบันทึกภาพมุมมองผู้ขับขี่
6. ปรับทะเบียนเมื่อมีหลักฐานจากแหล่งต้นทางเท่านั้น ห้ามเลื่อนสถานะผู้สมัครโดยอัตโนมัติ

**สถานะทะเบียน:** DOCUMENTED — มีเอกสารการคัดกรองและขั้นตอนตรวจสอบเท่านั้น  
**ยังไม่ผ่านการยืนยัน:** การอนุมัติ PUI89 ครบวงจรของทรัพยากรใด ๆ การดาวน์โหลดโมเดล การจัดหาชุดข้อมูล การฝึก การทดลอง การผสานเข้ากับสกู๊ตเตอร์ หรือการตรวจสอบผลิตภัณฑ์
