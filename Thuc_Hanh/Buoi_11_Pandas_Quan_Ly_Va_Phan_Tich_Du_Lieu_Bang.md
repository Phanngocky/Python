# BUỔI 11: PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Phân bổ thực hành:** Tiết 1 (`BT11.1`, `BT11.2`) · Tiết 2 (`BT11.3`) · Tiết 3 (`BT11.4`, `BT11.5` tích hợp)
- **Liên kết lý thuyết:** [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT11.1 – Bắt buộc) – Tổ chức dữ liệu cảm biến bằng `DataFrame` (kế thừa `Dictionary`)

Tạo `Dictionary` gồm các khóa `Timestamp`, `Station_ID`, `Temperature_C`, `Humidity_pct`, `Voltage_V`, `Current_A`, `Pump_Status`, chuyển thành `DataFrame` bằng `pd.DataFrame()`, sau đó thử truy xuất 1 cột (`Series`), nhiều cột (`DataFrame`), lát cắt hàng và in `shape`, `columns`.

> **Hàm / cú pháp hữu ích:** `import pandas as pd`, `pd.DataFrame()`, `df["col"]`, `df[["c1", "c2"]]`, `df.shape`

---

### Bài 2 (BT11.2 – Bắt buộc) – Đọc và khảo sát tệp chuẩn `measurements.csv`

Đọc [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (**288 dòng × 7 cột**). Hiển thị 5 dòng đầu (`head`), 5 dòng cuối (`tail`), kiểm tra `shape`, `columns`, `dtypes`, `info()`, `describe()`, đếm ô thiếu (`isna().sum()`) và đếm số trạm duy nhất (`nunique()`).

**Nhật ký chạy mẫu:**
<pre>
Kích thước bảng   : (288, 7)
Số mã trạm duy nhất: 12
Tổng số ô thiếu   : 0
</pre>

---

### Bài 3 (BT11.3 – Bắt buộc) – Tìm kiếm, lọc đa điều kiện và sắp xếp

Trên bảng `measurements.csv`: (1) lấy toàn bộ bản ghi của trạm `S01`; (2) lọc các mẫu có `Temperature_C > 30.0` và `Pump_Status == "ON"` (kèm tính cột công suất `Power_W = Voltage_V * Current_A`); (3) sắp xếp giảm dần theo nhiệt độ; (4) tìm bản ghi có nhiệt độ lớn nhất bằng `idxmax()` và xuất kết quả lọc ra `bt11_3_filtered_sorted.csv` (`index=False`).

> **Hàm / cú pháp hữu ích:** `df.loc[]`, `&`, `sort_values(by=..., ascending=False)`, `idxmax()`, `to_csv(..., index=False)`

---

### Bài 4 (BT11.4 – Bắt buộc) – Xử lý dữ liệu thiếu và thống kê theo từng trạm

Đọc tệp kiểm thử [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv) (lọc 12 trạm `S01`–`S12`). Đếm số ô thiếu ở `Temperature_C` (`6` ô) và `Voltage_V` (`4` ô), tách tập nhiệt độ hợp lệ bằng `dropna(subset=["Temperature_C"])` (**không dùng `fillna(0)`**), dùng `groupby("Station_ID")` tính số mẫu hợp lệ, nhiệt độ trung bình và tỷ lệ thiếu của mỗi trạm.

> **Hàm / cú pháp hữu ích:** `isna().sum()`, `dropna(subset=[...])`, `groupby("Station_ID").agg(...)`

---

### Bài 5 (BT11.5 – Tích hợp) – Chương trình quản lý và xuất báo cáo 12 trạm

Xây dựng chương trình đọc `measurements.csv`, kiểm tra chất lượng, lọc các mẫu cảnh báo (`> 30.0 °C`) xuất ra `temperature_warning.csv`, đồng thời tổng hợp báo cáo chuẩn 5 cột (`Station_ID`, `Sample_Count`, `Mean_Temperature`, `Max_Temperature`, `Warning_Count`) sắp xếp giảm dần theo nhiệt độ trung bình và xuất ra `sensor_summary.csv`.

---

## PHẦN B. BÀI TẬP VỀ NHÀ

### Bài 1 (HW11.1 – Củng cố) – Quản lý dữ liệu điện áp
Đọc [`data/He_12_Tram/voltage_measurements.csv`](data/He_12_Tram/voltage_measurements.csv), phân loại điện áp theo ngưỡng, lọc mẫu cao, tính trung bình theo trạm và xuất kết quả CSV.

### Bài 2 (HW11.2 – Mở rộng) – Bảng xếp hạng cảnh báo 12 trạm
Tính số mẫu hợp lệ, nhiệt độ TB/min/max, số lần vượt ngưỡng và **tỷ lệ phần trăm mẫu cảnh báo** của từng trạm.

### Bài 3 (HW11.3 – Cầu nối sang Buổi 12) – Chuẩn bị bảng đặc trưng và nhãn
Tạo tệp `sensor_dataset.csv` gồm các cột (`Temperature_C`, `Humidity_pct`, `Voltage_V`, `Current_A`, `Power_W`, `Pump_Status`), thống kê số lượng trạng thái `ON`/`OFF` và công suất trung bình khi bơm chạy (chưa huấn luyện mô hình).
