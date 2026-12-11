# BUỔI 11: PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md)
- **Vị trí trong tiến trình 12 buổi:** Chuyển từ mảng số thuần nhất (NumPy) sang quản lý bảng dữ liệu hỗn hợp nhiều kiểu cột (`Timestamp`, `Station_ID`, `Pump_Command`, các cột số) bằng `DataFrame` (không lặp lại toàn bộ thao tác mảng của NumPy).

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Nạp và khám phá cấu trúc bảng dữ liệu đo bằng `pd.read_csv()`, `.shape`, `.dtypes`, `.info()`, `.describe()`, `.isna().sum()`.
2. Lựa chọn dòng/cột bằng `.loc`, lọc đa điều kiện và sắp xếp bằng `.sort_values()`.
3. Phát hiện, chuyển kiểu an toàn (`pd.to_numeric(..., errors="coerce")`) và so sánh các chiến lược xử lý dữ liệu thiếu/ngoài miền có tiêu chí rõ ràng trên `measurements_missing.csv`.
4. Tổng hợp đa chỉ số theo trạm bằng `groupby("Station_ID").agg(...)`, tạo cột dẫn xuất `Power_W`, `K_I` và xuất báo cáo CSV chuẩn.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| `Series`, `DataFrame`, `.loc`, lọc bảng, `pd.to_numeric`, `dropna/fillna`, `groupby().agg()`, `to_csv` (Chương 11) | Kiểm định CSV (Buổi 05), lọc NumPy (Buổi 09), chạy thử `groupby()` (HW10.3) | Quản lý bảng dữ liệu có cấu trúc, làm sạch có tiêu chí và tổng hợp đa chỉ số |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `pandas` (có thể kết hợp `numpy` khi cần).
- **Dữ liệu chuẩn:** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 dòng chuẩn) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv) (288 dòng chứa dữ liệu thiếu `""`, sai kiểu `"ERR"`/`"N/A"`, ngoài miền và `S99`).

---

## 5. Nội dung bài tập thực hành tại lớp

### Bài 1 (BT11.1) – Nạp `measurements.csv` và khám phá cấu trúc `DataFrame` `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Bước đầu tiên khi tiếp nhận một bảng dữ liệu đo mới là kiểm tra kích thước, kiểu cột, phân bố sơ bộ và tình trạng thiếu dữ liệu.
- **Mục tiêu:** Dùng bộ lệnh khám phá chuẩn của Pandas để kiểm tra nhanh `measurements.csv`.
- **Kiến thức và cú pháp sử dụng:** `pd.read_csv()`, `.shape`, `.dtypes`, `.head()`, `.tail()`, `.info()`, `.describe()`, `.isna().sum()`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Đọc tệp vào `df` và kiểm tra `df.shape == (288, 8)`.
  2. In `df.dtypes`, `df.head(5)`, `df.info()` và bảng `df.describe().round(2)`.
  3. Xác nhận `df.isna().sum().sum() == 0`.
- **Kết quả đầu ra & Kiểm thử:** Khớp `(288, 8)`, 0 ô thiếu, cột số nhận đúng `int64`/`float64`, cột văn bản nhận `object`/`string`.
- **Câu hỏi nhận xét:** Vì sao khi đọc `measurements_missing.csv` (có chữ `"ERR"` trong cột `Temperature_C`), Pandas lại không tự nhận cột đó là `float64`?
- **Tiêu chí đánh giá (10 điểm):** Đọc đúng tệp (2đ), chạy đủ bộ lệnh khám phá (5đ), xác nhận không thiếu dữ liệu (1đ), trả lời chính xác nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.shape`, `.dtypes`, `.head()`, `.info()`, `.describe()`, `.isna().sum()`

### Bài 2 (BT11.2) – Lựa chọn dòng, cột bằng `.loc`, lọc và sắp xếp `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Truy vấn nhanh dữ liệu của một trạm cụ thể hoặc các thời điểm máy bơm chạy trong điều kiện nhiệt độ cao.
- **Mục tiêu:** Thành thạo `.loc[cond, cols]`, kết hợp điều kiện `&` và `.sort_values()`.
- **Kiến thức và cú pháp sử dụng:** `df.loc[...]`, `&`, `.sort_values()`, `.head(5)`.
- **Dữ liệu đầu vào:** `df` từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Trích bảng con gồm 4 cột `["Timestamp", "Station_ID", "SoilMoisture_pct", "Pump_Command"]` của riêng `S01` (kiểm tra đủ `24` dòng).
  2. Lọc các dòng có `(df["Pump_Command"] == "ON") & (df["Temperature_C"] >= 30.0)` và đếm số dòng (`33` dòng).
  3. Sắp xếp toàn bảng theo `SoilMoisture_pct` tăng dần và in Top 5 bản ghi khô nhất.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `S01` có `24` dòng; điều kiện `ON & Temp >= 30` có `33` dòng.
  - *Biên:* Lọc `df["SoilMoisture_pct"] < 0` → `DataFrame` rỗng (`0` dòng), không lỗi.
- **Câu hỏi nhận xét:** Vì sao nên dùng `.loc[cond, cols]` thay vì viết lồng hai ngoặc vuông `df[cond][cols]` khi cần gán hoặc chỉnh sửa dữ liệu?
- **Tiêu chí đánh giá (10 điểm):** Dùng chuẩn `.loc` (3đ), khớp `24` dòng `S01` và `33` dòng lọc kết hợp (4đ), sắp xếp đúng Top 5 (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `df.loc[row_cond, col_list]`, `&`, `.sort_values(by=..., ascending=True)`, `.head(5)`

### Bài 3 (BT11.3) – Phát hiện và xử lý dữ liệu thiếu / sai kiểu trên `measurements_missing.csv` `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa nhận thức về 5 nhóm lỗi ở Buổi 05, nay dùng Pandas để chuyển kiểu an toàn, kiểm kê `NaN` và so sánh hai chiến lược xử lý thiếu có tiêu chí rõ ràng.
- **Mục tiêu:** Dùng `pd.to_numeric(..., errors="coerce")`, phát hiện ngoài miền và so sánh `dropna()` với điền trung bình theo đúng từng trạm (`groupby().transform("mean")`).
- **Kiến thức và cú pháp sử dụng:** `pd.to_numeric(..., errors="coerce")`, `.isna().sum()`, `.dropna()`, `.fillna()`, `.groupby("Station_ID")[col].transform("mean")`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements_missing.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Ép 4 cột số bằng `pd.to_numeric(..., errors="coerce")` để đưa cả ô trống `""` lẫn chuỗi sai kiểu `"ERR"`, `"N/A"` về chuẩn `NaN`.
  2. Thống kê số ô `NaN` từng cột (tổng `10` ô: `Temperature_C=3`, `SoilMoisture_pct=3`, `Pump_Voltage_V=2`, `Pump_Current_A=2`).
  3. Lọc và in `Sample_ID` các dòng ngoài miền vật lý (`[80, 152, 235]`).
  4. So sánh số dòng còn lại và `Temperature_C.mean()` giữa phương án `dropna()` và phương án điền trung bình theo trạm `transform("mean")` (trên tập đã loại ngoài miền và `S99`).
- **Kết quả đầu ra & Kiểm thử:** Khớp `10` ô `NaN` sau `coerce` và 3 mẫu ngoài miền `[80, 152, 235]`.
- **Câu hỏi nhận xét:** Vì sao với cột `Temperature_C` và `SoilMoisture_pct` ta có thể cân nhắc điền trung bình theo trạm, còn với cột `Pump_Current_A` khi máy bơm có thể đang `ON` hoặc `OFF` thì **không** nên điền máy móc bằng trung bình cả trạm?
- **Tiêu chí đánh giá (10 điểm):** Chuyển kiểu an toàn bằng `coerce` (3đ), thống kê khớp `10` ô và `[80, 152, 235]` (3đ), so sánh đúng 2 chiến lược xử lý thiếu (2đ), nhận xét kỹ thuật sắc bén (2đ).

> **Hàm / cú pháp gợi ý:** `pd.to_numeric(..., errors="coerce")`, `.isna().sum()`, `.dropna()`, `.fillna()`, `.groupby("Station_ID").transform("mean")`

### Bài 4 (BT11.4) – Tổng hợp đa chỉ số theo trạm bằng `groupby().agg()` `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Thay vì viết hàng chục dòng vòng lặp Python thuần như BT7.3–BT7.4, Pandas cho phép tổng hợp nhiều phép thống kê khác nhau trên nhiều cột chỉ bằng một lệnh `groupby().agg()`.
- **Mục tiêu:** Tạo bảng `station_summary` 12 dòng gồm `Temp_Mean`, `Temp_Max`, `Moist_Mean`, `Moist_Min`, `ON_Hours`, `Current_Max`.
- **Kiến thức và cú pháp sử dụng:** `.groupby("Station_ID").agg(...)`, `(df["Pump_Command"] == "ON").astype(int)`, `.sort_values()`, `.round(2)`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Tạo cột phụ `Is_ON = (df["Pump_Command"] == "ON").astype(int)`.
  2. Dùng `groupby("Station_ID").agg(...)` tính đồng thời 6 chỉ số cho cả 12 trạm.
  3. Sắp xếp `station_summary` theo `Moist_Mean` tăng dần và đối chiếu với kết quả Buổi 07.
- **Kết quả đầu ra & Kiểm thử:** Khớp hoàn toàn Buổi 07: trạm khô nhất `S11` (`34.23%`), trạm bật bơm nhiều giờ nhất `S06` (`7` giờ).
- **Câu hỏi nhận xét:** So sánh độ dài mã nguồn và khả năng mở rộng khi thêm một chỉ số mới giữa BT7.3 (Python thuần) và BT11.4 (Pandas `groupby`).
- **Tiêu chí đánh giá (10 điểm):** Dùng chuẩn `groupby().agg()` (4đ), tính đúng đủ 6 cột cho 12 trạm khớp đối chiếu (4đ), sắp xếp và nhận xét rõ ràng (2đ).

> **Hàm / cú pháp gợi ý:** `.groupby("Station_ID").agg(...)`, `.astype(int)`, `.sort_values()`, `.round(2)`

### Bài 5 (BT11.5) – Tạo cột dẫn xuất `Power_W`, `K_I` và xuất báo cáo CSV `[M5 – Tích hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Hoàn thiện bảng báo cáo vận hành 12 trạm kèm các chỉ số điện máy bơm khi `ON` và xuất ra tệp CSV chuẩn để chuyển tiếp sang Buổi 12.
- **Mục tiêu:** Tạo cột dẫn xuất trên `DataFrame`, tổng hợp riêng tập `ON` rồi ghép cột và xuất tệp bằng `.to_csv()`.
- **Kiến thức và cú pháp sử dụng:** Tạo cột mới `df["Power_W"] = ...`, lọc `df[df["Pump_Command"] == "ON"]`, `.join()`, `.to_csv(..., encoding="utf-8-sig")`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Tạo `df["Power_W"] = (df["Pump_Voltage_V"] * df["Pump_Current_A"]).round(2)` và `df["K_I"] = (df["Pump_Current_A"] / 1.5).round(3)`.
  2. Tính `Power_ON_Mean`, `Power_ON_Max`, `K_I_Max` riêng trên các dòng `Pump_Command == "ON"` theo từng `Station_ID`.
  3. Ghép vào `station_summary` (BT11.4), xuất `station_report_buoi11.csv` và đọc lại kiểm chứng đủ 12 dòng.
- **Kết quả đầu ra & Kiểm thử:** Tệp `station_report_buoi11.csv` mở bằng Excel không lỗi tiếng Việt, đủ 12 trạm và không có giá trị `NaN` ngoài ý muốn.
- **Câu hỏi nhận xét:** Vì sao khi xuất tệp CSV chứa tiêu đề tiếng Việt để mở bằng Excel trên Windows, ta thường dùng `encoding="utf-8-sig"` thay vì `"utf-8"`?
- **Tiêu chí đánh giá (10 điểm):** Tạo đúng cột `Power_W` và `K_I` (2đ), tổng hợp chính xác riêng nhóm `ON` (3đ), ghép bảng và xuất/đọc kiểm chứng CSV chuẩn (3đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** Tạo cột mới trên `DataFrame`, `.groupby().agg()`, `.join()`, `.to_csv(..., encoding="utf-8-sig")`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### Bài tập về nhà 1 (HW11.1 – Nhóm A: Củng cố) – Chuyển `Timestamp` sang `datetime` và tổng hợp theo giờ
- **Mục tiêu:** Làm quen xử lý cột thời gian bằng `pd.to_datetime()` và `.dt.hour`.
- **Yêu cầu & Kiểm thử:** Tạo cột `Hour = pd.to_datetime(df["Timestamp"]).dt.hour`, dùng `groupby("Hour")` tính nhiệt độ TB và số máy bơm đang bật tại từng giờ `00..23`. Xác nhận giờ nóng nhất khớp Buổi 08 (`14:00`).
- **Câu hỏi nhận xét:** Ngoài `.dt.hour`, kiểu `datetime` của Pandas còn hỗ trợ trích xuất nhanh những thành phần thời gian nào?

> **Hàm / cú pháp gợi ý:** `pd.to_datetime()`, `.dt.hour`, `.groupby("Hour")`

### Bài tập về nhà 2 (HW11.2 – Nhóm B: Mở rộng) – Đối chiếu `adc_measurements.csv` bằng Pandas
- **Mục tiêu:** Thực hành kiểm tra nhất quán dữ liệu cảm biến bằng phép tính cột trên `DataFrame`.
- **Yêu cầu & Kiểm thử:** Đọc `adc_measurements.csv`, tạo cột `V_Check = (df_adc["ADC_Value"] / 4095 * 3.3).round(4)`, đếm số dòng có `|V_Check - Sensor_Output_V| > 0.0002` (kết quả: `0` dòng) và tính `ADC_Value` trung bình theo từng trạm.
- **Câu hỏi nhận xét:** Trạm nào có `ADC_Value` trung bình cao nhất? Điều đó tương ứng với đất khô hơn hay ẩm hơn theo mô hình cảm biến điện dung?

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.abs()`, `.groupby("Station_ID")["ADC_Value"].mean()`

### Bài tập về nhà 3 (HW11.3 – Nhóm C: Cầu nối sang Buổi 12) – Chuẩn bị bảng đặc trưng (`Features`) và nhãn (`Label`)
- **Mục tiêu:** Làm quen khái niệm tổ chức bảng đặc trưng–nhãn sạch làm đầu vào cho bài toán dự báo/học máy ở Buổi 12 (chưa huấn luyện mô hình).
- **Yêu cầu:** Tạo `DataFrame` gồm `["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]` và cột nhãn `Pump_ON = (df["Pump_Command"] == "ON").astype(int)`, lưu ra `ml_ready_features.csv` (`index=False`).
- **Câu hỏi nhận xét:** Nếu muốn dự báo `Pump_Command` trước khi cấp điện cho máy bơm, ta có được đưa `Pump_Voltage_V` và `Pump_Current_A` vào làm đặc trưng đầu vào không? (Gợi ý: rò rỉ dữ liệu – *data leakage*).

> **Hàm / cú pháp gợi ý:** `.astype(int)`, lựa chọn cột `df[...]`, `.to_csv(..., index=False)`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK05, SK06, SK07, SK11):** Quản lý, làm sạch có tiêu chí, tổng hợp đa chỉ số theo nhóm và xuất báo cáo bảng dữ liệu bằng `Pandas`.
- **Rubric chấm điểm tham khảo Buổi 11 (thang 10 điểm):**
  - Khám phá và truy vấn chuẩn bằng `.loc` / `.sort_values`: `2.0 đ`
  - Ép kiểu an toàn `coerce`, kiểm kê `NaN` và so sánh 2 chiến lược xử lý thiếu: `3.0 đ`
  - Tổng hợp chính xác bằng `groupby().agg()` khớp đáp án: `2.5 đ`
  - Tạo cột dẫn xuất `Power_W`, `K_I` và xuất CSV chuẩn: `1.5 đ`
  - Trả lời chặt chẽ các câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT11.1–BT11.2) | *Khá* (BT11.3) | *Tốt* (BT11.4–BT11.5) | *Mở rộng* (đủ HW11.1–HW11.3).
