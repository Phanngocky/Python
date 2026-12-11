# BUỔI 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md)
- **Mục tiêu trọng tâm:** Chọn đúng loại biểu đồ theo mục đích phân tích (`Line`, `Bar`, `Histogram`, `Subplots`), tuân thủ quy tắc tách trục cho các đại lượng khác đơn vị (`°C`, `%`, `V`, `A`, `W`), có đủ tiêu đề/nhãn trục/đơn vị/chú giải/lưới, và **viết nhận xét kỹ thuật** từ hình vẽ (không dừng lại ở việc xuất đồ thị).
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT10.1) – Biểu đồ đường (`Line`) diễn biến nhiệt độ 24 giờ của 3 trạm [25 phút]

Vẽ biểu đồ đường biểu diễn `Temperature_C` theo `24 giờ` (`00:00` → `23:00`) cho 3 trạm đại diện 3 hàng: `S01`, `S06`, `S12` trên cùng một hệ trục:
- Đầy đủ tiêu đề, nhãn trục `Thời gian (giờ)`, `Nhiệt độ (°C)`, lưới `grid(True, linestyle="--", alpha=0.5)` và chú giải `legend()`.
- Đánh dấu điểm cực đại nhiệt độ của `S01` bằng `annotate()`.
- **Yêu cầu diễn giải:** Viết 2–3 dòng nhận xét khung giờ nhiệt độ đạt đỉnh và chênh lệch giữa 3 trạm.

> **Hàm / cú pháp gợi ý:** `plt.figure()`, `plt.plot()`, `plt.xlabel()`, `plt.ylabel()`, `plt.legend()`, `plt.annotate()`

### Bài 2 (BT10.2) – Biểu đồ đường độ ẩm đất kèm 2 ngưỡng vùng trễ `30%` và `40%` [30 phút]

Vẽ biểu đồ đường biểu diễn `SoilMoisture_pct` theo 24 giờ của trạm `S01` (hoặc `S04`):
- Vẽ hai đường ngang tham chiếu bằng `plt.axhline()`: ngưỡng bật bơm `30%` (màu đỏ, nét đứt) và ngưỡng tắt bơm `40%` (màu xanh lá, nét đứt).
- Tô vùng trễ `30% – 40%` bằng `plt.axhspan(30, 40, alpha=0.12, color="orange")` và đánh dấu các giờ máy bơm ở trạng thái `ON` bằng `plt.scatter()` nổi bật trên đường cong.
- **Yêu cầu diễn giải:** Giải thích trên biểu đồ tại sao ở những điểm nằm trong vùng `30% – 40%`, độ ẩm vẫn tiếp tục tăng (khi đang giữ `ON`) hoặc tiếp tục giảm (khi đang giữ `OFF`).

> **Hàm / cú pháp gợi ý:** `plt.plot()`, `plt.axhline()`, `plt.axhspan()`, `plt.scatter()`

### Bài 3 (BT10.3) – Biểu đồ cột (`Bar`) so sánh độ ẩm đất trung bình của 12 trạm [25 phút]

Tính độ ẩm đất trung bình 24 giờ của cả 12 trạm `S01`–`S12` từ `measurements.csv` và vẽ biểu đồ cột đứng (`plt.bar`):
- Tô màu nổi bật trạm khô nhất (`S11`, `34.23%`) so với các trạm còn lại.
- Hiển thị giá trị số ngay trên đầu mỗi cột (`plt.text`).
- Kẻ đường ngang thể hiện độ ẩm đất trung bình toàn hệ thống (`36.07%`).
- **Yêu cầu diễn giải:** Nêu 3 trạm khô nhất và đề xuất thứ tự ưu tiên kiểm tra hệ thống tưới.

> **Hàm / cú pháp gợi ý:** `plt.bar()`, `plt.axhline()`, `plt.text()`

### Bài 4 (BT10.4) – Biểu đồ tần suất (`Histogram`) phân bố độ ẩm đất và dòng điện (288 mẫu) [30 phút]

Tạo hình gồm 2 biểu đồ con đặt cạnh nhau (`plt.subplots(1, 2, figsize=(11, 4.5))`):
- **Hình trái:** `Histogram` phân bố `SoilMoisture_pct` trên toàn bộ **288 mẫu** (`bins=15`), kèm đường dọc `axvline` tại ngưỡng `30%` và `40%`.
- **Hình phải:** `Histogram` phân bố `Pump_Current_A` trên các mẫu `Pump_Command == "ON"` (`61` mẫu), kèm đường dọc dòng định mức `1.5 A`.
- **Yêu cầu diễn giải:** Nhận xét dạng phân bố và lý do cần đủ số lượng mẫu (ví dụ 288 mẫu thay vì 10 mẫu) khi vẽ Histogram.

> **Hàm / cú pháp gợi ý:** `plt.subplots(1, 2)`, `ax.hist(..., bins=15, edgecolor="black")`, `ax.axvline()`

### Bài 5 (BT10.5) – Hệ `Subplots` tách trục `Voltage – Current – Power` và đánh dấu mẫu bất thường [40 phút]

> **Nguyên tắc kỹ thuật bắt buộc:** Không vẽ chồng `Pump_Voltage_V` (`V`), `Pump_Current_A` (`A`) và `Power_W` (`W`) lên cùng một trục tung duy nhất vì khác đơn vị và biên độ.

Từ `measurements_missing.csv`, trích xuất dữ liệu các mẫu `ON` (đã loại `NaN` và `S99`) và vẽ 3 biểu đồ con xếp dọc dùng chung trục hoành (`plt.subplots(3, 1, sharex=True, figsize=(10, 8))`):
1. **Trục 1:** `Pump_Voltage_V` (`V`), kẻ dải chuẩn `11.4 – 12.6 V`, khoanh tròn màu đỏ các mẫu sụt áp (`Sample_ID = [30, 123]`).
2. **Trục 2:** `Pump_Current_A` (`A`), kẻ dải chuẩn `1.20 – 1.80 A`, khoanh tròn đỏ các mẫu mất dòng (`[10, 75]`) và quá dòng (`[62, 138]`).
3. **Trục 3:** Công suất tức thời `Power_W = U × I` (`W`), đường tham chiếu công suất định mức `18.0 W`.

Lưu biểu đồ ra tệp ảnh độ phân giải cao `pump_diagnostics.png` (`dpi=150`) và viết nhận xét kỹ thuật tổng hợp.

> **Hàm / cú pháp gợi ý:** `plt.subplots(3, 1, sharex=True)`, `ax.scatter(..., color="red")`, `plt.tight_layout()`, `plt.savefig(..., dpi=150)`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW10.1 – Củng cố) – Biểu đồ phân tán (`Scatter`) giữa nhiệt độ và độ ẩm đất

Vẽ biểu đồ `Scatter` với trục hoành là `Temperature_C` (`°C`) và trục tung là `SoilMoisture_pct` (`%`) cho toàn bộ 288 mẫu trong `measurements.csv`, phân màu khác nhau cho nhóm `Pump_Command == "ON"` và `"OFF"`. Nhận xét xu hướng quan hệ giữa hai đại lượng.

> **Hàm / cú pháp gợi ý:** `plt.scatter()`, `alpha=0.7`, `plt.legend()`

### Bài tập về nhà 2 (HW10.2 – Vận dụng) – Bản đồ phân bố không gian 12 trạm trên lưới 4 × 3

Đọc `stations.csv` và vẽ biểu đồ vị trí 12 trạm theo tọa độ `(X_m, Y_m)` (`X = 10..40 m`, `Y = 10..30 m`), dùng màu sắc (`cmap`) hoặc kích thước điểm biểu thị độ ẩm đất trung bình của từng trạm, gắn nhãn mã trạm `S01`–`S12` và thanh màu `plt.colorbar()`.

> **Hàm / cú pháp gợi ý:** `plt.scatter(x, y, c=..., cmap="YlGnBu")`, `plt.colorbar()`, `plt.annotate()`

### Bài tập về nhà 3 (HW10.3 – Cầu nối sang Buổi 11) – Nhận xét công đoạn gom nhóm thủ công trước khi vẽ

Ở BT10.3, để tính trung bình theo từng mã trạm `S01`–`S12`, người lập trình phải lọc lặp lại 12 lần. Hãy chạy thử 3 dòng `pandas` dưới đây để thấy cách tính bảng tổng hợp 12 trạm chỉ bằng một lệnh `groupby()` chuẩn bị cho Buổi 11:

```python
import pandas as pd
df = pd.read_csv("data/He_12_Tram/measurements.csv")
print(df.groupby("Station_ID")[["Temperature_C", "SoilMoisture_pct"]].mean().round(2))
```

> **Hàm / cú pháp gợi ý:** `import pandas as pd`, `pd.read_csv()`, `.groupby().mean()`
