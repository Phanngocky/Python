# BUỔI 11: PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md)
- **Mục tiêu trọng tâm:** Tổ chức và quản lý dữ liệu dạng bảng bằng `DataFrame`/`Series`, khám phá cấu trúc dữ liệu, phát hiện và xử lý dữ liệu thiếu/ngoài miền có tiêu chí trên `measurements_missing.csv`, tổng hợp nhiều chỉ số theo trạm bằng `groupby().agg()`, tạo cột dẫn xuất `Power_W` và xuất báo cáo CSV.
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT11.1) – Đọc `measurements.csv` và khám phá cấu trúc `DataFrame` [20 phút]

Viết chương trình dùng `pd.read_csv("data/He_12_Tram/measurements.csv")` nạp bảng dữ liệu chuẩn và thực hiện:
1. In `df.shape` (`(288, 8)`), `df.columns.tolist()` và `df.dtypes`.
2. Hiển thị 5 dòng đầu (`df.head()`) và 5 dòng cuối (`df.tail()`).
3. Gọi `df.info()` và `df.describe().round(2)` để quan sát phân bố nhanh của các cột số.
4. Kiểm tra tổng số giá trị thiếu bằng `df.isna().sum()` (xác nhận đều bằng `0`).

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.shape`, `.dtypes`, `.head()`, `.info()`, `.describe()`, `.isna().sum()`

### Bài 2 (BT11.2) – Lựa chọn dòng, cột, lọc và sắp xếp bảng dữ liệu [25 phút]

Trên `df` (`measurements.csv`), thực hiện các truy vấn bằng `.loc` và điều kiện lọc:
1. Trích xuất bảng con chỉ gồm 4 cột `["Timestamp", "Station_ID", "SoilMoisture_pct", "Pump_Command"]` của riêng trạm `S01`.
2. Lọc tất cả các bản ghi có `Pump_Command == "ON"` và `Temperature_C >= 30.0`, đếm số dòng thỏa mãn (`33` dòng).
3. Sắp xếp toàn bộ bảng theo `SoilMoisture_pct` tăng dần bằng `.sort_values()` và in Top 5 bản ghi khô nhất.

> **Hàm / cú pháp gợi ý:** `df.loc[row_cond, col_list]`, `.sort_values(by=..., ascending=True)`, `.head(5)`

### Bài 3 (BT11.3) – Phát hiện và xử lý dữ liệu thiếu / bất thường trên `measurements_missing.csv` [35 phút]

Đọc tệp `data/He_12_Tram/measurements_missing.csv` (`290` dòng) vào `df_raw`. Thực hiện quy trình làm sạch có kiểm soát (không ghi đè tệp gốc):
1. Thống kê số ô thiếu (`NaN`) theo từng cột bằng `df_raw.isna().sum()` (tổng `13` ô thiếu: `Temperature_C=4`, `SoilMoisture_pct=4`, `Pump_Voltage_V=3`, `Pump_Current_A=2`).
2. Lọc ra các dòng có giá trị ngoài miền vật lý (`Temperature_C > 60` hoặc `SoilMoisture_pct < 0` hoặc `SoilMoisture_pct > 100`) và in `Sample_ID` (`[80, 152, 235]`).
3. So sánh hai chiến lược xử lý thiếu cho `Temperature_C` và `SoilMoisture_pct`: loại dòng thiếu (`dropna`) so với điền theo trung bình của đúng trạm tương ứng (`groupby("Station_ID").transform("mean")`). Nêu nhận xét khi nào nên dùng cách nào.

> **Hàm / cú pháp gợi ý:** `.isna().sum()`, `.dropna()`, `.fillna()`, `.groupby("Station_ID")[col].transform("mean")`

### Bài 4 (BT11.4) – Tổng hợp đa chỉ số theo từng trạm bằng `groupby().agg()` [35 phút]

Trên `measurements.csv`, dùng `groupby("Station_ID").agg(...)` tạo bảng tổng hợp `station_summary` gồm 12 dòng (một dòng cho mỗi trạm) với các cột:
- `Temp_Mean`, `Temp_Max` (`°C`)
- `Moist_Mean`, `Moist_Min` (`%`)
- `ON_Hours`: tổng số giờ máy bơm có lệnh `ON`
- `Current_Max` (`A`)

Sắp xếp `station_summary` theo `Moist_Mean` tăng dần và in toàn bộ bảng kết quả (xác nhận trạm khô nhất là `S11` với `34.23%`, trạm bật bơm nhiều giờ nhất là `S06` với `7` giờ).

> **Hàm / cú pháp gợi ý:** `df.groupby("Station_ID").agg(...)`, cột phụ `(df["Pump_Command"] == "ON").astype(int)`, `.round(2)`

### Bài 5 (BT11.5) – Tạo cột dẫn xuất `Power_W`, `K_I` và xuất báo cáo CSV [35 phút]

Trên `measurements.csv`:
1. Tạo hai cột mới: `df["Power_W"] = (df["Pump_Voltage_V"] * df["Pump_Current_A"]).round(2)` và `df["K_I"] = (df["Pump_Current_A"] / 1.5).round(3)`.
2. Tính bảng thống kê công suất riêng cho các giờ máy bơm `ON` theo từng trạm (`Power_ON_Mean`, `Power_ON_Max`, `K_I_Max`).
3. Ghép thêm vào báo cáo và xuất ra tệp `station_report_buoi11.csv` bằng `.to_csv(..., index=True, encoding="utf-8-sig")`.
4. Đọc lại tệp vừa xuất để xác nhận cấu trúc bảng sạch, không lỗi tiếng Việt.

> **Hàm / cú pháp gợi ý:** Tạo cột mới trên `DataFrame`, lọc `df[df["Pump_Command"] == "ON"]`, `.to_csv()`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW11.1 – Củng cố) – Chuyển cột `Timestamp` sang `datetime` và tổng hợp theo giờ

Dùng `pd.to_datetime(df["Timestamp"])` trích xuất cột `Hour = df["Timestamp"].dt.hour`. Dùng `groupby("Hour")` tính nhiệt độ trung bình và số trạm đang bật máy bơm (`ON`) tại từng khung giờ `00` → `23`. Xác định khung giờ có nhiều máy bơm hoạt động đồng thời nhất.

> **Hàm / cú pháp gợi ý:** `pd.to_datetime()`, `.dt.hour`, `.groupby("Hour")`

### Bài tập về nhà 2 (HW11.2 – Vận dụng) – Đối chiếu nhanh `measurements.csv` và `adc_measurements.csv`

Đọc `adc_measurements.csv` bằng `pd.read_csv()`, tính cột `V_Check = (df_adc["ADC_Value"] / 4095 * 3.3).round(4)` và kiểm tra số dòng có chênh lệch lớn hơn `0.0002 V` so với `Sensor_Output_V`. Tính giá trị `ADC_Value` trung bình theo từng `Station_ID`.

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.abs()`, `.groupby("Station_ID")["ADC_Value"].mean()`

### Bài tập về nhà 3 (HW11.3 – Cầu nối sang Buổi 12) – Chuẩn bị bảng đặc trưng (`Features`) và nhãn (`Label`)

Từ `measurements.csv`, tạo một `DataFrame` gồm các cột đặc trưng `["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]` và cột nhãn nhị phân `Pump_ON = (df["Pump_Command"] == "ON").astype(int)`. Lưu ra tệp `ml_ready_features.csv` (chỉ chuẩn bị dữ liệu bảng sạch, chưa huấn luyện mô hình).

> **Hàm / cú pháp gợi ý:** `.astype(int)`, lựa chọn cột `df[...]`, `.to_csv(..., index=False)`
