# BUỔI 06: DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU CẢM BIẾN

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 7 – Dictionary và tổ chức dữ liệu nhiều đối tượng](../Ly_Thuyet/Chuong_07_Dictionary_Va_To_Chuc_Du_Lieu_Nhieu_Doi_Tuong.md)
- **Vị trí trong tiến trình 12 buổi:** Chuyển từ dữ liệu đơn lẻ/danh sách rời sang mô hình hóa có cấu trúc cho 12 trạm và 12 máy bơm bằng `Dictionary`, `List of Dictionaries` và `Nested Dictionary`.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Tạo, truy xuất an toàn (`.get()`), cập nhật, thêm và xóa khóa trong `Dictionary` biểu diễn thông tin 1 trạm và máy bơm riêng.
2. Phân biệt rõ khi nào nên dùng `List`, `List of Dictionaries` và `Nested Dictionary` (tra cứu trực tiếp theo khóa `Station_ID`).
3. Tổ chức đồng bộ dữ liệu tĩnh từ `stations.csv` và chuỗi 24 bản ghi đo từ `measurements.csv` vào một cấu trúc `Nested Dictionary` duy nhất cho cả 12 trạm.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Khái niệm `dict`, cặp `key: value`, các phương thức `.get()`, `.items()`, `.keys()`, `.pop()`, `Nested Dict` (Chương 7) | Đọc `stations.csv` và `measurements.csv` bằng `csv.DictReader` (Buổi 05) | Thiết kế `List of Dicts` và `Nested Dictionary` lồng `list` bản ghi cho 12 trạm |

> **Giới hạn bắt buộc của Buổi 06:** Tập trung vào cấu trúc dữ liệu `Dictionary` (không lặp lại bài tập thiết kế hàm cơ bản của Buổi 04; không dùng `Pandas`/`NumPy`).

## 4. Công cụ và dữ liệu sử dụng
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** [`data/He_12_Tram/stations.csv`](data/He_12_Tram/stations.csv) (12 trạm) và [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 bản ghi, sắp xếp theo `(Timestamp, Station_ID)`).
- **Quy ước kỹ thuật:** Mỗi trạm quản lý 1 máy bơm riêng (`P01`–`P12`, `12.0 V`, `1.5 A` giả định mô phỏng); lệnh điều khiển vùng trễ `30% / 40%` phải dựa vào trạng thái trước đó của đúng trạm tương ứng.

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT6.1) – Xây dựng và truy xuất Dictionary cho một trạm và máy bơm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Mỗi trạm có nhiều thuộc tính khác kiểu dữ liệu (chuỗi, số nguyên, số thực), phù hợp để lưu theo cặp `khóa : giá trị` thay vì chỉ số `0, 1, 2...`.
- **Mục tiêu:** Tạo `dict` cho trạm `S01`, truy xuất an toàn khóa có sẵn và khóa chưa có bằng `.get()`, thêm khóa dẫn xuất.
- **Kiến thức và cú pháp sử dụng:** `dict`, `.items()`, `.get(key, default)`, gán khóa mới.
- **Dữ liệu đầu vào:** Thông tin trạm `S01` (`X_m=10`, `Y_m=10`, `Pump_ID="P01"`, `Pump_RatedVoltage_V=12.0`, `Pump_RatedCurrent_A=1.5`, `Pump_Command="OFF"`).
- **Yêu cầu thực hiện:**
  1. Khởi tạo từ điển `station_s01` với 6 khóa trên.
  2. Duyệt và in toàn bộ cặp `key : value` bằng `.items()`.
  3. Dùng `.get("Last_Maintenance", "Chưa ghi nhận")` để truy xuất khóa chưa tồn tại mà không gây `KeyError`.
  4. Tính và bổ sung khóa `"Rated_Power_W"` bằng `Pump_RatedVoltage_V * Pump_RatedCurrent_A`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `station_s01["Rated_Power_W"] == 18.0`.
  - *Trường hợp biên / không tồn tại:* truy xuất khóa `"Last_Maintenance"` trả về `"Chưa ghi nhận"`.
- **Câu hỏi nhận xét:** Điều gì xảy ra nếu dùng `station_s01["Last_Maintenance"]` thay vì `station_s01.get("Last_Maintenance", "Chưa ghi nhận")`?
- **Bảng kiểm chất lượng thực hiện:** Khởi tạo đúng tên khóa chuẩn (3đ), dùng đúng `.items()` và `.get()` (4đ), bổ sung khóa mới chính xác (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `dict`, `.items()`, `.get(key, default)`, gán khóa mới `d[key] = value`

### Bài 2 (BT6.2) – Cập nhật trạng thái một trạm theo chuỗi mẫu đo và vùng trễ `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Trạng thái hoạt động của trạm thay đổi theo từng thời điểm ghi nhận; từ điển cần lưu trạng thái mới nhất để làm căn cứ cho quy tắc vùng trễ `30% / 40%`.
- **Mục tiêu:** Cập nhật giá trị các khóa trong `dict` và sử dụng khóa `"Pump_Command"` hiện tại làm trạng thái trước đó cho bước tiếp theo (mô hình rời rạc đơn giản hóa).
- **Kiến thức và cú pháp sử dụng:** Cập nhật giá trị theo khóa `d[key] = new_val`, `if – elif – else`.
- **Dữ liệu đầu vào:** Từ điển `station_s01` (khởi tạo `Pump_Command = "OFF"`) và 3 bộ số đo nhập từ bàn phím gồm `SoilMoisture_pct` (`%`), `Pump_Voltage_V` (`V`), `Pump_Current_A` (`A`).
- **Yêu cầu thực hiện:**
  1. Ở mỗi bước cập nhật, đọc 3 giá trị đo mới và cập nhật vào `station_s01`.
  2. Dựa trên `SoilMoisture_pct` mới và `station_s01["Pump_Command"]` trước đó, cập nhật `"Pump_Command"` theo vùng trễ `30% / 40%`.
  3. Cập nhật `"Power_W" = U * I` và in lại trạng thái của `station_s01`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Chuỗi kiểm thử bắt buộc:* `28.0%` → `ON`; tiếp theo `35.0%` (vùng trễ) → giữ `ON`; tiếp theo `42.0%` → `OFF`.

<pre>
Bước 1: Độ ẩm = <b>28.0</b>% | U = <b>12.0</b> V | I = <b>1.50</b> A -> Lệnh mới: ON | P = 18.00 W
Bước 2: Độ ẩm = <b>35.0</b>% | U = <b>12.0</b> V | I = <b>1.48</b> A -> Lệnh mới: ON | P = 17.76 W
Bước 3: Độ ẩm = <b>42.0</b>% | U = <b>0.0</b> V  | I = <b>0.00</b> A -> Lệnh mới: OFF | P = 0.00 W
</pre>

- **Câu hỏi nhận xét:** Vì sao trong bài này ta phải lưu khóa `"Pump_Command"` ngay trong từ điển `station_s01` thay vì tính độc lập từ độ ẩm đất hiện tại?
- **Bảng kiểm chất lượng thực hiện:** Cập nhật đúng các khóa (3đ), xử lý đúng vùng trễ giữ trạng thái ở bước `35.0%` (4đ), tính đúng `Power_W` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** Cập nhật `dict[key] = value`, `if – elif – else`, biến trạng thái vùng trễ

### Bài 3 (BT6.3) – Quản lý thêm, sửa, xóa trạm trong từ điển mạng lưới `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Trong thực tế vận hành, hệ thống có thể bổ sung trạm mới, hiệu chỉnh thông số cấu hình hoặc tạm gỡ một trạm đang bảo trì.
- **Mục tiêu:** Thực hiện thành thạo thao tác thêm, sửa, xóa khóa trên từ điển nhiều trạm có kiểm tra an toàn.
- **Kiến thức và cú pháp sử dụng:** `in`, `not in`, `.pop(key, None)`, `.keys()`.
- **Dữ liệu đầu vào:** Từ điển `network` khởi tạo sẵn 3 trạm `S01`, `S02`, `S03`.
- **Yêu cầu thực hiện:**
  1. Thêm trạm `S04` (nếu mã đã tồn tại thì cảnh báo, không ghi đè).
  2. Sửa tạm thông số `Pump_RatedCurrent_A` của `S02` trong RAM thành `1.6` để minh họa thao tác cập nhật cấu hình (không làm thay đổi tệp chuẩn `stations.csv`).
  3. Xóa trạm `S03` bằng `.pop("S03", None)` và thử xóa mã không tồn tại `"S99"` để kiểm chứng không phát sinh `KeyError`.
  4. In danh sách các mã trạm hiện có.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* thêm `S04`, xóa `S03` → còn `['S01', 'S02', 'S04']`.
  - *Trường hợp biên / không hợp lệ:* thêm trùng `S01` bị từ chối; xóa `S99` trả về `None` và in thông báo không tìm thấy.
- **Câu hỏi nhận xét:** So với thao tác `del network["S99"]`, phương thức `network.pop("S99", None)` có ưu điểm an toàn gì?
- **Bảng kiểm chất lượng thực hiện:** Thêm có chống ghi đè (3đ), sửa đúng khóa lồng (2đ), xóa an toàn cả mã hợp lệ và `S99` (3đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `in`, `not in`, `.pop(key, None)`, `.keys()`

### Bài 4 (BT6.4) – Tổ chức 12 trạm bằng `List of Dictionaries` và so sánh với `Dictionary` `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Khi đọc `stations.csv`, `csv.DictReader` trả về từng dòng là một `dict`, tự nhiên tạo thành cấu trúc `List of Dictionaries`.
- **Mục tiêu:** Nạp `stations.csv` thành `stations_list` (12 phần tử) và đối chiếu cách truy vấn theo vị trí/điều kiện với cách truy vấn theo khóa.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `list` của `dict`, vòng lặp `for`, `if`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/stations.csv` (12 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc `stations.csv` vào `stations_list`, chuyển `X_m`, `Y_m` sang `int` và `Pump_RatedVoltage_V`, `Pump_RatedCurrent_A` sang `float`.
  2. Lọc và in các trạm nằm ở hàng giữa `Y_m == 20` (`S05`, `S06`, `S07`, `S08`).
  3. Tìm kiếm trạm có `Station_ID == "S10"` trên `stations_list` và in thông tin máy bơm tương ứng (`P10`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* hàng `Y_m == 20` có 4 trạm; `S10` ở `(20, 30) m`, bơm `P10`.
  - *Trường hợp không hợp lệ:* tìm `S99` in thông báo không tìm thấy.
- **Câu hỏi nhận xét:** Khi cần tra cứu nhanh theo `Station_ID` hàng nghìn lần, vì sao cấu trúc `dict` lấy `Station_ID` làm khóa có ưu thế tra cứu trung bình tốt hơn so với duyệt `list` tuần tự (đặc biệt khi số lượng trạm/bản ghi lớn)?
- **Bảng kiểm chất lượng thực hiện:** Đọc và chuyển đúng kiểu số (3đ), lọc đúng hàng `Y_m == 20` (3đ), tìm kiếm có xử lý `S99` (2đ), so sánh đúng `List of Dicts` và `Dict` (2đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `List of Dictionaries`, `int()`, `float()`, vòng lặp `for + if`

### Bài 5 (BT6.5) – `Nested Dictionary` quản lý trọn vẹn 12 trạm và 288 bản ghi đo `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Cần gộp thông tin cấu hình tĩnh của 12 trạm (`stations.csv`) và chuỗi 24 giờ đo của từng trạm (`measurements.csv`) vào một mô hình dữ liệu thống nhất trong bộ nhớ.
- **Mục tiêu:** Xây dựng `Nested Dictionary` `stations_db` ánh xạ mỗi `Station_ID` tới thông tin cấu hình và danh sách 24 bản ghi đo của riêng trạm đó.
- **Kiến thức và cú pháp sử dụng:** `Nested Dictionary`, `csv.DictReader`, `list.append()`, tra cứu theo khóa.
- **Dữ liệu đầu vào:** `stations.csv` (12 dòng) và `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc `stations.csv` để khởi tạo `stations_db[sid]` gồm tọa độ, thông số máy bơm và khóa `"records": []`.
  2. Đọc `measurements.csv` (288 dòng) và gắn từng bản ghi đo (đã chuyển kiểu số) vào `stations_db[sid]["records"]`.
  3. Đảm bảo đúng kiểu dữ liệu sau khi đọc CSV (`X_m`, `Y_m`: `int`; thông số định mức và đại lượng đo: `float`; mã trạm, mã bơm, `Pump_Command`: `str`). Cho người dùng nhập một mã trạm (chuẩn hóa `.strip().upper()`). Nếu tồn tại, in tọa độ, mã máy bơm, số bản ghi (`24`), nhiệt độ TB, độ ẩm đất TB và **số mẫu ghi nhận lệnh `ON` (`ON_Samples`)**; nếu không tồn tại (`S99`), in cảnh báo.
  - *Mã khung khởi tạo `stations_db`:*

```python
def load_stations_db(stations_path, meas_path):
    stations_db = {}
    # TODO 1: Đọc stations_path -> khởi tạo stations_db[sid] kèm "records": []
    # TODO 2: Đọc meas_path -> ép kiểu số và append vào stations_db[sid]["records"]
    return stations_db
```
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* nhập `S01` → `24` bản ghi, tọa độ `(10, 10) m`, bơm `P01`, nhiệt độ TB `27.19 °C`, độ ẩm đất TB `35.36%`, `ON_Samples = 6` mẫu.
  - *Trường hợp không hợp lệ:* nhập `S99` → báo `Không tồn tại mã trạm S99 trong hệ thống`.
- **Câu hỏi nhận xét:** Cấu trúc `stations_db[sid]["records"]` giải quyết được vấn đề gì so với việc giữ `stations.csv` và `measurements.csv` ở hai danh sách tách rời?
- **Bảng kiểm chất lượng thực hiện:** Khởi tạo đúng cấu trúc `Nested Dictionary` cho 12 trạm (3đ), nạp đủ 24 bản ghi/trạm không lệch mã (3đ), truy vấn và xử lý tốt mã không tồn tại (2đ), trình bày và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `Nested Dictionary`, `csv.DictReader`, `.strip().upper()`, `list.append()`


---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW6.1 – Bài A – Củng cố (bắt buộc)) – Đếm số mẫu ghi nhận lệnh `ON` (`ON_Samples`) theo từng trạm bằng `dict`
- **Mục tiêu:** Thành thạo mẫu cộng dồn tần suất `counts[sid] = counts.get(sid, 0) + 1`.
- **Yêu cầu & Kiểm thử:** Đọc `measurements.csv`, tạo từ điển `pump_on_counts` cho 12 trạm (kể cả trạm có `0` mẫu `ON` nếu có), in ra trạm có số mẫu ghi nhận lệnh `ON` nhiều nhất và ít nhất.
- **Câu hỏi nhận xét:** Vì sao cần khởi tạo sẵn giá trị `0` cho cả 12 trạm trước khi đếm thay vì chỉ thêm khóa khi gặp `Pump_Command == "ON"`?

> **Hàm / cú pháp gợi ý:** `dict.get(sid, 0) + 1`, `max(..., key=...)`, `min(..., key=...)`

### Bài tập về nhà 2 (HW6.2 – Bài B – Mở rộng (khuyến khích)) – Xây dựng từ điển tra cứu ngược từ `Pump_ID` sang `Station_ID`
- **Mục tiêu:** Biết xây dựng ánh xạ ngược phục vụ bảo trì thiết bị.
- **Yêu cầu & Kiểm thử:** Từ `stations.csv`, tạo `pump_to_station` ánh xạ `"P01" -> ("S01", 10, 10)`. Kiểm thử tra cứu `"P07"` → `("S07", 30, 20)` và mã không tồn tại `"P99"`.
- **Câu hỏi nhận xét:** Điều kiện nào để có thể tạo ánh xạ ngược 1–1 từ `Pump_ID` sang `Station_ID`? (Gợi ý: mỗi trạm có 1 máy bơm riêng, mã bơm không trùng lặp).

> **Hàm / cú pháp gợi ý:** Dictionary comprehension `{r["Pump_ID"]: ...}`, `tuple`, `.get()`

### Bài tập về nhà 3 (HW6.3 – Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 07) – Xuất từ điển tóm tắt 12 trạm phục vụ sắp xếp
- **Mục tiêu:** Chuẩn bị dữ liệu tổng hợp từ `stations_db` (BT6.5) để dùng trực tiếp cho các bài lọc, tìm kiếm, sắp xếp ở Buổi 07.
- **Yêu cầu:** Tạo từ điển `summary_by_station` ánh xạ mỗi `Station_ID` tới `{"temp_avg": ..., "moist_avg": ..., "ON_Samples": ...}` và in ra 3 trạm đầu tiên `S01`, `S02`, `S03`.
- **Câu hỏi nhận xét:** Để sắp xếp 12 trạm theo `moist_avg` tăng dần từ `summary_by_station`, ta cần truyền tham số gì cho hàm `sorted()` ở Buổi 07?

> **Hàm / cú pháp gợi ý:** `Nested Dictionary`, hàm `def`, `return` (chuẩn bị `sorted` ở Buổi 07)


---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK04, SK05):** Tổ chức dữ liệu nhiều trạm–nhiều thiết bị có cấu trúc bằng `Dictionary` và `Nested Dictionary`, tra cứu an toàn không phát sinh `KeyError`.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 06 (thang 10 điểm):**
  - Chọn đúng cấu trúc `Dict` / `List of Dicts` / `Nested Dict`: `2.5 đ`
  - Truy xuất, cập nhật, xóa an toàn (`.get()`, `.pop()`, kiểm tra `in`): `2.5 đ`
  - Nạp chính xác 12 trạm × 24 bản ghi vào `stations_db`: `3.0 đ`
  - Kiểm thử cả mã hợp lệ và `S99`: `1.0 đ`
  - Giải thích đúng ưu điểm của `Dictionary` so với `List`: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT6.1–BT6.3) | *Khá* (BT6.4) | *Tốt* (BT6.5 hoàn chỉnh) | *Mở rộng* (đủ HW6.1–HW6.3).
