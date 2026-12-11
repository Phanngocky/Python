# BUỔI 05: ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 6 – Đọc, ghi và xử lý tệp TXT, CSV](../Ly_Thuyet/Chuong_06_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md)
- **Vị trí trong tiến trình 12 buổi:** Chuyển từ dữ liệu nhập tay/tạo sẵn trong RAM sang đọc, kiểm định chất lượng và ghi tệp dữ liệu thực tế `TXT`/`CSV` của hệ thống 12 trạm.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Đọc và ghi tệp văn bản `.txt` an toàn bằng khối `with open(..., encoding="utf-8")`.
2. Đọc và ghi tệp bảng `.csv` bằng thư viện chuẩn `csv` (`csv.DictReader`, `csv.DictWriter`) không cần Pandas/NumPy.
3. Phân biệt và phát hiện đủ **5 nhóm lỗi dữ liệu** trên `measurements_missing.csv`: dữ liệu thiếu, dữ liệu sai kiểu (`"ERR"`, `"N/A"`), dữ liệu ngoài miền vật lý, mã trạm không tồn tại (`S99`) và dấu hiệu bất đồng bộ lệnh–điện.
4. Xuất tệp dữ liệu sạch và tệp báo cáo kiểm định mà không ghi đè dữ liệu gốc.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Đọc/ghi tệp `TXT`, `CSV`, chế độ `r/w/a`, ngoại lệ `ValueError`/`FileNotFoundError` (Chương 6) | Điều kiện, vòng lặp, chuỗi, `list`, hàm `def` (Buổi 01–04) | `with open(...)`, `csv.DictReader`, `csv.DictWriter`, `try – except ValueError` khi ép kiểu từ CSV |

> **Giới hạn bắt buộc của Buổi 05:** Chỉ dùng Python chuẩn và mô-đun `csv`; **không** dùng `Pandas` hoặc `NumPy` trong các bài bắt buộc.

## 4. Công cụ và dữ liệu sử dụng
- **Tệp dữ liệu chuẩn (từ LMS / [`data/He_12_Tram/`](data/He_12_Tram/)):**
  - `stations.csv` (12 dòng × 6 cột): danh mục 12 trạm `S01`–`S12` và 12 máy bơm `P01`–`P12` (`12.0 V`, `1.5 A` giả định mô phỏng).
  - `measurements.csv` (288 dòng chuẩn × 8 cột): sắp xếp theo `(Timestamp, Station_ID)`, chu kỳ lấy mẫu `1 giờ/mẫu` (lưu ý: chu kỳ lấy mẫu giám sát không mặc định là chu kỳ điều khiển).
  - `measurements_missing.csv` (288 dòng × 8 cột): giữ nguyên 288 dòng để đối chiếu trực tiếp, chứa 22 dòng có lỗi được phân loại rõ.
- **Quy ước thư mục làm việc:** Mở thư mục `Thuc_Hanh/` làm thư mục làm việc (nếu chạy từ thư mục gốc dự án thì đổi đường dẫn thành `Thuc_Hanh/data/He_12_Tram/...`). **Không** ghi đè tệp chuẩn trong `data/He_12_Tram/`; các tệp xuất ra (`station_config.txt`, `clean_measurements.csv`, `audit_report.txt`, `pump_alerts.log`) lưu ở thư mục làm việc hoặc thư mục `outputs/`.

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT5.1) – Đọc tệp cấu hình trạm dạng văn bản TXT `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Trước khi nạp tệp đo lường, hệ thống thường đọc tệp cấu hình văn bản có dòng chú thích bắt đầu bằng `#`.
- **Mục tiêu:** Sử dụng `with open(..., "r", encoding="utf-8")` để đọc tệp văn bản, bỏ qua dòng trống và dòng chú thích.
- **Kiến thức và cú pháp sử dụng:** `with open`, vòng lặp `for line in f`, `.strip()`, `.startswith("#")`, `.split(",")`.
- **Dữ liệu đầu vào:** Tạo tệp `station_config.txt` theo đúng nội dung mẫu sau:

```text
# Station_ID,X_m,Y_m,Pump_ID,Pump_RatedVoltage_V,Pump_RatedCurrent_A

S01,10,10,P01,12.0,1.5
S02,20,10,P02,12.0,1.5
S03,30,10,P03,12.0,1.5
```
- **Yêu cầu thực hiện:**
  1. Tạo tệp `station_config.txt` trong thư mục làm việc.
  2. Viết chương trình mở tệp, bỏ qua dòng trống và dòng bắt đầu bằng `#`.
  3. Tách các trường bằng dấu phẩy và in thông tin từng trạm kèm tổng số trạm hợp lệ đọc được.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* đọc đúng 3 trạm `S01`, `S02`, `S03`.
  - *Trường hợp biên:* tệp chỉ có dòng chú thích và dòng trống → in `0` trạm hợp lệ (không báo lỗi).
  - *Trường hợp không hợp lệ:* thử mở tên tệp không tồn tại và bắt `FileNotFoundError` để in thông báo thân thiện.

<pre>
Đọc tệp cấu hình: station_config.txt
Trạm S01 | Tọa độ (10, 10) m | Máy bơm P01 (12.0 V - 1.5 A)
Trạm S02 | Tọa độ (20, 10) m | Máy bơm P02 (12.0 V - 1.5 A)
Trạm S03 | Tọa độ (30, 10) m | Máy bơm P03 (12.0 V - 1.5 A)
Tổng số trạm hợp lệ đọc được: 3
</pre>

- **Câu hỏi nhận xét:** Vì sao nên dùng khối `with open(...)` thay vì gọi `open()` và `close()` thủ công?
- **Bảng kiểm chất lượng thực hiện:** Tạo và đọc tệp đúng `utf-8` (3đ), lọc đúng dòng trống và `#` (3đ), xử lý trường hợp tệp rỗng/không tồn tại (2đ), trình bày và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `with open(..., encoding="utf-8")`, `.strip()`, `.startswith("#")`, `.split(",")`, `FileNotFoundError`

### Bài 2 (BT5.2) – Đọc tệp `measurements.csv` và tính thống kê cơ bản `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa phép tính thống kê ở Buổi 03–04 nhưng nạp dữ liệu trực tiếp từ tệp CSV 288 bản ghi của cả 12 trạm.
- **Mục tiêu:** Đọc tệp CSV bằng `csv.DictReader`, chuyển đúng kiểu số và tính các chỉ số tổng hợp toàn hệ thống.
- **Kiến thức và cú pháp sử dụng:** `import csv`, `csv.DictReader`, `float()`, `sum()`, `min()`, `max()`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements.csv` (288 dòng, 8 cột).
- **Yêu cầu thực hiện:**
  1. Đọc toàn bộ các dòng từ `measurements.csv`.
  2. Tính tổng số bản ghi (`288`), nhiệt độ trung bình/min/max (`°C`), độ ẩm đất trung bình (`%`).
  3. Đếm số bản ghi có `Pump_Command == "ON"` và `"OFF"`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Kết quả đối chiếu trên `measurements.csv`:* Tổng `288` dòng; `ON = 61`, `OFF = 227`; `Temperature_C`: TB `27.51 °C` (Min `21.28`, Max `33.61`); `SoilMoisture_pct`: TB `36.07%`.
  - *Trường hợp biên:* Kiểm tra tổng `ON + OFF == 288`.
- **Câu hỏi nhận xét:** Vì sao mọi giá trị đọc ra từ `csv.DictReader` đều có kiểu `str` dù trong tệp CSV trông như số thực?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng tệp bằng `csv.DictReader` (2đ), ép kiểu chính xác (2đ), kết quả khớp hoàn toàn số liệu đối chiếu (4đ), trình bày và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `import csv`, `csv.DictReader`, `float()`, `sum()`, `min()`, `max()`

### Bài 3 (BT5.3) – Đối chiếu danh sách 12 trạm giữa `stations.csv` và `measurements.csv` `[M3 – Kết hợp | 25 phút]`
- **Bối cảnh kỹ thuật:** Trong hệ thống nhiều trạm, cần xác minh tính đầy đủ của dữ liệu (mỗi trạm phải đủ 24 mẫu trong 1 ngày và không có trạm lạ).
- **Mục tiêu:** Đọc đồng thời hai tệp CSV, lấy danh mục mã trạm chuẩn từ `stations.csv` và kiểm đếm số mẫu của từng trạm trong `measurements.csv`.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `list`, vòng lặp `for`, định dạng cột.
- **Dữ liệu đầu vào:** `stations.csv` (12 dòng) và `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc danh sách `valid_stations` từ `stations.csv` (`S01`–`S12`).
  2. Đếm số bản ghi của từng trạm trong `measurements.csv`.
  3. In bảng 12 dòng gồm `Station_ID`, `Pump_ID`, `Số bản ghi` và xác nhận tất cả đều bằng `24`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường (`measurements.csv`):* 12/12 trạm đều có đúng `24` bản ghi.
  - *Trường hợp kiểm thử bổ sung:* Chạy lại hàm đếm trên `measurements_missing.csv` để thấy `S01` chỉ còn `22` bản ghi (vì 2 bản ghi đã bị thay thành `S99`).
- **Câu hỏi nhận xét:** Vì sao không nên viết cứng danh sách `["S01", ..., "S12"]` trong mã nguồn mà nên đọc trực tiếp từ `stations.csv`?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 2 tệp (3đ), đếm chính xác cho 12 trạm (4đ), kiểm thử trên cả 2 tệp dữ liệu (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `list`, vòng lặp `for`, định dạng cột `f-string`

### Bài 4 (BT5.4) – Kiểm định 5 nhóm lỗi dữ liệu trên `measurements_missing.csv` `[M4 – Phân tích | 40 phút]`
- **Bối cảnh kỹ thuật:** Dữ liệu đo thực địa có thể phát sinh ô trống, chuỗi sai kiểu (`"ERR"`, `"N/A"`), số đo ngoài miền vật lý, sai mã trạm (`S99`) hoặc dấu hiệu bất đồng bộ giữa lệnh bơm và số đo điện.
- **Mục tiêu:** Xây dựng quy trình rà soát và phân loại chính xác 5 nhóm lỗi trên `measurements_missing.csv` (288 dòng) mà không làm mất dấu `Sample_ID`.
- **Kiến thức và cú pháp sử dụng:** `csv.DictReader`, `try – except ValueError`, `if – elif – else`, các danh sách lưu `Sample_ID`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements_missing.csv` (288 dòng) và `stations.csv`.
- **Yêu cầu thực hiện:**
  1. Đọc danh mục `valid_stations` từ `stations.csv`.
  2. Duyệt từng dòng của `measurements_missing.csv` và kiểm tra theo **đúng thứ tự ưu tiên** 5 nhóm lỗi được thiết kế trong bộ dữ liệu mô phỏng (nếu dùng `if – elif – else`, mỗi bản ghi được xếp vào nhóm lỗi đầu tiên thỏa mãn; lưu ý `Sample_ID` là mã định danh, không thuộc nhóm đại lượng đo kiểm tra miền vật lý):
     - *Nhóm 1 – Thiếu giá trị (`""`)* ở bất kỳ cột số nào.
     - *Nhóm 2 – Sai kiểu dữ liệu* (không ép được sang `float` bằng `try – except ValueError`).
     - *Nhóm 3 – Mã trạm không tồn tại* (`Station_ID not in valid_stations`).
     - *Nhóm 4 – Ngoài miền vật lý* (`Temperature_C` ngoài `[-10, 60] °C` hoặc `SoilMoisture_pct` ngoài `[0, 100]%`).
     - *Nhóm 5 – Dấu hiệu bất đồng bộ lệnh–điện* (so với khoảng mô phỏng bình thường: `ON` phải có `11.4 <= U <= 12.6` và `1.20 <= I <= 1.80`; `OFF` phải có `U == 0` và `I == 0`).
  3. In số lượng và danh sách `Sample_ID` của từng nhóm lỗi.
  - *Mã khung gợi ý cho BT5.4 – BT5.5 (sinh viên hoàn thiện phần `# TODO`):*

```python
import csv

def audit_measurements(meas_path, stations_path):
    # TODO 1: Đọc stations_path -> tập valid_stations
    # TODO 2: Khởi tạo 5 danh sách ID lỗi và danh sách clean_rows
    # TODO 3: Duyệt csv.DictReader(meas_path), kiểm tra theo thứ tự ưu tiên 1 -> 5
    # return clean_rows, error_dict
    pass
```
- **Kết quả đầu ra & Kiểm thử (đối chiếu chính xác với `measurements_missing.csv`):**
  - Nhóm 1 (Thiếu giá trị): `8` dòng → `Sample_ID = [15, 29, 42, 55, 140, 175, 190, 225]`.
  - Nhóm 2 (Sai kiểu `"ERR"`, `"N/A"`): `2` dòng → `Sample_ID = [68, 210]`.
  - Nhóm 3 (Sai mã trạm `S99`): `2` dòng → `Sample_ID = [145, 277]`.
  - Nhóm 4 (Ngoài miền vật lý): `3` dòng → `Sample_ID = [80, 152, 235]`.
  - Nhóm 5 (Dấu hiệu bất đồng bộ lệnh–điện): `7` dòng → `Sample_ID = [16, 23, 36, 58, 92, 143, 161]`.
  - Tổng số dòng sạch hoàn toàn: `266 / 288` dòng.
- **Câu hỏi nhận xét:** Vì sao khi gặp dòng có `Pump_Command = ON` nhưng `Pump_Current_A = 0.00 A`, ta chỉ ghi nhận là **dấu hiệu bất thường trong dữ liệu mô phỏng** chứ không kết luận ngay máy bơm đã cháy cuộn dây?
- **Bảng kiểm chất lượng thực hiện:** Bắt đúng lỗi thiếu và sai kiểu không sập chương trình (3đ), phát hiện đủ 5 nhóm khớp `Sample_ID` đối chiếu (4đ), giữ nguyên dữ liệu gốc (1đ), trả lời câu hỏi nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `try – except ValueError`, `if – elif – else`, danh sách lưu `Sample_ID`

### Bài 5 (BT5.5) – Xuất tệp dữ liệu sạch và báo cáo kiểm định `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Sau bước kiểm định, kỹ sư cần lưu bản sao sạch phục vụ tính toán tiếp theo và giữ lại biên bản lỗi để đối soát.
- **Mục tiêu:** Ghi tệp CSV sạch (`clean_measurements.csv`) và tệp báo cáo văn bản (`audit_report.txt`), sau đó đọc kiểm chứng lại tệp đầu ra.
- **Kiến thức và cú pháp sử dụng:** `csv.DictWriter`, `writeheader()`, `writerows()`, `with open(..., "w", encoding="utf-8")`.
- **Dữ liệu đầu vào:** Kết quả phân loại từ BT5.4.
- **Yêu cầu thực hiện:**
  1. Ghi `266` dòng hoàn toàn sạch ra `clean_measurements.csv` (đủ 8 cột tiêu đề chuẩn).
  2. Ghi báo cáo kiểm định ra `audit_report.txt` gồm tổng số dòng đầu vào (`288`), số dòng sạch (`266`), số dòng và danh sách `Sample_ID` của từng nhóm lỗi.
  3. Mở đọc lại `clean_measurements.csv` để xác nhận số dòng ghi ra đúng bằng `266` và không bị dòng trắng thừa (`newline=""`).
- **Kết quả đầu ra & Kiểm thử:** Hai tệp `clean_measurements.csv` và `audit_report.txt` tồn tại, mở được bằng trình soạn thảo/Excel không lỗi tiếng Việt và không chứa dòng rỗng xen kẽ.
- **Câu hỏi nhận xét:** Nếu quên tham số `newline=""` khi mở tệp ghi CSV trên Windows, tệp xuất ra sẽ gặp hiện tượng gì?
- **Bảng kiểm chất lượng thực hiện:** Ghi đúng `clean_measurements.csv` đủ 8 cột và `266` dòng (4đ), báo cáo `audit_report.txt` đầy đủ 5 nhóm lỗi (3đ), có bước đọc kiểm chứng lại tệp (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `csv.DictWriter`, `writeheader()`, `writerows()`, `newline=""`, `encoding="utf-8"`


---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW5.1 – Bài A – Củng cố (bắt buộc)) – Ghi nối tiếp nhật ký cảnh báo (`append`)
- **Mục tiêu:** Thực hành chế độ ghi nối tiếp `mode="a"` mà không xóa lịch sử cũ.
- **Yêu cầu & Kiểm thử:** Lọc riêng một loại dấu hiệu cụ thể là `Pump_Command == "ON"` nhưng `Pump_Current_A == 0.0` (không phải nhật ký tổng hợp mọi lỗi điện) trong `measurements_missing.csv` (`Sample_ID = [16, 92]`) và ghi nối tiếp vào `pump_alerts.log`. Chạy chương trình 2 lần và xác nhận số dòng trong `pump_alerts.log` tăng gấp đôi.
- **Câu hỏi nhận xét:** Khác biệt cốt lõi giữa `mode="w"` và `mode="a"` khi ghi nhật ký vận hành thiết bị là gì?

> **Hàm / cú pháp gợi ý:** `open(..., "a", encoding="utf-8")`, `csv.DictReader`

### Bài tập về nhà 2 (HW5.2 – Bài B – Mở rộng (khuyến khích)) – Kiểm chứng công thức quy đổi trên `adc_measurements.csv`
- **Mục tiêu:** Áp dụng đọc CSV vào tệp riêng `adc_measurements.csv` (288 dòng) và kiểm tra tính nhất quán số học.
- **Yêu cầu & Kiểm thử:** Đọc `adc_measurements.csv`, tính lại `v_calc = int(ADC_Value) / 4095 * 3.3`, tìm sai số lớn nhất `max(|v_calc - float(Sensor_Output_V)|)` và xác nhận nhỏ hơn `0.0002 V` (đồng thời kiểm tra toàn bộ `ADC_Value` nằm trong `[0, 4095]`).
- **Câu hỏi nhận xét:** Vì sao tệp `adc_measurements.csv` phải tách riêng khỏi `measurements.csv` thay vì gộp chung điện áp cảm biến vào cột `Pump_Voltage_V`?

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `int()`, `float()`, `abs()`, `max()`

### Bài tập về nhà 3 (HW5.3 – Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 06) – Phân tích hạn chế của nhiều `list` rời khi quản lý 12 trạm
- **Mục tiêu:** Tạo động lực sư phạm cho kiểu `Dictionary` ở Buổi 06.
- **Yêu cầu:** Từ BT5.3, liệt kê ít nhất 2 rủi ro khi dùng 5 `list` rời (`station_ids`, `xs`, `ys`, `pump_ids`, `counts`) để lưu thông tin 12 trạm, và viết phác thảo cấu trúc cặp `khóa : giá trị` cho trạm `S01`.
- **Câu hỏi nhận xét:** Nếu chỉ biết mã trạm `"S07"`, thao tác tra cứu trên `list` và trên `dict` khác nhau như thế nào?

> **Hàm / cú pháp gợi ý:** Ánh xạ `Station_ID -> dict thông tin trạm` (chuẩn bị cho Buổi 06)


---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK05, SK08, SK11):** Đọc/ghi tệp `TXT`/`CSV`, kiểm định đầy đủ 5 nhóm lỗi dữ liệu đo, bảo toàn tính toàn vẹn dữ liệu gốc và nhận thức giới hạn kết luận từ dữ liệu mô phỏng.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 05 (thang 10 điểm):**
  - Đọc/ghi tệp đúng mã hóa `utf-8` và `newline=""`: `2.0 đ`
  - Phân biệt và bắt đúng 5 nhóm lỗi không sập chương trình: `3.5 đ`
  - Kết quả đếm và danh sách `Sample_ID` khớp đáp án chuẩn: `2.5 đ`
  - Tổ chức mã nguồn rõ ràng, không ghi đè tệp gốc: `1.0 đ`
  - Trả lời chặt chẽ câu hỏi nhận xét kỹ thuật: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT5.1–BT5.3) | *Khá* (BT5.4 đủ 5 nhóm lỗi) | *Tốt* (BT5.5 kèm đọc kiểm chứng) | *Mở rộng* (đủ HW5.1–HW5.3).
