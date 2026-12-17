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
| `Series`, `DataFrame`, `.loc`, lọc bảng, `pd.to_numeric`, `dropna/fillna`, `groupby().agg()`, `to_csv` (Chương 11) | Kiểm định CSV (Buổi 05), lọc NumPy (Buổi 09), chạy thử `groupby()` (BT_VN_10.3) | Quản lý bảng dữ liệu có cấu trúc, làm sạch có tiêu chí và tổng hợp đa chỉ số |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `pandas` (có thể kết hợp `numpy` khi cần).
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (288 dòng chuẩn) và [`data/He_12_Tram/measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv) (288 dòng chứa dữ liệu thiếu `""`, sai kiểu `"ERR"`/`"N/A"`, ngoài miền và `S99`).

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_11.1 – Nạp `measurements.csv` và khám phá cấu trúc `DataFrame` `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Bước đầu tiên khi tiếp nhận một bảng dữ liệu đo mới là kiểm tra kích thước, kiểu cột, phân bố sơ bộ và tình trạng thiếu dữ liệu.
- **Mục tiêu:** Dùng bộ lệnh khám phá chuẩn của Pandas để kiểm tra nhanh `measurements.csv`.
- **Kiến thức và cú pháp sử dụng:** `pd.read_csv()`, `.shape`, `.dtypes`, `.head()`, `.tail()`, `.info()`, `.describe()`, `.isna().sum()`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Đọc tệp vào `df` và kiểm tra `df.shape == (288, 8)`, đủ 12 trạm (`24` mẫu/trạm), `12` trạm mỗi thời điểm và `0` cặp `(Timestamp, Station_ID)` trùng.
  2. In `df.dtypes`, `df.head(5)`, `df.info()` và bảng `df.describe().round(2)`.
  3. Xác nhận `df.isna().sum().sum() == 0` trên `measurements.csv`. Sau đó đọc thử nhanh `measurements_missing.csv` để in số `NaN` **theo từng cột** và đối chiếu tổng `NaN` **trước** `pd.to_numeric` (`9` ô `NaN`, gồm `8` ô trống `""` cộng thêm `Sample_ID = 210` chứa chuỗi `"N/A"`) và **sau** `pd.to_numeric(..., errors="coerce")` (`10` ô `NaN`, do `"ERR"` ở `Sample_ID = 68` chuyển tiếp thành `NaN`). *(Lưu ý: nếu muốn tách riêng đúng `8` ô trống và `2` chuỗi sai kiểu `"ERR"`, `"N/A"`, truyền `keep_default_na=False, na_values=[""]` khi gọi `pd.read_csv()`.)*
- **Kết quả đầu ra & Kiểm thử:** Khớp `(288, 8)`, `0` ô thiếu; nhận diện đúng các cột số và các cột chuỗi qua `df.dtypes`.
- **Câu hỏi nhận xét:** Vì sao `"N/A"` được Pandas chuyển thành `NaN` ngay khi đọc, còn `"ERR"` khiến cột `Temperature_C` mang kiểu chuỗi và chỉ thành `NaN` sau `pd.to_numeric()`?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng tệp (2đ), chạy đủ bộ lệnh khám phá (5đ), xác nhận không thiếu dữ liệu (1đ), trả lời chính xác nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.shape`, `.dtypes`, `.head()`, `.info()`, `.describe()`, `.isna().sum()`

### BT_TL_11.2 – Lựa chọn dòng, cột bằng `.loc`, lọc và sắp xếp `[M2 – Thực hiện | 25 phút]`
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
- **Bảng kiểm chất lượng thực hiện:** Dùng chuẩn `.loc` (3đ), khớp `24` dòng `S01` và `33` dòng lọc kết hợp (4đ), sắp xếp đúng Top 5 (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `df.loc[row_cond, col_list]`, `&`, `.sort_values(by=..., ascending=True)`, `.head(5)`

### BT_TL_11.3 – Phát hiện và xử lý dữ liệu thiếu / sai kiểu theo từng nhóm cột `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Không thể áp dụng cùng một chiến lược điền thiếu cho mọi cột: `Temperature_C` và `SoilMoisture_pct` là đại lượng môi trường liên tục theo trạm, còn `Pump_Voltage_V` và `Pump_Current_A` phụ thuộc trạng thái `ON/OFF` nên không được điền trung bình máy móc.
- **Mục tiêu:** Chuyển kiểu an toàn bằng `pd.to_numeric(..., errors="coerce")`, loại trước 2 dòng `S99` và 3 dòng ngoài miền vật lý, rồi so sánh định lượng các phương án xử lý thiếu theo đúng phạm vi từng cột.
- **Kiến thức và cú pháp sử dụng:** `pd.to_numeric(..., errors="coerce")`, `.isna().sum()`, `.dropna()`, `.fillna()`, `.groupby("Station_ID")[col].transform("mean")`.
- **Dữ liệu đầu vào:** `data/He_12_Tram/measurements_missing.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Ép 4 cột số bằng `pd.to_numeric(..., errors="coerce")` và thống kê số ô `NaN` từng cột (`Temperature_C=3`, `SoilMoisture_pct=3`, `Pump_Voltage_V=2`, `Pump_Current_A=2`; tổng `10` ô).
  2. Tách 2 dòng `S99` (`[145, 277]`) và 3 dòng ngoài miền vật lý mô phỏng (`Temperature_C` ngoài `[0, 50] °C` hoặc `SoilMoisture_pct` ngoài `[0, 100]%`: `[80, 152, 235]`) để thu được tập cơ sở `283` dòng (lưu ý `7` dòng bất đồng bộ điện vẫn được giữ lại trong `283` dòng để phân tích riêng, không bị bỏ sót).
  3. Tạo bản sao và so sánh rõ 3 phương án trên cùng tập cơ sở `283` dòng (không sửa tệp CSV gốc): (1) `dropna()` trên cả 4 cột số; (2a) chỉ điền trung bình theo trạm bằng `groupby("Station_ID")[col].transform("mean")` (in `len(base), len(group_mean)` để thấy giữ nguyên `283` hàng) cho `Temperature_C`, `SoilMoisture_pct` và giữ nguyên `NaN` ở cột điện; (2b) điền 2 cột môi trường + loại các dòng thiếu cột điện `U, I`.
- **Kết quả đầu ra & Kiểm thử (bảng tham chiếu bắt buộc đối chiếu):**

| Phương án xử lý (trên tập cơ sở 283 dòng sau khi tách 2 dòng `S99` và 3 dòng ngoài miền) | Cột áp dụng | Số dòng bị loại | Số dòng giữ lại | `Temperature_C` TB (°C) |
| :--- | :--- | :---: | :---: | :---: |
| **Phương án 1 (`dropna` toàn bộ 4 cột số)** | `Temp, Moist, U, I` | 10 | 273 | 27.51 |
| **Phương án 2a (điền TB theo trạm 2 cột môi trường, giữ nguyên `NaN` ở 2 cột điện)** | `Temp, Moist` | 0 | 283 (còn 4 dòng thiếu `U/I`) | 27.51 |
| **Phương án 2b (điền TB theo trạm 2 cột môi trường + loại dòng thiếu `U/I`)** | Điền `Temp, Moist`; loại thiếu `U, I` | 4 | 279 | 27.52 |

- **Câu hỏi nhận xét:** Vì sao không được so sánh số dòng còn lại của `dropna()` trên cả 4 cột với số dòng sau khi chỉ điền 2 cột môi trường mà không giải thích số phận 4 dòng thiếu điện áp/dòng điện?
- **Bảng kiểm chất lượng thực hiện:** Chuyển kiểu `coerce` đúng (2đ), tách đúng `S99` và 3 dòng ngoài miền về 283 dòng cơ sở (3đ), khớp hoàn toàn bảng tham chiếu 3 phương án (3đ), nhận xét đúng nguyên tắc không điền máy móc cột điện (2đ).

> **Hàm / cú pháp gợi ý:** `pd.to_numeric(..., errors="coerce")`, `.isna().sum()`, `.dropna()`, `.fillna()`, `.groupby("Station_ID").transform("mean")`

### BT_TL_11.4 – Tổng hợp đa chỉ số theo trạm bằng `groupby().agg()` `[M4 – Phân tích | 30 phút]`
- **Bối cảnh kỹ thuật:** Thay vì viết hàng chục dòng vòng lặp Python thuần như BT_TL_7.3–BT_TL_7.4, Pandas cho phép tổng hợp nhiều phép thống kê khác nhau trên nhiều cột chỉ bằng một lệnh `groupby().agg()`.
- **Mục tiêu:** Tạo bảng `station_summary` 12 dòng gồm `Temp_Mean`, `Temp_Max`, `Moist_Mean`, `Moist_Min`, `ON_Samples`, `Current_Max`.
- **Kiến thức và cú pháp sử dụng:** `.groupby("Station_ID").agg(...)`, `(df["Pump_Command"] == "ON").astype(int)`, `.sort_values()`, `.round(2)`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Tạo cột phụ `Is_ON = (df["Pump_Command"] == "ON").astype(int)`.
  2. Dùng `groupby("Station_ID").agg(...)` tính đồng thời 6 chỉ số cho cả 12 trạm.
  3. Sắp xếp `station_summary` theo `Moist_Mean` tăng dần và đối chiếu với kết quả Buổi 07.
- **Kết quả đầu ra & Kiểm thử:** Khớp hoàn toàn Buổi 07: trạm khô nhất `S11` (`34.23%`), hai trạm có số mẫu ghi nhận lệnh `ON` nhiều nhất đồng hạng là `S06` và `S12` (`7` mẫu `ON`, không suy diễn là 7 giờ chạy liên tục).
- **Câu hỏi nhận xét:** So sánh độ dài mã nguồn và khả năng mở rộng khi thêm một chỉ số mới giữa BT_TL_7.3 (Python thuần) và BT_TL_11.4 (Pandas `groupby`).
- **Bảng kiểm chất lượng thực hiện:** Dùng chuẩn `groupby().agg()` (4đ), tính đúng đủ 6 cột cho 12 trạm khớp đối chiếu (4đ), sắp xếp và nhận xét rõ ràng (2đ).

> **Hàm / cú pháp gợi ý:** `.groupby("Station_ID").agg(...)`, `.astype(int)`, `.sort_values()`, `.round(2)`

### BT_TL_11.5 – Tạo cột dẫn xuất `Power_W`, `K_I` và xuất báo cáo CSV `[M5 – Tích hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Hoàn thiện bảng báo cáo vận hành 12 trạm kèm các chỉ số điện máy bơm khi `ON` và xuất ra tệp CSV chuẩn để chuyển tiếp sang Buổi 12.
- **Mục tiêu:** Tạo cột dẫn xuất trên `DataFrame`, tổng hợp riêng tập `ON` rồi ghép cột và xuất tệp bằng `.to_csv()`.
- **Kiến thức và cú pháp sử dụng:** Tạo cột mới `df["Power_W"] = ...`, lọc `df[df["Pump_Command"] == "ON"]`, `.join()`, `.to_csv(..., encoding="utf-8-sig")`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng).
- **Yêu cầu thực hiện:**
  1. Khai báo hằng số giả định `I_RATED_A = 1.5` (vì chưa ghép `stations.csv`; sang Buổi 12 sẽ lấy trực tiếp cột `Pump_RatedCurrent_A` theo từng trạm), tạo `df["Power_W"] = df["Pump_Voltage_V"] * df["Pump_Current_A"]` và `df["K_I"] = df["Pump_Current_A"] / I_RATED_A` (lưu ý `K_I` là tỷ số dòng điện so với `1.5 A`, không phải hệ số công suất điện).
  2. Lọc đúng `df["Pump_Command"] == "ON"` (không thay bằng `Power_W > 0`), tính `Power_ON_Mean`, `Power_ON_Max`, `K_I_Max` theo từng `Station_ID` (giữ `NaN` nếu trạm không có mẫu `ON`).
  3. Ghép vào `station_summary` (BT_TL_11.4), xuất `station_report_buoi11.csv` và đọc lại kiểm chứng đủ 12 dòng.
- **Kết quả đầu ra & Kiểm thử:** Tệp `station_report_buoi11.csv` mở bằng Excel không lỗi tiếng Việt, đủ 12 trạm và không có giá trị `NaN` ngoài ý muốn.
- **Câu hỏi nhận xét:** Vì sao khi xuất tệp CSV chứa tiêu đề tiếng Việt để mở bằng Excel trên Windows, ta thường dùng `encoding="utf-8-sig"` thay vì `"utf-8"`?
- **Bảng kiểm chất lượng thực hiện:** Tạo đúng cột `Power_W` và `K_I` (2đ), tổng hợp chính xác riêng nhóm `ON` (3đ), ghép bảng và xuất/đọc kiểm chứng CSV chuẩn (3đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** Tạo cột mới trên `DataFrame`, `.groupby().agg()`, `.join()`, `.to_csv(..., encoding="utf-8-sig")`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_11.1 (Bài A – Củng cố (bắt buộc)) – Chuyển `Timestamp` sang `datetime` và tổng hợp theo giờ
- **Mục tiêu:** Làm quen xử lý cột thời gian bằng `pd.to_datetime()` và `.dt.hour`.
- **Yêu cầu & Kiểm thử:** Tạo cột `Hour = pd.to_datetime(df["Timestamp"]).dt.hour`, dùng `groupby("Hour")` tính nhiệt độ TB trên 12 trạm (`°C`) và số bản ghi có lệnh `ON` (`ON_Count`) tại từng thời điểm lấy mẫu `00..23`. Xác nhận giờ nóng nhất khớp Buổi 08 (`14:00`, `32.76 °C`).
- **Câu hỏi nhận xét:** Ngoài `.dt.hour`, kiểu `datetime` của Pandas còn hỗ trợ trích xuất nhanh những thành phần thời gian nào?

> **Hàm / cú pháp gợi ý:** `pd.to_datetime()`, `.dt.hour`, `.groupby("Hour")`

### BT_VN_11.2 (Bài B – Mở rộng (khuyến khích)) – Đối chiếu `adc_measurements.csv` bằng Pandas
- **Mục tiêu:** Thực hành kiểm tra nhất quán dữ liệu cảm biến bằng phép tính cột trên `DataFrame`.
- **Yêu cầu & Kiểm thử:** Đọc `adc_measurements.csv`, tạo cột `V_Check = (df_adc["ADC_Value"] / 4095 * 3.3).round(4)`, đếm số dòng có `|V_Check - Sensor_Output_V| > 0.0002` (kết quả: `0` dòng) và tính `ADC_Value` trung bình theo từng trạm.
- **Câu hỏi nhận xét:** Trạm nào có `ADC_Value` trung bình cao nhất (`S11`)? Theo mô hình cảm biến điện dung mô phỏng trong bài tập này (không khái quát cho mọi cảm biến), `ADC` tăng tương ứng với điện áp đầu ra cảm biến (`Sensor_Output_V`, khác hoàn toàn với `Pump_Voltage_V`) tăng và độ ẩm đất giảm như thế nào?

> **Hàm / cú pháp gợi ý:** `pd.read_csv()`, `.abs()`, `.groupby("Station_ID")["ADC_Value"].mean()`

### BT_VN_11.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 12) – Chuẩn bị bảng đặc trưng (`Features`) và nhãn (`Label`)
- **Mục tiêu:** Làm quen khái niệm tổ chức bảng đặc trưng–nhãn sạch làm đầu vào cho bài toán dự báo/học máy ở Buổi 12 (chưa huấn luyện mô hình).
- **Yêu cầu:** Để dự báo `Pump_Command` **trước khi** cấp điện cho máy bơm, tạo `DataFrame` chỉ gồm các đặc trưng có sẵn trước quyết định điều khiển `["Temperature_C", "SoilMoisture_pct"]` (không đưa `Pump_Voltage_V`, `Pump_Current_A`, `Power_W`) và cột nhãn `Pump_ON = (df["Pump_Command"] == "ON").astype(int)`, lưu ra `ml_ready_features.csv` (`index=False`).
- **Câu hỏi nhận xét:** Vì sao không được đưa `Pump_Voltage_V`, `Pump_Current_A` và `Power_W` vào `Features` khi dự báo lệnh điều khiển trước khi bơm chạy? (Gợi ý: rò rỉ dữ liệu – *data leakage* do dùng thông tin xuất hiện sau lệnh điều khiển).

> **Hàm / cú pháp gợi ý:** `.astype(int)`, lựa chọn cột `df[...]`, `.to_csv(..., index=False)`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK05, SK06, SK07, SK11):** Quản lý, làm sạch có tiêu chí, tổng hợp đa chỉ số theo nhóm và xuất báo cáo bảng dữ liệu bằng `Pandas`.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 11 (thang 10 điểm):**
  - Khám phá và truy vấn chuẩn bằng `.loc` / `.sort_values`: `2.0 đ`
  - Ép kiểu an toàn `coerce`, kiểm kê `NaN` và so sánh 2 chiến lược xử lý thiếu: `3.0 đ`
  - Tổng hợp chính xác bằng `groupby().agg()` khớp đáp án: `2.5 đ`
  - Tạo cột dẫn xuất `Power_W`, `K_I` và xuất CSV chuẩn: `1.5 đ`
  - Trả lời chặt chẽ các câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_11.1–BT_TL_11.2) | *Khá* (BT_TL_11.3) | *Tốt* (BT_TL_11.4–BT_TL_11.5) | *Mở rộng* (đủ BT_VN_11.1–BT_VN_11.3).
