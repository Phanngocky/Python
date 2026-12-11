# BUỔI 05: ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 6 – Đọc, ghi và xử lý tệp TXT, CSV](../Ly_Thuyet/Chuong_06_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md)
- **Tệp dữ liệu chuẩn (từ LMS / thư mục [`data/He_12_Tram/`](data/He_12_Tram/)):** `stations.csv`, `measurements.csv`, `measurements_missing.csv`.
- **Phân biệt nguồn tệp:** Các tệp đầu vào chuẩn của hệ thống 12 trạm lấy từ thư mục `data/He_12_Tram/`; tệp báo cáo đầu ra (`.txt`, `.csv`) do chương trình của sinh viên tự tạo trong thư mục làm việc.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT5.1) – Đọc tệp cấu hình trạm dạng văn bản TXT [20 phút]

Tự tạo một tệp văn bản `station_config.txt` chứa thông tin cấu hình của 3 trạm theo định dạng `key=value` hoặc mỗi dòng một trạm (`S01,10,10,P01,12.0,1.5`). Viết chương trình dùng `with open(..., "r", encoding="utf-8")` để đọc tệp, bỏ qua dòng trống hoặc dòng bắt đầu bằng `#`, rồi in ra màn hình danh sách cấu hình đã đọc. Nhật ký chạy mẫu:

<pre>
Đọc tệp cấu hình: station_config.txt
Trạm S01 | Tọa độ (10, 10) m | Máy bơm P01 (12.0 V - 1.5 A)
Trạm S02 | Tọa độ (20, 10) m | Máy bơm P02 (12.0 V - 1.5 A)
Trạm S03 | Tọa độ (30, 10) m | Máy bơm P03 (12.0 V - 1.5 A)
Tổng số trạm hợp lệ đọc được: 3
</pre>

> **Hàm / cú pháp gợi ý:** `with open`, `.strip()`, `.startswith("#")`, `.split(",")`

### Bài 2 (BT5.2) – Đọc từng dòng `measurements.csv` và thống kê cơ bản [25 phút]

Viết chương trình dùng thư viện chuẩn `csv` (`csv.DictReader`) đọc tệp `data/He_12_Tram/measurements.csv` (288 bản ghi chuẩn). Tính và in ra:
1. Tổng số bản ghi đọc được (`288`).
2. Nhiệt độ trung bình, lớn nhất, nhỏ nhất toàn hệ thống.
3. Độ ẩm đất trung bình toàn hệ thống.
4. Số bản ghi có `Pump_Command == "ON"` và số bản ghi `OFF`.

> **Hàm / cú pháp gợi ý:** `import csv`, `csv.DictReader`, `float`, `sum`, `min`, `max`

### Bài 3 (BT5.3) – Đọc `stations.csv` và đối chiếu danh sách 12 trạm [25 phút]

Viết chương trình đọc tệp `data/He_12_Tram/stations.csv` để lấy tập mã trạm hợp lệ (`S01`–`S12`), sau đó đọc `data/He_12_Tram/measurements.csv` và đếm số bản ghi tương ứng của từng trạm (xác nhận mỗi trạm có đúng `24` bản ghi). In kết quả dạng bảng gọn gàng.

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `list`, vòng lặp `for`, định dạng cột `f"{sid:<6} | {cnt:>4}"`

### Bài 4 (BT5.4) – Kiểm tra dữ liệu thiếu, sai miền và sai mã trạm trên `measurements_missing.csv` [40 phút]

Viết chương trình đọc tệp `data/He_12_Tram/measurements_missing.csv` (290 bản ghi) và `stations.csv` để rà soát chất lượng dữ liệu đầu vào. Chương trình phải phát hiện và thống kê chính xác số dòng vi phạm theo 4 nhóm:
1. **Thiếu giá trị (`""`):** thiếu `Temperature_C`, `SoilMoisture_pct`, `Pump_Voltage_V` hoặc `Pump_Current_A`.
2. **Mã trạm không hợp lệ:** `Station_ID` không có trong `stations.csv` (ví dụ `S99`).
3. **Giá trị ngoài miền vật lý:** `Temperature_C` ngoài `[-10, 60] °C` hoặc `SoilMoisture_pct` ngoài `[0, 100]%`.
4. **Bất đồng bộ lệnh bơm và điện áp/dòng điện:** `ON` nhưng `I == 0` hoặc `U < 11.4` hoặc `I > 1.80`; hoặc `OFF` nhưng `U > 0` / `I > 0`.

In ra mã `Sample_ID` của các dòng vi phạm để kỹ sư kiểm tra, **không tự ý xóa dữ liệu gốc**.

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `try – except ValueError`, `if – elif – else`, danh sách lưu `Sample_ID` lỗi

### Bài 5 (BT5.5) – Xuất báo cáo kiểm định và lọc dữ liệu sạch ra tệp [40 phút]

Từ kết quả kiểm tra ở BT5.4, viết chương trình:
1. Ghi các bản ghi hoàn toàn hợp lệ sang tệp mới `clean_measurements.csv` (giữ nguyên dòng tiêu đề 8 cột).
2. Ghi báo cáo tổng hợp sang tệp văn bản `audit_report.txt` nêu rõ: tổng số dòng đầu vào (`290`), số dòng hợp lệ, số dòng từng loại lỗi và danh sách `Sample_ID` cần kiểm tra.
3. Đọc lại `audit_report.txt` và in nội dung ra màn hình để xác nhận tệp đã được ghi thành công.

> **Hàm / cú pháp gợi ý:** `csv.DictWriter`, `writeheader()`, `writerows()`, `with open(..., "w", encoding="utf-8")`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW5.1 – Củng cố) – Ghi bổ sung nhật ký (`append`) sự kiện cảnh báo

Viết chương trình đọc `measurements_missing.csv`, lọc riêng các dòng có sự cố `ON` nhưng `Pump_Current_A == 0.0` (nghi đứt mạch / bơm không chạy) và ghi nối tiếp (`mode="a"`) vào tệp `pump_alerts.log` kèm thời điểm kiểm tra.

> **Hàm / cú pháp gợi ý:** `open(..., "a", encoding="utf-8")`, `csv.DictReader`

### Bài tập về nhà 2 (HW5.2 – Vận dụng) – Đối chiếu `adc_measurements.csv` bằng công thức quy đổi

Viết chương trình đọc `data/He_12_Tram/adc_measurements.csv` (288 dòng), tự tính lại `v_calc = ADC_Value / 4095 * 3.3` cho từng dòng và kiểm tra xem sai lệch tuyệt đối `|v_calc - Sensor_Output_V|` có luôn nhỏ hơn `0.0002 V` hay không. In ra sai lệch lớn nhất và kết luận.

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `abs()`, `max()`

### Bài tập về nhà 3 (HW5.3 – Cầu nối sang Buổi 06) – Nhận xét hạn chế khi lưu 12 trạm bằng nhiều `list` rời

Ở BT5.3, nếu muốn lưu đồng thời tọa độ `(X_m, Y_m)`, mã máy bơm `Pump_ID`, nhiệt độ trung bình và số giờ bơm `ON` cho cả 12 trạm bằng các `list` riêng rẽ thì rất dễ lệch chỉ số. Hãy đề xuất cách lưu thông tin 1 trạm theo từng cặp `khóa : giá trị` (chuẩn bị cho `Dictionary` ở Buổi 06).

> **Hàm / cú pháp gợi ý:** Khái niệm ánh xạ `Station_ID -> thông tin trạm`
