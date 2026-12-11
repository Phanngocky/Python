# BUỔI 04: CHUỖI, LIST VÀ HÀM TRONG PYTHON

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 4 – Chuỗi và List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md) và [Chương 5 – Hàm và tổ chức chương trình](../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md)
- **Mục tiêu trọng tâm:** Thiết kế và tái sử dụng các hàm kỹ thuật độc lập (quy đổi ADC, tính công suất máy bơm, phân loại độ ẩm đất, tính thống kê danh sách) rồi ghép nối thành chương trình hoàn chỉnh xử lý dữ liệu của một trạm.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT4.1) – Hàm chuyển đổi ADC 12 bit sang điện áp cảm biến [20 phút]

Viết hàm `adc_to_voltage(adc_value, v_ref=3.3, bits=12)` nhận giá trị `adc_value` (số nguyên) và trả về điện áp ngõ ra cảm biến `Sensor_Output_V` (làm tròn 4 chữ số thập phân). Nếu `adc_value` nằm ngoài `[0, 2**bits - 1]`, hàm trả về `None`. Viết đoạn mã kiểm thử hàm với danh sách `[0, 1024, 2048, 4095, 5000]`. Nhật ký chạy mẫu:

<pre>
ADC =    0 -> 0.0000 V
ADC = 1024 -> 0.8252 V
ADC = 2048 -> 1.6504 V
ADC = 4095 -> 3.3000 V
ADC = 5000 -> Giá trị ADC không hợp lệ (None)
</pre>

> **Hàm / cú pháp gợi ý:** `def`, tham số mặc định, `return`, `None`, `round`

### Bài 2 (BT4.2) – Hàm tính công suất tức thời và tỷ số dòng máy bơm [25 phút]

Viết hàm `pump_power(voltage_v, current_a, rated_current=1.5)` trả về một `tuple` gồm 2 giá trị `(power_w, k_i)` với `power_w = round(voltage_v * current_a, 2)` và `k_i = round(current_a / rated_current, 3)`. Nếu `voltage_v < 0` hoặc `current_a < 0`, hàm trả về `(None, None)`. Kiểm thử hàm với 3 trường hợp: bơm tắt `(0.0, 0.0)`, bơm chạy chuẩn `(12.0, 1.50)` và bơm quá dòng `(11.9, 2.45)`. Nhật ký chạy mẫu:

<pre>
(0.0 V, 0.00 A)   -> P = 0.00 W, K_I = 0.000
(12.0 V, 1.50 A)  -> P = 18.00 W, K_I = 1.000
(11.9 V, 2.45 A)  -> P = 29.16 W, K_I = 1.633
</pre>

> **Hàm / cú pháp gợi ý:** `def`, `return (p, k_i)`, gán giải nén `p, ki = pump_power(...)`

### Bài 3 (BT4.3) – Hàm phân loại độ ẩm đất và cập nhật lệnh vùng trễ [30 phút]

Viết hai hàm:
1. `classify_soil_moisture(moisture_pct)`: trả về chuỗi `"DRY"` (`<= 30%`), `"HYSTERESIS"` (`30% < m < 40%`), `"WET"` (`>= 40%`), hoặc `"INVALID"` nếu ngoài `[0, 100]`.
2. `next_pump_command(moisture_pct, prev_command)`: áp dụng quy tắc vùng trễ `30% / 40%` trả về `"ON"` hoặc `"OFF"`.

Kiểm thử cả hai hàm trên chuỗi `[36.0, 29.5, 34.0, 40.5, 35.0]` với trạng thái ban đầu `prev_command = "OFF"`. Nhật ký chạy mẫu:

<pre>
m = 36.0% | Mức: HYSTERESIS | Lệnh mới: OFF
m = 29.5% | Mức: DRY        | Lệnh mới: ON
m = 34.0% | Mức: HYSTERESIS | Lệnh mới: ON
m = 40.5% | Mức: WET        | Lệnh mới: OFF
m = 35.0% | Mức: HYSTERESIS | Lệnh mới: OFF
</pre>

> **Hàm / cú pháp gợi ý:** `def`, `if – elif – else`, `return`

### Bài 4 (BT4.4) – Hàm tính thống kê cơ bản cho danh sách số đo [30 phút]

Viết hàm `compute_stats(values)` nhận vào một danh sách số thực `values` và trả về `(count, mean_val, min_val, max_val)`. Nếu danh sách rỗng (`len(values) == 0`), hàm trả về `(0, None, None, None)` để tránh lỗi chia cho 0 (`ZeroDivisionError`). Kiểm thử hàm với danh sách nhiệt độ `[24.5, 27.1, 31.4, 32.8, 28.2]` và danh sách rỗng `[]`. Nhật ký chạy mẫu:

<pre>
Tập nhiệt độ: n = 5 | TB = 28.80 | Min = 24.50 | Max = 32.80
Tập rỗng    : n = 0 | Không có dữ liệu thống kê
</pre>

> **Hàm / cú pháp gợi ý:** `def`, `len`, `sum`, `min`, `max`, `return`

### Bài 5 (BT4.5) – Tích hợp các hàm thành chương trình phân tích một trạm [45 phút]

Tái sử dụng các hàm đã viết ở BT4.2, BT4.3 và BT4.4 để xây dựng chương trình xử lý dữ liệu 6 giờ đo của trạm `S01`:

```python
station_id = "S01"
temps = [24.2, 26.5, 29.8, 32.1, 30.4, 27.0]
moistures = [35.0, 29.2, 33.5, 38.8, 41.0, 36.4]
voltages = [0.0, 12.05, 11.98, 12.10, 0.0, 0.0]
currents = [0.0, 1.50, 1.54, 1.48, 0.0, 0.0]
```

Viết hàm điều phối `analyze_station(station_id, temps, moistures, voltages, currents)` thực hiện:
1. Mô phỏng lại chuỗi lệnh `Pump_Command` theo quy tắc vùng trễ (bắt đầu từ `OFF`).
2. Tính danh sách công suất `P` tại những giờ máy bơm `ON`.
3. Gọi `compute_stats()` cho nhiệt độ, độ ẩm đất và công suất khi `ON`, rồi in báo cáo tổng hợp của trạm `S01`.

Nhật ký chạy mẫu:

<pre>
=== BÁO CÁO PHÂN TÍCH TRẠM S01 (6 GIỜ) ===
Chuỗi lệnh bơm : ['OFF', 'ON', 'ON', 'ON', 'OFF', 'OFF'] (3 giờ ON)
Nhiệt độ (°C)  : TB = 28.33 | Min = 24.20 | Max = 32.10
Độ ẩm đất (%)  : TB = 35.65 | Min = 29.20 | Max = 41.00
Công suất ON(W): TB = 18.14 | Min = 17.91 | Max = 18.45
</pre>

> **Hàm / cú pháp gợi ý:** Tổ chức mô-đun bằng nhiều hàm `def`, hàm gọi hàm, `zip()`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW4.1 – Củng cố) – Hàm kiểm tra tính đồng bộ lệnh bơm và thông số điện

Viết hàm `check_pump_consistency(cmd, voltage_v, current_a)` trả về `"OK"` nếu hợp lệ (khi `ON`: `11.4 <= U <= 12.6` và `1.20 <= I <= 1.80`; khi `OFF`: `U == 0` và `I == 0`), ngược lại trả về chuỗi mô tả lỗi cụ thể. Kiểm thử tối thiểu 5 trường hợp khác nhau.

> **Hàm / cú pháp gợi ý:** `def`, `if – elif – else`, `return`

### Bài tập về nhà 2 (HW4.2 – Vận dụng) – Hàm phân tách và làm sạch một dòng dữ liệu CSV

Viết hàm `parse_record(line)` nhận một dòng văn bản dạng `"1,2026-01-01 00:00:00,S01,25.50,36.00,OFF,0.00,0.00"` và trả về một danh sách hoặc `tuple` gồm 8 giá trị đã chuyển đúng kiểu (`int`, `str`, `float`). Nếu dòng bị thiếu cột hoặc không chuyển được sang số, hàm trả về `None`.

> **Hàm / cú pháp gợi ý:** `.strip().split(",")`, `len`, `try – except ValueError`

### Bài tập về nhà 3 (HW4.3 – Cầu nối sang Buổi 05) – Đóng gói báo cáo thành chuỗi nhiều dòng

Viết hàm `format_station_report(station_id, temp_stats, moist_stats)` trả về một chuỗi văn bản nhiều dòng (dùng `\n`) sẵn sàng để ghi ra tệp `.txt` ở Buổi 05. In chuỗi trả về ra màn hình để kiểm tra hình thức căn lề.

> **Hàm / cú pháp gợi ý:** `def`, `f-string`, ký tự xuống dòng `\n`
