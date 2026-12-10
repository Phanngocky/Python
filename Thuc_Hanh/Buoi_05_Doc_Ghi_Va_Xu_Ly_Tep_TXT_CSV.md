# BUỔI 05: ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 6 – Đọc, ghi và xử lý tệp TXT, CSV](../Ly_Thuyet/Chuong_06_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md)
- **Dữ liệu đầu vào:** [`data/Buoi_05/`](data/Buoi_05/)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Chủ đề: Đọc, ghi và xử lý dữ liệu đo từ tệp TXT và CSV (100% tiếng Việt)


### Bài 5.1 (Nền tảng – Mức M1/M2): Đọc và hiển thị dữ liệu từ tệp voltage.txt

Tệp đầu vào: data/voltage.txt (gồm 5 dòng: 0.5, 1.2, 2.8, 3.0, 3.3).

- Mở tệp bằng with open(..., 'r', encoding='utf-8'), đọc toàn bộ bằng read() và in ra màn hình.
- Thử thay read() bằng readline() và nhận xét sự khác biệt.
- Kiểm tra điều gì xảy ra nếu mở sai tên tệp (FileNotFoundError).

> **Hàm / cú pháp gợi ý:** `with open`, `read`, `readline`, `print`, `try-except FileNotFoundError`

Tiêu chí chấm (10 điểm): mở đúng chế độ (2đ); đọc đúng (3đ); hiển thị đúng (2đ); dùng with open (2đ); giải thích được kết quả (1đ).


### Bài 5.2 (Cơ bản – Mức M2/M3): Đọc từng dòng và thống kê số phép đo

Tệp đầu vào: data/temperature.txt (10 dòng: 24.5, 25.0, 31.2, 28.5, 35.0, 29.0, 32.5, 26.0, 38.0, 27.5).

- Duyệt từng dòng bằng for line in file, loại bỏ khoảng trắng/\n bằng strip(), bỏ qua dòng trống.
- Chuyển sang float, tính số phép đo, tổng nhiệt độ, nhiệt độ trung bình và số mẫu lớn hơn 30 °C.
Kết quả tham chiếu: Số phép đo = 10 | Tổng = 297.2 °C | Trung bình = 29.72 °C | Trên 30 °C = 4.


> **Hàm / cú pháp gợi ý:** `with open`, `for line in file`, `strip`, `float`, `if`, `print`, `f-string`


### Bài 5.3 (Vận dụng – Mức M3): Đọc tệp CSV và tính điện áp từ ADC 12 bit

Tệp đầu vào: data/adc_measurements.csv (tiêu đề sensor_id,adc_value và 8 dòng ST01..ST08).

- Bỏ qua dòng tiêu đề bằng file.readline().
- Đọc từng dòng, tách trường bằng split(','), chuyển adc_value sang int và tính V = ADC / 4095 * 3.3.
- Hiển thị từng cảm biến (3 chữ số thập phân), lưu điện áp vào List và tính điện áp trung bình.
Kết quả tham chiếu: ST01=1.007 V, ST02=1.692 V, ST03=2.458 V, ST04=3.300 V, ST05=0.000 V, ST06=2.216 V, ST07=2.659 V, ST08=1.451 V | Trung bình = 1.848 V.


> **Hàm / cú pháp gợi ý:** `with open`, `readline`, `for line in file`, `strip`, `split`, `int`, `append`, `f-string (:.3f)`


### Bài 5.4 (Nâng cao – Mức M3/M4): Đọc tệp và lọc các bản ghi không hợp lệ

Tệp đầu vào: data/sensor_log_bt54.csv (8 dòng ST01..ST08). Quy ước miền: sensor_id không rỗng, nhiệt độ 0–60 °C, ADC 0–4095.

- Bỏ qua dòng tiêu đề; kiểm tra đúng 4 tầng: số trường == 3 -> không rỗng -> ép kiểu try-except ValueError -> miền giá trị.
- Lưu đồng bộ bản ghi hợp lệ vào 3 danh sách: sensor_ids, temperatures, adc_values.
- In nguyên nhân của từng dòng không hợp lệ và tổng hợp số bản ghi hợp lệ / không hợp lệ.
- Mở rộng: tính nhiệt độ trung bình của 4 bản ghi hợp lệ (27.525 °C).
Kết quả tham chiếu: 4 hợp lệ (ST01, ST05, ST06, ST08 — lưu ý ADC=0 hợp lệ), 4 không hợp lệ (ST02 thiếu trường, ST03 sai kiểu, ST04 ADC=4200 ngoài miền, ST07 nhiệt độ rỗng).


> **Hàm / cú pháp gợi ý:** `with open`, `readline`, `strip`, `split`, `len`, `try-except ValueError`, `append`


### Bài 5.5 (Tích hợp – Mức M4/M5): Xây dựng chương trình đọc dữ liệu và tạo báo cáo

Tệp đầu vào: data/sensor_log_bt55.csv (8 bản ghi ST01..ST08). Đầu ra: output/sensor_report.txt.

- Đọc tệp (bọc FileNotFoundError), bỏ tiêu đề và dòng trống, kiểm định 4 tầng (nhiệt độ 0–60 °C, ADC 0–4095).
- Trên các bản ghi hợp lệ, tính: số lượng, nhiệt độ TB/min/max, số mẫu > 30 °C, ADC TB và điện áp TB.
- Ghi báo cáo có cấu trúc rõ ràng ra tệp output/sensor_report.txt bằng chế độ 'w' (UTF-8).

<pre>
BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN
--------------------------------
Tổng số bản ghi dữ liệu: 8
Bản ghi hợp lệ: 6
Bản ghi không hợp lệ: 2
Nhiệt độ trung bình: 28.32 °C | Nhỏ nhất: 24.80 °C | Lớn nhất: 32.40 °C | &gt; 30 °C: 2
ADC trung bình: 2419.17 | Điện áp trung bình: 1.950 V
</pre>


> **Hàm / cú pháp gợi ý:** `with open ('r' & 'w')`, `readline`, `strip`, `split`, `try-except (FileNotFoundError`, `ValueError)`, `write`, `\n`

Rubric (10 điểm): đọc tệp (1.5đ); tách & chuyển kiểu (1.5đ); kiểm tra lỗi (2.0đ); thống kê hợp lệ (2.0đ); ghi báo cáo (1.5đ); tổ chức rõ ràng (1.0đ); kiểm thử & giải thích (0.5đ).

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố đọc/ghi tệp – Tách dữ liệu hợp lệ/lỗi – Cầu nối tái cấu trúc mô-đun Buổi 06


### HW5.1 (Củng cố): Đọc data/adc_data.txt và xuất output/adc_report.txt

- Đọc 8 giá trị ADC từ data/adc_data.txt, chuyển sang int và lưu vào List.
- Tính tổng, trung bình, min, max, số mẫu > 3000, số mẫu == 0 và ghi báo cáo vào output/adc_report.txt.
- Trả lời câu hỏi: nếu số mẫu tăng từ 8 lên 10.000 dòng, cấu trúc vòng lặp for line in file có cần thay đổi không?
Kết quả chuẩn: Số mẫu=8 | Tổng=18345 | TB=2293.125 | Min=0 | Max=4095 | >3000: 3 | ==0: 1.


> **Hàm / cú pháp gợi ý:** `with open ('r' & 'w')`, `for line in file`, `int`, `append`, `write`


### HW5.2 (Vận dụng mở rộng): Tách tệp hợp lệ và không hợp lệ

Tệp đầu vào: data/sensor_data_hw52.csv (7 bản ghi ST01..ST07).

- Đọc tệp và kiểm định 4 tầng (nhiệt độ 0–60 °C, ADC 0–4095).
- Ghi các bản ghi hợp lệ (giữ nguyên dòng tiêu đề và định dạng CSV gốc) vào output/valid_data.csv bằng writelines().
- Ghi các bản ghi không hợp lệ kèm nguyên nhân lỗi vào output/invalid_data.txt.
Kết quả chuẩn: 4 hợp lệ (ST01, ST02, ST05, ST07); 3 không hợp lệ (ST03 sai kiểu, ST04 ADC=4200 ngoài miền, ST06 nhiệt độ rỗng).


> **Hàm / cú pháp gợi ý:** `with open`, `readline`, `strip`, `split`, `try-except ValueError`, `writelines`


### HW5.3 (Cầu nối sang Buổi 06): Thiết kế tái cấu trúc chương trình xử lý tệp thành các chức năng

- Từ chương trình BT5.5, phân tách thành 6 nhóm chức năng độc lập: đọc tệp, kiểm tra cấu trúc/kiểu/miền, chuyển đổi ADC, tính thống kê, phân loại cảnh báo, ghi báo cáo.
- Lập bảng mô tả cho từng chức năng: tên dự kiến, đầu vào, đầu ra và vẽ sơ đồ luồng dữ liệu.
- Chỉ rõ chức năng nào đã viết ở Buổi 04 có thể đưa vào tái sử dụng ngay ở Buổi 06.
