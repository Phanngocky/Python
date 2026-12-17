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

### BT_TL_6.1 – Xây dựng và truy xuất Dictionary cho một trạm và máy bơm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Mỗi trạm có nhiều thuộc tính khác kiểu dữ liệu (chuỗi, số nguyên, số thực), phù hợp để lưu theo cặp `khóa : giá trị` thay vì chỉ số `0, 1, 2...`.
- **Mục tiêu:** Tạo `dict` cho trạm `S01`, truy xuất an toàn khóa có sẵn và khóa chưa có bằng `.get()`, thêm khóa dẫn xuất.
- **Kiến thức và cú pháp sử dụng:** `dict`, `.items()`, `.get(key, default)`, gán khóa mới.
- **Dữ liệu đầu vào:** Thông tin trạm `S01` (`X_m=10`, `Y_m=10`, `Pump_ID="P01"`, `Pump_RatedVoltage_V=12.0`, `Pump_RatedCurrent_A=1.5`, `Pump_Command="OFF"`).
- **Yêu cầu thực hiện:**
  1. Khởi tạo từ điển `station_s01` với 6 khóa trên.
  2. Duyệt và in toàn bộ cặp `key : value` bằng `.items()`.
  3. Dùng `.get("Last_Maintenance", "Chưa ghi nhận")` để truy xuất khóa chưa tồn tại mà không gây `KeyError` (lưu ý đây chỉ là giá trị mặc định để hiển thị, **không** tự động lưu vào `station_s01`; phân biệt trường chưa có với trường có giá trị rỗng).
  4. Tính và bổ sung khóa `"Rated_Power_W"` bằng `Pump_RatedVoltage_V * Pump_RatedCurrent_A` (công suất định mức giả định, phân biệt với `Power_W` tính từ số đo ở bài sau).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `station_s01["Rated_Power_W"] == 18.0`.
  - *Trường hợp biên / không tồn tại:* truy xuất khóa `"Last_Maintenance"` trả về `"Chưa ghi nhận"`.
- **Câu hỏi nhận xét:** Điều gì xảy ra nếu dùng `station_s01["Last_Maintenance"]` thay vì `station_s01.get("Last_Maintenance", "Chưa ghi nhận")`?
- **Bảng kiểm chất lượng thực hiện:** Khởi tạo đúng tên khóa chuẩn (3đ), dùng đúng `.items()` và `.get()` (4đ), bổ sung khóa mới chính xác (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `dict`, `.items()`, `.get(key, default)`, gán khóa mới `d[key] = value`

### BT_TL_6.2 – Cập nhật trạng thái một trạm theo chuỗi mẫu đo và vùng trễ `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Trạng thái hoạt động của trạm thay đổi theo từng thời điểm ghi nhận; từ điển cần lưu trạng thái mới nhất để làm căn cứ cho quy tắc vùng trễ `30% / 40%`.
- **Mục tiêu:** Cập nhật giá trị các khóa trong `dict` và sử dụng khóa `"Pump_Command"` hiện tại làm trạng thái trước đó cho bước tiếp theo (mô hình rời rạc đơn giản hóa).
- **Kiến thức và cú pháp sử dụng:** Cập nhật giá trị theo khóa `d[key] = new_val`, `if – elif – else`.
- **Dữ liệu đầu vào:** Từ điển `station_s01` (khởi tạo `Pump_Command = "OFF"`) và 3 bộ số đo nhập từ bàn phím gồm `SoilMoisture_pct` (`%`), `Pump_Voltage_V` (`V`), `Pump_Current_A` (`A`).
- **Yêu cầu thực hiện (theo đúng thứ tự cập nhật):**
  1. Khởi tạo `station_s01["Pump_Command"] = "OFF"`. Ở mỗi bước, lưu trạng thái `Pump_Command` trước đó, đọc bộ số liệu mô phỏng mới (`SoilMoisture_pct`, `Pump_Voltage_V`, `Pump_Current_A`) và cập nhật vào `station_s01`.
  2. Dựa trên `SoilMoisture_pct` mới và trạng thái trước đó để xác định trạng thái sau theo bảng vùng trễ `30% / 40%`:
     - `OFF` + `<= 30%` → `ON`; `OFF` + `> 30%` → giữ `OFF`.
     - `ON` + `< 40%` → giữ `ON`; `ON` + `>= 40%` → `OFF`.
  3. Cập nhật `"Pump_Command"`, tính `"Power_W" = U * I` và in lại trạng thái của `station_s01`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Chuỗi kiểm thử bắt buộc:* `28.0%` → `ON`; tiếp theo `35.0%` (vùng trễ) → giữ `ON`; tiếp theo `42.0%` → `OFF` (dữ liệu `U, I` là số liệu mô phỏng cho bài tập).
  - *Kiểm thử biên:* `OFF` tại đúng `30.0%` → `ON`; `ON` tại đúng `40.0%` → `OFF`.

<pre>
Bước 1: Độ ẩm = <b>28.0</b>% | U = <b>12.0</b> V | I = <b>1.50</b> A -> Lệnh mới: ON | P = 18.00 W
Bước 2: Độ ẩm = <b>35.0</b>% | U = <b>12.0</b> V | I = <b>1.48</b> A -> Lệnh mới: ON | P = 17.76 W
Bước 3: Độ ẩm = <b>42.0</b>% | U = <b>0.0</b> V  | I = <b>0.00</b> A -> Lệnh mới: OFF | P = 0.00 W
</pre>

- **Câu hỏi nhận xét:** Vì sao trong bài này ta phải lưu khóa `"Pump_Command"` ngay trong từ điển `station_s01` thay vì tính độc lập từ độ ẩm đất hiện tại?
- **Bảng kiểm chất lượng thực hiện:** Cập nhật đúng các khóa (3đ), xử lý đúng vùng trễ giữ trạng thái ở bước `35.0%` (4đ), tính đúng `Power_W` (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** Cập nhật `dict[key] = value`, `if – elif – else`, biến trạng thái vùng trễ

### BT_TL_6.3 – Quản lý thêm, sửa, xóa trạm trong từ điển mạng lưới `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Trong thực tế vận hành, hệ thống có thể bổ sung trạm mới, hiệu chỉnh thông số cấu hình hoặc tạm gỡ một trạm đang bảo trì.
- **Mục tiêu:** Thực hiện thành thạo thao tác thêm, sửa, xóa khóa trên từ điển nhiều trạm có kiểm tra an toàn.
- **Kiến thức và cú pháp sử dụng:** `in`, `not in`, `.pop(key, None)`, `.keys()`.
- **Dữ liệu đầu vào:** Từ điển `network` khởi tạo sẵn 3 trạm `S01`, `S02`, `S03`.
- **Yêu cầu thực hiện:**
  1. Thêm trạm `S04` có kiểm tra chống ghi đè (`if "S04" not in network:` mới thêm; nếu mã đã tồn tại thì cảnh báo, không ghi đè).
  2. Sửa tạm thông số `Pump_RatedCurrent_A` của `S02` trong RAM thành `1.6` theo đúng khóa lồng `network["S02"]["Pump_RatedCurrent_A"] = 1.6` (không viết nhầm `network["Pump_RatedCurrent_A"] = 1.6` và không làm thay đổi tệp chuẩn `stations.csv`).
  3. Xóa trạm `S03` bằng `.pop("S03", None)` và thử xóa mã không tồn tại `"S99"` để kiểm chứng không phát sinh `KeyError` (trong bài này giá trị mỗi trạm là `dict`, không phải `None`, nên `None` phân biệt rõ khóa không tồn tại).
  4. In danh sách các mã trạm hiện có.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* thêm `S04`, xóa `S03` → còn `['S01', 'S02', 'S04']`.
  - *Trường hợp biên / không hợp lệ:* thêm trùng `S01` bị từ chối; xóa `S99` trả về `None` và in thông báo không tìm thấy.
- **Câu hỏi nhận xét:** So với thao tác `del network["S99"]`, phương thức `network.pop("S99", None)` có ưu điểm an toàn gì?
- **Bảng kiểm chất lượng thực hiện:** Thêm có chống ghi đè (3đ), sửa đúng khóa lồng (2đ), xóa an toàn cả mã hợp lệ và `S99` (3đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `in`, `not in`, `.pop(key, None)`, `.keys()`

### BT_TL_6.4 – Tổ chức 12 trạm bằng `List of Dictionaries` và so sánh với `Dictionary` `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Khi đọc `stations.csv`, `csv.DictReader` trả về từng dòng là một `dict`, tự nhiên tạo thành cấu trúc `List of Dictionaries`.
- **Mục tiêu:** Nạp `stations.csv` thành `stations_list` (12 phần tử) và đối chiếu cách truy vấn theo vị trí/điều kiện với cách truy vấn theo khóa.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `list` của `dict`, vòng lặp `for`, `if`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/stations.csv` (12 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc `stations.csv` bằng `csv.DictReader` (mỗi dòng trả về là một `dict`), chủ động thêm vào `stations_list` (12 phần tử), chuyển `X_m`, `Y_m` sang `int` và `Pump_RatedVoltage_V`, `Pump_RatedCurrent_A` sang `float`.
  2. Lọc và in các trạm nằm ở hàng giữa `Y_m == 20` (`S05`, `S06`, `S07`, `S08`).
  3. Tìm kiếm trạm có `Station_ID == "S10"` trên `stations_list`, sau đó tạo thêm `stations_by_id` (`dict` lấy `Station_ID` làm khóa) để so sánh trực tiếp hai cách tra cứu (`for` trên `list` vs `stations_by_id.get("S10")`, `S99`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* hàng `Y_m == 20` có 4 trạm; `S10` ở `(20, 30) m`, bơm `P10`.
  - *Trường hợp không hợp lệ:* tìm `S99` trên cả hai cấu trúc đều không phát sinh `KeyError` và in thông báo không tìm thấy.
- **Câu hỏi nhận xét:** Khi cần tra cứu nhanh theo `Station_ID` hàng nghìn lần trên tập dữ liệu lớn, vì sao `dict` (thời gian tra cứu trung bình gần $O(1)$) phù hợp hơn duyệt `list` tuần tự, dù với chỉ `12` trạm thì thời gian chạy thực tế gần như không chênh lệch?
- **Bảng kiểm chất lượng thực hiện:** Đọc và chuyển đúng kiểu số (3đ), lọc đúng hàng `Y_m == 20` (3đ), tìm kiếm có xử lý `S99` (2đ), so sánh đúng `List of Dicts` và `Dict` (2đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `List of Dictionaries`, `int()`, `float()`, vòng lặp `for + if`

### BT_TL_6.5 – `Nested Dictionary` quản lý trọn vẹn 12 trạm và 288 bản ghi đo `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Cần gộp thông tin cấu hình tĩnh của 12 trạm (`stations.csv`) và chuỗi 24 giờ đo của từng trạm (`measurements.csv`) vào một mô hình dữ liệu thống nhất trong bộ nhớ.
- **Mục tiêu:** Xây dựng `Nested Dictionary` `stations_db` ánh xạ mỗi `Station_ID` tới thông tin cấu hình và danh sách 24 bản ghi đo của riêng trạm đó.
- **Kiến thức và cú pháp sử dụng:** `Nested Dictionary`, `csv.DictReader`, `list.append()`, tra cứu theo khóa.
- **Dữ liệu đầu vào:** `stations.csv` (12 dòng) và `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện (phân tầng 2 mức để bảo đảm thời lượng 40 phút):**
  1. *Phần bắt buộc:* Đọc `stations.csv` để khởi tạo đủ `12` khóa ngoài `stations_db[sid]` (không viết cứng 12 trạm; mỗi trạm gồm `X_m`, `Y_m`, `Pump_ID`, `Pump_RatedVoltage_V`, `Pump_RatedCurrent_A` và `"records": []`); đọc `measurements.csv` (`288` dòng), kiểm tra `if sid in stations_db:` trước khi `append` vào `stations_db[sid]["records"]`; xác nhận đủ `12` trạm × `24` bản ghi = `288`.
  2. *Phần hoàn thiện (chuyển kiểu & thống kê):* Bảo đảm đúng kiểu dữ liệu (`Sample_ID`, `X_m`, `Y_m`: `int`; thông số định mức và đại lượng đo `Temperature_C`, `SoilMoisture_pct`, `Pump_Voltage_V`, `Pump_Current_A`: `float`; `Station_ID`, `Pump_ID`, `Timestamp`, `Pump_Command`: `str`). Khi truy vấn một mã trạm (`.strip().upper()`, thử `S01` và `S99`), tính tách bạch từ `records` các chỉ số `temp_avg`, `moist_avg` và `ON_Samples` (không lẫn dữ liệu đo gốc với số liệu tổng hợp).
  - *Cấu trúc mẫu `stations_db["S01"]` và mã khung khởi tạo:*

```python
# Cấu trúc mục tiêu cho mỗi trạm trong stations_db:
# "S01": {
#     "X_m": 10, "Y_m": 10, "Pump_ID": "P01",
#     "Pump_RatedVoltage_V": 12.0, "Pump_RatedCurrent_A": 1.5,
#     "records": [...]
# }

def load_stations_db(stations_path, meas_path):
    stations_db = {}
    # TODO 1: Đọc stations_path -> khởi tạo stations_db[sid] kèm "records": []
    # TODO 2: Đọc meas_path -> kiểm tra sid in stations_db, ép kiểu số và append vào records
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

### BT_VN_6.1 (Bài A – Củng cố (bắt buộc)) – Đếm số mẫu ghi nhận lệnh `ON` (`ON_Samples`) theo từng trạm bằng `dict`
- **Mục tiêu:** Thành thạo mẫu cộng dồn tần suất `counts[sid] = counts.get(sid, 0) + 1`.
- **Yêu cầu & Kiểm thử:** Khởi tạo `pump_on_counts` với giá trị `0` cho cả `12` trạm từ `stations.csv` trước khi duyệt `measurements.csv` để cộng dồn; in tất cả các trạm đạt giá trị cực đại và cực tiểu (xử lý đúng trường hợp nhiều trạm đồng hạng).
- **Câu hỏi nhận xét:** Vì sao cần khởi tạo sẵn giá trị `0` cho cả 12 trạm trước khi đếm thay vì chỉ thêm khóa khi gặp `Pump_Command == "ON"`?

> **Hàm / cú pháp gợi ý:** `dict.get(sid, 0) + 1`, `max(..., key=...)`, `min(..., key=...)`

### BT_VN_6.2 (Bài B – Mở rộng (khuyến khích)) – Xây dựng từ điển tra cứu ngược từ `Pump_ID` sang `Station_ID`
- **Mục tiêu:** Biết xây dựng ánh xạ ngược phục vụ bảo trì thiết bị.
- **Yêu cầu & Kiểm thử:** Từ `stations.csv`, dùng vòng lặp `for` thông thường tạo `pump_to_station` ánh xạ `"P01" -> ("S01", 10, 10)` (có thể viết thêm bằng Dictionary comprehension ở phần khuyến khích). Kiểm thử tra cứu `"P07"` → `("S07", 30, 20)` và mã không tồn tại `"P99"`.
- **Câu hỏi nhận xét:** Điều kiện nào để có thể tạo ánh xạ ngược 1–1 từ `Pump_ID` sang `Station_ID` (điều gì xảy ra nếu có hai trạm dùng chung một `Pump_ID`)?

> **Hàm / cú pháp gợi ý:** Vòng lặp `for` tạo `dict`, `tuple`, `.get()` (khuyến khích mở rộng: `{r["Pump_ID"]: ...}`)

### BT_VN_6.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 07) – Xuất từ điển tóm tắt 12 trạm phục vụ sắp xếp
- **Mục tiêu:** Chuẩn bị dữ liệu tổng hợp từ `stations_db` (BT_TL_6.5) để dùng trực tiếp cho các bài lọc, tìm kiếm, sắp xếp ở Buổi 07.
- **Yêu cầu:** Lấy trực tiếp dữ liệu từ `stations_db` (đã xây dựng ở `BT_TL_6.5`, không đọc lại từ tệp CSV), xử lý an toàn trường hợp trạm có `records` rỗng, tạo từ điển `summary_by_station` ánh xạ mỗi `Station_ID` tới `{"temp_avg": ..., "moist_avg": ..., "ON_Samples": ...}` và in ra 3 trạm đầu tiên `S01`, `S02`, `S03`.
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
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_6.1–BT_TL_6.3) | *Khá* (BT_TL_6.4) | *Tốt* (BT_TL_6.5 hoàn chỉnh) | *Mở rộng* (đủ BT_VN_6.1–BT_VN_6.3).
