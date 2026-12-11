# BUỔI 03: CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) và [Chương 4 – Chuỗi và List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md)
- **Mục tiêu trọng tâm:** Sử dụng vòng lặp `for`, `while`, thao tác chuỗi và `list` để chuẩn hóa mã trạm/máy bơm, lưu trữ chuỗi nhiều mẫu đo điện áp/dòng điện/độ ẩm đất, tính thống kê cơ bản và phát hiện mã trạm trùng hoặc không hợp lệ.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT3.1) – Chuẩn hóa danh sách mã trạm cảm biến [25 phút]

Trong quá trình nhập liệu thủ công, mã trạm có thể bị thừa khoảng trắng hoặc viết thường, ví dụ `"  s01 "`, `"S02"`, `" s12	"`. Viết chương trình đọc `n` mã trạm từ bàn phím (dùng vòng lặp `for`), chuẩn hóa từng mã bằng `.strip().upper()`, lưu vào một `list` và in ra danh sách sau chuẩn hóa. Nhật ký chạy mẫu:

<pre>
Nhập số lượng mã trạm: <b>4</b>
Mã thứ 1: <b>  s01 </b>
Mã thứ 2: <b>s05</b>
Mã thứ 3: <b> S12 </b>
Mã thứ 4: <b>s08  </b>
Danh sách mã trạm đã chuẩn hóa: ['S01', 'S05', 'S12', 'S08']
</pre>

> **Hàm / cú pháp gợi ý:** `for`, `range`, `.strip()`, `.upper()`, `list.append()`

### Bài 2 (BT3.2) – Tách thành phần từ bản ghi dạng chuỗi của một trạm [25 phút]

Một bản ghi đo truyền về dưới dạng chuỗi ngăn cách bằng dấu phẩy theo định dạng:
`"S01,P01,28.5,29.2,ON,12.05,1.52"` (tương ứng: mã trạm, mã bơm, nhiệt độ, độ ẩm đất, lệnh bơm, điện áp, dòng điện).
Viết chương trình tách chuỗi bằng `.split(",")`, chuyển đổi đúng kiểu dữ liệu cho từng trường, tính công suất tức thời `P = U × I` và in ra thông tin chi tiết. Kiểm thử thêm với một chuỗi có lệnh `OFF` (`"S03,P03,24.1,42.5,OFF,0.00,0.00"`). Nhật ký chạy mẫu:

<pre>
Nhập chuỗi bản ghi: <b>S01,P01,28.5,29.2,ON,12.05,1.52</b>
Trạm: S01 | Máy bơm: P01 | Lệnh: ON
Nhiệt độ: 28.50 °C | Độ ẩm đất: 29.20 %
Điện áp: 12.05 V | Dòng điện: 1.52 A | Công suất: 18.32 W
</pre>

> **Hàm / cú pháp gợi ý:** `.split(",")`, `.strip()`, `float`, `f-string`

### Bài 3 (BT3.3) – Lưu và xử lý danh sách điện áp, dòng điện máy bơm [30 phút]

Viết chương trình nhập `n` cặp số đo `(Pump_Voltage_V, Pump_Current_A)` của một máy bơm trong trạng thái `ON`, lưu lần lượt vào hai danh sách `voltages` và `currents`. Dùng vòng lặp để:
1. Tạo danh sách công suất tức thời `powers` (`P_k = U_k * I_k`).
2. Tính công suất trung bình, công suất lớn nhất và nhỏ nhất.
3. Đếm số mẫu có điện áp nằm ngoài dải bình thường `[11.4, 12.6] V` hoặc dòng điện ngoài `[1.20, 1.80] A`.

Nhật ký chạy mẫu:

<pre>
Số mẫu đo (ON): <b>3</b>
Mẫu 1 - Điện áp (V): <b>12.0</b>
Mẫu 1 - Dòng điện (A): <b>1.50</b>
Mẫu 2 - Điện áp (V): <b>11.2</b>
Mẫu 2 - Dòng điện (A): <b>1.55</b>
Mẫu 3 - Điện áp (V): <b>12.1</b>
Mẫu 3 - Dòng điện (A): <b>1.95</b>
Danh sách công suất (W): [18.0, 17.36, 23.6]
Công suất TB: 19.65 W | Min: 17.36 W | Max: 23.60 W
Số mẫu điện áp hoặc dòng điện ngoài dải chuẩn: 2
</pre>

> **Hàm / cú pháp gợi ý:** `list`, `for`, `range(len(...))`, `round`, `min`, `max`, `sum`

### Bài 4 (BT3.4) – Duyệt chuỗi 24 giờ độ ẩm đất mô phỏng điều khiển vùng trễ [35 phút]

Cho danh sách 8 mẫu độ ẩm đất liên tiếp (theo giờ) của trạm `S01`:
`moistures = [36.0, 34.2, 31.8, 29.4, 33.8, 38.5, 41.2, 37.9]`
Giả sử trạng thái bơm ban đầu `cmd = "OFF"`. Viết chương trình dùng vòng lặp `for` duyệt qua từng giờ, áp dụng quy tắc vùng trễ (`<= 30%` bật `ON`, `>= 40%` tắt `OFF`, giữa `30%` và `40%` giữ nguyên `cmd`), in ra bảng lịch sử từng giờ và đếm tổng số giờ máy bơm ở trạng thái `ON`. Nhật ký chạy mẫu:

<pre>
Giờ 00: Độ ẩm = 36.0% -> Lệnh: OFF
Giờ 01: Độ ẩm = 34.2% -> Lệnh: OFF
Giờ 02: Độ ẩm = 31.8% -> Lệnh: OFF
Giờ 03: Độ ẩm = 29.4% -> Lệnh: ON
Giờ 04: Độ ẩm = 33.8% -> Lệnh: ON
Giờ 05: Độ ẩm = 38.5% -> Lệnh: ON
Giờ 06: Độ ẩm = 41.2% -> Lệnh: OFF
Giờ 07: Độ ẩm = 37.9% -> Lệnh: OFF
Tổng số giờ có lệnh ON: 3 / 8 giờ
</pre>

> **Hàm / cú pháp gợi ý:** `enumerate`, `for`, `if – elif – else`, biến đếm

### Bài 5 (BT3.5) – Kiểm tra mã trạm trùng lặp và mã trạm không hợp lệ [35 phút]

Hệ thống chỉ có 12 mã trạm hợp lệ từ `S01` đến `S12`. Cho danh sách mã trạm thu nhận từ mạng cảm biến:
`raw_ids = ["S01", "s02", "S05", "S02", "S99", "S13", "S01", "S12", "AB1"]`
Viết chương trình chuẩn hóa từng mã và phân loại thành 3 danh sách riêng:
1. `valid_unique`: các mã hợp lệ duy nhất (giữ thứ tự xuất hiện đầu tiên).
2. `duplicates`: các mã hợp lệ bị xuất hiện trùng lặp.
3. `invalid_ids`: các mã không thuộc tập `S01`–`S12`.

Nhật ký chạy mẫu:

<pre>
Mã hợp lệ (không trùng): ['S01', 'S02', 'S05', 'S12']
Mã bị trùng lặp        : ['S02', 'S01']
Mã không hợp lệ        : ['S99', 'S13', 'AB1']
</pre>

> **Hàm / cú pháp gợi ý:** `list`, `for`, toán tử `in`, `not in`, `f"S{i:02d}"`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW3.1 – Củng cố) – Nhập kiểm chứng giá trị ADC bằng vòng lặp `while`

Viết chương trình yêu cầu người dùng nhập giá trị `ADC_Value` (số nguyên trong `[0, 4095]`). Nếu người dùng nhập ngoài đoạn `[0, 4095]`, dùng vòng lặp `while` thông báo lỗi và yêu cầu nhập lại cho đến khi hợp lệ, sau đó tính và in `Sensor_Output_V = ADC_Value / 4095 * 3.3`.

> **Hàm / cú pháp gợi ý:** `while`, `int`, `if`, `break`

### Bài tập về nhà 2 (HW3.2 – Vận dụng) – Lọc và thống kê mẫu nhiệt độ hợp lệ

Cho danh sách mẫu nhiệt độ có lẫn dữ liệu lỗi cảm biến:
`temps = [25.4, 26.8, 99.5, 28.1, -15.0, 29.3, 30.2, 27.6]`
Viết chương trình tách các mẫu hợp lệ (trong đoạn `[-10.0, 60.0] °C`) sang danh sách mới, đếm số mẫu lỗi bị loại bỏ và tính nhiệt độ trung bình, nhỏ nhất, lớn nhất trên tập hợp lệ (kết quả: `6` mẫu hợp lệ, `TB = 27.90 °C`, `Min = 25.40 °C`, `Max = 30.20 °C`).

> **Hàm / cú pháp gợi ý:** `for`, `if`, `append`, `sum`, `min`, `max`, `len`

### Bài tập về nhà 3 (HW3.3 – Cầu nối sang Buổi 04) – Tách đoạn mã lặp thành ý tưởng hàm

Trong BT3.3, phép tính công suất `P = U * I` và kiểm tra ngưỡng điện áp `[11.4, 12.6] V` phải lặp đi lặp lại. Hãy viết một chương trình ngắn xử lý cho 2 trạm (`S01` và `S02`) và tự ghi nhận xét: phần xử lý nào lặp lại giống hệt nhau và có thể đóng gói thành một **hàm (`def`)** ở Buổi 04.

> **Hàm / cú pháp gợi ý:** `for`, danh sách lồng nhau, nhận diện khối mã lặp
