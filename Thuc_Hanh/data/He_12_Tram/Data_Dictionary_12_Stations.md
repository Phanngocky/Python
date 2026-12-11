# TỪ ĐIỂN DỮ LIỆU CHUẨN – HỆ THỐNG 12 TRẠM GIÁM SÁT ĐỘ ẨM ĐẤT VÀ ĐIỀU KHIỂN MÁY BƠM TƯỚI

> **Phạm vi áp dụng:** Bộ dữ liệu mô phỏng dùng xuyên suốt cho các bài tập thực hành từ Buổi 01 đến Buổi 12 của học phần *Python và Ứng dụng* (khối ngành Điện – Điện tử).

---

## 1. Tổng quan hệ thống kỹ thuật

- **Quy mô mạng lưới:** 12 trạm (`S01`–`S12`) bố trí theo lưới hình chữ nhật **4 cột × 3 hàng** (`X = 10, 20, 30, 40 m`; `Y = 10, 20, 30 m`). Không sử dụng tên thành phố, quận/huyện hay địa danh thực tế.
- **Kiến trúc mỗi trạm:** gồm 4 khối chức năng: (1) Khối cảm biến đo nhiệt độ môi trường (`°C`) và độ ẩm đất (`%`); (2) Khối xử lý và điều khiển tạo lệnh `Pump_Command`; (3) Khối công suất đóng/ngắt nguồn DC 12 V; (4) Khối giám sát điện đo điện áp và dòng điện tại đầu vào máy bơm.
- **Thiết bị công suất:** Mỗi trạm quản lý **01 máy bơm DC 12 V riêng** (`P01`–`P12`). Thông số mô phỏng giả định: điện áp định mức `12.0 V`, dòng điện định mức `1.5 A` (dùng làm thông số mô hình cho bài tập).
- **Chu kỳ lấy mẫu:** `1 giờ/mẫu`, trong `24 giờ` (`2026-01-01 00:00:00` → `2026-01-01 23:00:00`), tổng cộng **288 bản ghi chuẩn** (`12 trạm × 24 giờ`).

---

## 2. Nguyên tắc điều khiển vùng trễ và quy ước đo điện

### 2.1. Điều khiển máy bơm có vùng trễ (Hysteresis) theo độ ẩm đất
- `SoilMoisture_pct <= 30.0%` → `Pump_Command = ON` (bật máy bơm tưới).
- `SoilMoisture_pct >= 40.0%` → `Pump_Command = OFF` (tắt máy bơm).
- `30.0% < SoilMoisture_pct < 40.0%` → **giữ nguyên trạng thái điều khiển ở thời điểm trước đó** để tránh đóng/ngắt liên tục quanh một ngưỡng.

### 2.2. Quy ước đo điện tại đầu vào máy bơm (sau khối đóng/ngắt công suất)
- Khi `Pump_Command = ON` (bình thường): `Pump_Voltage_V` trong khoảng `11.4 – 12.6 V`, `Pump_Current_A` trong khoảng `1.20 – 1.80 A`.
- Khi `Pump_Command = OFF` (bình thường): `Pump_Voltage_V = 0.00 V` và `Pump_Current_A = 0.00 A`.
- **Phân biệt hai loại điện áp:** `Pump_Voltage_V` (nguồn cấp máy bơm `0 V` hoặc xấp xỉ `12 V`) hoàn toàn tách biệt với `Sensor_Output_V` (điện áp ngõ ra cảm biến nối vào ADC 12 bit `0 – 3.3 V` trong tệp riêng `adc_measurements.csv`).

### 2.3. Các đại lượng dẫn xuất (tính bằng chương trình, không lưu sẵn)
- **Công suất điện tức thời của máy bơm DC:** `P = U × I` (đơn vị `W`).
- **Tỷ số dòng điện so với định mức:** `K_I = I / I_rated` (với `I_rated = 1.5 A`).
- **Lưu ý về điện năng:** Không tính điện năng tiêu thụ (`Wh`) trực tiếp từ một mẫu đo tức thời mỗi giờ nếu đề bài không cung cấp thời gian chạy thực tế của máy bơm.

---

## 3. Danh mục 5 tệp dữ liệu trong `Thuc_Hanh/data/He_12_Tram/`

### 3.1. `stations.csv` (12 dòng × 6 cột)
Lưu thông tin tĩnh của 12 trạm và 12 máy bơm tương ứng:
- `Station_ID` (`str`): Mã trạm `S01`–`S12`.
- `X_m`, `Y_m` (`float/int`): Tọa độ vị trí trạm (`m`).
- `Pump_ID` (`str`): Mã máy bơm riêng `P01`–`P12`.
- `Pump_RatedVoltage_V` (`float`): Điện áp định mức máy bơm (`12.0 V`).
- `Pump_RatedCurrent_A` (`float`): Dòng điện định mức giả định (`1.5 A`).

### 3.2. `measurements.csv` (288 dòng chuẩn × 8 cột)
Dữ liệu đo sạch, đầy đủ, tuân thủ nghiêm ngặt quy tắc vùng trễ `30% / 40%` và quy ước đo điện:
- `Sample_ID` (`int`): Mã mẫu duy nhất `1..288`.
- `Timestamp` (`str`): Thời điểm đo `YYYY-MM-DD HH:MM:SS`.
- `Station_ID` (`str`): Mã trạm `S01`–`S12`.
- `Temperature_C` (`float`): Nhiệt độ môi trường (`°C`).
- `SoilMoisture_pct` (`float`): Độ ẩm đất (`%`).
- `Pump_Command` (`str`): Lệnh điều khiển máy bơm (`ON` / `OFF`).
- `Pump_Voltage_V` (`float`): Điện áp đo tại đầu vào máy bơm (`V`).
- `Pump_Current_A` (`float`): Dòng điện tiêu thụ của máy bơm (`A`).

Thống kê nhanh của tập `measurements.csv`: `61` mẫu `ON`, `227` mẫu `OFF` (trong vùng trễ `30–40%` có `41` mẫu giữ `ON` và `173` mẫu giữ `OFF`).

### 3.3. `measurements_missing.csv` (290 dòng × 8 cột)
Bản sao có chủ đích chứa các lỗi kỹ thuật và dữ liệu thiếu (dùng cho Buổi 05, 09, 11, 12; không ghi đè `measurements.csv`):
- **Giá trị thiếu (`NaN` / ô trống – 13 ô):** `Temperature_C` tại `Sample_ID` `[15, 68, 140, 210]`; `SoilMoisture_pct` tại `[29, 95, 175, 250]`; `Pump_Voltage_V` tại `[42, 128, 225]`; `Pump_Current_A` tại `[55, 190]`.
- **Giá trị ngoài miền vật lý (3 dòng):** `Sample_ID = 80` (`Temperature_C = 99.50 °C`), `Sample_ID = 152` (`SoilMoisture_pct = -5.00%`), `Sample_ID = 235` (`SoilMoisture_pct = 115.00%`).
- **Bất đồng bộ lệnh điều khiển và thông số điện (7 dòng):**
  - Lệnh `ON` nhưng `Pump_Current_A = 0.00 A` (nghi đứt mạch / bơm không chạy): `Sample_ID = 10, 75`.
  - Lệnh `ON` nhưng sụt áp (`< 11.4 V`): `Sample_ID = 30` (`8.40 V`), `Sample_ID = 123` (`9.10 V`).
  - Lệnh `ON` nhưng quá dòng (`> 1.80 A`, nghi kẹt cánh bơm): `Sample_ID = 62` (`2.45 A`), `Sample_ID = 138` (`2.60 A`).
  - Lệnh `OFF` nhưng vẫn có điện (`12.10 V`, `1.48 A`, nghi dính tiếp điểm rơ-le): `Sample_ID = 26`.
- **Mã trạm không hợp lệ (2 dòng):** `Sample_ID = 289, 290` có `Station_ID = S99` (không tồn tại trong `stations.csv`).

### 3.4. `adc_measurements.csv` (288 dòng × 5 cột)
Tệp riêng mô phỏng dữ liệu thu thập từ bộ ADC 12 bit (`0–4095`, `V_ref = 3.3 V`) của cảm biến độ ẩm đất:
- `Sample_ID`, `Timestamp`, `Station_ID`
- `ADC_Value` (`int`): Giá trị số nguyên `0–4095`.
- `Sensor_Output_V` (`float`): Điện áp ngõ ra cảm biến tính theo `ADC_Value / 4095 × 3.3` (`V`).

### 3.5. `station_graph.csv` (21 cạnh × 3 cột)
Đồ thị vô hướng trọng số không âm biểu diễn khoảng cách Euclide (`Distance_m`, đơn vị `m`) giữa các trạm kề nhau trên lưới 4 × 3, phục vụ bài mở rộng thuật toán **Dijkstra** tìm đường đi ngắn nhất giữa hai trạm (ví dụ `S01 → S06 → S07 → S12 = 38.28 m`).
