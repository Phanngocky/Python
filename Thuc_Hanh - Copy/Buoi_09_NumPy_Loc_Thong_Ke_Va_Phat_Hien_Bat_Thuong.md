# BUỔI 09: NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Vị trí trong tiến trình 12 buổi:** Nâng cao từ tính toán vectơ hóa toàn mảng (Buổi 08) sang chọn lọc theo điều kiện phức hợp (`Boolean Mask`), kiểm tra giới hạn mô phỏng và nhận diện dấu hiệu bất thường trên 288 mẫu.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Tạo và kết hợp `Boolean Mask` bằng các toán tử `&`, `|`, `~` và hàm `np.where()` để lọc mẫu và phân loại 3 vùng độ ẩm đất (`<= 30%`, `30–40%`, `>= 40%`).
2. Kiểm tra an toàn trước khi tính thống kê trên mảng lọc (`np.any(mask)` / kiểm tra kích thước > 0) và xử lý giá trị `NaN` (`np.isnan()`).
3. Kiểm tra giới hạn mô phỏng điện áp (`11.4 – 12.6 V`), dòng điện (`1.20 – 1.80 A`), tính ngưỡng thống kê `±2σ` và phát hiện dấu hiệu bất đồng bộ giữa `Pump_Command` và số đo điện.
4. Diễn giải đúng giới hạn kỹ thuật: mẫu vượt `±2σ` hoặc lệch khoảng mô phỏng là **dấu hiệu cần kiểm tra**, không mặc nhiên kết luận hỏng thiết bị hay tự ý xóa dữ liệu.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| `Boolean Mask`, toán tử `& | ~`, `np.where()`, `np.isnan()`, chuẩn thống kê `±kσ` (Chương 9) | Tạo `ndarray`, `reshape`, phép toán vectơ hóa `P = U * I`, `K_I = I / 1.5` (Buổi 08) | Lọc đa điều kiện trên 288 mẫu, kiểm tra chéo 3 lớp thông tin bằng NumPy |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `numpy` (đọc CSV bằng `csv` chuẩn hoặc `np.genfromtxt`; xử lý mảng bằng `numpy`).
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 mẫu sạch) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv) (288 mẫu có 22 dòng lỗi đã lập danh mục).
- **Lưu ý kỹ thuật khóa chặt:**
  - Khoảng `1.20 – 1.80 A` (và `11.4 – 12.6 V`) là **khoảng mô phỏng bình thường của bộ dữ liệu**, không phải giới hạn bảo vệ máy bơm thực tế.
  - Không được kết luận chắc chắn hỏng hóc phần cứng từ một mẫu đo đơn lẻ hoặc từ tiêu chí `±2σ`.

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_9.1 – Lọc các mẫu có độ ẩm đất không vượt quá ngưỡng `30%` (`SoilMoisture_pct <= 30%`) bằng `Boolean Mask` `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa mảng 288 mẫu ở Buổi 08, ta cần trích xuất riêng những thời điểm độ ẩm đất giảm xuống ngưỡng yêu cầu bật bơm (`<= 30%`) mà không dùng vòng lặp `for`.
- **Mục tiêu:** Tạo `Boolean Mask`, đếm mẫu, giữ chỉ số gốc bằng `np.where()` và kiểm tra an toàn mảng rỗng trước khi tính trung bình.
- **Kiến thức và cú pháp sử dụng:** `mask = moist <= 30.0`, `np.sum()`, `np.where()`, `np.any()`.
- **Dữ liệu đầu vào:** Mảng `sample_id`, `temp`, `moist` đọc từ `measurements.csv` (288 phần tử).
- **Yêu cầu thực hiện:**
  1. Tạo `mask_dry = moist <= 30.0`, tính số lượng và tỷ lệ `%` trên `288` mẫu.
  2. Lấy danh sách `Sample_ID` tương ứng bằng `sample_id[mask_dry]` và in 5 mã đầu tiên.
  3. Kiểm tra `if np.any(mask_dry):` trước khi tính nhiệt độ trung bình tại các mẫu đất khô.
  4. Kiểm thử thêm trường hợp biên không có mẫu thỏa mãn (`moist < 0.0`) để xác nhận chương trình không báo `RuntimeWarning` / `nan`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường (`<= 30%`):* `20 / 288` mẫu (`6.94%`); nhiệt độ TB `28.56 °C`.
  - *Trường hợp biên (mặt nạ rỗng `moist < 0`):* `0` mẫu → in thông báo `Không có mẫu thỏa điều kiện`.
- **Câu hỏi nhận xét:** Nếu không kiểm tra `np.any(mask)` mà gọi thẳng `temp[mask].mean()` khi mặt nạ toàn `False`, NumPy trả về giá trị gì?
- **Bảng kiểm chất lượng thực hiện:** Tạo mặt nạ đúng không dùng vòng lặp (3đ), kết quả khớp `20` mẫu và `28.56 °C` (3đ), xử lý an toàn trường hợp mặt nạ rỗng (2đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `Boolean Mask`, `np.sum()`, `np.where()`, `np.any()`

### BT_TL_9.2 – Phân loại 288 mẫu thành 3 vùng độ ẩm đất bằng mặt nạ kết hợp `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Mô hình điều khiển vùng trễ chia miền độ ẩm đất thành 3 vùng không giao nhau: vùng bật (`<= 30%`), vùng trễ (`30% – 40%`) và vùng tắt (`>= 40%`).
- **Mục tiêu:** Kết hợp điều kiện bằng toán tử `&` có ngoặc đơn đúng cú pháp NumPy và đối chiếu trạng thái `ON/OFF` bên trong vùng trễ.
- **Kiến thức và cú pháp sử dụng:** `&`, `|`, `~`, `np.sum()`.
- **Dữ liệu đầu vào:** Mảng `moist` và `cmd` từ `measurements.csv` (288 phần tử).
- **Yêu cầu thực hiện:**
  1. Tạo 3 mặt nạ: `m_dry = moist <= 30.0`, `m_hyst = (moist > 30.0) & (moist < 40.0)`, `m_wet = moist >= 40.0`.
  2. Kiểm chứng tổng số phần tử 3 vùng bằng đúng `288` (không bỏ sót điểm biên `30.0` và `40.0`).
  3. Riêng trong `m_hyst`, đếm số mẫu giữ `ON` và số mẫu giữ `OFF`.
- **Kết quả đầu ra & Kiểm thử:**
  - Vùng khô (`<= 30%`): `20` mẫu.
  - Vùng trễ (`30% – 40%`): `214` mẫu (giữ `ON`: `41`, giữ `OFF`: `173`).
  - Vùng đủ ẩm (`>= 40%`): `54` mẫu. Tổng kiểm chứng: `288 / 288`.
- **Câu hỏi nhận xét:** Vì sao trong cùng vùng trễ `30% – 40%` lại tồn tại song song `41` mẫu `ON` và `173` mẫu `OFF`?
- **Bảng kiểm chất lượng thực hiện:** Cú pháp `&` có ngoặc đơn chuẩn (3đ), không sót biên `30.0`/`40.0` và tổng bằng `288` (4đ), phân tách đúng `ON/OFF` trong vùng trễ (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** Toán tử `&`, `|`, `~` (có ngoặc đơn quanh từng điều kiện), `np.sum()`

### BT_TL_9.3 – Kiểm tra giới hạn mô phỏng điện áp và dòng điện máy bơm khi `ON` `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Cần đối chiếu các số đo điện khi máy bơm có lệnh `ON` trên `measurements_missing.csv` với khoảng mô phỏng bình thường (`11.4 – 12.6 V` và `1.20 – 1.80 A`).
- **Mục tiêu:** Lọc bỏ tạm các ô `NaN` và mã trạm `S99` bằng mặt nạ hợp lệ, sau đó phát hiện các mẫu vượt khoảng mô phỏng điện áp và dòng điện.
- **Kiến thức và cú pháp sử dụng:** `np.isnan()`, `~`, `&`, `|`, trích xuất `Sample_ID`.
- **Dữ liệu đầu vào:** `measurements_missing.csv` (chuyển cột số không hợp lệ `"ERR"`, `"N/A"`, `""` thành `np.nan`) và danh mục 12 trạm hợp lệ.
- **Yêu cầu thực hiện:**
  1. Tạo mặt nạ `on_complete_records = (station_valid) & (cmd == "ON") & (~np.isnan(volt)) & (~np.isnan(curr))`.
  2. Tìm các mẫu sụt/quá áp (`(volt < 11.4) | (volt > 12.6)`) trong tập `on_complete_records`.
  3. Tìm các mẫu mất dòng (`curr == 0.0`), dòng thấp (`(curr > 0) & (curr < 1.20)`) và dòng cao (`curr > 1.80`) trong tập `on_complete_records`.
  4. In danh sách `Sample_ID` của từng nhóm.
- **Kết quả đầu ra & Kiểm thử (đối chiếu `measurements_missing.csv`):**
  - Điện áp thấp `< 11.4 V`: `Sample_ID = [36, 143]`.
  - Mất dòng `0.00 A` khi `ON`: `Sample_ID = [16, 92]`.
  - Dòng cao `> 1.80 A` khi `ON`: `Sample_ID = [58, 161]`.
- **Câu hỏi nhận xét:** Vì sao cần phân biệt rõ khoảng `1.20 – 1.80 A` ở đây là *khoảng mô phỏng bình thường của bộ dữ liệu* chứ không gọi là *ngưỡng cắt bảo vệ của rơ-le nhiệt*?
- **Bảng kiểm chất lượng thực hiện:** Xử lý đúng `np.isnan()` và loại `S99` trước khi lọc (3đ), khớp chính xác các `Sample_ID` bất thường (4đ), mã nguồn rõ ràng không vòng lặp (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `np.isnan()`, `~`, `&`, `|`, trích xuất `sample_id[mask]`

### BT_TL_9.4 – Thống kê dòng điện khi `ON` và gắn cờ theo quy tắc `±2σ` `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Bên cạnh ngưỡng kỹ thuật cố định, kỹ sư thường dùng quy tắc thống kê `|x - μ| > kσ` để khoanh vùng nhanh các điểm đo lệch xa phân bố chung.
- **Mục tiêu:** Tính `mean` (`μ`), `std` (`σ`) trên tập dòng điện khi `ON` (không có `NaN`), gắn cờ `±2σ` và so sánh với kết quả kiểm tra ngưỡng ở BT_TL_9.3.
- **Kiến thức và cú pháp sử dụng:** `np.mean()`, `np.std()`, `np.abs()`, `Boolean Mask`.
- **Dữ liệu đầu vào:** Mảng `curr` (lọc `on_complete_records` bỏ `NaN`) từ `measurements_missing.csv`.
- **Yêu cầu thực hiện:**
  1. Xác nhận số mẫu dòng điện có thể sử dụng `n = len(i_on) = 60`, sau đó tính `mu = np.mean(i_on)` và độ lệch chuẩn tổng thể `sigma = np.std(i_on, ddof=0)` (ghi rõ `ddof=0` để phân biệt với mặc định `ddof=1` của Pandas `.std()`).
  2. Tạo cờ thống kê `flag_2s = np.abs(i_on - mu) > 2.0 * sigma`.
  3. In khoảng `[mu - 2*sigma, mu + 2*sigma]` và các `Sample_ID` bị gắn cờ.
  4. Đối chiếu danh sách gắn cờ với 4 mẫu dòng bất thường đã biết ở BT_TL_9.3 (`[16, 92, 58, 161]`).
- **Kết quả đầu ra & Kiểm thử (đối chiếu `measurements_missing.csv`):**
  - Số mẫu `n = 60`; `μ = 1.484 A`, `σ = 0.339 A` (`ddof=0`).
  - Các `Sample_ID` vượt `±2σ`: `[16, 58, 92, 161]`.
- **Câu hỏi nhận xét:** Nếu trong tập dữ liệu thực tế có một mẫu vượt `±2σ`, có được tự động xóa mẫu đó hoặc kết luận ngay máy bơm hỏng không? Hãy giải thích ngắn gọn.
- **Bảng kiểm chất lượng thực hiện:** Tính đúng `μ` và `σ` (3đ), gắn cờ khớp `[16, 58, 92, 161]` (3đ), đối chiếu rõ với BT_TL_9.3 (2đ), giải thích đúng bản chất dấu hiệu thống kê (2đ).

> **Hàm / cú pháp gợi ý:** `np.mean()`, `np.std(..., ddof=0)`, `np.abs()`, `Boolean Mask`

### BT_TL_9.5 – Kiểm tra chéo 3 lớp thông tin phát hiện đầy đủ các dấu hiệu bất thường `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Để không bỏ sót bất kỳ dấu hiệu nào trên `measurements_missing.csv`, ta tổ chức bộ mặt nạ kiểm tra thành hai phần gọn gàng: (1) phát hiện từng nhóm dấu hiệu bằng `Boolean Mask` (lưu ý: mọi phép so sánh thông thường với `NaN` đều trả về `False`, nên bắt buộc dùng `np.isnan()`), và (2) tổng hợp mảng cờ `is_flagged`.
- **Mục tiêu:** Xây dựng bộ mặt nạ đầy đủ cho cả 7 nhóm dấu hiệu bất thường trên 288 bản ghi, giữ nguyên chỉ số gốc để chuyển sang Buổi 10 trực quan hóa.
- **Kiến thức và cú pháp sử dụng:** Kết hợp nhiều `Boolean Mask`, `np.isnan()`, `np.where()`, toán tử `|`, `&`, `~`.
- **Dữ liệu đầu vào:** Toàn bộ `measurements_missing.csv` (288 dòng, đã chuyển ô trống / `"ERR"` / `"N/A"` sang `np.nan`) và danh mục 12 trạm chuẩn.
- **Yêu cầu thực hiện:**
  - *Phần 1 – Phát hiện từng nhóm dấu hiệu bằng mặt nạ:*
    1. `err_nan`: có ít nhất một cột số là `NaN` (`np.isnan(...)`).
    2. `err_sid`: `Station_ID` không thuộc `S01`–`S12`.
    3. `err_phys`: `Temperature_C` ngoài `[0, 50] °C` hoặc `SoilMoisture_pct` ngoài `[0, 100]%` (đồng bộ với Chương 9; lưu ý kiểm tra thêm cảnh báo vận hành `T > 35 °C` trên tập hợp lệ).
    4. `err_on_v`: lệnh `ON` nhưng điện áp ngoài khoảng mô phỏng `[11.4, 12.6] V`.
    5. `err_on_i0`: lệnh `ON` nhưng `Pump_Current_A == 0.0`.
    6. `err_on_i_range`: lệnh `ON` nhưng `Pump_Current_A > 0` và ngoài `[1.20, 1.80] A`.
    7. `err_off_powered`: lệnh `OFF` nhưng `Pump_Voltage_V > 0` hoặc `Pump_Current_A > 0`.
  - *Phần 2 – Tổng hợp cờ:* Tạo `is_flagged = err_nan | err_sid | err_phys | err_on_v | err_on_i0 | err_on_i_range | err_off_powered`, in số lượng và danh sách `Sample_ID` của từng nhóm cũng như tổng số bản ghi bị gắn cờ.
- **Kết quả đầu ra & Kiểm thử (đối chiếu `measurements_missing.csv`):**
  - `err_nan` (10 dòng): `[15, 29, 42, 55, 68, 140, 175, 190, 210, 225]`; `err_sid` (2 dòng): `[145, 277]`; `err_phys` (3 dòng): `[80, 152, 235]`.
  - `err_on_v` (2 dòng): `[36, 143]`; `err_on_i0` (2 dòng): `[16, 92]`; `err_on_i_range` (2 dòng): `[58, 161]`; `err_off_powered` (1 dòng): `[23]`.
  - Tổng hợp `np.sum(is_flagged) == 22` bản ghi bị gắn cờ trên tổng `288` dòng (không trùng lặp giữa 7 nhóm).
- **Câu hỏi nhận xét:** Vì sao ta lưu mảng cờ `is_flagged` cùng kích thước `288` thay vì xóa thẳng các dòng bất thường ngay lập tức?
- **Bảng kiểm chất lượng thực hiện:** Viết đủ 7 mặt nạ (kể cả `np.isnan()`) (4đ), khớp toàn bộ 22 `Sample_ID` đối chiếu (3đ), tổng hợp đúng mảng cờ giữ nguyên chỉ số gốc (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `np.isnan()`, kết hợp nhiều `Boolean Mask` bằng `|`, `&`, `~`, `np.sum()`, `sample_id[mask]`
---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_9.1 (Bài A – Củng cố (bắt buộc)) – Gắn nhãn phân loại dòng điện khi `ON` bằng `np.where`
- **Mục tiêu:** Thành thạo `np.where()` lồng nhau và đếm nhãn bằng `np.unique(..., return_counts=True)`.
- **Yêu cầu & Kiểm thử:** Phân loại các mẫu `on_complete_records` thành 4 nhãn `"MAT_DONG"`, `"DONG_THAP"`, `"TRONG_KHOANG_MP"`, `"DONG_CAO"` và in bảng đếm số lượng từng nhãn.
- **Câu hỏi nhận xét:** So với viết vòng lặp `for + if – elif – else`, `np.where()` có ưu điểm gì khi xử lý mảng lớn?

> **Hàm / cú pháp gợi ý:** `np.where(cond, val_true, val_false)`, `np.unique(..., return_counts=True)`

### BT_VN_9.2 (Bài B – Mở rộng (khuyến khích)) – So sánh `mean` và `std` dòng điện trước và sau khi tách mẫu bất thường
- **Mục tiêu:** Đánh giá định lượng ảnh hưởng của các mẫu bất thường lên các đại lượng thống kê.
- **Yêu cầu & Kiểm thử:** Tính `mean` và `std` của `Pump_Current_A` (khi `ON`) trên `measurements_missing.csv` trước khi tách và sau khi tách các mẫu ngoài khoảng mô phỏng `[1.20, 1.80] A` (ghi rõ tiêu chí tách).
- **Câu hỏi nhận xét:** Độ lệch chuẩn `std` giảm mạnh sau khi tách các mẫu bất thường cho thấy điều gì về độ nhạy của `mean/std` trước ngoại lai?

> **Hàm / cú pháp gợi ý:** `np.mean()`, `np.std()`, lọc theo khoảng mô phỏng `[1.20, 1.80]`

### BT_VN_9.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 10) – Trích xuất chuỗi 24 giờ của trạm `S01` kèm mặt nạ `ON`
- **Mục tiêu:** Chuẩn bị mảng trục hoành `hours = np.arange(24)`, mảng độ ẩm `s01_moist` và mặt nạ `s01_on` cho bài vẽ đồ thị kèm vùng trễ ở Buổi 10.
- **Yêu cầu & Kiểm thử:** Lọc `station_ids == "S01"` trên `measurements.csv`, xác nhận độ dài bằng `24` và in ra các giờ `S01` có lệnh `ON`.
- **Câu hỏi nhận xét:** Khi vẽ biểu đồ độ ẩm đất của `S01` ở Buổi 10, mặt nạ `s01_on` giúp ta đánh dấu nổi bật thông tin gì trên đường cong?

> **Hàm / cú pháp gợi ý:** `np.arange(24)`, mặt nạ `station_ids == "S01"`, `cmd == "ON"`


---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK06, SK07, SK08, SK11):** Sử dụng thành thạo `Boolean Mask` và `np.where()` để lọc, phân loại và phát hiện dấu hiệu bất đồng bộ 3 lớp thông tin mà không đưa ra kết luận vượt quá bằng chứng.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 09 (thang 10 điểm):**
  - Viết đúng `Boolean Mask` vectơ hóa (không lạm dụng vòng lặp): `2.5 đ`
  - Xử lý an toàn `NaN`, mã trạm `S99` và trường hợp mặt nạ rỗng: `2.0 đ`
  - Kết quả lọc và danh sách `Sample_ID` khớp đáp án chuẩn: `3.0 đ`
  - Tổ chức mã nguồn rõ ràng, giữ nguyên chỉ số gốc bằng mảng cờ: `1.0 đ`
  - Trả lời chính xác câu hỏi nhận xét về giới hạn `±2σ` và khoảng mô phỏng: `1.5 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_9.1–BT_TL_9.2) | *Khá* (BT_TL_9.3) | *Tốt* (BT_TL_9.4–BT_TL_9.5 hoàn chỉnh) | *Mở rộng* (đủ BT_VN_9.1–BT_VN_9.3).
