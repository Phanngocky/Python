# BUỔI 07: XỬ LÝ DỮ LIỆU BẰNG PYTHON THUẦN

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 8 – Xử lý dữ liệu bằng Python thuần](../Ly_Thuyet/Chuong_08_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md)
- **Vị trí trong tiến trình 12 buổi:** Tổng hợp toàn bộ kiến thức Python thuần (không dùng `NumPy`/`Pandas`) để tìm kiếm, lọc, sắp xếp và tổng hợp toàn bộ 288 bản ghi của 12 trạm (không lặp lại thao tác `Dictionary` đơn giản của Buổi 06), tạo mốc đối chiếu trực tiếp trước khi sang `NumPy` ở Buổi 08.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Kế thừa cấu trúc `stations_db` từ Buổi 06 để duyệt, truy xuất và kiểm chứng dữ liệu đồng bộ của cả 12 trạm trên 288 bản ghi.
2. Lọc bản ghi theo điều kiện kỹ thuật (`SoilMoisture_pct <= 30%`, `Pump_Command == "ON"`), tìm kiếm và sắp xếp 12 trạm bằng `sorted(..., key=lambda ...)`.
3. Tính thống kê thông số điện riêng từng trạm (xử lý an toàn trạm có `0` giờ `ON`) và xuất bảng tổng hợp 12 trạm ra tệp CSV bằng Python thuần.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Lọc bằng list comprehension, `sorted()` với `key=lambda`, `all()/any()`, tổng hợp nhóm bằng Python thuần (Chương 8) | `csv.DictReader/DictWriter`, `Nested Dictionary` `stations_db` (Buổi 05–06) | Chuỗi thao tác lọc – sắp xếp – thống kê theo nhóm – xuất báo cáo toàn hệ thống bằng Python thuần |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** Chỉ dùng thư viện chuẩn Python (`csv`, `math`); **chưa** dùng `NumPy` hay `Pandas`.
- **Dữ liệu chuẩn:** [`data/He_12_Tram/stations.csv`](data/He_12_Tram/stations.csv) (12 dòng) và [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 dòng sắp xếp theo `(Timestamp, Station_ID)`).

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT7.1) – Duyệt và kiểm chứng dữ liệu đồng bộ của 12 trạm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa trực tiếp `stations_db` ở BT6.5, ta kiểm tra chuỗi 24 giờ của từng trạm trong tệp `measurements.csv` (vốn đang sắp xếp theo `(Timestamp, Station_ID)`).
- **Mục tiêu:** Nạp đầy đủ 12 trạm × 24 bản ghi và in bảng tổng quan giờ đầu (`00:00`) – giờ cuối (`23:00`) của mỗi trạm.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `Nested Dictionary`, `sorted(stations_db.keys())`.
- **Dữ liệu đầu vào:** `stations.csv` và `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Xây dựng `stations_db` cho 12 trạm, mỗi trạm lưu đủ danh sách `records`.
  2. Kiểm tra mọi trạm đều có đúng `24` bản ghi.
  3. In bảng 12 dòng: `Station_ID`, tọa độ `(X_m, Y_m)`, `Pump_ID`, độ ẩm đất lúc `00:00` và lúc `23:00`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* 12/12 trạm đủ 24 bản ghi; `S01` lúc `00:00` là `36.00%`, lúc `23:00` là `41.35%`.
  - *Biên:* kiểm chứng `sum(len(v["records"]) for v in stations_db.values()) == 288`.
- **Câu hỏi nhận xét:** Vì tệp `measurements.csv` được sắp xếp theo `(Timestamp, Station_ID)`, khi duyệt từ đầu đến cuối tệp và `.append()` vào `stations_db[sid]["records"]`, danh sách `records` của từng trạm đã tự động sắp theo thời gian tăng dần chưa?
- **Tiêu chí đánh giá (10 điểm):** Nạp đúng `stations_db` (3đ), kiểm chứng đủ 24 bản ghi/trạm (3đ), in bảng thẳng cột đúng số liệu `S01` (3đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `Nested Dictionary`, `sorted()`, `f-string` căn cột

### Bài 2 (BT7.2) – Lọc các bản ghi đất khô `<= 30%` và kiểm chứng quy tắc bật bơm `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Cần rà soát tất cả các thời điểm đất khô trên toàn mạng lưới và xác minh mô hình điều khiển không bỏ sót lệnh `ON` nào.
- **Mục tiêu:** Viết hàm lọc bằng Python thuần và dùng `all()` để kiểm chứng tính nhất quán điều khiển.
- **Kiến thức và cú pháp sử dụng:** List comprehension, `set`, `all()`, `len()`.
- **Dữ liệu đầu vào:** Danh sách 288 bản ghi đọc từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Viết `filter_dry_records(records, threshold=30.0)` trả về danh sách các bản ghi có `SoilMoisture_pct <= threshold`.
  2. In tổng số bản ghi khô (`20 / 288`) và tập mã trạm từng xuất hiện tình trạng khô (sắp xếp tăng dần).
  3. Kiểm chứng `all(r["Pump_Command"] == "ON" for r in dry_records)` trả về `True`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (`threshold=30.0`):* `20` bản ghi, kiểm chứng `all(...) == True`.
  - *Biên (`threshold=10.0`):* `0` bản ghi → hàm trả về `[]` không lỗi.
- **Câu hỏi nhận xét:** Ngược lại, mệnh đề `all(r["SoilMoisture_pct"] <= 30.0 for r in on_records)` có đúng là `True` không? Vì sao? (Gợi ý: vùng trễ `30%–40%`).
- **Tiêu chí đánh giá (10 điểm):** Viết hàm lọc đúng tham số mặc định (3đ), khớp `20` bản ghi và kiểm chứng `all()` (4đ), kiểm thử biên `threshold=10.0` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** List comprehension `[r for r in ... if ...]`, `set()`, `sorted()`, `all()`

### Bài 3 (BT7.3) – Tìm kiếm và sắp xếp 12 trạm theo tiêu chí kỹ thuật `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Người vận hành cần xếp hạng ngay các trạm khô nhất và các trạm phải bật máy bơm nhiều giờ nhất để lên lịch kiểm tra.
- **Mục tiêu:** Dùng `sorted(..., key=lambda ..., reverse=...)` để xếp hạng danh sách từ điển tổng hợp 12 trạm.
- **Kiến thức và cú pháp sử dụng:** `sorted()`, `key=lambda`, `reverse=True`, cắt lát `[:3]`.
- **Dữ liệu đầu vào:** `stations_db` từ BT7.1.
- **Yêu cầu thực hiện:**
  1. Tạo danh sách tóm tắt 12 trạm gồm `Station_ID`, `Temp_Mean`, `Moist_Mean`, `ON_Hours`.
  2. Sắp xếp theo `Moist_Mean` tăng dần để tìm trạm khô nhất và ẩm nhất.
  3. Sắp xếp theo `ON_Hours` giảm dần và in Top 3 trạm bật bơm nhiều giờ nhất.
- **Kết quả đầu ra & Kiểm thử:**
  - Trạm khô nhất: `S11` (`34.23%`); ẩm nhất: `S07` (`38.02%`).
  - Trạm bật bơm nhiều nhất: `S06` (`7` giờ).
- **Câu hỏi nhận xét:** Vì sao cần dùng `sorted()` trả về danh sách mới thay vì `.sort()` tại chỗ nếu ta muốn giữ nguyên thứ tự gốc `S01`–`S12`?
- **Tiêu chí đánh giá (10 điểm):** Tính đúng chỉ số cho 12 trạm (3đ), dùng chuẩn `sorted(..., key=lambda ...)` (4đ), khớp đúng `S11`, `S07`, `S06` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `sorted()`, `key=lambda x: x["Moist_Mean"]`, `reverse=True`, `[:3]`

### Bài 4 (BT7.4) – Thống kê thông số điện máy bơm riêng từng trạm `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Công suất tiêu thụ chỉ có ý nghĩa đánh giá tải máy bơm khi xét riêng các giờ máy bơm được cấp điện (`Pump_Command == "ON"`).
- **Mục tiêu:** Viết hàm `station_pump_stats(records)` tính thống kê điện khi `ON` và xử lý an toàn trường hợp trạm có `0` giờ `ON`.
- **Kiến thức và cú pháp sử dụng:** `def`, lọc theo điều kiện, `sum()`, `max()`, kiểm tra `len(on_recs) == 0`.
- **Dữ liệu đầu vào:** Danh sách `records` của từng trạm trong `stations_db`.
- **Yêu cầu thực hiện:**
  1. Lọc các bản ghi có `Pump_Command == "ON"`.
  2. Nếu không có bản ghi `ON`, trả về `0` giờ và `None` cho các trung bình/cực đại.
  3. Ngược lại tính `U_mean`, `I_mean`, `I_max`, `P_mean` (`P = U * I`) và in bảng 12 trạm.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* Bảng 12 trạm đầy đủ `ON_Hours`, `U_mean (V)`, `I_mean (A)`, `P_mean (W)`.
  - *Biên:* Truyền thử danh sách toàn bản ghi `OFF` vào `station_pump_stats()` → không phát sinh `ZeroDivisionError`.
- **Câu hỏi nhận xét:** Nếu không lọc riêng `Pump_Command == "ON"` mà lấy trung bình `Pump_Voltage_V` trên cả 24 giờ (gồm nhiều mẫu `0.00 V`), giá trị thu được sẽ bị sai lệch ý nghĩa kỹ thuật như thế nào?
- **Tiêu chí đánh giá (10 điểm):** Lọc đúng nhánh `ON` (3đ), tính chính xác 4 chỉ số điện (3đ), xử lý an toàn trường hợp `0` giờ `ON` (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `def`, list comprehension lọc `ON`, `sum`, `max`, kiểm tra `if not on_recs:`

### Bài 5 (BT7.5) – Chương trình tổng hợp và xuất báo cáo 12 trạm bằng Python thuần `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Đóng gói toàn bộ quy trình xử lý bằng Python thuần thành một kịch bản chạy độc lập và xuất tệp CSV tổng hợp.
- **Mục tiêu:** Tổ chức chương trình gồm các hàm rõ ràng, in thống kê toàn hệ thống và xuất tệp `pure_python_summary.csv`.
- **Kiến thức và cú pháp sử dụng:** `csv.DictWriter`, `if __name__ == "__main__":`, hàm điều phối.
- **Dữ liệu đầu vào:** `stations.csv` và `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Tính thống kê toàn hệ thống (`288` bản ghi, `61` `ON`, `227` `OFF`, nhiệt độ TB `27.51 °C`, độ ẩm đất TB `36.07%`).
  2. Ghép bảng tổng hợp 12 trạm đã sắp xếp theo `Moist_Mean` tăng dần.
  3. Xuất ra `pure_python_summary.csv` (đủ tiêu đề cột, `encoding="utf-8-sig"`, `newline=""`).
- **Kết quả đầu ra & Kiểm thử:** Tệp `pure_python_summary.csv` có đúng 1 dòng tiêu đề + 12 dòng dữ liệu, mở kiểm tra không lỗi phông chữ.
- **Câu hỏi nhận xét:** Qua BT7.5, hãy nêu 2 thao tác tốn nhiều vòng lặp nhất khi viết bằng Python thuần mà ta kỳ vọng các thư viện `NumPy`/`Pandas` sẽ rút gọn.
- **Tiêu chí đánh giá (10 điểm):** Tổ chức chương trình mô-đun sạch (2đ), số liệu toàn hệ thống và 12 trạm khớp đáp án (4đ), xuất CSV chuẩn không lỗi (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `csv.DictWriter`, `writeheader()`, `writerows()`, `if __name__ == "__main__":`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW7.1 – Nhóm A: Củng cố) – Truy vấn bản ghi theo trạm và khung giờ
- **Mục tiêu:** Kết hợp lọc đa điều kiện trên chuỗi thời gian và mã trạm.
- **Yêu cầu & Kiểm thử:** Viết `query_records(records, station_id, start_hour, end_hour)` tách giờ bằng `int(r["Timestamp"][11:13])`. Kiểm thử với `("S01", 8, 16)` (đúng `9` bản ghi) và trường hợp biên `("S01", 20, 10)` (`start > end` → `[]`).
- **Câu hỏi nhận xét:** Vì sao cách cắt chuỗi `Timestamp[11:13]` chỉ an toàn khi mọi dòng đều tuân thủ đúng định dạng chuẩn `YYYY-MM-DD HH:MM:SS`?

> **Hàm / cú pháp gợi ý:** Cắt chuỗi `ts[11:13]`, `int()`, list comprehension

### Bài tập về nhà 2 (HW7.2 – Nhóm B: Mở rộng tùy chọn) – Tính chiều dài tuyến cáp theo lưới hàng–cột
- **Mục tiêu:** Vận dụng tọa độ `(X_m, Y_m)` từ `stations.csv` vào bài toán hình học lưới trạm.
- **Yêu cầu & Kiểm thử:** Tính tổng chiều dài nối 3 hàng ngang (`S01->S04`, `S05->S08`, `S09->S12`) cộng 2 đoạn nối dọc (`S01->S05->S09`) bằng `math.hypot()`. Kết quả kiểm chứng: `3 × 30 + 2 × 10 = 110.00 m`.
- **Câu hỏi nhận xét:** Nếu chỉ nối giữa 2 trạm đầu cuối `S01` và `S12` có các đường chéo `14.14 m`, chiều dài ngắn nhất sẽ nhỏ hơn hay lớn hơn `50 m`?

> **Hàm / cú pháp gợi ý:** `import math`, `math.hypot(x2 - x1, y2 - y1)`, `for`

### Bài tập về nhà 3 (HW7.3 – Nhóm C: Cầu nối sang Buổi 08) – Trải nghiệm phép nhân vectơ hóa với `NumPy`
- **Mục tiêu:** Tạo cầu nối trực quan giữa vòng lặp Python thuần và phép toán mảng `NumPy`.
- **Yêu cầu:** Cài đặt phép nhân 5 phần tử `u * i` bằng `numpy.array` và so sánh số dòng mã với vòng lặp `for` ở BT7.4.
- **Câu hỏi nhận xét:** Ngoài việc viết gọn hơn, vì sao `NumPy` xử lý nhanh hơn `list` Python khi số mẫu tăng lên hàng chục nghìn?

> **Hàm / cú pháp gợi ý:** `import numpy as np`, `np.array([...])`, phép nhân `u * i`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK04, SK05, SK06):** Xây dựng trọn vẹn quy trình lọc, tìm kiếm, sắp xếp, tổng hợp theo nhóm và xuất CSV bằng Python thuần.
- **Rubric chấm điểm tham khảo Buổi 07 (thang 10 điểm):**
  - Kế thừa và duyệt chính xác cấu trúc `stations_db`: `2.0 đ`
  - Lọc, tìm kiếm và sắp xếp đúng bằng `sorted(..., key=lambda ...)`: `3.0 đ`
  - Tính thống kê riêng từng trạm an toàn (xử lý `0` giờ `ON`): `2.5 đ`
  - Xuất `pure_python_summary.csv` chuẩn và kiểm thử biên: `1.5 đ`
  - Trả lời chặt chẽ câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT7.1–BT7.2) | *Khá* (BT7.3) | *Tốt* (BT7.4–BT7.5) | *Mở rộng* (đủ HW7.1–HW7.3).
