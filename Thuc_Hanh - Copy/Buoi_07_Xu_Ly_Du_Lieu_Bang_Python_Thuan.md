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
3. Tính thống kê thông số điện riêng từng trạm (xử lý an toàn trạm có `0` mẫu ghi nhận lệnh `ON`) và xuất bảng tổng hợp 12 trạm ra tệp CSV bằng Python thuần.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Lọc bằng list comprehension, `sorted()` với `key=lambda`, `all()/any()`, tổng hợp nhóm bằng Python thuần (Chương 8) | `csv.DictReader/DictWriter`, `Nested Dictionary` `stations_db` (Buổi 05–06) | Chuỗi thao tác lọc – sắp xếp – thống kê theo nhóm – xuất báo cáo toàn hệ thống bằng Python thuần |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** Chỉ dùng thư viện chuẩn Python (`csv`, `math`); **chưa** dùng `NumPy` hay `Pandas`.
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** [`data/He_12_Tram/stations.csv`](data/He_12_Tram/stations.csv) (12 dòng) và [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 dòng sắp xếp theo `(Timestamp, Station_ID)`). Mỗi tệp chương trình phải tự chạy độc lập (không giả định biến trong RAM từ Buổi 06 còn tồn tại).

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_7.1 – Nạp độc lập và kiểm chứng dữ liệu đồng bộ của 12 trạm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa trực tiếp `stations_db` ở BT_TL_6.5, ta kiểm tra chuỗi 24 giờ của từng trạm trong tệp `measurements.csv` (vốn đang sắp xếp theo `(Timestamp, Station_ID)`).
- **Mục tiêu:** Nạp đầy đủ 12 trạm × 24 bản ghi và in bảng tổng quan giờ đầu (`00:00`) – giờ cuối (`23:00`) của mỗi trạm.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `Nested Dictionary`, `sorted(stations_db.keys())`.
- **Dữ liệu đầu vào:** `stations.csv` và `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Tái sử dụng hàm `load_stations_db(stations_path, meas_path)` từ Buổi 06 bằng cách đặt ở đầu chương trình (hoặc tách thành tệp `.py` dùng chung; **không** import từ notebook `.ipynb` của Buổi 06) để nạp độc lập `stations_db` cho 12 trạm.
  2. Kiểm chứng cả 3 điều kiện cấu trúc: `len(stations_db) == 12`, mỗi trạm đều có đúng `len(station["records"]) == 24`, và tổng `sum(len(v["records"]) for v in stations_db.values()) == 288` (phân biệt tổng 288 toàn hệ thống với đủ 24 bản ghi ở từng trạm).
  3. In bảng 12 dòng: `Station_ID`, tọa độ `(X_m, Y_m)`, `Pump_ID`, độ ẩm đất lúc `00:00` và lúc `23:00`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* 12/12 trạm đủ 24 bản ghi; `S01` lúc `00:00` là `36.00%`, lúc `23:00` là `41.35%`.
  - *Biên:* kiểm chứng `sum(len(v["records"]) for v in stations_db.values()) == 288`.
- **Câu hỏi nhận xét:** Vì tệp `measurements.csv` được sắp xếp theo `(Timestamp, Station_ID)`, khi duyệt từ đầu đến cuối tệp và `.append()` vào `stations_db[sid]["records"]`, danh sách `records` của từng trạm đã tự động sắp theo thời gian tăng dần chưa?
- **Bảng kiểm chất lượng thực hiện:** Nạp đúng `stations_db` (3đ), kiểm chứng đủ 24 bản ghi/trạm (3đ), in bảng thẳng cột đúng số liệu `S01` (3đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `Nested Dictionary`, `sorted()`, `f-string` căn cột

### BT_TL_7.2 – Lọc các bản ghi đất khô `<= 30%` và kiểm chứng quy tắc bật bơm `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Cần rà soát tất cả các thời điểm đất khô trên toàn mạng lưới và xác minh mô hình điều khiển không bỏ sót lệnh `ON` nào.
- **Mục tiêu:** Viết hàm lọc bằng Python thuần và dùng `all()` để kiểm chứng tính nhất quán điều khiển.
- **Kiến thức và cú pháp sử dụng:** List comprehension, `set`, `all()`, `len()`.
- **Dữ liệu đầu vào:** Danh sách 288 bản ghi đọc từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Viết `filter_dry_records(records, threshold=30.0)` trả về danh sách các bản ghi có `SoilMoisture_pct <= threshold`.
  2. In tổng số bản ghi khô (`20 / 288`) và tập mã trạm từng xuất hiện tình trạng khô (sắp xếp tăng dần).
  3. Kiểm chứng bằng nhánh bảo vệ rỗng: chỉ kết luận `all(r["Pump_Command"] == "ON" for r in dry_records)` khi `len(dry_records) > 0`; nếu rỗng thì in thông báo `"Không có bản ghi để kiểm chứng"` (vì `all([]) == True` trong Python).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (`threshold=30.0`):* `20` bản ghi, kiểm chứng `all(...) == True`.
  - *Biên (`threshold=10.0`):* `0` bản ghi → hàm trả về `[]` không lỗi (lưu ý đặc biệt: trong Python `all([])` trả về `True` theo quy ước logic rỗng, nên cần kiểm tra `len(dry_records) > 0` trước khi kết luận).
- **Câu hỏi nhận xét:** Ngược lại, mệnh đề `all(r["SoilMoisture_pct"] <= 30.0 for r in on_records)` có đúng là `True` không? Vì sao? (Gợi ý: vùng trễ `30%–40%`).
- **Bảng kiểm chất lượng thực hiện:** Viết hàm lọc đúng tham số mặc định (3đ), khớp `20` bản ghi và kiểm chứng `all()` (4đ), kiểm thử biên `threshold=10.0` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** List comprehension `[r for r in ... if ...]`, `set()`, `sorted()`, `all()`

### BT_TL_7.3 – Tìm kiếm và sắp xếp 12 trạm theo tiêu chí kỹ thuật `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Người vận hành cần xếp hạng ngay các trạm khô nhất và các trạm có số mẫu ghi nhận lệnh `ON` nhiều nhất để lên lịch kiểm tra.
- **Mục tiêu:** Dùng `sorted(..., key=lambda ..., reverse=...)` để xếp hạng danh sách từ điển tổng hợp 12 trạm.
- **Kiến thức và cú pháp sử dụng:** `sorted()`, `key=lambda`, `reverse=True`, cắt lát `[:3]`.
- **Dữ liệu đầu vào:** `stations_db` từ BT_TL_7.1.
- **Yêu cầu thực hiện:**
  1. Tạo danh sách tóm tắt 12 trạm gồm `Station_ID`, `Temp_Mean`, `Moist_Mean`, `ON_Samples`.
  2. Sắp xếp theo `Moist_Mean` tăng dần để tìm trạm khô nhất và ẩm nhất.
  3. Sắp xếp giảm dần theo `ON_Samples` và tăng dần theo `Station_ID` (`key=lambda x: (-x["ON_Samples"], x["Station_ID"])`) để kết quả xác định khi đồng hạng; tìm **tất cả** các trạm có `ON_Samples == max_on` và in Top 3.
- **Kết quả đầu ra & Kiểm thử:**
  - Trạm khô nhất: `S11` (`34.23%`); ẩm nhất: `S07` (`38.02%`).
  - Các trạm có `ON_Samples` lớn nhất (đồng hạng `7` mẫu): `S06` (`7` mẫu) và `S12` (`7` mẫu).
- **Câu hỏi nhận xét:** Vì sao cần dùng `sorted()` trả về danh sách mới thay vì `.sort()` tại chỗ nếu ta muốn giữ nguyên thứ tự gốc `S01`–`S12`?
- **Bảng kiểm chất lượng thực hiện:** Tính đúng chỉ số cho 12 trạm (3đ), dùng chuẩn `sorted(..., key=lambda ...)` có xử lý đồng hạng (4đ), khớp đúng `S11`, `S07`, `S06` & `S12` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `sorted()`, `key=lambda x: x["Moist_Mean"]`, `reverse=True`, `[:3]`

### BT_TL_7.4 – Thống kê thông số điện máy bơm riêng từng trạm `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Công suất tiêu thụ chỉ có ý nghĩa đánh giá tải máy bơm khi xét riêng các mẫu ghi nhận lệnh `ON` (`Pump_Command == "ON"`).
- **Mục tiêu:** Viết hàm `station_pump_stats(records)` tính thống kê điện khi `ON` và xử lý an toàn trường hợp trạm có `0` mẫu `ON`.
- **Kiến thức và cú pháp sử dụng:** `def`, lọc theo điều kiện, `sum()`, `max()`, kiểm tra `len(on_recs) == 0`.
- **Dữ liệu đầu vào:** Danh sách `records` của từng trạm trong `stations_db`.
- **Yêu cầu thực hiện:**
  1. Lọc các bản ghi có `Pump_Command == "ON"` (giữ nguyên điều kiện lệnh `ON`, không thay bằng `Pump_Current_A > 0`).
  2. Nếu không có bản ghi `ON`, trả về `0` mẫu và `None` cho các trung bình/cực đại (khi in bảng phải kiểm tra `is not None` trước khi định dạng số thập phân).
  3. Ngược lại, tính công suất từng bản ghi trước ($P_i = U_i \cdot I_i$) rồi tính trung bình $P_{\text{mean}} = \frac{1}{N}\sum_{i=1}^{N} U_i I_i$ (lưu ý $P_{\text{mean}} \neq U_{\text{mean}} \cdot I_{\text{mean}}$ nói chung), cùng `U_mean`, `I_mean`, `I_max` và in bảng 12 trạm.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bảng kết quả tham chiếu đầy đủ cho 12 trạm:*

| Station_ID | ON_Samples | U_mean khi ON (V) | I_mean khi ON (A) | I_max khi ON (A) | P_mean khi ON (W) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| S01 | 6 | 11.76 | 1.42 | 1.48 | 16.73 |
| S02 | 6 | 11.94 | 1.54 | 1.58 | 18.37 |
| S03 | 3 | 11.92 | 1.58 | 1.63 | 18.88 |
| S04 | 6 | 12.13 | 1.40 | 1.45 | 16.97 |
| S05 | 3 | 11.77 | 1.48 | 1.56 | 17.46 |
| S06 | 7 | 11.97 | 1.56 | 1.64 | 18.69 |
| S07 | 3 | 12.15 | 1.46 | 1.50 | 17.74 |
| S08 | 6 | 12.12 | 1.52 | 1.57 | 18.45 |
| S09 | 3 | 11.83 | 1.52 | 1.54 | 17.98 |
| S10 | 6 | 11.93 | 1.43 | 1.48 | 17.01 |
| S11 | 5 | 12.05 | 1.48 | 1.53 | 17.85 |
| S12 | 7 | 12.17 | 1.57 | 1.61 | 19.10 |

  - *Biên:* Truyền thử danh sách toàn bản ghi `OFF` vào `station_pump_stats()` → không phát sinh `ZeroDivisionError`.
- **Câu hỏi nhận xét:** Nếu không lọc riêng `Pump_Command == "ON"` mà lấy trung bình `Pump_Voltage_V` trên cả 24 giờ (gồm nhiều mẫu `0.00 V`), giá trị thu được sẽ bị sai lệch ý nghĩa kỹ thuật như thế nào?
- **Bảng kiểm chất lượng thực hiện:** Lọc đúng nhánh `ON` (3đ), tính chính xác 4 chỉ số điện (3đ), xử lý an toàn trường hợp `0` mẫu `ON` (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `def`, list comprehension lọc `ON`, `sum`, `max`, kiểm tra `if not on_recs:`

### BT_TL_7.5 – Chương trình tổng hợp và xuất báo cáo 12 trạm bằng Python thuần `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Đóng gói toàn bộ quy trình xử lý bằng Python thuần thành một kịch bản chạy độc lập và xuất tệp CSV tổng hợp.
- **Mục tiêu:** Tổ chức chương trình gồm các hàm rõ ràng, in thống kê toàn hệ thống và xuất tệp `pure_python_summary.csv`.
- **Kiến thức và cú pháp sử dụng:** `csv.DictWriter`, `if __name__ == "__main__":`, hàm điều phối.
- **Dữ liệu đầu vào:** `stations.csv` và `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Tính thống kê toàn hệ thống (`288` bản ghi, `61` `ON`, `227` `OFF`, nhiệt độ TB `27.51 °C`, độ ẩm đất TB `36.07%`).
  2. Ghép bảng tổng hợp 12 trạm đã sắp xếp theo `Moist_Mean_pct` tăng dần (`assert len(summary) == 12`).
  3. Xuất ra `pure_python_summary.csv` ở thư mục làm việc (`encoding="utf-8-sig"`, `newline=""`) với đúng **10 cột theo thứ tự**: `Station_ID`, `X_m`, `Y_m`, `Temp_Mean_C`, `Moist_Mean_pct`, `ON_Samples`, `U_Mean_ON_V`, `I_Mean_ON_A`, `I_Max_ON_A`, `P_Mean_ON_W` (nếu giá trị là `None` thì ghi chuỗi rỗng `""`, không ghi `"None"`).
  4. Mở đọc lại `pure_python_summary.csv` bằng `csv.DictReader` để xác nhận đủ `12` dòng dữ liệu và đúng thứ tự 10 cột.
  - *Mã khung gợi ý cho BT_TL_7.5:*

```python
def export_summary_csv(summary_rows, out_path="pure_python_summary.csv"):
    # TODO: Dùng csv.DictWriter ghi header và 12 dòng tổng hợp
    pass
```
- **Kết quả đầu ra & Kiểm thử:** Tệp `pure_python_summary.csv` có đúng 1 dòng tiêu đề + 12 dòng dữ liệu, mở kiểm tra không lỗi phông chữ.
- **Câu hỏi nhận xét:** Qua BT_TL_7.5, hãy nêu 2 thao tác tốn nhiều vòng lặp nhất khi viết bằng Python thuần mà ta kỳ vọng các thư viện `NumPy`/`Pandas` sẽ rút gọn.
- **Bảng kiểm chất lượng thực hiện:** Tổ chức chương trình mô-đun sạch (2đ), số liệu toàn hệ thống và 12 trạm khớp đáp án (4đ), xuất CSV chuẩn không lỗi (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `csv.DictWriter`, `writeheader()`, `writerows()`, `if __name__ == "__main__":`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_7.1 (Bài A – Củng cố (bắt buộc)) – Truy vấn bản ghi theo trạm và khung giờ
- **Mục tiêu:** Kết hợp lọc đa điều kiện trên chuỗi thời gian và mã trạm.
- **Yêu cầu & Kiểm thử:** Viết `query_records(records, station_id, start_hour, end_hour)` tách giờ bằng `int(r["Timestamp"][11:13])` với điều kiện bao gồm hai đầu mút `start_hour <= hour <= end_hour`. Kiểm thử với `("S01", 8, 16)` (đúng `9` bản ghi) và trường hợp biên `("S01", 20, 10)` (`start > end` → `[]`).
- **Câu hỏi nhận xét:** Vì sao cách cắt chuỗi `Timestamp[11:13]` chỉ an toàn khi mọi dòng đều tuân thủ đúng định dạng chuẩn `YYYY-MM-DD HH:MM:SS` (nếu định dạng thay đổi cần dùng `datetime` ở phần mở rộng)?

> **Hàm / cú pháp gợi ý:** Cắt chuỗi `ts[11:13]`, `int()`, list comprehension

### BT_VN_7.2 (Bài B – Mở rộng (khuyến khích) tùy chọn) – Tính chiều dài tuyến dây theo một cấu hình kết nối xác định (không phải tối ưu tổng quát)
- **Mục tiêu:** Vận dụng tọa độ `(X_m, Y_m)` từ `stations.csv` vào bài toán hình học lưới trạm.
- **Yêu cầu & Kiểm thử:** Tính tổng chiều dài nối 3 hàng ngang (`S01->S04`, `S05->S08`, `S09->S12`) cộng 2 đoạn nối dọc (`S01->S05->S09`) bằng `math.hypot()`. Kết quả kiểm chứng: `3 × 30 + 2 × 10 = 110.00 m`.
- **Câu hỏi nhận xét:** Nếu chỉ xét kết nối trực tiếp giữa hai trạm đầu cuối `S01` và `S12` (có đoạn chéo $14.14\text{ m}$), tổng chiều dài đường nối giữa hai trạm này sẽ nhỏ hơn hay lớn hơn `50 m` (lưu ý đây không phải là phương án thay thế cho mạng nối đủ 12 trạm)?

> **Hàm / cú pháp gợi ý:** `import math`, `math.hypot(x2 - x1, y2 - y1)`, `for`

### BT_VN_7.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 08) – Trải nghiệm phép nhân vectơ hóa với `NumPy`
- **Mục tiêu:** Tạo cầu nối trực quan giữa vòng lặp Python thuần và phép toán mảng `NumPy`.
- **Yêu cầu:** Trên cùng bộ dữ liệu `u = [12.0, 11.8, 12.1, 11.9, 12.0]` và `i = [1.5, 1.4, 1.6, 1.5, 1.3]`, cài đặt phép nhân `u * i` bằng `numpy.array`, đối chiếu cùng kết quả với vòng lặp `for` Python thuần và so sánh độ gọn mã nguồn (không kết luận `NumPy` luôn nhanh hơn trên 5 phần tử do chi phí khởi tạo mảng).
- **Câu hỏi nhận xét:** Ngoài việc viết gọn hơn, vì sao `NumPy` xử lý nhanh hơn `list` Python khi số mẫu tăng lên hàng chục nghìn?

> **Hàm / cú pháp gợi ý:** `import numpy as np`, `np.array([...])`, phép nhân `u * i`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK04, SK05, SK06):** Xây dựng trọn vẹn quy trình lọc, tìm kiếm, sắp xếp, tổng hợp theo nhóm và xuất CSV bằng Python thuần.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 07 (thang 10 điểm):**
  - Kế thừa và duyệt chính xác cấu trúc `stations_db`: `2.0 đ`
  - Lọc, tìm kiếm và sắp xếp đúng bằng `sorted(..., key=lambda ...)`: `3.0 đ`
  - Tính thống kê riêng từng trạm an toàn (xử lý `0` mẫu `ON`): `2.5 đ`
  - Xuất `pure_python_summary.csv` chuẩn và kiểm thử biên: `1.5 đ`
  - Trả lời chặt chẽ câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_7.1–BT_TL_7.2) | *Khá* (BT_TL_7.3) | *Tốt* (BT_TL_7.4–BT_TL_7.5) | *Mở rộng* (đủ BT_VN_7.1–BT_VN_7.3).
