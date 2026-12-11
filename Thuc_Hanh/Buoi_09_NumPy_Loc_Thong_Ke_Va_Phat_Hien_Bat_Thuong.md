# BUỔI 09: NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Mục tiêu trọng tâm:** Dùng `Boolean Mask`, toán tử logic `& | ~`, `np.where` và ngưỡng thống kê `±kσ` để lọc mẫu theo điều kiện, phân loại 3 vùng độ ẩm đất, kiểm tra giới hạn điện áp/dòng điện máy bơm và phát hiện mẫu bất đồng bộ trên `measurements_missing.csv` (nhấn mạnh: `±kσ` chỉ là **dấu hiệu nghi ngờ cần kiểm tra**, không mặc nhiên kết luận hỏng thiết bị).
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT9.1) – Lọc các mẫu đất khô `SoilMoisture_pct <= 30%` bằng Boolean Mask [20 phút]

Trên tập chuẩn `measurements.csv` (288 mẫu):
1. Tạo mặt nạ `mask_dry = moist <= 30.0`.
2. Đếm số mẫu đất khô (`20` mẫu) và tính tỷ lệ phần trăm trên tổng số 288 mẫu (`6.94%`).
3. Trích xuất các chỉ số vị trí mẫu bằng `np.where(mask_dry)[0]` và in 5 `Sample_ID` đầu tiên có đất khô.
4. Xử lý an toàn: kiểm tra `if np.any(mask_dry):` trước khi tính `temp[mask_dry].mean()`.

<pre>
Số mẫu đất khô (<= 30%): 20 / 288 (6.94%)
Nhiệt độ TB tại các mẫu đất khô: 28.56 °C
</pre>

> **Hàm / cú pháp gợi ý:** `Boolean Mask`, `np.sum()`, `np.where()`, `np.any()`

### Bài 2 (BT9.2) – Phân loại 288 mẫu thành 3 vùng độ ẩm đất bằng mặt nạ kết hợp [25 phút]

Sử dụng toán tử logic NumPy (`&`, `|`, `~`) để tạo 3 mặt nạ không giao nhau trên `measurements.csv`:
- `m_dry = moist <= 30.0` (vùng bật bơm)
- `m_hyst = (moist > 30.0) & (moist < 40.0)` (vùng trễ giữ trạng thái)
- `m_wet = moist >= 40.0` (vùng tắt bơm)

Kiểm tra tổng 3 nhóm phải bằng đúng `288`. Riêng trong vùng trễ `m_hyst`, đếm xem có bao nhiêu mẫu đang giữ `ON` và bao nhiêu mẫu đang giữ `OFF`.

<pre>
Vùng khô (<= 30%)       : 20 mẫu
Vùng trễ (30% - 40%)    : 214 mẫu (giữ ON: 41, giữ OFF: 173)
Vùng đủ ẩm (>= 40%)     : 54 mẫu
Tổng kiểm chứng         : 288 / 288 mẫu
</pre>

> **Hàm / cú pháp gợi ý:** Toán tử `&` (có ngoặc đơn quanh từng điều kiện), `np.sum()`

### Bài 3 (BT9.3) – Kiểm tra giới hạn điện áp và dòng điện máy bơm khi `ON` [30 phút]

Đọc `measurements_missing.csv` (loại trước các dòng thiếu `NaN` hoặc mã trạm `S99` vào nhóm kiểm tra riêng). Trên các mẫu có `Pump_Command == "ON"` và đủ số đo điện:
1. Tạo mặt nạ `mask_v_out = (volt < 11.4) | (volt > 12.6)` để tìm các mẫu điện áp ngoài dải chuẩn.
2. Tạo mặt nạ `mask_i_out = (curr < 1.20) | (curr > 1.80)` để tìm các mẫu dòng điện ngoài dải chuẩn.
3. In danh sách `Sample_ID` vi phạm từng nhóm (kết quả tham chiếu trên `measurements_missing.csv`: sụt áp `< 11.4 V` tại `Sample_ID = [30, 123]`; mất dòng `0 A` tại `[10, 75]`; quá dòng `> 1.80 A` tại `[62, 138]`).

> **Hàm / cú pháp gợi ý:** `np.isnan()`, `~`, `&`, `|`, lọc đồng bộ mảng `sample_ids[mask]`

### Bài 4 (BT9.4) – Thống kê dòng điện khi `ON` và gắn cờ bất thường theo quy tắc `±2σ` [35 phút]

Trên tập dòng điện máy bơm khi `Pump_Command == "ON"` (đã bỏ `NaN`) của `measurements_missing.csv`:
1. Tính giá trị trung bình `mu = np.mean(i_on)` (`1.481 A`) và độ lệch chuẩn `sigma = np.std(i_on)` (`0.336 A`).
2. Gắn cờ các mẫu nằm ngoài khoảng `[mu - 2*sigma, mu + 2*sigma]` bằng mặt nạ `flag_stat = np.abs(i_on - mu) > 2 * sigma`.
3. In các `Sample_ID` bị gắn cờ thống kê (`[10, 62, 75, 138]`) và viết nhận xét ngắn gọn: vì sao mẫu vượt `±2σ` mới chỉ là **dấu hiệu bất thường cần kiểm tra kỹ thuật**, không được tự động xóa hay kết luận ngay là máy bơm đã hỏng.

> **Hàm / cú pháp gợi ý:** `np.mean()`, `np.std()`, `np.abs()`, `Boolean Mask`

### Bài 5 (BT9.5) – Kết hợp độ ẩm đất, `Pump_Command` và `Pump_Current_A` phát hiện lỗi bất đồng bộ [40 phút]

Xây dựng bộ quy tắc kiểm tra chéo bằng NumPy trên `measurements_missing.csv` (các dòng đủ số đo):
1. **Lỗi 1 (Lệnh `ON` nhưng không có dòng):** `(cmd == "ON") & (curr == 0.0)` → `Sample_ID = [10, 75]`.
2. **Lỗi 2 (Lệnh `OFF` nhưng máy bơm vẫn có điện):** `(cmd == "OFF") & ((volt > 0.0) | (curr > 0.0))` → `Sample_ID = [26]`.
3. **Lỗi 3 (Giá trị cảm biến ngoài miền vật lý):** `(temp < -10) | (temp > 60) | (moist < 0) | (moist > 100)` → `Sample_ID = [80, 152, 235]`.

Tổng hợp bảng báo cáo số lượng và mã `Sample_ID` của từng loại lỗi, giữ nguyên toàn bộ chỉ số gốc để phục vụ bước trực quan hóa đánh dấu bất thường ở Buổi 10.

> **Hàm / cú pháp gợi ý:** Kết hợp nhiều `Boolean Mask`, `np.where()`, lưu mảng cờ trạng thái

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW9.1 – Củng cố) – Dùng `np.where` tạo nhãn trạng thái tải máy bơm

Trên các mẫu `ON` của `measurements_missing.csv`, dùng `np.where` lồng nhau tạo mảng chuỗi phân loại: `"MAT_DONG"` (`I == 0`), `"QUA_DONG"` (`I > 1.80`), `"NON_TAI"` (`0 < I < 1.20`), và `"BINH_THUONG"`. Đếm số phần tử mỗi nhãn bằng `np.unique(..., return_counts=True)`.

> **Hàm / cú pháp gợi ý:** `np.where(cond, val_true, val_false)`, `np.unique(..., return_counts=True)`

### Bài tập về nhà 2 (HW9.2 – Vận dụng) – So sánh thống kê dòng điện `ON` trước và sau khi tách mẫu bất thường

Tính `mean`, `std`, `min`, `max` của `Pump_Current_A` (khi `ON`) trên `measurements_missing.csv` trước khi tách các mẫu mất dòng/quá dòng và sau khi tách các mẫu đó (với tiêu chí kỹ thuật rõ ràng `1.20 <= I <= 1.80`). Nhận xét độ lệch chuẩn `std` thay đổi như thế nào.

> **Hàm / cú pháp gợi ý:** `np.mean`, `np.std`, lọc có tiêu chí rõ ràng

### Bài tập về nhà 3 (HW9.3 – Cầu nối sang Buổi 10) – Trích xuất chuỗi 24 giờ của trạm `S01` kèm vị trí `ON`

Tạo hai mảng `hours = np.arange(24)` và `s01_moist` từ `measurements.csv`, cùng mặt nạ `s01_on` đánh dấu các giờ máy bơm `S01` bật `ON`. Dữ liệu này sẽ được đưa thẳng vào đồ thị đường có vạch ngưỡng `30% / 40%` ở Buổi 10.

> **Hàm / cú pháp gợi ý:** `np.arange(24)`, mặt nạ chọn trạm `station_ids == "S01"`
