# TỪ ĐIỂN DỮ LIỆU CHUẨN – HỆ THỐNG 12 TRẠM CẢM BIẾN (BUỔI 8–12)

## 1. Bối cảnh và quy ước thống nhất
- **Hệ thống:** 12 trạm cảm biến (`S01`–`S12`) bố trí theo lưới chữ nhật ($X \in \{10, 20, 30, 40\}$, $Y \in \{10, 20, 30\}$, đơn vị `m`). Không sử dụng tên thành phố hoặc quận/huyện có thật.
- **Quy mô chuẩn:** **12 trạm × 24 thời điểm đo (`00:00` → `23:00`) = 288 bản ghi**.
- **Bốn đại lượng đo chuẩn:** `Temperature_C` (`°C`), `Humidity_pct` (`%`), `Light_lux` (`lux`), `Voltage_V` (`V`).
- **Quy ước ADC 12 bit (Buổi 8–9):** miền hợp lệ `0–4095`, $V_{\text{ref}} = 3{,}3\text{ V}$, công thức $V = \frac{\text{ADC}}{4095} \times 3{,}3$.

## 2. Danh mục tệp dữ liệu chuẩn
1. **`stations.csv`** (12 dòng): `Station_ID`, `X`, `Y`.
2. **`measurements.csv`** (288 dòng chuẩn): `Sample_ID`, `Time`, `Station_ID`, `Temperature_C`, `Humidity_pct`, `Light_lux`, `Voltage_V`.
3. **`measurements_missing.csv`** (290 dòng cho `BT11.4` & `BT12.1`): gồm 288 bản ghi có **6 ô thiếu `Temperature_C`**, **4 ô thiếu `Voltage_V`** (chỉ số hàng 0-based cố định) và **2 bản ghi mã trạm `S99` không có trong `stations.csv`**.
4. **`station_graph.csv`** (21 cạnh vô hướng): `Source`, `Target`, `Distance_m` (khoảng cách Euclid tính từ tọa độ `X, Y` trong `stations.csv`, trọng số không âm phục vụ `BT12.5` mở rộng).
5. **`voltage_measurements.csv`** (36 dòng cho `HW11.1`): `Sample_ID`, `Time`, `Station_ID`, `Voltage_V`.
