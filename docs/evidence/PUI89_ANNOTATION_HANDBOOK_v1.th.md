## วัตถุประสงค์และขอบเขตหลักฐาน
ติดป้ายอันตรายบนถนนจากมุมมองผู้ขับขี่สำหรับสกูตเตอร์ step-through แบบ mild hybrid เอกสารนี้เป็น SPECIFIED ยังไม่มีข้อมูลจากกล้องที่ติดตั้งบนสกูตเตอร์หรือผลทดสอบถนน

## งานหลัก
- `road_hazard`: pothole, debris, standing_water, flooded_road, slippery_surface, road_edge, unknown
- `road_surface`: dry, wet, standing_water, flooded, gravel, damaged, unknown
- บันทึกชนิดรถและตำแหน่งกล้องแยกกัน: scooter, motorcycle, car, bicycle, pedestrian-held, unknown

## Metadata และกฎ
บันทึกรุ่นรถถ้าทราบ, camera mount/position/angle, helmet หรือ vehicle mount, route/session, road surface, weather/rain/visibility, timestamp, sensor origin และ speed/IMU เฉพาะเมื่อ calibrate และมีสิทธิ์ ห้ามใช้ car dashcam เป็น rider POV ของ scooter ห้ามอนุมานสถานะ mild-hybrid จากวิดีโอรถจักรยานยนต์ทั่วไป ความลึกน้ำต้องวัดจริง แยก ride/route/video session ทั้งชุดไว้ใน split เดียว

## QC และความปลอดภัย
ตรวจมุมกล้อง การสั่น/เบลอ ฝน แสงสะท้อน ความต่อเนื่อง privacy ภาพซ้ำและ route leakage การแจ้งเตือนต้องไม่รบกวน ผู้ขับขี่ควบคุมพวงมาลัย/คันเร่ง/เบรกเอง และห้ามระบุว่าน้ำที่ไม่ทราบความลึกปลอดภัย