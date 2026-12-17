# CHƯƠNG 11: PANDAS – QUẢN LÝ VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG

> **Thời lượng học phần:** 1 tiết lý thuyết + 3 tiết thực hành tại lớp (sinh viên đọc trước tài liệu và chuẩn bị dữ liệu theo hướng dẫn)  
> **Liên kết thực hành:** Buổi 11 ([`Buoi_11`](../Thuc_Hanh/Buoi_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md))  
> **Ngữ cảnh xuyên suốt:** Quản lý, khảo sát chất lượng, tìm kiếm, lọc, sắp xếp, xử lý dữ liệu thiếu (`NaN`) và tổng hợp báo cáo trên bảng dữ liệu chuẩn 12 trạm cảm biến × 24 giờ (`measurements.csv` – 288 bản ghi và `measurements_missing.csv`).

---

## 11.1. Giới thiệu chương

Ở Chương 7 và Chương 9, dữ liệu đo được lưu dưới dạng `Dictionary` hoặc các mảng `NumPy` rời nhau (`station_ids`, `temps`, `volts`, `humidities`). Khi bảng đo chuẩn mở rộng lên **8 cột khác kiểu dữ liệu** (`Sample_ID`, `Timestamp`, `Station_ID`, `Temperature_C`, `SoilMoisture_pct`, `Pump_Command`, `Pump_Voltage_V`, `Pump_Current_A`) trên **288 bản ghi** kèm các ô bị thiếu (`NaN`), việc đồng bộ nhiều mảng song song mỗi khi lọc hay sắp xếp trở nên rất dễ sai lệch chỉ số.

**Pandas** (*Python Data Analysis Library*) không thay thế `NumPy`: `DataFrame` được xây dựng trên nền tảng các cấu trúc mảng và cho phép quản lý dữ liệu có nhãn hàng, nhãn cột (trong khi `NumPy` vẫn phù hợp cho phép tính số học và xử lý mảng chuyên biệt). Với `DataFrame`, mỗi **hàng** biểu diễn một bản ghi đo tại một trạm và một thời điểm (bản ghi có thể đầy đủ hoặc chứa thuộc tính bị thiếu, sai kiểu hay ngoài phạm vi hợp lệ), và mỗi **cột** là một thuộc tính kỹ thuật có tên và kiểu dữ liệu riêng.

---

## 11.2. Mục tiêu học tập

Sau khi hoàn thành Chương 11, sinh viên có khả năng:

1. Phân biệt rõ hai cấu trúc lõi của `Pandas`: **`Series`** (một cột dữ liệu kèm chỉ số) và **`DataFrame`** (bảng dữ liệu 2 chiều dạng dài *long format*), cũng như mối liên hệ trực tiếp giữa **`Dictionary`** và **`DataFrame`**.
2. Đọc tệp `CSV` bằng `pd.read_csv()` và khảo sát toàn diện chất lượng dữ liệu bằng `head()`, `tail()`, `shape`, `columns`, `dtypes`, `info()`, `describe()`, `isna().sum()`, `nunique()` và kiểm tra trùng khóa.
3. Truy xuất cột/hàng bằng `loc[]`, `iloc[]`, lọc đa điều kiện (`&`, `|`, `~`), sắp xếp `sort_values()` và tìm bản ghi cực trị bằng `idxmax()` / `idxmin()`.
4. Nhận diện được dữ liệu thiếu, dữ liệu sai kiểu, dữ liệu ngoài miền hợp lệ và dấu hiệu bất thường; biết chuyển kiểu an toàn (`pd.to_numeric(..., errors="coerce")`), kiểm kê lỗi và lựa chọn phương án xử lý phù hợp với ý nghĩa từng cột dữ liệu.
5. Phân biệt được thống kê theo nhóm bằng `groupby().agg()` với phép biến đổi giữ nguyên số hàng bằng `groupby().transform()`, đồng thời xuất báo cáo sạch bằng `to_csv(..., index=False)` mà vẫn bảo toàn dữ liệu gốc.

---

## 11.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Tệp `CSV` (Chương 6), `Dictionary` (Chương 7), `NumPy` và `Boolean Mask` (Chương 9).
- **Phạm vi và giới hạn kiến thức:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 11 |
| :--- | :--- | :--- |
| **Kiến thức chính thức** | `import pandas as pd`, `Series`, `DataFrame`, `read_csv()`, `to_csv(index=False)`, `head/tail/shape/columns/dtypes/info/describe/nunique`, `loc/iloc`, lọc `&`/`\|`/`~`, `sort_values()`, `idxmax()`, `isna/notna/dropna/fillna`, `groupby().agg()`, `transform()` | Hiểu bản chất quản lý bảng, tự viết quy trình kiểm định và xuất báo cáo |
| **Tự nghiên cứu có hướng dẫn** | `pd.to_datetime()`, `.dt.hour` | Biết áp dụng trong bài tập về nhà `BT_VN_11.1` |
| **Chuyển sang Chương 12** | Kết hợp nhiều bảng `merge()`, trung bình trượt `rolling()`, hồi quy tuyến tính | Chưa yêu cầu tự triển khai trong Buổi 11 |

---

## 11.4. Cấu trúc `Series`, `DataFrame` và mối liên hệ với `Dictionary`

- **`Series`** là một mảng một chiều có nhãn chỉ số (*index*), tương ứng với **một cột** duy nhất (ví dụ `df["Temperature_C"]`).
- **`DataFrame`** là bảng hai chiều gồm nhiều `Series` dùng chung chỉ số hàng (`index` mặc định `0, 1, 2, ...` — lưu ý `index` là nhãn hàng dùng để truy xuất/căn chỉnh, **không đồng nghĩa** với cột `Sample_ID`).
- **Bảng dạng dài (*long format*) vs dạng rộng (*wide format*):** Trong bảng dạng dài chuẩn của học phần, mỗi hàng là một trạm tại một thời điểm (khác với dạng rộng có 1 hàng/thời điểm và nhiều cột `S01..S12`):

| `Timestamp` | `Station_ID` | `Temperature_C` |
| :---: | :---: | :---: |
| `00:00` | `S01` | `25.2` |
| `00:00` | `S02` | `25.6` |
| `01:00` | `S01` | `25.4` |
| `01:00` | `S02` | `25.8` |

| Cấu trúc | Khai báo / Truy xuất | Kiểu trả về |
| :--- | :--- | :--- |
| **Dictionary** (Chương 7) | `{"Station_ID": ["S01", "S02"], "Temperature_C": [25.2, 26.1]}` | `dict` (mô tả cấu trúc thô) |
| **DataFrame** | `df = pd.DataFrame(data_dict)` | `pandas.DataFrame` (2 chiều) |
| **Lấy 1 cột (Series)** | `df["Temperature_C"]` | `pandas.Series` (1 chiều) |
| **Lấy nhiều cột (DataFrame)** | `df[["Station_ID", "Temperature_C"]]` | `pandas.DataFrame` (2 chiều) |

### Ví dụ 11.1 (Khởi đầu đơn giản): Tạo `Series` 4 mẫu đo và `DataFrame` 3 trạm

Trước khi làm việc với tệp `288` bản ghi, ta khởi tạo một `Series` đơn giản và một bảng `DataFrame` nhỏ 3 hàng ngay trong bộ nhớ để thấy trực tiếp cách chọn cột và tính thống kê nhanh:

```python
import pandas as pd

# 1. Series: 1 cột dữ liệu nhiệt độ kèm chỉ số
s_temp = pd.Series([25.2, 26.1, 28.4, 27.0], name="Temperature_C")
print("Nhiệt độ TB (Series):", s_temp.mean(), "°C | Max:", s_temp.max(), "°C")

# 2. DataFrame: bảng 3 trạm tạo từ Dictionary
df_mini = pd.DataFrame({
    "Station_ID": ["S01", "S02", "S03"],
    "Temperature_C": [28.1, 28.5, 31.2],
    "Pump_Voltage_V": [12.04, 12.02, 11.78],
    "Pump_Current_A": [0.05, 0.05, 0.92],
    "Pump_Command": ["OFF", "OFF", "ON"],
})
print(df_mini)
print("Các trạm > 30 °C:\n", df_mini[df_mini["Temperature_C"] > 30.0])
```

**Kết quả thực thi:**
```text
Nhiệt độ TB (Series): 26.675 °C | Max: 28.4 °C
  Station_ID  Temperature_C  Pump_Voltage_V
0        S01           28.1       12.04
1        S02           28.5       12.02
2        S03           31.2       11.78
Các trạm > 30 °C:
   Station_ID  Temperature_C  Pump_Voltage_V
2        S03           31.2       11.78
```

---

## 11.5. Đọc `CSV` và khảo sát toàn diện chất lượng dữ liệu đầu vào

Trước khi thực hiện bất kỳ phép lọc hay thống kê nào, người lập trình **bắt buộc phải khảo sát bảng dữ liệu** bằng năm lệnh cơ bản: `shape`, `info()`, `describe()`, `isna().sum()` và `nunique()`. Không bao giờ dùng riêng `describe()` làm công cụ duy nhất vì `describe()` mặc định bỏ qua cột chuỗi và không chỉ rõ vị trí các ô thiếu.

### Ví dụ 11.2: Khảo sát tệp chuẩn `measurements.csv` (288 bản ghi)

```python
df = pd.read_csv("data/measurements.csv")

print("Kích thước bảng:", df.shape)
print("Số mã trạm duy nhất:", df["Station_ID"].nunique())
print("Số ô thiếu từng cột:\n", df.isna().sum())
print("\n5 bản ghi đầu:\n", df.head())
print("\nThống kê mô tả các cột số:\n", df[["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]].describe().round(2))
```

**Phân tích kỹ thuật:** `shape = (288, 8)` và `nunique() = 12` mới chỉ cho biết tổng dòng và số mã trạm khác nhau; cần kiểm tra đầy đủ cấu trúc bảng trước khi phân tích:

```python
print("Số mẫu theo trạm:\n", df.groupby("Station_ID").size().value_counts())
print("Số trạm mỗi thời điểm:", df.groupby("Timestamp")["Station_ID"].nunique().unique())
print("Số cặp (Timestamp, Station_ID) trùng:", df.duplicated(subset=["Timestamp", "Station_ID"]).sum())
# Xem tổng hợp cả cột chuỗi khi cần: df.describe(include="all")
```

---

## 11.6. Truy xuất (`loc`/`iloc`), tìm kiếm, lọc đa điều kiện và sắp xếp

Sau khi đã đọc và khảo sát bảng dữ liệu, người lập trình thường cần trích xuất đúng tập con bản ghi phục vụ phân tích. `Pandas` cung cấp bốn nhóm thao tác nền tảng:

| Thao tác | Cú pháp chuẩn | Nguyên tắc sử dụng |
| :--- | :--- | :--- |
| **Truy xuất theo nhãn** | `df.loc[row_label, ["col1", "col2"]]` | Dùng tên nhãn hàng và tên cột tường minh |
| **Truy xuất theo vị trí số** | `df.iloc[0:5, 0:3]` | Dùng chỉ số nguyên `0-based` (giống lát cắt `NumPy`) |
| **Lọc đa điều kiện** | `df[(dk1) & (dk2)]` | Dùng `&`, `\|`, `~` kèm ngoặc đơn `()` cho từng điều kiện con |
| **Sắp xếp & tìm cực trị** | `df.sort_values(by="col", ascending=False)` · `df["col"].idxmax()` | Giữ nguyên liên kết toàn bộ các cột của mỗi bản ghi; `idxmax()` trả về nhãn hàng đạt cực đại |

Khi xuất bảng kết quả lọc ra tệp `CSV` bằng `to_csv("output/...", index=False)`, luôn kèm tham số **`index=False`** để không ghi thừa cột chỉ số hàng vào tệp đầu ra.

### Ví dụ 11.3: Lọc theo trạm, lọc đa điều kiện, sắp xếp và tìm cực trị (`idxmax`)

```python
# 1. Lấy dữ liệu của riêng trạm S01
df_s01 = df[df["Station_ID"] == "S01"]

# 2. Lọc đa điều kiện: nhiệt độ > 30 °C VÀ máy bơm đang bật (`Pump_Command == 'ON'`), sắp xếp giảm dần theo nhiệt độ
df_hot = df[(df["Temperature_C"] > 30.0) & (df["Pump_Command"] == "ON")].sort_values(
    by="Temperature_C", ascending=False
)

# 3. Tìm bản ghi có nhiệt độ lớn nhất toàn hệ thống bằng idxmax()
max_idx = df["Temperature_C"].idxmax()
max_record = df.loc[max_idx, ["Timestamp", "Station_ID", "Temperature_C", "Pump_Voltage_V", "Pump_Current_A", "Pump_Command"]]

print("Số bản ghi S01:", len(df_s01))
print("Số bản ghi T > 30 °C & Pump_Command == ON:", len(df_hot))
print("Bản ghi nóng nhất:", max_record.to_dict())

# Xuất kết quả lọc ra CSV (bắt buộc index=False để không sinh cột chỉ số thừa)
df_hot.to_csv("output/bt11_3_filtered_sorted.csv", index=False)
```

**Phân tích kỹ thuật:**
- `df.loc[5, ["Station_ID", "Temperature_C"]]` truy xuất theo **nhãn hàng/tên cột**, còn `df.iloc[5, [2, 3]]` truy xuất theo **vị trí số nguyên** (chỉ cho cùng kết quả khi nhãn index tại vị trí đó tình cờ là `5`).
- `sort_values()` trả về bảng mới mà **không làm thay đổi bảng gốc** mặc định.
- `idxmax()` trả về **nhãn index** của lần xuất hiện đầu tiên đạt cực đại (không phải giá trị cực đại hay vị trí hàng). Nếu cột toàn `NaN`, cần xử lý riêng trước khi gọi; nếu cần lấy tất cả các hàng đồng hạng cực đại, lọc `max_val = df["Temperature_C"].max(); df.loc[df["Temperature_C"] == max_val]` (trên dữ liệu chuẩn là `33.61 °C` tại `S04`, `14:00`, `Sample_ID = 172`).
- Tham số `index=False` trong `to_csv()` giúp tệp đầu ra sạch, không sinh thêm cột `Unnamed: 0` khi đọc lại.

---

## 11.7. Xử lý dữ liệu thiếu (`NaN`) có căn cứ và tổng hợp theo nhóm (`groupby`)

### 11.7.1. Nguyên tắc xử lý dữ liệu thiếu trong đo lường kỹ thuật

Trong tệp `measurements_missing.csv`, cần phân biệt rõ **ô trống thực**, **`NaN` sau `pd.read_csv()` mặc định** (vì Pandas tự nhận `"N/A"` ở `Sample_ID = 210` là `NaN`) và **`NaN` sau `pd.to_numeric(..., errors="coerce")`** (vì `"ERR"` ở `Sample_ID = 68` chuyển tiếp thành `NaN`):

| Cột số | Ô trống thực (`""`) | `NaN` sau `read_csv()` mặc định | `NaN` sau `to_numeric(errors="coerce")` |
| :--- | :-: | :-: | :-: |
| `Temperature_C` | 2 (`15, 140`) | 2 | 3 (`+68: "ERR"`) |
| `SoilMoisture_pct` | 2 (`29, 175`) | 3 (`+210: "N/A"`) | 3 |
| `Pump_Voltage_V` | 2 (`42, 225`) | 2 | 2 |
| `Pump_Current_A` | 2 (`55, 190`) | 2 | 2 |
| **Tổng** | **8** | **9** | **10** |

Bên cạnh kiểm kê `NaN`, cần phân biệt 4 nhóm vấn đề dữ liệu (không gộp chung để xóa hết):

| Loại vấn đề | Ví dụ | Cách xử lý ở Buổi 11 |
| :--- | :--- | :--- |
| Thiếu dữ liệu | Ô CSV rỗng `""` | `isna()`, `dropna(subset=[...])` |
| Sai kiểu | `"ERR"`, `"N/A"` | `pd.to_numeric(..., errors="coerce")` |
| Ngoài miền vật lý | `99.5 °C`, `-5%` | Kiểm tra điều kiện miền |
| Bất thường điện (`7` dòng) | `ON` nhưng dòng `0 A`, áp thấp, dòng cao | Giữ lại phân tích riêng, không coi là `NaN` |

Khi xử lý dữ liệu thiếu, có hai sai lầm nghiêm trọng cần tránh:
1. **Tự ý gọi `df.fillna(0)`:** Thay ô nhiệt độ bị thiếu bằng `0 °C` hoặc điện áp bị thiếu bằng `0 V` sẽ **làm sai lệch hoàn toàn** giá trị trung bình và biến lỗi mất tín hiệu thành một phép đo vật lý giả.
2. **Gọi `df.dropna()` không chỉ định `subset`:** Nếu chỉ đang tính thống kê nhiệt độ mà gọi `df.dropna()`, các hàng chỉ bị thiếu điện áp/dòng điện (nhưng nhiệt độ vẫn hợp lệ) cũng bị xóa oan.

Cách làm chuẩn là **chỉ lọc theo đúng cột đang phân tích**: `df.dropna(subset=["Temperature_C"])`, đồng thời báo cáo rõ số lượng và tỷ lệ phần trăm dữ liệu thiếu theo từng trạm. Hình 11.1 minh họa trực quan cấu trúc bảng `DataFrame` dạng dài và so sánh hai cách xử lý giá trị thiếu `NaN`:

<p align="center"><img src="assets/ch11/fig11_01_cau_truc_dataframe_va_xu_ly_thieu.png" alt="Cấu trúc bảng DataFrame dạng dài và so sánh dropna(subset) với fillna(0)" width="780"/></p>
<p align="center"><em>Hình 11.1: Cấu trúc bảng <code>DataFrame</code> dạng dài (<code>measurements.csv</code>) và đối chiếu quy tắc xử lý giá trị thiếu <code>dropna(subset=...)</code> với sai lầm <code>fillna(0)</code>.</em></p>

Từ Hình 11.1, việc quản lý `DataFrame` dạng dài và xử lý giá trị thiếu cần tuân thủ ba quy tắc:
1. **Cấu trúc bảng dạng dài:** Mỗi hàng biểu diễn một bản ghi `(Timestamp, Station_ID)` gắn với các cột đại lượng đo riêng biệt.
2. **Lọc đúng cột phân tích:** Dùng `dropna(subset=...)` theo từng cột đang thống kê để không xóa nhầm các hàng chỉ thiếu ở cột khác.
3. **Tránh `fillna(0)` cho số đo cảm biến:** Không thay `NaN` bằng `0` vì sẽ biến lỗi mất dữ liệu thành giá trị đo vật lý giả và làm lệch trung bình.

### Ví dụ 11.4: Đếm dữ liệu thiếu, tính tỷ lệ thiếu theo trạm và thống kê `groupby`

```python
df_m = pd.read_csv("data/measurements_missing.csv")
for col in ["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]:
    df_m[col] = pd.to_numeric(df_m[col], errors="coerce")
df_m12 = df_m[df_m["Station_ID"] != "S99"].copy()

print("Số ô thiếu nhiệt độ sau coerce:", int(df_m12["Temperature_C"].isna().sum()))
print("Số ô thiếu điện áp sau coerce :", int(df_m12["Pump_Voltage_V"].isna().sum()))

# Tổng hợp theo từng trạm: phân biệt size (tổng số hàng) với count (chỉ đếm non-null)
miss_summary = df_m12.groupby("Station_ID").agg(
    Total_Rows=("Timestamp", "size"),
    Valid_Temp=("Temperature_C", "count"),
    Missing_Temp_Pct=("Temperature_C", lambda s: round(float(s.isna().mean() * 100), 2)),
    Mean_Temp=("Temperature_C", "mean"),
).round(2).reset_index()

print(miss_summary.head(6))
```

**Phân tích kỹ thuật:** Trong `groupby()`, hàm `count()` chỉ đếm các giá trị **không bị thiếu (`non-null`)**, còn `size` đếm **tất cả các hàng** kể cả hàng có `NaN`. Lưu ý Ví dụ 11.4 chỉ mới tách `S99` (chưa loại 3 mẫu ngoài miền vật lý `[0, 50] °C` / `[0, 100]%`), nên đây là **bảng kiểm kê thiếu dữ liệu**, không phải bảng số liệu đã làm sạch để diễn giải kỹ thuật. Khi dùng `groupby(...).transform("mean")` để điền thiếu: chỉ thực hiện khi nhóm có ít nhất một giá trị hợp lệ; nếu cả trạm đều `NaN`, trung bình nhóm cũng là `NaN` và phải báo cáo riêng.

---

## 11.8. Ví dụ tổng hợp: Quy trình quản lý dữ liệu 12 trạm và xuất báo cáo `CSV`

### Ví dụ 11.5: Đọc `measurements.csv`, lọc cảnh báo và xuất `temperature_warning.csv` + `sensor_summary.csv`

```python
df = pd.read_csv("data/measurements.csv")

# 1. Tách danh sách cảnh báo (> 30.0 °C — ngưỡng mô phỏng phân loại trong học phần) sắp xếp giảm dần
df_warn = df[df["Temperature_C"] > 30.0].sort_values(by="Temperature_C", ascending=False)
df_warn.to_csv("output/temperature_warning.csv", index=False)

# 2. Tổng hợp báo cáo chuẩn 5 cột theo từng trạm
summary = df.groupby("Station_ID").agg(
    Sample_Count=("Temperature_C", "count"),
    Mean_Temperature=("Temperature_C", "mean"),
    Max_Temperature=("Temperature_C", "max"),
    Warning_Count=("Temperature_C", lambda s: int((s > 30.0).sum())),
).round(2).sort_values(by="Mean_Temperature", ascending=False).reset_index()

summary.to_csv("output/sensor_summary.csv", index=False)
print("Đã xuất", len(df_warn), "mẫu cảnh báo và bảng tổng hợp", len(summary), "trạm.")
print(summary.head(4))
```

Hình 11.2 trực quan hóa trực tiếp kết quả tổng hợp `groupby("Station_ID").agg(...)` và bảng xếp hạng số lần cảnh báo theo từng trạm trong hệ thống 12 trạm:

<p align="center"><img src="assets/ch11/fig11_02_groupby_tong_hop_12_tram.png" alt="Biểu đồ kết quả groupby 12 trạm: Nhiệt độ TB/Max và xếp hạng số mẫu cảnh báo" width="780"/></p>
<p align="center"><em>Hình 11.2: Trực quan hóa kết quả <code>groupby("Station_ID").agg(...)</code> trên <code>288</code> bản ghi: nhiệt độ trung bình/cực đại (trái) và xếp hạng số lần vượt ngưỡng <code>&gt; 30 °C</code> (phải).</em></p>

Từ Hình 11.2, kết quả tổng hợp `groupby("Station_ID").agg(...)` trên `288` bản ghi cung cấp hai góc nhìn bổ trợ:
1. **Mức nền và cực trị theo trạm (trái):** Đối chiếu nhiệt độ trung bình và nhiệt độ cực đại của từng trạm trong ngày.
2. **Xếp hạng tần suất cảnh báo (phải):** Sắp xếp số lần vượt ngưỡng `> 30 °C` theo thứ tự giảm dần để khoanh vùng trạm cần ưu tiên kiểm tra.

### Ví dụ 11.6: Tạo bảng đặc trưng và nhãn trạng thái (`sensor_dataset.csv`) không rò rỉ dữ liệu

Để dự báo lệnh `Pump_Command` **trước khi** cấp điện máy bơm, tập đặc trưng (`Features`) chỉ được chứa các đại lượng có sẵn trước quyết định điều khiển (`Temperature_C`, `SoilMoisture_pct`), **không** đưa `Pump_Voltage_V`, `Pump_Current_A` hay `Power_W` vào:

```python
dataset = df[["Temperature_C", "SoilMoisture_pct", "Pump_Command"]].dropna().copy()
dataset["Pump_ON"] = (dataset["Pump_Command"] == "ON").astype(int)
print("Phân bố nhãn Pump_ON:\n", dataset["Pump_ON"].value_counts())
dataset.to_csv("output/sensor_dataset.csv", index=False)
```

---


### Chuyển kiểu an toàn `pd.to_numeric()`, phân biệt `agg()` với `transform()` và nguyên tắc chống rò rỉ dữ liệu

1. **Chuyển kiểu an toàn với `pd.to_numeric(..., errors="coerce")`:** Khi tệp CSV chứa chuỗi lỗi kiểu (`"ERR"`, `"N/A"`) xen lẫn số thực, cần lưu ý `pd.read_csv()` mặc định tự coi `"N/A"` là `NaN` (`9` ô `NaN` trước khi ép kiểu), còn `"ERR"` khiến cột `Temperature_C` mang kiểu chuỗi. Dùng `errors="coerce"` để chuyển mọi giá trị không ép được sang `NaN`, rồi kiểm kê bằng `.isna().sum()` (trên `measurements_missing.csv`, tổng số ô `NaN` trên 4 cột số là **10 ô**: `Temperature_C=3`, `SoilMoisture_pct=3`, `Pump_Voltage_V=2`, `Pump_Current_A=2`; nếu cần tách riêng đúng `8` ô trống và `2` chuỗi sai kiểu, đọc bằng `keep_default_na=False, na_values=[""]`):

```python
import pandas as pd

df_miss = pd.read_csv("data/He_12_Tram/measurements_missing.csv")
for col in ["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]:
    df_miss[col] = pd.to_numeric(df_miss[col], errors="coerce")
print(df_miss[["Temperature_C", "SoilMoisture_pct", "Pump_Voltage_V", "Pump_Current_A"]].isna().sum())
```

2. **Phân biệt `groupby().agg()` và `groupby().transform()`:**
   - `agg()`: gom nhóm thành bảng tổng hợp ngắn hơn (ví dụ 288 dòng → 12 dòng theo `Station_ID`).
   - `transform("mean")`: trả về một `Series` có **cùng độ dài 288 dòng** với bảng gốc, thuận tiện để điền thử giá trị đại diện theo đúng từng trạm (chỉ áp dụng cho biến môi trường liên tục sau khi đã tách lỗi ngoài miền; **không** điền trung bình máy móc cho `Pump_Voltage_V` và `Pump_Current_A` vì phụ thuộc lệnh `ON/OFF`, và luôn lưu cờ ghi nhận ô đã thay thế).
3. **Chống rò rỉ dữ liệu (*Data Leakage*) khi tạo `Features` / `Label`:** Nếu mục tiêu là dự báo lệnh điều khiển `Pump_Command` **trước khi** cấp điện máy bơm, **không** được đưa `Pump_Voltage_V`, `Pump_Current_A` hay `Power_W` vào tập đặc trưng đầu vào (vì các đại lượng này chỉ xuất hiện sau khi lệnh đã thực thi); chỉ dùng các đặc trưng đo trước khâu điều khiển như `SoilMoisture_pct`, `Temperature_C` và thời gian.

## 11.9. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Lỗi `KeyError` khi chọn cột | Gõ sai chính tả hoặc hoa/thường tên cột (`Temperature` thay vì `Temperature_C`) | Kiểm tra chính xác tên cột bằng `df.columns.tolist()` |
| Tự ý gọi `df.fillna(0)` trên cột đo | Biến dữ liệu mất tín hiệu thành giá trị vật lý giả `0 °C` / `0 V` | Dùng `dropna(subset=[...])` hoặc ghi rõ quy tắc thay thế có căn cứ |
| Xuất tệp CSV xuất hiện cột `Unnamed: 0` | Quên `index=False` trong `df.to_csv(...)` | Luôn viết `df.to_csv("output/...", index=False)` |
| Cảnh báo `SettingWithCopyWarning` | Gán cột mới trực tiếp lên lát cắt chưa sao chép | Gọi `.copy()` khi tạo bảng con từ bảng gốc (`sub = df[...].copy()`) |
| Nhầm lẫn giữa `count()` và `size` | Cho rằng cả hai đều đếm tổng số dòng | `count()` bỏ qua `NaN`, còn `size` đếm cả `NaN` |

---

## 11.10. Tổng kết kiến thức và Liên kết kế thừa

- **`Pandas`** hoàn thiện kỹ năng quản lý bảng dữ liệu đo có cấu trúc: đọc/khảo sát chất lượng CSV, lọc đa điều kiện, sắp xếp, xử lý thiếu có căn cứ và tổng hợp `groupby().agg()`.
- **Cầu nối sang Chương 12 (Buổi 12):** Khi thông tin tọa độ trạm nằm ở tệp riêng (`stations.csv`) còn dữ liệu đo theo thời gian nằm ở `measurements.csv`, ta cần kết hợp bảng (`merge()`), phân tích chuỗi thời gian, làm trơn xu hướng (`rolling`), dự báo tuyến tính và giải bài toán đồ thị — đó là nội dung tích hợp của **Chương 12**.

---

## 11.11. Câu hỏi ôn tập

1. Phân biệt `Series` và `DataFrame`; cho ví dụ về mối liên hệ giữa `Dictionary` và `DataFrame`.
2. Vì sao không nên chỉ dựa vào `df.describe()` để kết luận một tệp CSV không có lỗi chất lượng?
3. Phân biệt `loc[]` và `iloc[]`; phân biệt `count()` và `size` trong `groupby()`.
4. Giải thích vì sao gọi `df.fillna(0)` cho cột nhiệt độ bị thiếu là sai về mặt vật lý và đo lường.
5. Tham số `index=False` trong `to_csv()` có tác dụng gì?

---

## 11.12. Bài tập thực hành tương ứng

- **Thực hành tương ứng:** [**Buổi 11 – Pandas: Quản lý, lọc và phân tích dữ liệu dạng bảng**](../Thuc_Hanh/Buoi_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md) (`BT_TL_11.1` → `BT_TL_11.5` và `BT_VN_11.1` → `BT_VN_11.3`).

---

## 11.13. Tài liệu tham khảo

1. Pandas Development Team, *10 Minutes to Pandas — Official User Guide*, https://pandas.pydata.org/docs/user_guide/10min.html.
2. Wes McKinney, *Python for Data Analysis* (3rd Edition), O'Reilly Media, 2022.
