# CHƯƠNG 8: TRỰC QUAN HÓA (`MATPLOTLIB`), DỮ LIỆU BẢNG (`PANDAS`) VÀ NHẬP MÔN HỌC MÁY / HỌC SÂU

> **Thời lượng dự kiến:** 3 giờ lên lớp / 9 giờ tự học trước ở nhà (phục vụ liên kết cho **Buổi 10, Buổi 11 và Buổi 12**, Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 10 (`Thuc_Hanh/Buoi_10/`), Buổi 11 (`Thuc_Hanh/Buoi_11/`) và Buổi 12 (`Thuc_Hanh/Buoi_12/`)  
> **Ngữ cảnh xuyên suốt:** Hoàn thiện chuỗi xử lý dữ liệu kỹ thuật khép kín từ trực quan hóa cảm biến (`Matplotlib`), quản lý bảng dữ liệu nhiều cột và xử lý thiếu (`Pandas`) đến phân loại trạng thái cảm biến (`Normal`/`Warning`) bằng mạng nơ-ron nhiều lớp `MLPClassifier` (`Scikit-learn`).

---

## 8.1. Giới thiệu chương

Sau khi làm chủ tính toán mảng và lọc Boolean Mask bằng `NumPy` ở Chương 7, kỹ sư Điện – Điện tử cần giải quyết ba bài toán kế tiếp trong quy trình phân tích dữ liệu đo lường hiện đại:
1. **Quan sát trực quan** xu hướng, phân bố và các mẫu vượt ngưỡng bằng biểu đồ chuẩn kỹ thuật (`Matplotlib` — Buổi 10).
2. **Quản lý dữ liệu dạng bảng** có nhiều cột thuộc tính, nhiều cảm biến và có thể chứa giá trị thiếu (`Pandas` — Buổi 11).
3. **Ứng dụng học máy có giám sát** ở mức nhập môn để phân loại trạng thái cảm biến từ dữ liệu thay vì chỉ viết ngưỡng cứng bằng tay (`Scikit-learn` / `MLPClassifier` — Buổi 12).

Chương 8 liên kết chặt ba mảng kiến thức trên thành một quy trình xử lý dữ liệu nhất quán, giữ đúng phạm vi nhập môn (không đưa xử lý ảnh, OpenCV hay CNN vào chương trình bắt buộc).

---

## 8.2. Mục tiêu học tập

Sau khi hoàn thành Chương 8, sinh viên có khả năng:

1. Lựa chọn và vẽ đúng ba loại biểu đồ cốt lõi bằng `Matplotlib` (`Line`, `Scatter`, `Bar`), thiết lập đầy đủ tiêu đề, nhãn trục có đơn vị, lưới, chú thích (`legend`) và đường ngưỡng ngang (`axhline`).
2. Tổ chức, đọc/ghi tệp `CSV` vào `Pandas DataFrame`, kiểm tra chất lượng dữ liệu (`shape`, `dtypes`, `info`, `describe`, `isna().sum()`).
3. Chọn cột/hàng (`loc`, `iloc`), lọc đa điều kiện, sắp xếp, xử lý dữ liệu thiếu theo nguyên tắc bảo toàn (`dropna(subset=...)`, không tự ý `fillna(0)`) và thống kê theo nhóm cảm biến bằng `groupby().agg()`.
4. Phân biệt lập trình theo quy tắc với học máy có giám sát; tách đúng ma trận đặc trưng `X` và nhãn `y`.
5. Thực hiện đúng trình tự chống rò rỉ dữ liệu: chia tập `train_test_split(..., stratify=y)` trước, chuẩn hóa `StandardScaler` (`fit_transform` chỉ trên tập huấn luyện, `transform` trên tập kiểm tra và dữ liệu mới).
6. Huấn luyện mạng nơ-ron `MLPClassifier`, đánh giá bằng `Accuracy`, `Confusion Matrix`, `Precision/Recall/F1-score` và nhận thức đúng giới hạn của dữ liệu mô phỏng.

---

## 8.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Toàn bộ nền tảng Python thuần và `NumPy` (`ndarray`, vectơ hóa, Boolean Mask, thống kê) từ Chương 1 đến Chương 7.
- **Phạm vi và giới hạn kiến thức của Chương 8:**

| Buổi thực hành | Trọng tâm bắt buộc | Giới hạn chưa đưa vào bắt buộc |
| :--- | :--- | :--- |
| **Buổi 10 (`Matplotlib`)** | `plt.plot`, `plt.scatter`, `plt.bar`, `axhline`, `title`, `xlabel/ylabel`, `legend`, `grid`, `savefig` | Histogram, Pie Chart, Subplot phức tạp, biểu đồ 3D |
| **Buổi 11 (`Pandas`)** | `Series`, `DataFrame`, `read_csv`, `to_csv(index=False)`, `loc/iloc`, lọc `&`/`|`, `sort_values`, `isna/dropna(subset=...)`, `groupby().agg()` | `merge/join`, Pivot Table, nội suy thiếu nâng cao, dữ liệu lớn |
| **Buổi 12 (`ML / MLP`)** | `X/y`, `train_test_split`, `StandardScaler`, `MLPClassifier`, `accuracy_score`, `confusion_matrix`, `classification_report` | CNN, xử lý ảnh, RNN/Transformer, TensorFlow/PyTorch, tự viết Backpropagation |

---

## 8.4. Trực quan hóa dữ liệu đo lường bằng `Matplotlib` (Buổi 10)

Trực quan hóa hỗ trợ quan sát xu hướng, phân bố và mẫu cần kiểm tra nhưng **không thay thế bước kiểm tra và lọc dữ liệu**. Phần trên của Hình 8.1 hệ thống hóa ba loại biểu đồ trọng tâm:
- **Biểu đồ đường (`plt.plot(x, y, marker='o')`):** Thể hiện xu hướng biến đổi theo thứ tự mẫu hoặc thời gian (chỉ gọi trục hoành là thời gian thực khi biết rõ chu kỳ lấy mẫu).
- **Biểu đồ phân tán (`plt.scatter(x, y)`):** Quan sát từng mẫu rời rạc, đặc biệt hữu ích khi kết hợp với Boolean Mask để tô màu riêng nhóm mẫu cảnh báo và mẫu ngoài giới hạn kỹ thuật mà vẫn giữ nguyên dữ liệu gốc.
- **Biểu đồ cột (`plt.bar(labels, values)`):** So sánh trực tiếp giá trị tổng hợp (như nhiệt độ trung bình) giữa các nhóm cảm biến `S01`, `S02`, `S03`.

Để biểu đồ đạt chuẩn kỹ thuật, mọi hình vẽ phải có đầy đủ: tiêu đề (`plt.title`), nhãn trục kèm đơn vị (`plt.xlabel`, `plt.ylabel`), lưới (`plt.grid`), đường ngưỡng (`plt.axhline(y=35, linestyle='--')`) và chú thích (`plt.legend`).

<p align="center"><img src="assets/ch08/fig08_01_truc_quan_hoa_matplotlib_va_bang_pandas.png" alt="Ba loại biểu đồ Matplotlib và quy trình xử lý bảng dữ liệu Pandas DataFrame" width="780"/></p>
<p align="center"><em>Hình 8.1: Lựa chọn loại biểu đồ chuẩn trong <code>Matplotlib</code> (Buổi 10) và quy trình bốn bước xử lý bảng dữ liệu cảm biến bằng <code>Pandas DataFrame</code> (Buổi 11).</em></p>

---

## 8.5. Quản lý và phân tích dữ liệu bảng bằng `Pandas` (Buổi 11)

### 8.5.1. Bước chuyển từ nhiều mảng `NumPy` song song sang `Pandas DataFrame`

Ở Buổi 09, khi một phép đo có đồng thời mã cảm biến, nhiệt độ và điện áp, ta phải lưu thành nhiều mảng `NumPy` riêng và tự áp cùng một mặt nạ lên từng mảng. **`Pandas DataFrame`** giữ nguyên tư duy lọc bằng mặt nạ điều kiện (`&`, `|`) của `NumPy`, nhưng gộp các mảng đó thành một bảng hai chiều đồng bộ theo hàng (Bảng 8.1).

| Tiêu chí so sánh | Nhiều mảng `NumPy` song song (Buổi 08–09) | Bảng `Pandas DataFrame` (Buổi 11) |
| :--- | :--- | :--- |
| **Lưu trữ nhiều cột khác kiểu** | Mỗi cột một mảng riêng (`str` và `float` tách nhau) | Gộp chung nhiều cột khác kiểu trong cùng một bảng `df` |
| **Lọc dữ liệu theo điều kiện** | Phải lọc thủ công từng mảng bằng cùng một `mask` | Lọc một lần `df[df["Temperature_C"] > 30]`, toàn bộ cột đi theo đồng bộ |
| **Thống kê theo nhóm cảm biến** | Tự lấy `np.unique()` và viết vòng lặp `for` tính từng nhóm | Dùng trực tiếp `df.groupby("Sensor_ID").agg(...)` |
| **Xử lý giá trị thiếu (`NaN`)** | Phải tự lọc kiểm tra thủ công trước khi tính | Hỗ trợ sẵn `isna()`, `dropna(subset=...)` và tự bỏ qua `NaN` trong `mean()` |

```python
# 1. NumPy (Buổi 09): áp cùng một mask lên từng mảng riêng lẻ
mask = temperature > 30
sel_id, sel_t, sel_v = sensor_id[mask], temperature[mask], voltage[mask]

# 2. Pandas DataFrame (Buổi 11): giữ nguyên biểu thức điều kiện, lọc đồng bộ cả bảng
high_df = df[df["Temperature_C"] > 30]
```

### 8.5.2. Đọc CSV, khảo sát và nguyên tắc xử lý giá trị thiếu (`NaN`)

Sau khi gọi `df = pd.read_csv("measurements.csv")`, ta luôn khảo sát bằng `df.shape`, `df.dtypes`, `df.info()`, `df.describe()` và `df.isna().sum()`.

**Nguyên tắc xử lý dữ liệu thiếu:** Không tự ý gọi `df.fillna(0)`, vì `0 °C` hoặc `0 V` là giá trị đo có nghĩa vật lý, không đồng nghĩa với mất dữ liệu. Thay vào đó, chỉ loại các bản ghi thiếu đúng đại lượng đang tính bằng `df.dropna(subset=["Temperature_C"])`.

### 8.5.3. Lọc điều kiện, `groupby().agg()` và xuất CSV

```python
summary = df.groupby("Sensor_ID").agg(
    sample_count=("Temperature_C", "count"),
    mean_temp=("Temperature_C", "mean"),
    min_temp=("Temperature_C", "min"),
    max_temp=("Temperature_C", "max"),
    mean_voltage=("Voltage_V", "mean"),
)
summary.to_csv("sensor_summary.csv", index=True)
```

Lưu ý phân biệt `count()` (chỉ đếm giá trị không thiếu `non-null`) với `size` (đếm toàn bộ số hàng của nhóm kể cả `NaN`). Khi xuất bảng bản ghi thông thường, truyền `index=False` để không tạo thêm cột chỉ mục thừa trong tệp CSV.

---

## 8.6. Nhập môn Học máy có giám sát và mạng nơ-ron `MLP` (Buổi 12)

### 8.6.1. Bước chuyển từ lập trình theo quy tắc cứng sang học máy có giám sát

Từ Buổi 02 đến Buổi 11, chương trình phân loại trạng thái cảm biến dựa vào quy tắc ngưỡng do người lập trình viết tường minh. Khi hệ thống có nhiều đại lượng tương tác phức tạp khó đặt ngưỡng thủ công, **học máy có giám sát (*Supervised Learning*)** tiếp nhận tập dữ liệu đã gắn nhãn `(X, y)` để mô hình tự tìm quy luật phân loại (Bảng 8.2).

| Tiêu chí so sánh | Lập trình theo quy tắc cứng (Buổi 02–11) | Phân tích xu hướng & Dự báo tuyến tính (Buổi 12) |
| :--- | :--- | :--- |
| **Đầu vào thiết kế** | Dữ liệu đo + **quy tắc `if/elif`** do kỹ sư viết sẵn | Chuỗi dữ liệu đo theo thời gian (`Timestamp`, biến đầu vào `X`, giá trị mục tiêu `y`) |
| **Cơ chế xử lý** | So sánh trực tiếp theo ngưỡng cố định | Kết hợp bảng (`merge`), làm mượt (`rolling`), ước lượng đường xu hướng (`LinearRegression`) |
| **Yêu cầu kiểm định** | Kiểm thử các ca biên (`0`, `32`, `4095`) | Chia `Train/Test` **theo đúng trình tự thời gian** (không xáo trộn), tính sai số `MAE` và `RMSE` |
| **Mở rộng & định hướng** | Quản lý từng trạm rời rạc | Tối ưu hóa tuyến kiểm tra 12 trạm bằng đồ thị trọng số (`Dijkstra`) và định hướng khái niệm `Deep Learning` |

### 8.6.2. Kết hợp bảng, phân tích chuỗi thời gian và làm mượt xu hướng

Khi làm việc với mạng lưới 12 trạm cảm biến (`stations.csv` và `measurements.csv`), quy trình phân tích tích hợp thực hiện tuần tự bốn bước:

1. **Kết hợp bảng và kiểm soát khóa (`merge`):** Ghép bảng đo với tọa độ/phân khu trạm bằng `pd.merge(ms, st, on="Sensor_ID", how="left", indicator=True)`. Luôn kiểm tra số dòng không khớp (`_merge == "left_only"`, ví dụ mã `S99`) và bảo đảm không nhân bản bản ghi ngoài dự kiến.
2. **Chuẩn hóa thời gian:** Chuyển `Timestamp` bằng `pd.to_datetime()` và sắp xếp tăng dần `sort_values(["Sensor_ID", "Timestamp"])` trước khi tính toán.
3. **Làm mượt bằng trung bình trượt (`rolling`):** Tính `series.rolling(window=k).mean()` để lọc nhiễu ngắn hạn và làm rõ xu hướng tăng/giảm. Lưu ý $k - 1$ mẫu đầu tiên sẽ mang giá trị `NaN` vì chưa đủ cửa sổ $k$ mẫu.
4. **Dự báo Hồi quy tuyến tính và đánh giá sai số:** Mô hình tuyến tính đơn giản $\hat{y} = a \cdot t + b$ được khớp trên phần đầu chuỗi thời gian (`Train`, ví dụ 80% đầu) và đánh giá trên phần sau (`Test`, 20% cuối — tuyệt đối không xáo trộn ngẫu nhiên để tránh rò rỉ tương lai):

$$\text{MAE} = \frac{1}{n}\sum_{i=1}^{n} |y_i - \hat{y}_i|, \qquad \text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$$

### 8.6.3. Tối ưu hóa mạng lưới trạm (`Dijkstra`) và định hướng Học sâu (*Deep Learning*)

Hình 8.2 tóm lược bốn công đoạn của quy trình phân tích, dự báo và tối ưu hóa mạng lưới 12 trạm cảm biến tại Buổi 12:

<p align="center"><img src="assets/ch08/fig08_02_quy_trinh_ml_mlp_va_chong_ro_ri_du_lieu.png" alt="Quy trình 4 bước phân tích chuỗi thời gian, dự báo tuyến tính và tối ưu hóa Dijkstra" width="780"/></p>
<p align="center"><em>Hình 8.2: Quy trình 4 bước tích hợp trên mạng lưới 12 trạm cảm biến (<code>merge</code> → chuỗi thời gian &amp; trung bình trượt → hồi quy tuyến tính chia theo thời gian → tối ưu <code>Dijkstra</code> mở rộng) cùng giới hạn khoa học.</em></p>

- **Tối ưu hóa tuyến kiểm tra (nội dung mở rộng):** Mạng lưới 12 trạm (`station_graph.csv`) được biểu diễn thành đồ thị vô hướng có trọng số không âm (khoảng cách mét dọc hành lang kỹ thuật). Thuật toán **Dijkstra** tìm đường đi ngắn nhất giữa hai trạm bất kỳ (ví dụ `S01 → S12`). Cần phân biệt rõ bài toán đường đi ngắn nhất giữa **hai trạm** (Dijkstra) với bài toán đi qua **toàn bộ các trạm** (TSP).
- **Định hướng khái niệm Học sâu (*Deep Learning*):** Mạng nơ-ron nhiều lớp gồm lớp đầu vào nhận các đặc trưng (*Features* như nhiệt độ, điện áp, độ ẩm), các lớp ẩn học mối quan hệ phi tuyến và lớp đầu ra dự báo mục tiêu (*Target/Label* như trạng thái thiết bị). Độ tin cậy của mọi mô hình Học máy/Học sâu phụ thuộc trực tiếp vào chất lượng dữ liệu đã làm sạch ở các bước `NumPy` và `Pandas`. Trong học phần nhập môn này, sinh viên chỉ nắm vững khái niệm định hướng và chưa yêu cầu tự huấn luyện mạng sâu.

---

## 8.7. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 8.1: Kết hợp bảng, làm mượt và dự báo nhiệt độ trạm `S01` bằng Hồi quy tuyến tính

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

st = pd.read_csv("data/stations.csv")
ms = pd.read_csv("data/measurements.csv")
mg = pd.merge(ms, st, on="Sensor_ID", how="left", indicator=True)

# 1. Phát hiện bản ghi không khớp khóa Sensor_ID (ví dụ S99)
unmatched = mg[mg["_merge"] == "left_only"]
print("Số bản ghi không khớp mã trạm:", len(unmatched))

# 2. Lọc trạm S01, chuẩn hóa thời gian và tính trung bình trượt window = 5
s01 = mg[(mg["_merge"] == "both") & (mg["Sensor_ID"] == "S01")].dropna(subset=["Temperature_C"]).copy()
s01["Timestamp"] = pd.to_datetime(s01["Timestamp"])
s01 = s01.sort_values("Timestamp").reset_index(drop=True)
s01["Temp_MA5"] = s01["Temperature_C"].rolling(window=5).mean()

# 3. Chia Train/Test theo trình tự thời gian (80% đầu / 20% cuối, không xáo trộn)
s01["Time_Index"] = np.arange(len(s01))
split = int(len(s01) * 0.8)
model = LinearRegression().fit(s01[["Time_Index"]].iloc[:split], s01["Temperature_C"].iloc[:split])
y_pred = model.predict(s01[["Time_Index"]].iloc[split:])

mae = mean_absolute_error(s01["Temperature_C"].iloc[split:], y_pred)
rmse = root_mean_squared_error(s01["Temperature_C"].iloc[split:], y_pred)
print(f"MAE = {mae:.2f} °C | RMSE = {rmse:.2f} °C")
```

---

## 8.8. Phân tích kết quả và giới hạn khoa học của mô hình

- **Giới hạn của hồi quy tuyến tính:** Mô hình $\hat{y} = a \cdot t + b$ chỉ phản ánh tốt xu hướng tuyến tính tổng quát; các dao động chu kỳ ngày–đêm hoặc đột biến tải cục bộ sẽ gây ra sai số `MAE`/`RMSE` nhất định.
- **Không xáo trộn dữ liệu chuỗi thời gian:** Nếu dùng `train_test_split(..., shuffle=True)`, mô hình sẽ nhìn thấy dữ liệu tương lai khi huấn luyện (*Data Leakage*), làm sai số đánh giá nhỏ giả tạo và sai bản chất dự báo thực tế.
- **Điều kiện áp dụng Dijkstra:** Mọi trọng số cạnh trên đồ thị phải **không âm** ($w \ge 0$).

---

## 8.9. Các bước triển khai sản phẩm tích hợp cuối học phần

Sản phẩm tích hợp cuối học phần trên mạng lưới 12 trạm cảm biến kết nối toàn bộ 8 Chương theo sáu bước:
1. Đọc và kết hợp `stations.csv` với `measurements.csv` bằng `pd.merge()`, báo cáo bản ghi không khớp.
2. Kiểm tra kiểu dữ liệu, giá trị thiếu (`NaN`), lỗi `ADC` ngoài `[0, 4095]` và bất thường thống kê `2σ`.
3. Chuyển đổi `Timestamp`, sắp xếp và tổng hợp thống kê theo trạm, khung giờ và phân khu.
4. Trực quan hóa dữ liệu gốc, đường ngưỡng cảnh báo, `Histogram` và đường trung bình trượt (`rolling`).
5. Xây dựng mô hình dự báo Hồi quy tuyến tính (chia theo thời gian), tính `MAE`/`RMSE` và viết nhận xét hạn chế.
6. *(Mở rộng)* Mô hình hóa lưới 12 trạm bằng đồ thị có trọng số và tìm tuyến kiểm tra ngắn nhất bằng `Dijkstra`.

---

## 8.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Biểu đồ thiếu đơn vị, thiếu chú thích hoặc ẩn mẫu lỗi | Quên `xlabel/ylabel/legend` hoặc vẽ sau khi xóa mẫu ngoài miền | Giữ dữ liệu gốc, vẽ riêng nhóm cảnh báo/ngoài miền bằng `scatter` |
| Tự ý thay giá trị thiếu `NaN` bằng `0` (`fillna(0)`) | Nhầm dữ liệu thiếu với giá trị đo `0 °C` hoặc `0 V` | Dùng `dropna(subset=[...])` chỉ trên cột cần tính |
| Nhân bản bản ghi hoặc bỏ sót mã lỗi khi `merge()` | Không kiểm tra khóa duy nhất hoặc dùng `inner` mà không kiểm tra dòng bị rơi | Dùng `how="left", indicator=True` để báo cáo rõ các mã không khớp (`S99`) |
| Xáo trộn ngẫu nhiên chuỗi thời gian khi chia `Train/Test` | Dùng `shuffle=True` làm rò rỉ dữ liệu tương lai vào tập huấn luyện | Cắt theo chỉ số thời gian tăng dần (`[:split]` và `[split:]`) |
| Nhầm đường đi ngắn nhất giữa 2 trạm với hành trình qua mọi trạm | Chưa phân biệt phạm vi bài toán của `Dijkstra` và `TSP` | Dùng `Dijkstra` cho cặp `(trạm đầu, trạm đích)` với trọng số không âm |

---

## 8.11. Tổng kết kiến thức toàn học phần

Kết thúc Chương 8, sinh viên đã hoàn thiện toàn bộ chuỗi năng lực lập trình Python cho kỹ thuật Điện – Điện tử: từ lập trình cơ bản, cấu trúc điều khiển, chuỗi, danh sách, tệp `TXT/CSV`, hàm và `Dictionary` (Chương 1–6) đến mảng số `NumPy` (Chương 7), trực quan hóa `Matplotlib`, quản lý bảng `Pandas`, phân tích chuỗi thời gian, dự báo tuyến tính, tối ưu hóa `Dijkstra` và định hướng `Deep Learning` (Chương 8).

---

## 8.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Khi nào nên chọn biểu đồ đường (`plot`), biểu đồ phân tán (`scatter`), biểu đồ cột (`bar`) và `Histogram` (`hist`)?
2. Phân biệt `df["Temperature_C"]` và `df[["Temperature_C"]]`; phân biệt `count()` và `size` trong `groupby()`.
3. Vì sao không nên gọi `df.fillna(0)` cho cột nhiệt độ hoặc điện áp bị thiếu?
4. Khi kết hợp `measurements.csv` và `stations.csv` bằng `pd.merge()`, làm thế nào để phát hiện các bản ghi có mã trạm không tồn tại?
5. Vì sao trong bài toán dự báo chuỗi thời gian phải chia `Train/Test` theo trình tự thời gian thay vì xáo trộn ngẫu nhiên?
6. Thuật toán `Dijkstra` đòi hỏi điều kiện gì ở trọng số cạnh và khác gì với bài toán đi qua toàn bộ 12 trạm?

---

## 8.13. Bài tập vận dụng và Thực hành tương ứng

- **Buổi 10 (`Thuc_Hanh/Buoi_10/`):** `BT10.1`–`BT10.5` & `HW10.1`–`HW10.3` (Line 24h, 3 đại lượng Nhiệt độ – Độ ẩm – Ánh sáng trên `subplots(3, 1)` kế thừa Lab 8, so sánh 3 trạm Line + Bar, `Histogram` trên đủ **288 mẫu**, đồ thị giám sát tách mẫu không hợp lệ và xuất báo cáo `TXT`).
- **Buổi 11 (`Thuc_Hanh/Buoi_11/`):** `BT11.1`–`BT11.5` & `HW11.1`–`HW11.3` (tạo `DataFrame` từ `Dictionary` kế thừa Lab 9, khảo sát `measurements.csv` **288 bản ghi**, lọc/sắp xếp/`idxmax()`, xử lý thiếu trên `measurements_missing.csv` + `groupby("Station_ID")`, xuất `temperature_warning.csv`, `sensor_summary.csv` và `sensor_dataset.csv`).
- **Buổi 12 (`Thuc_Hanh/Buoi_12/`):** `BT12.1`–`BT12.5` & `HW12.1`–`HW12.3` (`merge` kiểm tra 3 trường hợp khóa, phân tích 3 góc nhìn trạm/giờ/hệ thống, trung bình trượt `window = 3`, hồi quy tuyến tính chia **18/6 theo thời gian** + `MAE`, bài mở rộng `Dijkstra` tính khoảng cách Euclid từ tọa độ `(X, Y)` và định hướng khái niệm `Deep Learning`).

---

## 8.14. Tài liệu tham khảo

1. Matplotlib Development Team, *Pyplot Tutorial & Quick Start Guide*, https://matplotlib.org/stable/tutorials/index.html.
2. Pandas Development Team, *10 Minutes to Pandas — Official Documentation*, https://pandas.pydata.org/docs/user_guide/10min.html.
3. Scikit-learn Developers, *Linear Models (`LinearRegression`) & Regression Metrics (`MAE`, `RMSE`)*, https://scikit-learn.org/stable/modules/linear_model.html.
