# BUỔI 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Phân bổ thực hành:** Tiết 1 (`BT10.1`, `BT10.2`) · Tiết 2 (`BT10.3`) · Tiết 3 (`BT10.4` nâng cao, `BT10.5` tích hợp)
- **Liên kết lý thuyết:** [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu kỹ thuật](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT10.1 – Bắt buộc) – Biểu diễn biến thiên nhiệt độ trong 24 giờ (`Line Chart`)

Vẽ đồ thị đường nhiệt độ theo giờ (`00:00` → `23:00`) có điểm đánh dấu (`marker`), tiêu đề, nhãn trục kèm đơn vị (`giờ`, `°C`), lưới và nhận xét thời điểm cao nhất/thấp nhất.

**Dữ liệu đầu vào:**
```python
time = np.arange(0, 24)
temperature = np.array([
    24.0, 23.8, 23.5, 23.3, 23.2, 23.5, 24.0, 25.0,
    26.5, 28.0, 29.0, 30.0, 31.0, 31.5, 32.0, 32.2,
    31.8, 31.0, 30.0, 29.0, 28.0, 27.0, 26.0, 25.0
])
```

**Đầu ra cần nộp:** Ảnh `bt10_1_line_24h.png` + 2 câu nhận xét (cực tiểu `23.2 °C` lúc `04:00`, cực đại `32.2 °C` lúc `15:00`).

> **Hàm / cú pháp hữu ích:** `plt.subplots()`, `ax.plot(..., marker="o")`, `set_title()`, `set_xlabel()`, `set_ylabel()`, `grid()`, `savefig()`

---

### Bài 2 (BT10.2 – Bắt buộc) – Biểu diễn đồng thời 3 đại lượng đo bằng `subplots`

Từ [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv), lấy 24 giờ của trạm `S01` và vẽ **Nhiệt độ (`°C`)**, **Độ ẩm (`%`)** và **Dòng điện tiêu thụ máy bơm (`A`)** trên ba đồ thị con xếp dọc (`plt.subplots(3, 1, sharex=True)`).

> **Lưu ý kỹ thuật:** Không gộp 3 đại lượng khác đơn vị lên cùng một trục tung.

**Đầu ra cần nộp:** Ảnh `bt10_2_three_quantities_s01.png` + nhận xét mối liên hệ xu hướng giữa độ ẩm đất dưới ngưỡng tưới `45%` và dòng điện máy bơm DC bật (`ON`).

---

### Bài 3 (BT10.3 – Bắt buộc) – So sánh dữ liệu nhiều trạm (`Line` + `Bar`)

So sánh ba trạm `S01`, `S02` và `S03` trong 24 giờ trên hai đồ thị cạnh nhau (`plt.subplots(1, 2)`): bên trái vẽ **3 đường nhiệt độ theo giờ** có `legend`, bên phải vẽ **biểu đồ cột nhiệt độ trung bình** của 3 trạm.

**Đầu ra cần nộp:** Ảnh `bt10_3_compare_s01_s02_s03.png` + nhận xét trạm nóng nhất và sự khác biệt giữa `Line` và `Bar`.

---

### Bài 4 (BT10.4 – Nâng cao) – Phân tích phân bố 288 mẫu bằng `Histogram`

Tập hợp toàn bộ **288 mẫu nhiệt độ** (12 trạm × 24 giờ), vẽ 2 biểu đồ `Histogram` cạnh nhau với `bins = 10` và `bins = 20`, tính trung bình – độ lệch chuẩn và phân biệt rõ `Histogram` với `Bar Chart`.

**Đầu ra cần nộp:** Ảnh `bt10_4_histogram_288.png` + nhận xét vùng tập trung giá trị.

---

### Bài 5 (BT10.5 – Tích hợp) – Đồ thị giám sát ngưỡng cảnh báo, mẫu lỗi và xuất báo cáo `TXT`

Cho chuỗi nhiệt độ 24 giờ có 2 mẫu vượt ngưỡng cảnh báo (`> 32.0 °C`) và 1 mẫu ngoài giới hạn kỹ thuật (`62.0 °C` vượt `0–50 °C`). Dùng `Boolean Mask` vẽ đường nối **chỉ trên các mẫu hợp lệ** (không nối mẫu lỗi `62.0 °C`), thêm đường ngưỡng `axhline(32.0)`, đánh dấu riêng mẫu cảnh báo và mẫu lỗi bằng `scatter()`, lưu ảnh PNG và ghi báo cáo thống kê ra tệp `TXT`.

> **Hàm / cú pháp hữu ích:** `ax.axhline()`, `ax.scatter()`, `ax.annotate()`, `fig.savefig()`, `with open(..., "w")`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

### Bài 1 (HW10.1 – Củng cố) – Trực quan hóa 3 đại lượng đo của trạm `S04`
Vẽ 3 đồ thị riêng cho nhiệt độ, độ ẩm đất và dòng điện máy bơm trong 24 giờ của trạm `S04` kèm nhận xét xu hướng.

### Bài 2 (HW10.2 – Mở rộng) – Biểu đồ cột xếp hạng cả 12 trạm
Tính nhiệt độ trung bình của cả 12 trạm (`S01`–`S12`), sắp xếp giảm dần, vẽ `Bar Chart` kèm đường trung bình toàn mạng và chỉ ra trạm cao nhất/thấp nhất.

### Bài 3 (HW10.3 – Tích hợp) – Biểu đồ phân tán (`Scatter`) Nhiệt độ – Điện áp
Vẽ biểu đồ `Scatter` khảo sát đặc tuyến `Current_A` – `Voltage_V` (sụt áp nguồn DC khi máy bơm chạy tải) trên 288 mẫu, dùng `annotate()` đánh dấu điểm nhiệt độ cực đại và lưu tệp ảnh.
