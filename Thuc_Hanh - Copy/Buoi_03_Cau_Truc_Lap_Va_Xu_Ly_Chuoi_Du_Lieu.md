# BUỔI 03: CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng (50 phút) + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) và [Chương 4 – Chuỗi và List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md)
- **Vị trí trong tiến trình 12 buổi:** Mở rộng từ xử lý 1 mẫu đơn lẻ (Buổi 01–02) sang xử lý chuỗi nhiều mẫu đo bằng vòng lặp `for/while`, thao tác chuỗi và `list`.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
- **Kế thừa từ Chương 3:** Sử dụng thành thạo `for`, `while`, `if – elif – else`, `try-except ValueError`, kiểm tra miền và cập nhật biến đếm/tích lũy.
- **Năng lực mới của Chương 4:**
  1. Chuẩn hóa, tách chuỗi bản ghi nhiều trường bằng `.strip()`, `.upper()`, `.split(",")`.
  2. Lưu trữ, cập nhật và quản lý `list` (kể cả kiểm tra danh sách rỗng trước khi tính toán).
  3. Duyệt danh sách thống kê (`sum`, `min`, `max`, trung bình) và mô phỏng chuỗi điều khiển vùng trễ theo thời gian.
  4. Tổ chức dữ liệu nhiều trường bằng danh sách song song và phân loại mã trạm hợp lệ, xuất hiện lặp và không hợp lệ.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Vòng lặp `for`, `while`, `range()`, `break`, `continue` (Chương 3) | Điều kiện `if – elif – else`, quy tắc vùng trễ, công suất `P = U * I` (Buổi 01–02) | **Kiến thức mới hướng dẫn trong Buổi 03 theo Chương 4:** chuỗi (`.strip()`, `.upper()`, `.split()`), `list`, `append()`, `enumerate()` kết hợp vòng lặp `for/while` |

## 4. Công cụ và dữ liệu sử dụng
- **Công cụ:** `Python 3.11+` (`VS Code` hoặc `Google Colab`).
- **Dữ liệu:** Nhập từ bàn phím hoặc khởi tạo sẵn dạng `list` trong chương trình theo đúng tên trường và đơn vị của hệ thống 12 trạm.
- **Lưu ý mô hình:** Mô phỏng điều khiển trên danh sách mẫu theo giờ ở BT_TL_3.4 là **mô hình rời rạc đơn giản hóa phục vụ học tập**.

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_3.1 – Chuẩn hóa danh sách mã trạm cảm biến `[M1 – Nhận biết | 25 phút]`
- **Bối cảnh kỹ thuật:** Khi nhập liệu thủ công hoặc đọc chuỗi thô từ thiết bị, mã trạm thường bị dư khoảng trắng hoặc lẫn chữ thường (`" s01 "`).
- **Mục tiêu:** Dùng vòng lặp `for` đọc `n` mã trạm, chuẩn hóa bằng `.strip().upper()`, loại mã rỗng và lưu các mã không rỗng vào `list` *(lưu ý: bài này chỉ chuẩn hóa chữ hoa và loại rỗng, chưa xác nhận mã có thuộc danh mục `S01`–`S12` hay không)*.
- **Kiến thức và cú pháp sử dụng:** `for`, `range()`, `.strip()`, `.upper()`, `list.append()`.
- **Dữ liệu đầu vào:** Số nguyên `n` (giả sử người dùng nhập số nguyên) và `n` chuỗi mã trạm nhập từ bàn phím.
- **Yêu cầu thực hiện:**
  1. Nhập `n` (nếu `n <= 0` báo không có dữ liệu để xử lý và kết thúc).
  2. Dùng vòng lặp `for` đọc từng mã, chuẩn hóa bỏ khoảng trắng thừa và viết hoa bằng `.strip().upper()`.
  3. Nếu mã sau chuẩn hóa là chuỗi rỗng (`""`), thông báo mã không hợp lệ, tăng biến đếm `empty_count` và **không** lưu vào `station_ids`; ngược lại thêm vào `station_ids`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `["  s01 ", "s05", " S12 "]` → `['S01', 'S05', 'S12']`.
  - *Biên / không hợp lệ:* `"   "` → báo rỗng, không lưu; `"s99"` → chuẩn hóa thành `'S99'` (chưa kết luận hợp lệ theo danh mục); `n = 0` → thông báo không có dữ liệu.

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

### BT_TL_3.2 – Tách thành phần từ chuỗi bản ghi đo của một trạm `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Trong học phần, ba định dạng bản ghi phục vụ các mục tiêu khác nhau: (1) **bản ghi cơ bản 3 trường** ở Chương 4 (`sensor_id,temperature_c,adc_value`), (2) **bản ghi mô phỏng tích hợp 7 trường** dùng riêng trong bài tập `BT_TL_3.2` (`Station_ID,Pump_ID,Temperature_C,Soil_Moisture_pct,Pump_Command,Pump_Voltage_V,Pump_Current_A`), và (3) **tệp CSV chuẩn 8 cột** của Project cuối kỳ.
- **Mục tiêu:** Tách chuỗi bản ghi mô phỏng 7 trường, kiểm định cấu trúc – rỗng – kiểu – miền – lệnh `ON/OFF`, và chỉ tính công suất tức thời `P = U × I` khi mọi trường đều hợp lệ.
- **Kiến thức và cú pháp sử dụng:** `.split(",")`, `.strip()`, `.upper()`, `len()`, `float()`, `try-except ValueError`.
- **Dữ liệu đầu vào:** Chuỗi bản ghi dạng `"S01,P01,28.5,29.2,ON,12.05,1.52"`.
- **Yêu cầu thực hiện:**
  1. Đọc chuỗi bản ghi và tách bằng `.split(",")`.
  2. Kiểm tra lần lượt: (a) đủ 7 thành phần (`len(parts) == 7`), (b) không có trường rỗng sau `.strip()`, (c) `Pump_Command` sau `.strip().upper()` chỉ nhận `"ON"` hoặc `"OFF"`, (d) chuyển 4 trường số sang `float` trong `try-except ValueError`, và (e) kiểm tra miền (`Temperature_C` trong `[-40, 125] °C`, `Soil_Moisture_pct` trong `[0, 100]%`, `Pump_Voltage_V >= 0`, `Pump_Current_A >= 0`).
  3. Chỉ tính `P = U * I` và in phiếu đo sau khi các trường đều hợp lệ.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (`ON`):* `"S01,P01,28.5,29.2,ON,12.05,1.52"` → Hợp lệ, `P = 18.32 W`.
  - *Biên (`OFF`):* `"S03,P03,24.1,42.5,OFF,0.00,0.00"` → Hợp lệ, `P = 0.00 W`.
  - *Các trường hợp lỗi:* `"S01,P01,28.5"` (thiếu trường), thêm trường thứ 8 (thừa trường), `"S01,P01,,29.2,ON,12.05,1.52"` (trường rỗng), `"S01,P01,abc,29.2,ON,12.05,1.52"` (sai kiểu), `"S01,P01,28.5,29.2,RUN,12.05,1.52"` (lệnh sai), `"S01,P01,28.5,120,ON,12.05,1.52"` (độ ẩm ngoài miền), `"S01,P01,28.5,29.2,ON,-1,1.52"` (điện áp âm).

<pre>
Nhập chuỗi bản ghi: <b>S01,P01,28.5,29.2,ON,12.05,1.52</b>
Trạm: S01 | Máy bơm: P01 | Lệnh: ON
Nhiệt độ: 28.50 °C | Độ ẩm đất: 29.20 %
Điện áp: 12.05 V | Dòng điện: 1.52 A | Công suất: 18.32 W
</pre>

- **Câu hỏi nhận xét:** Vì sao cần kiểm tra `len(parts) == 7` trước khi truy cập `parts[6]`?
- **Bảng kiểm chất lượng thực hiện:** Tách chuỗi và kiểm tra đủ 7 trường (3đ), ép kiểu và tính đúng `P` (4đ), kiểm thử đủ 3 trường hợp (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `.split(",")`, `.strip()`, `len()`, `float()`, `f-string`

### BT_TL_3.3 – Lưu và thống kê danh sách điện áp, dòng điện máy bơm `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT_TL_1.3 và BT_TL_2.3, ta cần thống kê nhiều mẫu điện áp và dòng điện liên tiếp của một máy bơm khi có lệnh `ON`.
- **Mục tiêu:** Lưu chuỗi số đo vào `list`, tạo danh sách công suất `powers`, tính `mean/min/max` và đếm mẫu ngoài khoảng mô phỏng bình thường (`11.4–12.6 V`, `1.20–1.80 A`).
- **Kiến thức và cú pháp sử dụng:** `list`, `for`, `range(len(...))`, `sum()`, `min()`, `max()`.
- **Dữ liệu đầu vào:** `n` cặp `(Pump_Voltage_V, Pump_Current_A)` (`float`, `>= 0`).
- **Yêu cầu thực hiện:**
  1. Nhập số nguyên dương `n` (kiểm tra `n > 0`; nếu `n <= 0` hoặc danh sách rỗng thì báo lỗi và không tính thống kê), sau đó nhập `n` cặp `(u, i)` không âm lưu vào hai danh sách `voltages` và `currents`.
  2. Kiểm tra điều kiện đồng bộ `len(voltages) == len(currents)` trước khi duyệt theo chỉ số để tạo danh sách `powers` với từng phần tử bằng tích `u * i` **chưa làm tròn** (chỉ làm tròn 2 chữ số thập phân khi hiển thị).
  3. Tính công suất TB, nhỏ nhất, lớn nhất (khi danh sách không rỗng) và đếm số mẫu bất thường: **mỗi cặp `(U, I)` là một mẫu**, nếu `U` ngoài `[11.4, 12.6] V` **hoặc** `I` ngoài `[1.20, 1.80] A` (kể cả khi cả hai cùng ngoài khoảng) chỉ tính là **1 mẫu bất thường**, không cộng hai lần.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `(12.0, 1.50)`, `(11.2, 1.55)`, `(12.1, 1.95)` → `powers = [18.0, 17.36, 23.595]`, TB `19.65 W`, Min `17.36 W`, Max `23.60 W`, ngoài khoảng mô phỏng: `2` mẫu.
  - *Biên & đồng thời lệch U, I:* `n = 1` với `(11.4, 1.80)` → TB = Min = Max = `20.52 W`, ngoài khoảng: `0`; cặp `(11.0, 2.00)` → đếm `1` mẫu bất thường; `n = 0` → báo rỗng, không chia cho 0.
- **Câu hỏi nhận xét:** Nếu chỉ lưu `powers` mà không lưu `voltages` và `currents`, liệu có kiểm tra được mẫu nào bị sụt áp hoặc quá dòng không?
- **Bảng kiểm chất lượng thực hiện:** Lưu đúng 3 danh sách song song (3đ), thống kê chính xác (3đ), đếm đúng số mẫu ngoài khoảng mô phỏng (2đ), kiểm thử và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `list`, `append`, `for`, `range(len(...))`, `sum`, `min`, `max`

### BT_TL_3.4 – Duyệt chuỗi độ ẩm đất theo giờ mô phỏng điều khiển vùng trễ `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT_TL_2.4 và BT_VN_2.3, ta áp dụng quy tắc khởi tạo và vùng trễ `30% / 40%` trên chuỗi 8 giờ liên tiếp của trạm `S01` (mô hình rời rạc đơn giản hóa).
- **Mục tiêu:** Dùng vòng lặp cập nhật biến trạng thái `cmd` xuyên suốt chuỗi mẫu và đếm tổng số mẫu ghi nhận lệnh `ON`.
- **Kiến thức và cú pháp sử dụng:** `enumerate()`, `for`, `if – elif – else`, biến trạng thái `cmd`.
- **Dữ liệu đầu vào:** `moistures = [36.0, 34.2, 31.8, 29.4, 33.8, 38.5, 41.2, 37.9]` (`%`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `len(moistures) > 0`; nếu danh sách rỗng thì thông báo không có dữ liệu và kết thúc (không truy cập `moistures[0]`).
  2. Với mẫu đầu tiên (giờ `1`, `i == 0`): nếu `<= 30.0` khởi tạo `cmd = "ON"`, ngược lại `cmd = "OFF"`.
  3. Từ mẫu thứ hai trở đi (`i > 0`): `<= 30.0 → "ON"`, `>= 40.0 → "OFF"`, trong `(30.0, 40.0)` giữ nguyên `cmd` của giờ trước đó.
  4. In bảng từng giờ (đánh số giờ bắt đầu từ `1`, `start=1`) và tổng số mẫu ghi nhận lệnh `ON` (`3 / 8` mẫu).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bảng trạng thái chuẩn (`3 / 8` mẫu `ON`):* `1: 36.0% (Chưa có -> OFF)`, `2: 34.2% (OFF -> OFF)`, `3: 31.8% (OFF -> OFF)`, `4: 29.4% (OFF -> ON)`, `5: 33.8% (ON -> ON)`, `6: 38.5% (ON -> ON)`, `7: 41.2% (ON -> OFF)`, `8: 37.9% (OFF -> OFF)`.
  - *Biên:* `[]` → thông báo danh sách rỗng; `[28.0, 33.0, 37.0, 42.0, 36.0, 29.0]` → `ON, ON, ON, OFF, OFF, ON` (`4 / 6` mẫu `ON`); chuỗi có đúng biên `30.0` và `40.0` → chuyển trạng thái chính xác.
- **Câu hỏi nhận xét:** Tại giờ 04 (`33.8%`) và giờ 07 (`37.9%`), độ ẩm đất đều nằm trong `(30%, 40%)` nhưng lệnh bơm lại khác nhau (`ON` vs `OFF`) — giải thích ngắn gọn vì sao.
- **Bảng kiểm chất lượng thực hiện:** Khởi tạo đúng mẫu đầu (2đ), cập nhật đúng vùng trễ trong vòng lặp (4đ), kiểm thử cả 2 chuỗi khớp đáp án (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `enumerate`, `for`, `if – elif – else`, biến trạng thái `cmd`

### BT_TL_3.5 – Phân loại mã trạm hợp lệ, trùng lặp và không hợp lệ `[M4 – Phân tích | 40 phút]`
- **Bối cảnh kỹ thuật:** Dữ liệu thu nhận từ mạng cảm biến có thể chứa mã trùng hoặc mã lạ không thuộc hệ thống `S01`–`S12`.
- **Mục tiêu:** Dùng vòng lặp và toán tử thành viên `in / not in` phân loại **từng lần xuất hiện** trong danh sách đầu vào thành 3 nhóm rạch ròi.
- **Kiến thức và cú pháp sử dụng:** `for`, `in`, `not in`, `.strip().upper()`, `list.append()`.
- **Dữ liệu đầu vào:** `raw_ids = ["S01", "s02", "S05", "S02", "S99", "S13", "S01", "S12", "AB1"]`.
- **Yêu cầu thực hiện:**
  1. Sử dụng danh mục chuẩn `valid_catalog = ["S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08", "S09", "S10", "S11", "S12"]` (hoặc tạo sẵn bằng vòng lặp `for i in range(1, 13): valid_catalog.append(f"S{i:02d}")`).
  2. Chuẩn hóa từng mã bằng `.strip().upper()` rồi phân loại **từng lần xuất hiện** vào 3 danh sách: `valid_first` (mã hợp lệ xuất hiện lần đầu), `duplicate_occurrences` (từng lần xuất hiện lặp lại của mã hợp lệ), `invalid_ids` (từng mã không hợp lệ hoặc rỗng).
  3. In 3 danh sách kết quả và kiểm chứng `len(valid_first) + len(duplicate_occurrences) + len(invalid_ids) == len(raw_ids)` (đẳng thức này luôn đúng kể cả khi một mã lặp 3 lần).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `valid_first = ['S01', 'S02', 'S05', 'S12']`, `duplicate_occurrences = ['S02', 'S01']`, `invalid_ids = ['S99', 'S13', 'AB1']` (`4 + 2 + 3 = 9`).
  - *Lặp 3 lần:* `["S01", "S01", "S01"]` → `valid_first = ['S01']`, `duplicate_occurrences = ['S01', 'S01']`, `invalid_ids = []` (`1 + 2 + 0 = 3`).
  - *Biên:* `raw_ids = []` → cả 3 danh sách đều rỗng; `"  "`, `"s01"` xử lý đúng sau `.strip().upper()`.
- **Câu hỏi nhận xét:** Vì sao trong tệp `measurements.csv` sau này, một mã trạm `S01` xuất hiện 24 lần nhưng **không** bị coi là bản ghi trùng? (Gợi ý: khóa nhận diện là cặp `(Timestamp, Station_ID)`).
- **Bảng kiểm chất lượng thực hiện:** Tạo đúng danh mục `S01`–`S12` (2đ), phân tách chuẩn 3 danh sách (5đ), kiểm chứng tổng số phần tử và trường hợp rỗng (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `for`, `in`, `not in`, `.strip().upper()`, `f"S{i:02d}"`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_3.1 (Bài A – Củng cố (bắt buộc)) – Nhập kiểm chứng `ADC_Value` bằng vòng lặp `while`
- **Mục tiêu:** Thành thạo vòng lặp không biết trước số lần lặp để xác thực dữ liệu nhập.
- **Yêu cầu & Kiểm thử:** Dùng `while` yêu cầu nhập lại nếu `ADC_Value` ngoài `[0, 4095]` (giả sử đầu vào là số nguyên; có thể kết hợp `try-except ValueError` đã học ở Chương 3 để bắt `"abc"`); khi hợp lệ mới tính và in `Sensor_Output_V = ADC_Value / 4095 * 3.3`. Kiểm thử nhập sai `-5`, `5000` rồi nhập đúng biên `0` (`0.0000 V`), `4095` (`3.3000 V`) và `2048` (`1.6504 V`).
- **Câu hỏi nhận xét:** Vì sao bài toán yêu cầu nhập lại cho đến khi đúng phù hợp với `while` hơn là `for`?

> **Hàm / cú pháp gợi ý:** `while True`, `int`, `if`, `break`

### BT_VN_3.2 (Bài B – Mở rộng (khuyến khích)) – Lọc và thống kê mẫu nhiệt độ hợp lệ
- **Mục tiêu:** Tách mẫu ngoài miền vật lý trước khi tính thống kê để tránh làm méo giá trị trung bình.
- **Yêu cầu & Kiểm thử:** Với `temps = [25.4, 26.8, 99.5, 28.1, -15.0, 29.3, 30.2, 27.6]` (giữ nguyên danh sách gốc), lọc các mẫu trong `[-10.0, 60.0] °C` sang danh sách mới `valid_temps` (kết quả: `6` mẫu hợp lệ, `TB = 27.90 °C`, `Min = 25.40 °C`, `Max = 30.20 °C`; nếu `len(valid_temps) == 0` thì thông báo không có dữ liệu hợp lệ và không chia cho 0).
- **Câu hỏi nhận xét:** So sánh `TB` của cả 8 mẫu trước lọc (`31.49 °C` — giá trị bị méo do chứa 2 mẫu lỗi `99.5` và `-15.0`, không dùng làm kết quả thống kê chính thức) với `TB` sau lọc (`27.90 °C`).

> **Hàm / cú pháp gợi ý:** `for`, `if`, `append`, `sum`, `min`, `max`, `len`

### BT_VN_3.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 04) – Nhận diện khối mã lặp để đóng gói thành hàm
- **Mục tiêu:** Chuẩn bị tư duy mô-đun hóa trước khi học `def` ở Buổi 04.
- **Yêu cầu:** Viết đoạn mã tính `P = U * I` và đếm mẫu ngoài khoảng mô phỏng cho 2 danh sách đo riêng biệt của `S01` và `S02`, sau đó chỉ ra đoạn mã nào đang phải sao chép giống hệt nhau, đồng thời lập bảng xác định **đầu vào** và **đầu ra** của từng nhóm thao tác độc lập (kiểm tra cấu trúc, chuyển kiểu, kiểm tra miền, thống kê) — chưa viết `def`.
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
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_3.1–BT_TL_3.2) | *Khá* (BT_TL_3.3) | *Tốt* (BT_TL_3.4–BT_TL_3.5) | *Mở rộng* (đủ BT_VN_3.1–BT_VN_3.3).
