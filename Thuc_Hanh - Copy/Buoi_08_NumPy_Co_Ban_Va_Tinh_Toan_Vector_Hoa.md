# BUỔI 08: NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (145 phút bài tập + 5 phút kiểm tra và nộp bài)
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Vị trí trong tiến trình 12 buổi:** Chuyển từ vòng lặp Python thuần (Buổi 07) sang tính toán vectơ hóa trên toàn bộ mảng `ndarray` 288 mẫu (chưa đưa `Boolean Mask` phức hợp vào yêu cầu bắt buộc — phần đó dành cho Buổi 09).

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Khởi tạo mảng `ndarray` 1D/2D từ tệp CSV, kiểm tra `dtype`, `ndim`, `shape`, `size` và tái cấu trúc ma trận `(24, 12)` đúng theo thứ tự `(Timestamp, Station_ID)`.
2. Thực hiện `Indexing` và `Slicing` 2 chiều để trích xuất chuỗi 24 giờ của một trạm bất kỳ hoặc mặt cắt 12 trạm tại một thời điểm bất kỳ.
3. Tính toán vectơ hóa toàn mảng cho `Sensor_Output_V` (từ `adc_measurements.csv`), `Power_W = U × I`, `K_I = I / 1.5` và thống kê theo trục `axis=0`, `axis=1`.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Mảng `ndarray`, thuộc tính mảng, `reshape`, `indexing/slicing`, vectơ hóa, `axis=0/1` (Chương 9) | Đọc CSV 288 dòng, tính `P`, `K_I`, thử `np.array` (Buổi 07 & BT_VN_7.3) | Ma trận `(24, 12)`, tính toán không vòng lặp trên 288 mẫu, thống kê theo `axis` |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `numpy` (kết hợp `csv` chuẩn để đọc dữ liệu).
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 dòng, sắp xếp theo `(Timestamp, Station_ID)` nên `reshape(24, 12)` cho **24 hàng = 24 giờ**, **12 cột = 12 trạm `S01`–`S12`**) và [`data/He_12_Tram/adc_measurements.csv`](data/He_12_Tram/adc_measurements.csv) (288 dòng).

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_8.1 – Khởi tạo mảng `ndarray` và kiểm tra cấu trúc `(24, 12)` `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Khác với `list` Python lưu tham chiếu đến các đối tượng, `ndarray` được thiết kế cho dữ liệu đồng nhất theo `dtype`, giúp tính toán đồng loạt hiệu quả.
- **Mục tiêu:** Đọc 4 cột số của `measurements.csv` vào 4 mảng `float64` (288 phần tử) và định hình lại thành ma trận `(24, 12)`.
- **Kiến thức và cú pháp sử dụng:** `np.array(..., dtype=float)`, `.dtype`, `.ndim`, `.shape`, `.size`, `.nbytes`, `.reshape(24, 12)`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng × 8 cột).
- **Yêu cầu thực hiện:**
  1. Tạo 4 mảng 1D `temp`, `moist`, `volt`, `curr` kiểu `float64`.
  2. In `dtype`, `ndim`, `shape`, `size`, `nbytes` của `temp`.
  3. Trước khi gọi `.reshape(24, 12)`, thực hiện **4 kiểm tra điều kiện cấu trúc bắt buộc**: (a) tổng số bản ghi đúng `288`, (b) mỗi thời điểm có đủ `12` trạm, (c) thứ tự mã trạm trong mỗi thời điểm đúng `S01` → `S12`, (d) các thời điểm sắp xếp tăng dần. Sau khi thỏa cả 4 điều kiện mới gọi `temp_2d = temp.reshape(24, 12)` (hàng = mốc giờ `00:00..23:00`, cột = trạm `S01..S12`).
- **Kết quả đầu ra & Kiểm thử:**
  - `temp`: `dtype=float64 | ndim=1 | shape=(288,) | size=288 | nbytes=2304`.
  - `temp_2d.shape == (24, 12)`.
- **Câu hỏi nhận xét:** Vì tệp `measurements.csv` sắp xếp theo `(Timestamp, Station_ID)`, nếu gọi nhầm `.reshape(12, 24)` thay vì `.reshape(24, 12)` thì hàng đầu tiên của ma trận sẽ bị lẫn dữ liệu như thế nào?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 4 mảng `float64` (3đ), in đủ 5 thuộc tính (3đ), `reshape(24, 12)` đúng thứ tự dữ liệu (2đ), trả lời chính xác nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `import numpy as np`, `np.array(..., dtype=float)`, `.dtype`, `.shape`, `.size`, `.reshape(24, 12)`

### BT_TL_8.2 – Truy cập chỉ số (`Indexing`) và cắt lát (`Slicing`) trên ma trận `(24, 12)` `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Khi dữ liệu đã nằm trong ma trận `(24 giờ × 12 trạm)`, việc lấy lát cắt theo trạm hoặc theo khung giờ chỉ cần một biểu thức chỉ số.
- **Mục tiêu:** Thành thạo cắt lát 2 chiều theo hàng (giờ), theo cột (trạm) và theo khối con.
- **Kiến thức và cú pháp sử dụng:** `arr[row, col]`, `arr[:, 0]`, `arr[12, :]`, `arr[6:18, 0:4]`.
- **Dữ liệu đầu vào:** `temp_2d` và `moist_2d` kích thước `(24, 12)` từ BT_TL_8.1.
- **Yêu cầu thực hiện:**
  1. Trích xuất chuỗi 24 giờ độ ẩm đất của `S01` (cột `0`: `moist_2d[:, 0]`) và `S12` (cột `-1`).
  2. Trích xuất nhiệt độ cả 12 trạm lúc `12:00` (theo quy ước chỉ số: hàng `0` là `00:00`, hàng `12` là `12:00` → `temp_2d[12, :]`) và tính trung bình.
  3. Cắt khối con ban ngày (`06:00 – 17:00`) của 4 trạm hàng đầu (`S01`–`S04`): `temp_2d[6:18, 0:4]` và kiểm tra `shape == (12, 4)`.
- **Kết quả đầu ra & Kiểm thử:**
  - `S01` độ ẩm lúc `00:00`: `36.00%`, lúc `23:00`: `41.35%`.
  - Nhiệt độ TB 12 trạm lúc `12:00`: `31.97 °C`.
  - Kích thước lát cắt ban ngày: `(12, 4)`.
- **Câu hỏi nhận xét:** Vì sao lát cắt `6:18` lại gồm đúng 12 giờ (`06:00` đến `17:00`) chứ không bao gồm `18:00`?
- **Bảng kiểm chất lượng thực hiện:** Trích xuất đúng cột trạm và hàng giờ (4đ), khớp số liệu đối chiếu (4đ), nhận xét đúng quy ước chỉ số nửa mở `[start:stop)` (2đ).

> **Hàm / cú pháp gợi ý:** `arr[:, 0]`, `arr[12, :]`, `arr[6:18, 0:4]`, `.shape`, `.mean()`

### BT_TL_8.3 – Vectơ hóa quy đổi 288 mẫu ADC 12 bit sang điện áp cảm biến `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa phép tính ADC ở Buổi 01 và BT_VN_5.2, nay quy đổi đồng loạt 288 mẫu trong tệp `adc_measurements.csv` bằng một dòng lệnh duy nhất.
- **Mục tiêu:** Thực hiện phép toán vectơ hóa không vòng lặp và kiểm chứng sai số tuyệt đối lớn nhất.
- **Kiến thức và cú pháp sử dụng:** `adc / 4095.0 * 3.3`, `np.abs()`, `.max()`, `.min()`, `.mean()`, `.std(ddof=0)`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/adc_measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc cột `ADC_Value` (`int`) và `Sensor_Output_V` (`float`).
  2. Tính mảng `v_calc = adc / 4095.0 * 3.3`.
  3. Tính `max_err = np.abs(v_calc - v_file).max()` và thống kê `min, max, mean, std(ddof=0)` (độ lệch chuẩn tổng thể cho toàn bộ 288 mẫu) của `v_calc`.
- **Kết quả đầu ra & Kiểm thử:**
  - `max_err = 0.000050 V` (`< 0.0002 V`).
  - `Sensor_Output_V`: `Min = 1.4328 V`, `Max = 1.9566 V`, `TB = 1.6955 V`.
- **Câu hỏi nhận xét:** Vì sao sai số `max_err` vẫn còn một giá trị rất nhỏ (khoảng `0.00005 V`) thay vì bằng đúng `0.0`? (Gợi ý: làm tròn 4 chữ số thập phân khi lưu CSV).
- **Bảng kiểm chất lượng thực hiện:** Tính vectơ hóa không dùng vòng lặp (4đ), khớp chính xác số liệu đối chiếu (4đ), nhận xét đúng về sai số làm tròn (2đ).

> **Hàm / cú pháp gợi ý:** Phép toán vectơ hóa `/`, `*`, `np.abs()`, `.min()`, `.max()`, `.mean()`, `.std(ddof=0)`

### BT_TL_8.4 – Tính toán vectơ hóa công suất `P = U × I` và tỷ số dòng `K_I` `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Tính toàn bộ đại lượng dẫn xuất điện và thống kê tổng quát trên cả 288 bản ghi.
- **Mục tiêu:** Thực hiện nhân/chia từng phần tử trên mảng `volt`, `curr` và nắm rõ các hàm thống kê cơ bản (`mean`, `std`, `min`, `max`, `ptp`).
- **Kiến thức và cú pháp sử dụng:** `volt * curr`, `curr / 1.5`, `np.mean`, `np.std(..., ddof=0)`, `np.ptp`.
- **Dữ liệu đầu vào:** `temp`, `moist`, `volt`, `curr` từ `measurements.csv` (288 phần tử).
- **Yêu cầu thực hiện:**
  1. Khai báo hằng số giả định `I_RATED_A = 1.5`, tính `power = volt * curr` (`W`) và `k_i = curr / I_RATED_A` (lưu ý `k_i` không thứ nguyên, được tính trên toàn bộ 288 bản ghi kể cả các mẫu `OFF` có dòng bằng `0`).
  2. In `mean`, `std(ddof=0)` (độ lệch chuẩn tổng thể trên toàn bộ 288 mẫu mô phỏng; khi đối chiếu sang Pandas ở Buổi 11 cũng truyền `ddof=0`), `min`, `max` của `temp`, `moist`, `power` và biên độ dao động nhiệt độ `np.ptp(temp)`.
  3. In `k_i.max()` để kiểm tra tỷ số dòng lớn nhất toàn tập chuẩn.
- **Kết quả đầu ra & Kiểm thử:**
  - `Temperature_C`: TB `27.51 °C`, Std `3.71`, Min `21.28`, Max `33.61`, `ptp = 12.33 °C`.
  - `SoilMoisture_pct`: TB `36.07%`, Std `3.95`, Min `28.14`, Max `44.00`.
  - `Power_W` (gồm cả giờ `OFF`): TB `3.80 W`, Max `19.70 W`, `K_I max = 1.093`.
- **Câu hỏi nhận xét:** Vì sao giá trị `Power_W` trung bình toàn tập (`3.80 W`) lại nhỏ hơn rất nhiều so với công suất định mức `18.0 W`?
- **Bảng kiểm chất lượng thực hiện:** Tính vectơ hóa đúng `power` và `k_i` (3đ), khớp toàn bộ số liệu đối chiếu (4đ), dùng đúng `np.ptp()` (1đ), giải thích đúng ảnh hưởng của mẫu `OFF = 0 W` (2đ).

> **Hàm / cú pháp gợi ý:** `volt * curr`, `curr / 1.5`, `np.mean`, `np.std(..., ddof=0)`, `np.ptp`

### BT_TL_8.5 – Thống kê theo trục (`axis=0`, `axis=1`) trên ma trận `(24, 12)` `[M4 – Phân tích | 40 phút]`
- **Bối cảnh kỹ thuật:** Ma trận `(24 giờ × 12 trạm)` cho phép tính đồng thời thống kê theo từng trạm (`axis=0`, gom dọc 24 giờ) hoặc theo từng giờ (`axis=1`, gom ngang 12 trạm) chỉ bằng một lệnh.
- **Mục tiêu:** Phân biệt chính xác `axis=0` và `axis=1`, kết hợp `np.argmin()` và `np.argmax()` để tìm trạm khô nhất và giờ nóng nhất.
- **Kiến thức và cú pháp sử dụng:** `.mean(axis=0)`, `.mean(axis=1)`, `np.argmin()`, `np.argmax()`.
- **Dữ liệu đầu vào:** `temp_2d`, `moist_2d` kích thước `(24, 12)`.
- **Yêu cầu thực hiện:**
  1. Tính `station_moist_mean = moist_2d.mean(axis=0)` (12 phần tử, 1 giá trị cho mỗi trạm) và tìm trạm khô nhất bằng `np.argmin()`.
  2. Tính `hourly_temp_mean = temp_2d.mean(axis=1)` (24 phần tử, 1 giá trị cho mỗi giờ) và tìm giờ nóng nhất trong ngày bằng `np.argmax()`.
  3. In rõ `.shape` của hai mảng kết quả (`(12,)` và `(24,)`) để chứng minh đã chọn đúng trục `axis=0` và `axis=1`.
- **Kết quả đầu ra & Kiểm thử:**
  - Trạm khô nhất (`axis=0`): `S11` (`34.23%`).
  - Giờ nóng nhất (`axis=1`): `14:00` (`32.76 °C`).
- **Câu hỏi nhận xét:** Mẹo nhanh nào (kiểm tra `.shape`) giúp người lập trình phát hiện ngay nếu mình lỡ dùng nhầm `axis=0` thay cho `axis=1`?
- **Bảng kiểm chất lượng thực hiện:** Dùng đúng `axis=0` và `axis=1` (4đ), tìm đúng `S11` và `14:00` bằng `argmin/argmax` (4đ), trả lời đúng nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `.mean(axis=0)`, `.mean(axis=1)`, `np.argmin()`, `np.argmax()`, `.shape`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_8.1 (Bài A – Củng cố (bắt buộc)) – Đổi đơn vị nhiệt độ `°C` sang `K` và `°F`
- **Mục tiêu:** Củng cố tính toán vectơ hóa và cơ chế `Broadcasting` giữa mảng và số vô hướng.
- **Yêu cầu & Kiểm thử:** Tính `temp_k = temp + 273.15` và `temp_f = temp * 9 / 5 + 32`, in 5 mẫu đầu và giá trị trung bình của mỗi mảng (kiểm chứng `np.isclose(temp_k.mean(), temp.mean() + 273.15)` (không dùng `==` trực tiếp cho số thực dấu phẩy động`).
- **Câu hỏi nhận xét:** Vì sao ta không cần tạo một mảng 288 phần tử chứa toàn số `273.15` trước khi cộng với `temp`?

> **Hàm / cú pháp gợi ý:** Broadcasting, phép toán `+`, `*`, `/`, cắt lát `[:5]`

### BT_VN_8.2 (Bài B – Mở rộng (khuyến khích)) – Chuẩn hóa Min-Max mảng độ ẩm đất về đoạn `[0, 1]`
- **Mục tiêu:** Áp dụng công thức tiền xử lý dữ liệu chuẩn hóa phổ biến trong phân tích kỹ thuật.
- **Yêu cầu & Kiểm thử:** Tính `m_norm = (moist - moist.min()) / (moist.max() - moist.min())`, xác nhận `m_norm.min() == 0.0` và `m_norm.max() == 1.0`. Kiểm thử thêm trường hợp biên mảng hằng số (`max == min`) để tránh chia cho 0.
- **Câu hỏi nhận xét:** Khi tất cả các mẫu đo bằng nhau (`max == min`), biểu thức chuẩn hóa Min-Max gặp vấn đề gì?

> **Hàm / cú pháp gợi ý:** `.min()`, `.max()`, kiểm tra `if denom > 0:`

### BT_VN_8.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 09) – Làm quen `Boolean Mask` đơn giản
- **Mục tiêu:** Nhận diện mảng mặt nạ `bool` trước khi học lọc đa điều kiện ở Buổi 09.
- **Yêu cầu:** Đọc cột `Pump_Command` vào mảng `cmd = np.array(..., dtype=str)`, tạo `mask_on = (cmd == "ON")` (không dùng `curr > 0` để thay thế cho trạng thái lệnh điều khiển), in `mask_on.dtype`, `np.sum(mask_on)` (`61`) và so sánh `power[mask_on].mean()` (`17.95 W`) với `power.mean()` ở BT_TL_8.4 (`3.80 W`).
- **Câu hỏi nhận xét:** Sự chênh lệch giữa hai giá trị trung bình này giải thích rõ điều gì về cách lọc dữ liệu trước khi thống kê?

> **Hàm / cú pháp gợi ý:** `mask_on = (cmd == "ON")`, `np.sum(mask_on)`, chỉ mục logic `power[mask_on]`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK06, SK07):** Tổ chức dữ liệu đo thành mảng `ndarray` 1D/2D, cắt lát đúng chiều và tính toán vectơ hóa toàn bộ đại lượng kỹ thuật không cần vòng lặp.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 08 (thang 10 điểm):**
  - Khởi tạo mảng và `reshape(24, 12)` đúng thứ tự dữ liệu: `2.0 đ`
  - `Indexing/Slicing` 2 chiều chính xác: `2.0 đ`
  - Vectơ hóa hoàn toàn (không lạm dụng vòng lặp `for`): `3.0 đ`
  - Dùng đúng `axis=0/1`, `argmin/argmax` khớp số liệu đối chiếu: `2.0 đ`
  - Trả lời đúng các câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_8.1–BT_TL_8.2) | *Khá* (BT_TL_8.3–BT_TL_8.4) | *Tốt* (BT_TL_8.5) | *Mở rộng* (đủ BT_VN_8.1–BT_VN_8.3).
