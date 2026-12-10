# BUỔI 06: DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU CẢM BIẾN

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 7 – Dictionary và tổ chức dữ liệu nhiều đối tượng](../Ly_Thuyet/Chuong_07_Dictionary_Va_To_Chuc_Du_Lieu_Nhieu_Doi_Tuong.md)
- **Dữ liệu đầu vào:** [`data/Buoi_06/`](data/Buoi_06/)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Chủ đề: Thiết kế hàm chuẩn, trả nhiều giá trị, hàm gọi hàm và kiểm thử đơn vị (100% tiếng Việt)


### Bài 6.1 (Bắt buộc A – Mức M2): Hàm chuyển đổi ADC sang điện áp

Dữ liệu: adc_values = [0, 1250, 2500, 4095].

- Viết hàm adc_to_voltage(adc_value) trả về điện áp V = adc_value / 4095 * 3.3 (không dùng print() thay return).
- Chương trình chính duyệt danh sách và hiển thị 3 chữ số thập phân: 0 -> 0.000 V, 1250 -> 1.007 V, 2500 -> 2.015 V, 4095 -> 3.300 V.

> **Hàm / cú pháp gợi ý:** `def`, `return`, `for`, `print`, `f-string (:.3f)`


### Bài 6.2 (Bắt buộc B – Mức M2/M3): Hàm kiểm tra miền ADC trả về Boolean

Dữ liệu: adc_values = [0, 1200, 4095, -5, 4200, 2500].

- Viết hàm is_valid_adc(adc_value) trả về True nếu 0 <= adc_value <= 4095, ngược lại False.
- Chương trình chính duyệt danh sách, in trạng thái từng giá trị và tổng hợp: 4 hợp lệ, 2 không hợp lệ.

> **Hàm / cú pháp gợi ý:** `def`, `return True/False`, `for`, `if/else`, `biến đếm`


### Bài 6.3 (Bắt buộc C – Mức M3): Bộ hàm thống kê nhiệt độ có kiểm tra List rỗng

Dữ liệu: temperatures = [26.1, 28.4, 30.5, 29.8, 31.2, 27.6, 30.0, 32.4].

- Viết 4 hàm bằng vòng lặp (không dùng sum/min/max dựng sẵn): calculate_average(values), find_minimum(values), find_maximum(values), count_warning(values, threshold).
- Với List rỗng [], ba hàm đầu trả về None; không chia cho 0.
- Kết quả chuẩn: Số mẫu = 8 | TB = 29.50 °C | Min = 26.1 °C | Max = 32.4 °C | Vượt 30 °C = 3.

> **Hàm / cú pháp gợi ý:** `def`, `len`, `None`, `for`, `if (>)`, `return`


### Bài 6.4 (Vận dụng – Mức M3/M4): Hàm kiểm định bản ghi trả về 2 giá trị

Dữ liệu: records = ['ST01,25.6,2500', 'ST02,27.4,3120', 'ST03,abc,3100', 'ST04,29.1,4200', 'ST05,24.8,1800', 'ST06,31.2', 'ST07,,2200'].

- Viết hàm validate_record(record) kiểm tra đúng 1 bản ghi theo 4 tầng: số trường == 3 -> không rỗng -> ép kiểu (float, int) -> miền (nhiệt độ 0–60 °C, ADC 0–4095).
- Hàm trả về cặp giá trị (True, 'Hợp lệ') hoặc (False, '<lý do cụ thể>').
- Chương trình chính duyệt records, in kết quả từng dòng và tổng hợp: 3 hợp lệ (ST01, ST02, ST05), 4 không hợp lệ (ST03 sai kiểu, ST04 ADC ngoài miền, ST06 thiếu trường, ST07 nhiệt độ rỗng).

> **Hàm / cú pháp gợi ý:** `def`, `strip`, `split`, `len`, `try-except ValueError`, `return bool`, `str`


### Bài 6.5 (Vận dụng mở rộng – Mức M4): Tổ chức chương trình xử lý ADC nhiều hàm

Dữ liệu: adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800].

- Xây dựng 5 hàm: is_valid_adc(), adc_to_voltage(), classify_adc_list() (trả về đồng thời valid_adcs và invalid_adcs), convert_adc_list(), calculate_average() và show_report().
- Đảm bảo không dùng biến toàn cục để truyền dữ liệu giữa các hàm.
- Kết quả chuẩn: Tổng = 8 | Hợp lệ = 8 | Không hợp lệ = 0 | Điện áp TB = 1.848 V.

> **Hàm / cú pháp gợi ý:** `def`, `hàm gọi hàm`, `return nhiều giá trị`, `append`, `None`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố bộ hàm ADC – Tái cấu trúc chương trình đọc tệp Buổi 05 – Cầu nối sang Buổi 07 (Dictionary)


### HW6.1 (Củng cố): Bộ hàm phân tích 8 mẫu ADC

Dữ liệu: adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800].

- Viết đủ 5 hàm: is_valid_adc, adc_to_voltage, calculate_average, count_above_threshold (ngưỡng 3000) và count_equal_value (giá trị 0).
- Kết quả chuẩn: Số mẫu=8 | Hợp lệ=8 | >3000: 3 | ==0: 1 | ADC TB=2293.125 | Điện áp TB=1.848 V.

> **Hàm / cú pháp gợi ý:** `def`, `return`, `for`, `if`, `f-string`


### HW6.2 (Vận dụng trọng tâm): Tái cấu trúc chương trình đọc tệp data/sensor_data.csv

Tệp đầu vào: data/sensor_data.csv (7 bản ghi ST01..ST07). Đầu ra: output/sensor_report_b06.txt.

- Tổ chức lại chương trình xử lý tệp của Buổi 05 thành 5 hàm rõ ràng: read_file(filename), validate_record(record), adc_to_voltage(adc_value), calculate_average(values), write_report(filename, report_lines).
- Kiểm tra đủ 7 bản ghi: 4 hợp lệ (ST01, ST02, ST05, ST07) và 3 không hợp lệ (ST03 sai kiểu, ST04 ADC ngoài miền, ST06 nhiệt độ rỗng).
- Nộp kèm bảng mô tả tên hàm, nhiệm vụ, tham số và giá trị trả về.

> **Hàm / cú pháp gợi ý:** `def`, `with open`, `readline`, `try-except (FileNotFoundError`, `ValueError)`, `writelines`


### HW6.3 (Cầu nối sang Buổi 07 – Chưa dùng Dictionary): Bài toán nhiều cảm biến

- Một hệ thống có 3 cảm biến ST01, ST02, ST03; mỗi cảm biến gửi nhiều lần đo nhiệt độ và ADC.
- Phân tích các công việc cần làm, đề xuất tên hàm, đầu vào/đầu ra và chỉ ra khó khăn khi tiếp tục dùng nhiều List rời rạc để nhóm dữ liệu theo từng mã cảm biến.
- Không yêu cầu dùng Dictionary hay Class trong bài này.
