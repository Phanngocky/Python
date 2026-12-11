# BUỔI 08: NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Mục tiêu trọng tâm:** Làm chủ mảng `ndarray`, các thuộc tính (`dtype`, `shape`, `size`, `ndim`), truy cập chỉ số/cắt lát (`indexing`/`slicing`), tính toán vectơ hóa toàn bộ tập 288 mẫu đo (`Temperature_C`, `SoilMoisture_pct`, `Pump_Voltage_V`, `Pump_Current_A`, `ADC_Value`) và tính công suất `P = U × I`, tỷ số dòng `K_I = I / 1.5`.
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) và [`data/He_12_Tram/adc_measurements.csv`](data/He_12_Tram/adc_measurements.csv).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT8.1) – Khởi tạo mảng `ndarray` từ dữ liệu đo cảm biến [20 phút]

Đọc tệp `data/He_12_Tram/measurements.csv` (dùng `csv.DictReader` hoặc `np.genfromtxt`) để tạo 4 mảng NumPy 1 chiều (`float64`) có kích thước `288` phần tử: `temp`, `moist`, `volt`, `curr`. Thực hiện:
1. In các thuộc tính `dtype`, `ndim`, `shape`, `size` của từng mảng.
2. Kiểm tra kích thước bộ nhớ (`nbytes`) của mảng `temp`.
3. Chuyển đổi mảng `temp` sang ma trận 2 chiều `temp_2d` có kích thước `(12, 24)` tương ứng `12 trạm × 24 giờ` bằng `.reshape(12, 24)` và in `temp_2d.shape`.

<pre>
temp: dtype=float64 | ndim=1 | shape=(288,) | size=288
temp_2d: shape=(12, 24)
</pre>

> **Hàm / cú pháp gợi ý:** `import numpy as np`, `np.array(..., dtype=float)`, `.dtype`, `.shape`, `.size`, `.reshape(12, 24)`

### Bài 2 (BT8.2) – Truy cập chỉ số (`Indexing`) và cắt lát (`Slicing`) trên chuỗi 24 giờ [25 phút]

Từ ma trận `moist_2d = moist.reshape(12, 24)` và `temp_2d = temp.reshape(12, 24)`:
1. Trích xuất chuỗi 24 giờ độ ẩm đất của trạm `S01` (hàng `0`) và trạm `S12` (hàng `-1`).
2. Trích xuất dữ liệu nhiệt độ của cả 12 trạm tại thời điểm giữa trưa `12:00` (cột `12`).
3. Cắt lát dữ liệu nhiệt độ của 4 trạm hàng đầu (`S01`–`S04`) trong khung giờ ban ngày `06:00` đến `17:00` (`temp_2d[0:4, 6:18]`) và in kích thước lát cắt `(4, 12)`.

<pre>
S01 độ ẩm đất 00:00 -> 36.00% | 23:00 -> 41.35%
Nhiệt độ TB 12 trạm lúc 12:00: 31.97 °C
Kích thước lát cắt ban ngày (S01-S04, 06h-17h): (4, 12)
</pre>

> **Hàm / cú pháp gợi ý:** `arr[row, col]`, `arr[:, 12]`, `arr[0:4, 6:18]`

### Bài 3 (BT8.3) – Vectơ hóa chuyển đổi 288 mẫu ADC 12 bit sang điện áp cảm biến [25 phút]

Đọc cột `ADC_Value` và `Sensor_Output_V` từ tệp `data/He_12_Tram/adc_measurements.csv` vào hai mảng `adc` (`int`) và `v_ref_file` (`float`).
1. Tính đồng loạt 288 giá trị điện áp ngõ ra cảm biến bằng biểu thức vectơ hóa (không dùng vòng lặp `for`): `v_calc = adc / 4095.0 * 3.3`.
2. Tính mảng sai số tuyệt đối `err = np.abs(v_calc - v_ref_file)` và in sai số lớn nhất `err.max()`.
3. Tính `min`, `max`, `mean`, `std` của `v_calc`.

<pre>
Số mẫu ADC: 288 | Sai số lớn nhất so với tệp: 0.000050 V
Sensor_Output_V: Min = 1.4328 V | Max = 1.9566 V | TB = 1.6955 V
</pre>

> **Hàm / cú pháp gợi ý:** Phép toán vectơ hóa `/`, `*`, `np.abs()`, `.min()`, `.max()`, `.mean()`, `.std()`

### Bài 4 (BT8.4) – Tính toán vectơ hóa công suất `P = U × I` và tỷ số dòng `K_I` [35 phút]

Từ hai mảng `volt` (`Pump_Voltage_V`) và `curr` (`Pump_Current_A`) của `measurements.csv` (288 mẫu):
1. Tính mảng công suất tức thời `power = volt * curr` (đơn vị `W`).
2. Tính mảng tỷ số dòng điện `k_i = curr / 1.5` (giả định `I_rated = 1.5 A` cho cả 12 máy bơm).
3. Tính thống kê trên **toàn bộ 288 mẫu**: `mean`, `min`, `max`, `std` của `temp`, `moist`, `power`.
4. Tính độ chênh lệch nhiệt độ giữa mức cao nhất và thấp nhất toàn hệ thống bằng `np.ptp(temp)`.

<pre>
Toàn hệ thống (288 mẫu):
- Temperature_C    : TB = 27.51 °C | Std = 3.71 | Min = 21.28 | Max = 33.61
- SoilMoisture_pct : TB = 36.07 %  | Std = 3.95 | Min = 28.14 | Max = 44.00
- Power_W (gồm OFF): TB = 3.80 W  | Max = 19.70 W | K_I max = 1.093
</pre>

> **Hàm / cú pháp gợi ý:** Phép nhân từng phần tử `volt * curr`, `curr / 1.5`, `np.mean`, `np.std`, `np.ptp`

### Bài 5 (BT8.5) – Thống kê theo trục (`axis=0`, `axis=1`) trên ma trận `(12, 24)` [40 phút]

Chuyển `temp`, `moist`, `power` sang dạng ma trận `(12, 24)` (12 hàng = 12 trạm, 24 cột = 24 giờ). Sử dụng tham số `axis`:
1. `axis=1` (theo từng trạm): tính nhiệt độ TB và độ ẩm đất TB của từng trạm (mảng 12 phần tử); dùng `np.argmin` / `np.argmax` xác định chỉ số trạm khô nhất và trạm nóng nhất.
2. `axis=0` (theo từng giờ): tính nhiệt độ TB toàn khu vực tại từng giờ `00:00`–`23:00` (mảng 24 phần tử); dùng `np.argmax` tìm giờ nóng nhất trong ngày.
3. Giải thích ngắn gọn ý nghĩa khác biệt giữa `axis=0` và `axis=1`.

<pre>
Trạm khô nhất (axis=1) : S11 (34.23 %)
Giờ nóng nhất (axis=0) : 14:00 (32.76 °C)
</pre>

> **Hàm / cú pháp gợi ý:** `.reshape(12, 24)`, `.mean(axis=0)`, `.mean(axis=1)`, `np.argmin()`, `np.argmax()`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW8.1 – Củng cố) – Chuyển đổi đơn vị nhiệt độ `°C` sang `K` và `°F`

Dùng phép toán vectơ hóa trên mảng `temp` (288 phần tử) để tạo mảng `temp_k = temp + 273.15` và `temp_f = temp * 9 / 5 + 32`. In 5 phần tử đầu tiên và giá trị trung bình của mỗi mảng.

> **Hàm / cú pháp gợi ý:** Broadcasting trong NumPy, cắt lát `[:5]`

### Bài tập về nhà 2 (HW8.2 – Vận dụng) – Chuẩn hóa Min-Max cho mảng độ ẩm đất

Áp dụng công thức chuẩn hóa Min-Max `m_norm = (moist - moist.min()) / (moist.max() - moist.min())` để đưa toàn bộ 288 mẫu độ ẩm đất về đoạn `[0, 1]`. Xác minh `m_norm.min() == 0.0` và `m_norm.max() == 1.0`.

> **Hàm / cú pháp gợi ý:** `.min()`, `.max()`, biểu thức vectơ hóa

### Bài tập về nhà 3 (HW8.3 – Cầu nối sang Buổi 09) – Tạo mặt nạ logic (`Boolean Mask`) đơn giản

Chạy biểu thức `mask_on = (curr > 0)` trên mảng 288 phần tử, in ra kiểu dữ liệu `mask_on.dtype`, tổng số phần tử `True` bằng `np.sum(mask_on)` và tính công suất trung bình **chỉ trên các mẫu máy bơm đang chạy** bằng `power[mask_on].mean()`. So sánh với giá trị `power.mean()` ở BT8.4 (có lẫn mẫu `0 W` khi `OFF`).

> **Hàm / cú pháp gợi ý:** Biểu thức so sánh tạo mảng `bool`, `np.sum(mask)`, chỉ mục logic `arr[mask]`
