# TỪ ĐIỂN DỮ LIỆU CHUẨN – MẠNG LƯỚI 12 TRẠM CẢM BIẾN (BUỔI 8–12)

## 1. Bối cảnh kỹ thuật thống nhất
- Hệ thống giám sát gồm **12 trạm cảm biến** (`S01`–`S12`) bố trí theo lưới chữ nhật kích thước $300\text{ m} \times 200\text{ m}$, chia làm 3 phân khu kỹ thuật: `Zone_A` (khu nguồn và biến áp), `Zone_B` (khu bo mạch và tủ điều khiển), `Zone_C` (khu hành lang và làm mát).
- Không sử dụng tên thành phố hoặc quận/huyện có thật.
- Chuẩn ADC thống nhất: **ADC 12 bit**, miền hợp lệ `[0, 4095]`, $V_{\text{ref}} = 3{,}3\text{ V}$, công thức chuyển đổi $V = \frac{\text{ADC}}{4095} \times 3{,}3$.

## 2. Cấu trúc các tệp dữ liệu chuẩn

### 2.1. `stations.csv` (12 bản ghi)
| Cột | Kiểu dữ liệu | Đơn vị | Mô tả |
|---|---|---|---|
| `Sensor_ID` | `str` | — | Mã trạm duy nhất (`S01`–`S12`) |
| `X` | `float` | `m` | Tọa độ trục ngang ($0\text{–}300\text{ m}$) |
| `Y` | `float` | `m` | Tọa độ trục dọc ($0\text{–}200\text{ m}$) |
| `Area` | `str` | — | Phân khu (`Zone_A`, `Zone_B`, `Zone_C`) |

### 2.2. `measurements.csv` (578 bản ghi = 576 chuẩn + 2 `S99` không khớp)
| Cột | Kiểu dữ liệu | Đơn vị | Miền hợp lệ / Quy ước |
|---|---|---|---|
| `Sample` | `int` | — | Số thứ tự bản ghi ($1\text{–}578$) |
| `Sensor_ID` | `str` | — | Mã trạm đo (`S01`–`S12`; có 2 bản ghi `S99` không khớp để kiểm thử `merge()`) |
| `Timestamp` | `str` / `datetime` | — | Thời điểm đo cách nhau 1 giờ (`2026-03-01 00:00` → `2026-03-02 23:00`, 48 thời điểm/trạm) |
| `Temperature_C` | `float` | `°C` | Nhiệt độ đo (ngưỡng cảnh báo $> 32{,}0\text{ °C}$) |
| `Voltage_V` | `float` | `V` | Điện áp nguồn đo ($V_{\text{ref}} = 3{,}3\text{ V}$) |
| `Humidity_Percent` | `float` | `%` | Độ ẩm tương đối ($0\text{–}100\%$) |
| `ADC` | `int` | `bit` | Giá trị lượng tử 12 bit hợp lệ `[0, 4095]` |

### 2.3. `station_graph.csv` (23 cạnh vô hướng)
| Cột | Kiểu dữ liệu | Đơn vị | Mô tả |
|---|---|---|---|
| `Source` | `str` | — | Trạm đầu tuyến (`S01`–`S12`) |
| `Target` | `str` | — | Trạm cuối tuyến (`S01`–`S12`) |
| `Distance_m` | `int` | `m` | Chiều dài hành lang kỹ thuật không âm ($> 0$) |

## 3. Bảng các mẫu đặc biệt được thiết kế có chủ đích (phục vụ kiểm thử đáp án)

| Nhóm khiếm khuyết / sự kiện | Số lượng | Vị trí cụ thể (chỉ số hàng 0-based / `Sample`) | Quy tắc xử lý bắt buộc |
|---|---:|---|---|
| Thiếu `Temperature_C` (`NaN`) | 6 | `Sample` 16, 71, 161, 261, 391, 511 | Phát hiện bằng `isna()`, không tự ý `fillna(0)`; lọc `dropna(subset=["Temperature_C"])` khi tính thống kê nhiệt độ |
| Thiếu `Voltage_V` (`NaN`) | 4 | `Sample` 41, 211, 341, 471 | Không xóa hàng khi đang phân tích nhiệt độ; chỉ lọc đúng cột khi tính thống kê điện áp |
| `ADC` ngoài miền `[0, 4095]` | 3 | `Sample` 26 (`-15`), `Sample` 196 (`4250`), `Sample` 411 (`5000`) | Đánh dấu không hợp lệ kỹ thuật, báo cáo vị trí |
| Nhiệt độ vượt ngưỡng cảnh báo ($> 32{,}0\text{ °C}$) | 64 | Rải ở khung giờ cao điểm (chủ yếu `Zone_A`) | Giữ nguyên dữ liệu gốc, gắn cờ cảnh báo |
| Bất thường thống kê (tăng đột biến) | 3 | `Sample` 19 (`S01`: `41.50 °C`), `Sample` 115 (`S03`: `40.80 °C`), `Sample` 271 (`S06`: `42.00 °C`) | Gắn cờ bằng tiêu chí $|x_i - \mu| > 2\sigma$ để kiểm tra thực địa, **không tự động xóa** |
| Mã trạm không khớp `stations.csv` | 2 | `Sample` 577, 578 (`Sensor_ID = S99`) | Phát hiện bằng `pd.merge(..., how="left", indicator=True)` và báo cáo riêng |
