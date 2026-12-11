# BUỔI 04: CHUỖI, LIST VÀ HÀM TRONG PYTHON

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 4 – Chuỗi và List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md) và [Chương 5 – Hàm và tổ chức chương trình](../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md)
- **Vị trí trong tiến trình 12 buổi:** Đóng gói toàn bộ các phép tính và quy tắc kiểm tra từ Buổi 01–03 thành các **hàm độc lập, tái sử dụng được** và ghép thành chương trình xử lý hoàn chỉnh cho 1 trạm (không lặp lại các bài thao tác `String/List` đơn thuần của Buổi 03).

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Thiết kế hàm `def` có tham số mặc định, trả về giá trị đơn hoặc `tuple` nhiều giá trị và xử lý an toàn đầu vào không hợp lệ (trả về `None`).
2. Tách biệt rạch ròi giữa hàm tính toán (`return` dữ liệu) và phần hiển thị (`print`), giúp hàm dễ kiểm thử và tái sử dụng.
3. Ghép nhiều hàm độc lập (quy đổi ADC, tính `P`/`K_I`, cập nhật vùng trễ, thống kê `compute_stats`) thành một hàm điều phối phân tích hoàn chỉnh cho 1 trạm.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Định nghĩa hàm `def`, tham số mặc định, `return`, phạm vi biến cục bộ/toàn cục (Chương 5) | Vòng lặp, `list`, quy đổi ADC, `P = U * I`, vùng trễ `30%/40%` (Buổi 01–03) | Đóng gói mô-đun nhiều hàm độc lập, trả về `tuple`, hàm gọi hàm |

## 4. Công cụ và dữ liệu sử dụng
- **Công cụ:** Python 3.x (VS Code hoặc Google Colab).
- **Dữ liệu:** Các bộ dữ liệu kiểm thử chuẩn cho 1 trạm (`S01`) khai báo trong chương trình.

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT4.1) – Hàm chuyển đổi ADC 12 bit sang điện áp cảm biến `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT1.2 và BT2.2, ta đóng gói phép quy đổi ADC thành hàm tái sử dụng cho nhiều cảm biến có độ phân giải hoặc `V_ref` khác nhau.
- **Mục tiêu:** Viết hàm có tham số mặc định và trả về `None` khi đầu vào sai miền.
- **Kiến thức và cú pháp sử dụng:** `def`, tham số mặc định, `return`, `None`, `round()`.
- **Dữ liệu đầu vào:** `adc_value` (`int`), `v_ref=3.3` (`float`, `V`), `bits=12` (`int`).
- **Yêu cầu thực hiện:**
  1. Viết `adc_to_voltage(adc_value, v_ref=3.3, bits=12)` tính `adc_value / (2**bits - 1) * v_ref` làm tròn 4 chữ số thập phân.
  2. Kiểm tra điều kiện đầu vào hợp lệ (`bits > 0`, `v_ref > 0` và `0 <= adc_value <= 2**bits - 1`); nếu vi phạm thì trả về `None`.
  3. Kiểm thử hàm bằng vòng lặp qua `[0, 1024, 2048, 4095, -1, 5000]`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `2048 → 1.6504 V`.
  - *Biên:* `0 → 0.0000 V`, `4095 → 3.3000 V`.
  - *Không hợp lệ:* `-1`, `5000` → `None`.
- **Câu hỏi nhận xét:** Vì sao hàm nên `return None` khi gặp lỗi thay vì chỉ `print("Lỗi")` bên trong hàm?
- **Bảng kiểm chất lượng thực hiện:** Đúng chữ ký hàm và tham số mặc định (3đ), tính chính xác và trả về `None` khi sai miền (4đ), kiểm thử đủ 6 giá trị (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `def`, tham số mặc định `v_ref=3.3, bits=12`, `return`, `None`, `round`

### Bài 2 (BT4.2) – Hàm tính công suất tức thời và tỷ số dòng điện máy bơm `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Đóng gói phép tính `P = U × I` và `K_I = I / I_rated` (với giả định `rated_current=1.5 A`) thành hàm trả về đồng thời hai giá trị.
- **Mục tiêu:** Thành thạo trả về `tuple` và giải nén kết quả khi gọi hàm.
- **Kiến thức và cú pháp sử dụng:** `def`, `return (power_w, k_i)`, giải nén `p, ki = pump_power(...)`.
- **Dữ liệu đầu vào:** `voltage_v` (`float`, `V`), `current_a` (`float`, `A`), `rated_current=1.5` (`float`, `A`).
- **Yêu cầu thực hiện:**
  1. Nếu `voltage_v < 0` hoặc `current_a < 0` hoặc `rated_current <= 0`, trả về `(None, None)` (quy ước lỗi có chủ ý, chương trình gọi hàm phải kiểm tra `is None` trước khi tính tiếp).
  2. Ngược lại trả về `(round(voltage_v * current_a, 2), round(current_a / rated_current, 3))`.
  3. Kiểm thử với `(0.0, 0.0)`, `(12.0, 1.50)`, `(11.9, 2.45)` và `(-1.0, 1.5)`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Biên (`OFF`):* `(0.0, 0.0) → (0.0, 0.0)`.
  - *Bình thường:* `(12.0, 1.50) → (18.0, 1.0)`.
  - *Dòng cao / không hợp lệ:* `(11.9, 2.45) → (29.16, 1.633)`; `(-1.0, 1.5) → (None, None)`.
- **Câu hỏi nhận xét:** Vì sao cần kiểm tra thêm `rated_current <= 0` dù giá trị mặc định là `1.5`?
- **Bảng kiểm chất lượng thực hiện:** Chặn đầu vào âm và chia 0 (3đ), trả về đúng `tuple` 2 giá trị (4đ), kiểm thử đủ 4 bộ dữ liệu (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `def`, `return (p, k_i)`, giải nén `p, ki = ...`, `round`

### Bài 3 (BT4.3) – Cặp hàm phân loại độ ẩm đất và cập nhật lệnh vùng trễ `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Tách logic phân loại độ ẩm đất và logic cập nhật trạng thái máy bơm thành hai hàm ngắn gọn, dễ kiểm thử độc lập.
- **Mục tiêu:** Thiết kế 2 hàm `classify_soil_moisture(m)` và `next_pump_command(m, prev_cmd)` tuân thủ chặt quy tắc khởi tạo và vùng trễ `30% / 40%`.
- **Kiến thức và cú pháp sử dụng:** `def`, `if – elif – else`, `return`.
- **Dữ liệu đầu vào:** Chuỗi kiểm thử `[36.0, 29.5, 34.0, 40.5, 35.0]` (`%`) và `prev_cmd = None` (mẫu đầu tự khởi tạo theo quy tắc `<= 30 → ON`, `> 30 → OFF`).
- **Yêu cầu thực hiện:**
  1. `classify_soil_moisture(m)` trả về `"INVALID"`, `"DRY"`, `"HYSTERESIS"` hoặc `"WET"`.
  2. `next_pump_command(m, prev_cmd=None)` kiểm tra cả `0 <= m <= 100` lẫn `prev_cmd in (None, "ON", "OFF")`; nếu đầu vào sai thì trả về `None`, ngược lại trả về `"ON"` hoặc `"OFF"`.
  3. Kiểm thử trên chuỗi 5 mẫu trên (kết quả lệnh: `OFF, ON, ON, OFF, OFF`) và giá trị lỗi `-5.0`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `36.0 → OFF`, `29.5 → ON`, `34.0 → ON`, `40.5 → OFF`, `35.0 → OFF`.
  - *Biên / không hợp lệ:* `30.0 → ON`, `40.0 → OFF`, `-5.0 → INVALID / None`.
- **Câu hỏi nhận xét:** Lợi ích của việc tách thành 2 hàm nhỏ thay vì gộp chung vào một hàm dài là gì?
- **Bảng kiểm chất lượng thực hiện:** Đúng 2 hàm độc lập (4đ), xử lý chuẩn mẫu khởi tạo `prev_cmd=None` và vùng trễ (3đ), kiểm thử đủ biên và lỗi (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `def`, tham số mặc định `prev_cmd=None`, `if – elif – else`, `return`

### Bài 4 (BT4.4) – Hàm thống kê an toàn `compute_stats(values)` `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Mọi buổi sau đều cần tính nhanh `count, mean, min, max` cho nhiều danh sách số đo khác nhau mà không lo lỗi chia cho 0 khi danh sách rỗng.
- **Mục tiêu:** Viết hàm `compute_stats(values)` trả về `(count, mean_val, min_val, max_val)` an toàn với danh sách rỗng.
- **Kiến thức và cú pháp sử dụng:** `def`, `len()`, `sum()`, `min()`, `max()`, `return`.
- **Dữ liệu đầu vào:** `values` (`list` số thực).
- **Yêu cầu thực hiện:**
  1. Nếu `len(values) == 0`, trả về `(0, None, None, None)`.
  2. Ngược lại tính và trả về `(len(values), round(sum(values)/len(values), 2), min(values), max(values))`.
  3. Kiểm thử với `[24.5, 27.1, 31.4, 32.8, 28.2]`, danh sách 1 phần tử `[25.0]` và danh sách rỗng `[]`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `(5, 28.8, 24.5, 32.8)`.
  - *Biên:* `[25.0] → (1, 25.0, 25.0, 25.0)`; `[] → (0, None, None, None)`.
- **Câu hỏi nhận xét:** Trong thực tế phân tích 12 trạm, khi nào danh sách `powers_on` của một trạm có thể rỗng `[]`?
- **Bảng kiểm chất lượng thực hiện:** Xử lý đúng danh sách rỗng không gây `ZeroDivisionError` (3đ), tính chính xác 4 chỉ số (4đ), kiểm thử 3 trường hợp (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `def`, `if not values:`, `len`, `sum`, `min`, `max`, `return`

### Bài 5 (BT4.5) – Hàm điều phối tích hợp phân tích 6 giờ đo của một trạm `[M5 – Tích hợp | 45 phút]`
- **Bối cảnh kỹ thuật:** Ghép nối các hàm BT4.2, BT4.3 và BT4.4 thành một chương trình hoàn chỉnh phân tích dữ liệu 6 giờ đo của trạm `S01`.
- **Mục tiêu:** Rèn tư duy tổ chức chương trình mô-đun (hàm gọi hàm, không viết lặp lại logic đã có).
- **Kiến thức và cú pháp sử dụng:** Hàm gọi hàm, `zip()`, `f-string`.
- **Dữ liệu đầu vào:**

```python
station_id = "S01"
temps = [24.2, 26.5, 29.8, 32.1, 30.4, 27.0]
moistures = [35.0, 29.2, 33.5, 38.8, 41.0, 36.4]
voltages = [0.0, 12.05, 11.98, 12.10, 0.0, 0.0]
currents = [0.0, 1.50, 1.54, 1.48, 0.0, 0.0]
```

- **Yêu cầu thực hiện:**
  1. Viết `analyze_station(station_id, temps, moistures, voltages, currents)` gọi lại `next_pump_command`, `pump_power` và `compute_stats`.
  2. Mô phỏng chuỗi lệnh bơm, tính danh sách công suất riêng cho các mẫu ghi nhận lệnh `ON` và in báo cáo tổng hợp.
  3. Kiểm thử thêm trường hợp biên một trạm có cả 6 mẫu đều `OFF` (`0` mẫu `ON`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bảng kết quả tham chiếu đầy đủ cho `S01` (6 mẫu):*

| Mẫu | Nhiệt độ (°C) | Độ ẩm đất (%) | Lệnh mô phỏng | U (V) | I (A) | Công suất khi ON (W) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 24.20 | 35.00 | OFF | 0.00 | 0.00 | – |
| 2 | 26.50 | 29.20 | ON | 12.05 | 1.50 | 18.08 |
| 3 | 29.80 | 33.50 | ON | 11.98 | 1.54 | 18.45 |
| 4 | 32.10 | 38.80 | ON | 12.10 | 1.48 | 17.91 |
| 5 | 30.40 | 41.00 | OFF | 0.00 | 0.00 | – |
| 6 | 27.00 | 36.40 | OFF | 0.00 | 0.00 | – |

  - *Tổng hợp:* `3` mẫu ghi nhận lệnh `ON`; Nhiệt độ TB `28.33 °C` (`24.20 – 32.10`); Độ ẩm đất TB `35.65%` (`29.20 – 41.00`); Công suất tức thời khi `ON` TB `18.14 W` (`17.91 – 18.45`).
  - *Biên (0 mẫu `ON`):* in `Không có mẫu nào ghi nhận lệnh ON` thay vì phát sinh lỗi chia cho 0.
- **Câu hỏi nhận xét:** Nếu giả định dòng định mức máy bơm đổi từ `1.5 A` sang `2.0 A`, với cấu trúc hàm hiện tại ta cần sửa ở mấy vị trí?
- **Bảng kiểm chất lượng thực hiện:** Tái sử dụng đúng các hàm đã viết (3đ), kết quả khớp chính xác số liệu đối chiếu (4đ), xử lý an toàn trường hợp `0` mẫu `ON` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `def`, hàm gọi hàm, `zip()`, `compute_stats`, `pump_power`, `next_pump_command`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW4.1 – Bài A – Củng cố (bắt buộc)) – Hàm kiểm tra tính đồng bộ 3 lớp `check_pump_consistency`
- **Mục tiêu:** Đóng gói logic BT2.5 thành hàm trả về mã trạng thái chuẩn.
- **Yêu cầu & Kiểm thử:** Viết `check_pump_consistency(cmd, u, i)` trả về `"OK"` hoặc chuỗi mô tả dấu hiệu bất thường cụ thể. Kiểm thử ít nhất 5 trường hợp (`ON` chuẩn, `ON` mất dòng, `ON` sụt áp, `OFF` chuẩn, `OFF` có điện).
- **Câu hỏi nhận xét:** Vì sao hàm trả về mã trạng thái ngắn gọn giúp dễ đếm thống kê trên hàng trăm dòng ở Buổi 05?

> **Hàm / cú pháp gợi ý:** `def`, `if – elif – else`, `return`

### Bài tập về nhà 2 (HW4.2 – Bài B – Mở rộng (khuyến khích)) – Hàm phân tách an toàn một dòng CSV `parse_record(line)`
- **Mục tiêu:** Chuẩn bị trực tiếp hàm phân tách chuỗi cho Buổi 05 (Đọc tệp CSV).
- **Yêu cầu & Kiểm thử:** Nhận chuỗi `"1,2026-01-01 00:00:00,S01,25.50,36.00,OFF,0.00,0.00"`, tách và ép kiểu thành `tuple` 8 phần tử; nếu thiếu cột hoặc có chữ `"ERR"` thì bắt `ValueError` và trả về `None`.
- **Câu hỏi nhận xét:** Điều gì xảy ra nếu không có `try – except ValueError` khi dòng CSV chứa ô trống `""` hoặc `"ERR"`?

> **Hàm / cú pháp gợi ý:** `.strip().split(",")`, `len()`, `try – except ValueError`

### Bài tập về nhà 3 (HW4.3 – Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 05) – Hàm định dạng báo cáo nhiều dòng sẵn sàng ghi tệp
- **Mục tiêu:** Tách phần tạo nội dung văn bản báo cáo để ở Buổi 05 chỉ việc truyền vào `f.write(...)`.
- **Yêu cầu:** Viết `format_station_report(station_id, temp_stats, moist_stats)` trả về chuỗi nhiều dòng dùng `
` và in kiểm tra ra màn hình.
- **Câu hỏi nhận xét:** Sự khác nhau giữa hàm *in trực tiếp ra màn hình* và hàm *trả về chuỗi văn bản* là gì?

> **Hàm / cú pháp gợi ý:** `def`, `f-string`, `return`, ký tự xuống dòng `
`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK03, SK04, SK08):** Tổ chức chương trình kỹ thuật thành các hàm độc lập, dễ kiểm thử, tránh lặp mã và xử lý an toàn trường hợp biên (`None`, danh sách rỗng).
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 04 (thang 10 điểm):**
  - Thiết kế chữ ký hàm, tham số mặc định và `return` đúng chuẩn: `3.0 đ`
  - Xử lý an toàn đầu vào sai miền / danh sách rỗng: `2.0 đ`
  - Tích hợp hàm gọi hàm chính xác ở BT4.5: `3.0 đ`
  - Kiểm thử đủ các trường hợp biên: `1.0 đ`
  - Giải thích đúng giá trị của mô-đun hóa: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT4.1–BT4.2) | *Khá* (BT4.3–BT4.4) | *Tốt* (BT4.5 hoàn chỉnh) | *Mở rộng* (đủ HW4.1–HW4.3).
