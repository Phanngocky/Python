# TỪ ĐIỂN DỮ LIỆU CHUẨN – HỆ THỐNG 12 TRẠM GIÁM SÁT ĐỘ ẨM ĐẤT VÀ ĐIỀU KHIỂN MÁY BƠM TƯỚI

> **Phạm vi áp dụng:** Bộ dữ liệu mô phỏng chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng, dùng xuyên suốt cho 12 buổi thực hành học phần *Python và Ứng dụng* (ngành Điện – Điện tử).

---

## 1. Tổng quan và các quy ước kỹ thuật khóa chặt

### 1.1. Phân biệt chu kỳ lấy mẫu và chu kỳ điều khiển
- **Chu kỳ lấy mẫu ghi nhận vào CSV:** `1 giờ/mẫu` (`2026-01-01 00:00:00` → `2026-01-01 23:00:00`, tổng **288 bản ghi** cho 12 trạm).
- **Chu kỳ điều khiển máy bơm:** Không mặc định là `1 giờ`. Trong thực tế bộ điều khiển có thể đọc cảm biến và cập nhật lệnh thường xuyên hơn; tệp CSV chỉ lưu bản ghi giám sát theo giờ.
- Khi bài tập yêu cầu mô phỏng lệnh điều khiển trên chuỗi theo giờ, đó là **mô hình rời rạc đơn giản hóa phục vụ học tập**, không phải thiết kế chu kỳ điều khiển thực tế.

### 1.2. Quy tắc điều khiển có vùng trễ (`Hysteresis`) và trạng thái khởi tạo
- `SoilMoisture_pct <= 30.0%` → chuyển lệnh sang `ON`.
- `SoilMoisture_pct >= 40.0%` → chuyển lệnh sang `OFF`.
- `30.0% < SoilMoisture_pct < 40.0%` → **giữ lệnh của mẫu trước đó**.
- **Trạng thái khởi tạo (mẫu đầu tiên `00:00`):** nếu độ ẩm đất `<= 30.0%` thì khởi tạo `ON`; nếu `> 30.0%` thì khởi tạo `OFF`.

### 1.3. Phân biệt 3 lớp thông tin và 4 khái niệm dòng điện
- **Ba lớp thông tin độc lập:** (1) Điều kiện môi trường (`SoilMoisture_pct`, `Temperature_C`), (2) Lệnh điều khiển (`Pump_Command`), (3) Giám sát điện tại đầu vào máy bơm sau khối đóng/ngắt (`Pump_Voltage_V`, `Pump_Current_A`). Không suy luận `Pump_Command = ON` chắc chắn đồng nghĩa máy bơm đang chạy bình thường; các sai lệch chỉ gọi là **dấu hiệu bất thường trong dữ liệu mô phỏng**, không kết luận chắc chắn nguyên nhân hỏng hóc.
- **Bốn khái niệm về dòng điện:**
  1. *Dòng điện định mức (`Pump_RatedCurrent_A = 1.5 A`):* thông số cấu hình **giả định mô phỏng** (chưa gắn với một mã máy bơm thương mại cụ thể).
  2. *Dòng điện đo (`Pump_Current_A`):* giá trị ghi nhận tại thời điểm lấy mẫu.
  3. *Khoảng mô phỏng bình thường (`1.20 – 1.80 A` khi `ON`, điện áp `11.4 – 12.6 V`; và `0.00 A, 0.00 V` khi `OFF`):* khoảng dùng để tạo dữ liệu mô phỏng, **không phải** giới hạn bảo vệ máy bơm thực tế.
  4. *Dòng điện bất thường:* các giá trị cố ý đưa vào `measurements_missing.csv` phục vụ bài tập kiểm tra.
- **Các đại lượng dẫn xuất (tính bằng chương trình):** Công suất tức thời DC `P = U × I` (`W`); tỷ số dòng `K_I = I / I_rated`. Không tính điện năng (`Wh`) từ mẫu đo tức thời mỗi giờ nếu đề bài không cung cấp thời gian chạy thực tế của máy bơm.

---

## 2. Danh mục 5 tệp dữ liệu trong `Thuc_Hanh/data/He_12_Tram/`

### 2.1. `stations.csv` (12 dòng × 6 cột)
- Cột: `Station_ID, X_m, Y_m, Pump_ID, Pump_RatedVoltage_V, Pump_RatedCurrent_A`.
- 12 mã trạm duy nhất `S01`–`S12` trên lưới `4 cột × 3 hàng` (`X = 10, 20, 30, 40 m`; `Y = 10, 20, 30 m`), 12 mã máy bơm riêng `P01`–`P12`, `12.0 V`, `1.5 A`.

### 2.2. `measurements.csv` (288 dòng chuẩn × 8 cột)
- Cột: `Sample_ID, Timestamp, Station_ID, Temperature_C, SoilMoisture_pct, Pump_Command, Pump_Voltage_V, Pump_Current_A`.
- Sắp xếp chuẩn theo **`(Timestamp, Station_ID)`**, không trùng cặp `(Timestamp, Station_ID)`, mỗi thời điểm đủ `12` trạm và mỗi trạm đủ `24` bản ghi.
- Thống kê nhanh: `61` mẫu `ON`, `227` mẫu `OFF` (trong vùng trễ `30–40%` có `41` mẫu giữ `ON` và `173` mẫu giữ `OFF`).

### 2.3. `measurements_missing.csv` (288 dòng × 8 cột – giữ nguyên số dòng để đối chiếu trực tiếp)
Danh sách lỗi cố ý (22 dòng có lỗi, các dòng còn lại sạch):
1. **Dữ liệu thiếu (ô trống `""` – 8 dòng):**
   - `Temperature_C`: `Sample_ID = [15, 140]`
   - `SoilMoisture_pct`: `Sample_ID = [29, 175]`
   - `Pump_Voltage_V`: `Sample_ID = [42, 225]`
   - `Pump_Current_A`: `Sample_ID = [55, 190]`
2. **Dữ liệu sai kiểu (chuỗi không chuyển được sang số – 2 dòng):**
   - `Sample_ID = 68` (`Temperature_C = "ERR"`), `Sample_ID = 210` (`SoilMoisture_pct = "N/A"`).
3. **Giá trị ngoài miền vật lý (3 dòng):**
   - `Sample_ID = 80` (`Temperature_C = 99.50 °C`), `Sample_ID = 152` (`SoilMoisture_pct = -5.00%`), `Sample_ID = 235` (`SoilMoisture_pct = 115.00%`).
4. **Mã trạm không tồn tại (`S99` – 2 dòng, thay thế trực tiếp vào 2 bản ghi chuẩn nên tổng vẫn là `288` dòng):**
   - `Sample_ID = 145` (thay thế trạm gốc `S01` lúc `2026-01-01 12:00:00`), `Sample_ID = 277` (thay thế trạm gốc `S01` lúc `2026-01-01 23:00:00`). (Do thay thế trực tiếp, trạm gốc `S01` còn `22` bản ghi hợp lệ khi đối chiếu (24 - 2 = 22)).
5. **Dấu hiệu bất đồng bộ giữa lệnh điều khiển và thông số điện (7 dòng):**
   - Lệnh `ON` nhưng `Pump_Current_A = 0.00 A`: `Sample_ID = [16, 92]`.
   - Lệnh `ON` nhưng điện áp thấp (`< 11.4 V`): `Sample_ID = 36` (`8.40 V`), `Sample_ID = 143` (`9.10 V`).
   - Lệnh `ON` nhưng dòng điện cao (`> 1.80 A`): `Sample_ID = 58` (`2.45 A`), `Sample_ID = 161` (`2.60 A`).
   - Lệnh `OFF` nhưng vẫn ghi nhận điện áp và dòng điện (`12.10 V`, `1.48 A`): `Sample_ID = 23`.

### 2.4. `adc_measurements.csv` (288 dòng × 5 cột)
- Cột: `Sample_ID, Timestamp, Station_ID, ADC_Value, Sensor_Output_V`.
- Sắp xếp đồng bộ theo `(Timestamp, Station_ID)`; ADC 12 bit (`0–4095`), `V_ref = 3.3 V`, tách biệt hoàn toàn với `Pump_Voltage_V` (`12 V`).

### 2.5. `station_graph.csv` (21 cạnh × 3 cột)
- Đồ thị vô hướng trọng số không âm (`Distance_m > 0`) phục vụ bài mở rộng Dijkstra tìm đường đi ngắn nhất giữa hai nút (`S01 -> S06 -> S07 -> S12 = 38.28 m`).
