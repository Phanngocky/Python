# BUỔI 03: CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) và [Chương 4 – Chuỗi và List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md)
- **Vị trí trong tiến trình 12 buổi:** Mở rộng từ xử lý 1 mẫu đơn lẻ (Buổi 01–02) sang xử lý chuỗi nhiều mẫu đo bằng vòng lặp `for/while`, thao tác chuỗi và `list`.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Dùng vòng lặp `for`, `while` để nhập, chuẩn hóa và duyệt qua nhiều mẫu dữ liệu đo liên tiếp.
2. Dùng phương thức chuỗi (`.strip()`, `.upper()`, `.split()`) để làm sạch mã trạm và tách bản ghi truyền về dạng chuỗi CSV.
3. Lưu trữ nhiều giá trị đo vào `list`, tính thống kê cơ bản (`sum`, `min`, `max`, trung bình) và mô phỏng chuỗi điều khiển vùng trễ theo thời gian.
4. Phát hiện mã trạm trùng lặp và mã trạm không thuộc danh mục `S01`–`S12`.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Vòng lặp `for`, `while`, `range()`, `enumerate()`, phương thức `str` và `list` (Chương 3–4) | Điều kiện `if – elif – else`, quy tắc vùng trễ, công suất `P = U * I` (Buổi 01–02) | Duyệt chuỗi nhiều mẫu bằng `for/while`, tách chuỗi `.split()`, quản lý nhiều `list` song song |

## 4. Công cụ và dữ liệu sử dụng
- **Công cụ:** Python 3.x (VS Code hoặc Google Colab).
- **Dữ liệu:** Nhập từ bàn phím hoặc khởi tạo sẵn dạng `list` trong chương trình theo đúng tên trường và đơn vị của hệ thống 12 trạm.
- **Lưu ý mô hình:** Mô phỏng điều khiển trên danh sách mẫu theo giờ ở BT3.4 là **mô hình rời rạc đơn giản hóa phục vụ học tập**.

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT3.1) – Chuẩn hóa danh sách mã trạm cảm biến `[M1 – Nhận biết | 25 phút]`
- **Bối cảnh kỹ thuật:** Khi nhập liệu thủ công hoặc đọc chuỗi thô từ thiết bị, mã trạm thường bị dư khoảng trắng hoặc lẫn chữ thường (`" s01 "`).
- **Mục tiêu:** Dùng vòng lặp `for` đọc `n` mã trạm, chuẩn hóa bằng `.strip().upper()` và lưu vào `list`.
- **Kiến thức và cú pháp sử dụng:** `for`, `range()`, `.strip()`, `.upper()`, `list.append()`.
- **Dữ liệu đầu vào:** Số nguyên dương `n` và `n` chuỗi mã trạm nhập từ bàn phím.
- **Yêu cầu thực hiện:**
  1. Nhập `n` (nếu `n <= 0` báo lỗi và kết thúc).
  2. Dùng vòng lặp `for` đọc từng mã, chuẩn hóa bỏ khoảng trắng thừa và viết hoa.
  3. Lưu vào `station_ids` và in danh sách kết quả.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `["  s01 ", "s05", " S12 "]` → `['S01', 'S05', 'S12']`.
  - *Biên / không hợp lệ:* `n = 0` → thông báo không có mã nào để xử lý.

<pre>
Nhập số lượng mã trạm: <b>3</b>
Mã thứ 1: <b>  s01 </b>
Mã thứ 2: <b>s05</b>
Mã thứ 3: <b> S12 </b>
Danh sách mã trạm đã chuẩn hóa: ['S01', 'S05', 'S12']
</pre>

- **Câu hỏi nhận xét:** Nếu không chuẩn hóa `.strip().upper()`, phép so sánh `"s01 " == "S01"` trong Python trả về gì và gây hệ quả gì khi tra cứu trạm?
- **Bảng kiểm chất lượng thực hiện:** Kiểm tra `n > 0` (2đ), dùng vòng lặp và chuẩn hóa đúng (4đ), lưu `list` và in đúng kết quả (3đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `for`, `range`, `.strip()`, `.upper()`, `list.append()`

### Bài 2 (BT3.2) – Tách thành phần từ chuỗi bản ghi đo của một trạm `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Bản ghi đo truyền từ trạm được biểu diễn dưới dạng chuỗi 7 trường phân tách bằng dấu phẩy (đây là định dạng bản ghi giản lược dùng riêng cho bài tập thao tác chuỗi, không phải cấu trúc CSV chuẩn 8 cột của hệ thống).
- **Mục tiêu:** Tách chuỗi bản ghi thành 7 trường, ép đúng kiểu dữ liệu và tính công suất tức thời `P = U × I`.
- **Kiến thức và cú pháp sử dụng:** `.split(",")`, `.strip()`, `len()`, `float()`.
- **Dữ liệu đầu vào:** Chuỗi bản ghi dạng `"S01,P01,28.5,29.2,ON,12.05,1.52"`.
- **Yêu cầu thực hiện:**
  1. Đọc chuỗi bản ghi và tách bằng `.split(",")`.
  2. Kiểm tra đủ 7 thành phần (`len(parts) == 7`); nếu thiếu/thừa thì báo lỗi định dạng.
  3. Chuyển nhiệt độ, độ ẩm đất, điện áp, dòng điện sang `float`, tính `P = U * I` và in phiếu đo.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (`ON`):* `"S01,P01,28.5,29.2,ON,12.05,1.52"` → `P = 18.32 W`.
  - *Biên (`OFF`):* `"S03,P03,24.1,42.5,OFF,0.00,0.00"` → `P = 0.00 W`.
  - *Không hợp lệ:* `"S01,P01,28.5"` (thiếu trường) → báo lỗi thiếu cột.

<pre>
Nhập chuỗi bản ghi: <b>S01,P01,28.5,29.2,ON,12.05,1.52</b>
Trạm: S01 | Máy bơm: P01 | Lệnh: ON
Nhiệt độ: 28.50 °C | Độ ẩm đất: 29.20 %
Điện áp: 12.05 V | Dòng điện: 1.52 A | Công suất: 18.32 W
</pre>

- **Câu hỏi nhận xét:** Vì sao cần kiểm tra `len(parts) == 7` trước khi truy cập `parts[6]`?
- **Bảng kiểm chất lượng thực hiện:** Tách chuỗi và kiểm tra đủ 7 trường (3đ), ép kiểu và tính đúng `P` (4đ), kiểm thử đủ 3 trường hợp (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `.split(",")`, `.strip()`, `len()`, `float()`, `f-string`

### Bài 3 (BT3.3) – Lưu và thống kê danh sách điện áp, dòng điện máy bơm `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT1.3 và BT2.3, ta cần thống kê nhiều mẫu điện áp và dòng điện liên tiếp của một máy bơm khi có lệnh `ON`.
- **Mục tiêu:** Lưu chuỗi số đo vào `list`, tạo danh sách công suất `powers`, tính `mean/min/max` và đếm mẫu ngoài khoảng mô phỏng bình thường (`11.4–12.6 V`, `1.20–1.80 A`).
- **Kiến thức và cú pháp sử dụng:** `list`, `for`, `range(len(...))`, `sum()`, `min()`, `max()`.
- **Dữ liệu đầu vào:** `n` cặp `(Pump_Voltage_V, Pump_Current_A)` (`float`, `>= 0`).
- **Yêu cầu thực hiện:**
  1. Nhập `n` cặp `(u, i)` lưu vào hai danh sách `voltages` và `currents`.
  2. Kiểm tra điều kiện đồng bộ `len(voltages) == len(currents)` trước khi duyệt theo chỉ số để tạo danh sách `powers` (`round(u * i, 2)`).
  3. Tính công suất TB, nhỏ nhất, lớn nhất và đếm số mẫu ngoài khoảng mô phỏng.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `(12.0, 1.50)`, `(11.2, 1.55)`, `(12.1, 1.95)` → `powers = [18.0, 17.36, 23.6]`, TB `19.65 W`, ngoài khoảng mô phỏng: `2` mẫu.
  - *Biên:* `n = 1` với `(11.4, 1.80)` → TB = Min = Max = `20.52 W`, ngoài khoảng: `0`.
- **Câu hỏi nhận xét:** Nếu chỉ lưu `powers` mà không lưu `voltages` và `currents`, liệu có kiểm tra được mẫu nào bị sụt áp hoặc quá dòng không?
- **Bảng kiểm chất lượng thực hiện:** Lưu đúng 3 danh sách song song (3đ), thống kê chính xác (3đ), đếm đúng số mẫu ngoài khoảng mô phỏng (2đ), kiểm thử và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `list`, `append`, `for`, `range(len(...))`, `sum`, `min`, `max`

### Bài 4 (BT3.4) – Duyệt chuỗi độ ẩm đất theo giờ mô phỏng điều khiển vùng trễ `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT2.4 và HW2.3, ta áp dụng quy tắc khởi tạo và vùng trễ `30% / 40%` trên chuỗi 8 giờ liên tiếp của trạm `S01` (mô hình rời rạc đơn giản hóa).
- **Mục tiêu:** Dùng vòng lặp cập nhật biến trạng thái `cmd` xuyên suốt chuỗi mẫu và đếm tổng số mẫu ghi nhận lệnh `ON`.
- **Kiến thức và cú pháp sử dụng:** `enumerate()`, `for`, `if – elif – else`, biến trạng thái `cmd`.
- **Dữ liệu đầu vào:** `moistures = [36.0, 34.2, 31.8, 29.4, 33.8, 38.5, 41.2, 37.9]` (`%`).
- **Yêu cầu thực hiện:**
  1. Với mẫu đầu tiên (`i == 0`): nếu `<= 30.0` khởi tạo `cmd = "ON"`, ngược lại `cmd = "OFF"`.
  2. Từ mẫu thứ hai trở đi (`i > 0`): `<= 30.0 → "ON"`, `>= 40.0 → "OFF"`, trong `(30.0, 40.0)` giữ nguyên `cmd`.
  3. In bảng từng giờ và tổng số mẫu ghi nhận lệnh `ON` (`3 / 8` mẫu).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* chuỗi trên cho kết quả `OFF, OFF, OFF, ON, ON, ON, OFF, OFF` (`3 / 8` mẫu `ON`).
  - *Biên:* thử chuỗi khởi đầu khô `[28.0, 33.0, 37.0, 42.0, 36.0, 29.0]` → khớp đúng bảng ví dụ chuẩn `ON, ON, ON, OFF, OFF, ON` (`4 / 6` mẫu `ON`).
- **Câu hỏi nhận xét:** Tại giờ 04 (`33.8%`) và giờ 07 (`37.9%`), độ ẩm đất đều nằm trong `(30%, 40%)` nhưng lệnh bơm lại khác nhau (`ON` vs `OFF`) — giải thích ngắn gọn vì sao.
- **Bảng kiểm chất lượng thực hiện:** Khởi tạo đúng mẫu đầu (2đ), cập nhật đúng vùng trễ trong vòng lặp (4đ), kiểm thử cả 2 chuỗi khớp đáp án (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `enumerate`, `for`, `if – elif – else`, biến trạng thái `cmd`

### Bài 5 (BT3.5) – Phân loại mã trạm hợp lệ, trùng lặp và không hợp lệ `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Dữ liệu thu nhận từ mạng cảm biến có thể chứa mã trùng hoặc mã lạ không thuộc hệ thống `S01`–`S12`.
- **Mục tiêu:** Dùng vòng lặp và toán tử thành viên `in / not in` tách danh sách đầu vào thành 3 nhóm rạch ròi.
- **Kiến thức và cú pháp sử dụng:** `for`, `in`, `not in`, `f"S{i:02d}"`, `list.append()`.
- **Dữ liệu đầu vào:** `raw_ids = ["S01", "s02", "S05", "S02", "S99", "S13", "S01", "S12", "AB1"]`.
- **Yêu cầu thực hiện:**
  1. Tạo danh mục chuẩn `valid_catalog = [f"S{i:02d}" for i in range(1, 13)]`.
  2. Chuẩn hóa từng mã trong `raw_ids` và phân vào 3 danh sách: `valid_unique`, `duplicates`, `invalid_ids`.
  3. In 3 danh sách kết quả và tổng số phần tử kiểm chứng (`len(valid_unique) + len(duplicates) + len(invalid_ids) == len(raw_ids)`).
- **Kết quả đầu ra & Kiểm thử:**
  - `valid_unique = ['S01', 'S02', 'S05', 'S12']`, `duplicates = ['S02', 'S01']`, `invalid_ids = ['S99', 'S13', 'AB1']`.
  - *Biên:* `raw_ids = []` → cả 3 danh sách đều rỗng, không lỗi.
- **Câu hỏi nhận xét:** Vì sao trong tệp `measurements.csv` sau này, một mã trạm `S01` xuất hiện 24 lần nhưng **không** bị coi là bản ghi trùng? (Gợi ý: khóa nhận diện là cặp `(Timestamp, Station_ID)`).
- **Bảng kiểm chất lượng thực hiện:** Tạo đúng danh mục `S01`–`S12` (2đ), phân tách chuẩn 3 danh sách (5đ), kiểm chứng tổng số phần tử và trường hợp rỗng (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `for`, `in`, `not in`, `.strip().upper()`, `f"S{i:02d}"`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW3.1 – Bài A – Củng cố (bắt buộc)) – Nhập kiểm chứng `ADC_Value` bằng vòng lặp `while`
- **Mục tiêu:** Thành thạo vòng lặp không biết trước số lần lặp để xác thực dữ liệu nhập.
- **Yêu cầu & Kiểm thử:** Dùng `while` yêu cầu nhập lại nếu `ADC_Value` ngoài `[0, 4095]`; khi hợp lệ thì tính và in `Sensor_Output_V = ADC_Value / 4095 * 3.3`. Kiểm thử nhập sai `-5`, `5000` rồi nhập đúng `2048`.
- **Câu hỏi nhận xét:** Vì sao bài toán yêu cầu nhập lại cho đến khi đúng phù hợp với `while` hơn là `for`?

> **Hàm / cú pháp gợi ý:** `while True`, `int`, `if`, `break`

### Bài tập về nhà 2 (HW3.2 – Bài B – Mở rộng (khuyến khích)) – Lọc và thống kê mẫu nhiệt độ hợp lệ
- **Mục tiêu:** Tách mẫu ngoài miền vật lý trước khi tính thống kê để tránh làm méo giá trị trung bình.
- **Yêu cầu & Kiểm thử:** Với `temps = [25.4, 26.8, 99.5, 28.1, -15.0, 29.3, 30.2, 27.6]`, lọc các mẫu trong `[-10.0, 60.0] °C` sang danh sách mới (kết quả: `6` mẫu hợp lệ, `TB = 27.90 °C`, `Min = 25.40 °C`, `Max = 30.20 °C`; xử lý an toàn nếu không có mẫu nào hợp lệ).
- **Câu hỏi nhận xét:** So sánh `TB` trước lọc (`32.74 °C`) và sau lọc (`27.90 °C`) để thấy mức độ sai lệch chỉ từ 2 mẫu lỗi cảm biến.

> **Hàm / cú pháp gợi ý:** `for`, `if`, `append`, `sum`, `min`, `max`, `len`

### Bài tập về nhà 3 (HW3.3 – Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 04) – Nhận diện khối mã lặp để đóng gói thành hàm
- **Mục tiêu:** Chuẩn bị tư duy mô-đun hóa trước khi học `def` ở Buổi 04.
- **Yêu cầu:** Viết đoạn mã tính `P = U * I` và đếm mẫu ngoài khoảng mô phỏng cho 2 danh sách đo riêng biệt của `S01` và `S02`, sau đó chỉ ra đoạn mã nào đang phải sao chép giống hệt nhau.
- **Câu hỏi nhận xét:** Nếu phải làm thao tác đó cho cả 12 trạm, việc đóng gói thành một hàm `def` mang lại những lợi ích gì?

> **Hàm / cú pháp gợi ý:** `for`, nhận diện đầu vào/đầu ra của khối mã lặp

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK02, SK03, SK04):** Tự động hóa xử lý chuỗi nhiều mẫu đo bằng vòng lặp, chuẩn hóa mã thiết bị, tách chuỗi dữ liệu và mô phỏng chuỗi trạng thái vùng trễ.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 03 (thang 10 điểm):**
  - Chọn đúng `for` / `while` và không lặp vô hạn: `2.5 đ`
  - Thao tác chuẩn chuỗi (`.strip`, `.upper`, `.split`) và `list`: `2.5 đ`
  - Mô phỏng đúng vùng trễ và phân loại chính xác 3 nhóm mã trạm: `3.0 đ`
  - Kiểm thử đủ biên/rỗng/lỗi định dạng: `1.0 đ`
  - Trình bày và trả lời câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT3.1–BT3.2) | *Khá* (BT3.3) | *Tốt* (BT3.4–BT3.5) | *Mở rộng* (đủ HW3.1–HW3.3).
