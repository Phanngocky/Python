# BUỔI 07: XỬ LÝ DỮ LIỆU BẰNG PYTHON THUẦN

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 8 – Xử lý dữ liệu bằng Python thuần](../Ly_Thuyet/Chuong_08_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md)
- **Dữ liệu đầu vào:** [`data/Buoi_07/`](data/Buoi_07/)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Chủ đề: Dictionary, List of Dictionaries và Nested Dictionary (100% tiếng Việt)


### Bài 7.1 (Bắt buộc A – Mức M2): Tạo và truy xuất Dictionary 1 cảm biến

- Khởi tạo Dictionary sensor cho ST01 (temperature_c=25.6, humidity_pct=65.2, adc_value=2500).
- Tính trường dẫn xuất voltage_v = adc_value / 4095 * 3.3 và bổ sung vào sensor.
- Truy xuất từng trường bằng khóa và in đủ thông tin (Điện áp = 2.015 V).

> **Hàm / cú pháp gợi ý:** `dict {}`, `truy xuất bằng khóa []`, `f-string (:.3f)`


### Bài 7.2 (Bắt buộc B – Mức M2/M3): Cập nhật, thêm, xóa và duyệt Dictionary

- Khởi tạo sensor ST02 (27.4 °C, 68.5 %, ADC=3120). Cập nhật nhiệt độ -> 28.0 °C, độ ẩm -> 69.2 %.
- Thêm trường light_lux = 520.0 và voltage_v tính từ ADC (2.514 V); kiểm tra 'light_lux' in sensor.
- Duyệt bằng items(), sau đó xóa humidity_pct bằng pop('humidity_pct', None) và in lại Dictionary.

> **Hàm / cú pháp gợi ý:** `gán khóa`, `in`, `items()`, `pop(key`, `None)`


### Bài 7.3 (Bắt buộc C – Mức M3): Quản lý 6 bản ghi bằng List of Dictionaries

Dữ liệu: 6 cảm biến ST01..ST06 (25.6/2500, 27.4/3120, 29.1/1800, 31.2/4095, 24.8/0, 32.4/3300).

- Không tách thành các List song song; duyệt trực tiếp từng Dictionary trong List.
- Lọc danh sách mã cảm biến có nhiệt độ > 30 °C (['ST04', 'ST06']) và ADC == 0 (['ST05']).
- Tính nhiệt độ TB (28.42 °C), nhỏ nhất (24.8 °C) và lớn nhất (32.4 °C).

> **Hàm / cú pháp gợi ý:** `List of Dictionaries`, `for`, `truy xuất item[key]`, `append`


### Bài 7.4 (Vận dụng – Mức M3/M4): Quản lý hệ thống cảm biến bằng Nested Dictionary

- Khởi tạo Nested Dictionary sensors gồm 5 cảm biến ST01..ST05.
- Truy xuất nhiệt độ ST02 (27.4), độ ẩm ST04 (72.0), ADC ST05 (0) và kiểm tra 'ST06' in sensors (False).
- Cập nhật nhiệt độ ST01 -> 26.0, ADC ST03 -> 2000; thêm ST06 (32.4 °C, 75.0 %, ADC=3300).
- Lọc sau cập nhật: >30 °C (ST04, ST06); >70 % RH (ST03, ST04, ST06); ADC == 0 (ST05).

> **Hàm / cú pháp gợi ý:** `Nested Dictionary`, `sensors[sid][field]`, `in`, `items()`


### Bài 7.5 (Tổng hợp mở rộng – Mức M4): Chương trình thống kê nhiều cảm biến kết hợp hàm

- Trên bộ 5 cảm biến ban đầu (ST01..ST05), viết 5 hàm: get_sensor_data(sensors, sid), calculate_average(sensors, field), find_warning_sensors(sensors, field, threshold), convert_adc_to_voltage(adc), calculate_average_voltage(sensors) và show_summary(sensors).
- Xử lý an toàn trường hợp Dictionary rỗng (trả về None).
- Kết quả chuẩn: Số cảm biến=5 | Nhiệt độ TB=27.62 °C | Độ ẩm TB=67.86 % | >30 °C: ['ST04'] | >70 % RH: ['ST03', 'ST04'] | Điện áp TB=1.856 V.

> **Hàm / cú pháp gợi ý:** `def`, `return`, `None`, `get()`, `items()`, `values()`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố Nested Dictionary – Chuyển tệp TXT sang List of Dictionaries – Cầu nối sang Buổi 08 (NumPy)


### HW7.1 (Bắt buộc): Quản lý và thống kê 7 → 8 cảm biến

- Khởi tạo Nested Dictionary gồm 7 cảm biến ST01..ST07 (TB ban đầu: 28.43 °C, độ ẩm TB: 68.76 %).
- Cập nhật nhiệt độ ST02 -> 28.0 °C, bổ sung trường voltage_v cho mọi cảm biến và thêm ST08 (26.5 °C, 66.0 %, ADC=2200).
- Tính lại báo cáo sau cập nhật (8 cảm biến: nhiệt độ TB = 28.26 °C, độ ẩm TB = 68.41 %).

> **Hàm / cú pháp gợi ý:** `Nested Dictionary`, `items()`, `values()`, `def`


### HW7.2 (Bắt buộc): Đọc data/sensor_log.txt và chuyển thành List of Dictionaries

- Đọc data/sensor_log.txt (7 dòng ST01..ST07), kiểm định 4 tầng (nhiệt độ 0–60 °C, ADC 0–4095).
- Chuyển mỗi bản ghi hợp lệ thành 1 Dictionary và lưu vào valid_records; lưu dòng lỗi vào invalid_records.
- Kết quả chuẩn: 4 hợp lệ (ST01, ST02, ST05, ST06 — ADC=0 hợp lệ), 3 không hợp lệ (ST03 sai kiểu, ST04 ADC=4200, ST07 rỗng).

> **Hàm / cú pháp gợi ý:** `with open`, `strip`, `split`, `try-except ValueError`, `List of Dictionaries`


### HW7.3 (Cầu nối sang Buổi 08 – Chưa dùng NumPy): Phân tích 4 cảm biến × 10 lần đo

- Cho cấu trúc Dictionary chứa List: measurements = {'ST01': [10 mẫu], 'ST02': [10 mẫu], 'ST03': [10 mẫu], 'ST04': [10 mẫu]}.
- Tính nhiệt độ trung bình từng cảm biến (ST01=26.75, ST02=26.86, ST03=25.88, ST04=28.13 °C), tìm cảm biến lớn nhất (ST04) và nhỏ nhất (ST03).
- Trả lời câu hỏi định hướng: khi mỗi cảm biến tăng lên 10.000 mẫu đo, vòng lặp Python thuần gặp hạn chế gì?
