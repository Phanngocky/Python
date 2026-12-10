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

<p align="center"><img src="../assets/ch08/fig08_01_truc_quan_hoa_matplotlib_va_bang_pandas.png" alt="Ba loại biểu đồ Matplotlib và quy trình xử lý bảng dữ liệu Pandas DataFrame" width="780"/></p>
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

| Tiêu chí so sánh | Lập trình theo quy tắc cứng (Buổi 02–11) | Học máy có giám sát — `MLP` (Buổi 12) |
| :--- | :--- | :--- |
| **Đầu vào thiết kế** | Dữ liệu đo + **quy tắc `if/elif`** do kỹ sư viết sẵn | Dữ liệu đo **`X` + nhãn mẫu `y`** đã gán sẵn |
| **Cơ chế ra quyết định** | So sánh trực tiếp theo ngưỡng cố định | Tối ưu trọng số mạng nơ-ron qua huấn luyện (`fit()`) rồi dự đoán (`predict()`) |
| **Khi ngưỡng hoặc quan hệ thay đổi** | Phải tự sửa lại mã nguồn điều kiện | Huấn luyện lại mô hình trên tập dữ liệu mới |
| **Yêu cầu kiểm định** | Kiểm thử các ca biên (`0`, `30`, `4095`) | Chia `Train/Test` độc lập, chuẩn hóa `StandardScaler`, đánh giá `Accuracy` & `Confusion Matrix` |

```python
# 1. Lập trình theo quy tắc (Buổi 02–11): viết tường minh điều kiện ngưỡng
status = "Warning" if (temp > 32 or volt > 2.8) else "Normal"

# 2. Học máy có giám sát (Buổi 12): học từ dữ liệu gán nhãn rồi dự đoán mẫu mới
model.fit(X_train_scaled, y_train)
predicted_status = model.predict(X_new_scaled)
```

### 8.6.2. Cấu trúc một neuron và mạng `MLP`

Mạng nơ-ron truyền thẳng nhiều lớp (**MLP – *Multi-Layer Perceptron***) gồm lớp đầu vào (*Input layer*), một hoặc nhiều lớp ẩn (*Hidden layers*) và lớp đầu ra (*Output layer*). Mỗi neuron tính tổ hợp tuyến tính theo trọng số và hệ số dịch, sau đó đi qua hàm kích hoạt phi tuyến (như `ReLU`):

$$z = w_1 x_1 + w_2 x_2 + \cdots + w_n x_n + b, \qquad a = f(z)$$

Trong quá trình huấn luyện qua nhiều vòng lặp (*epochs*), mạng so sánh dự đoán với nhãn thực để tính hàm mất mát, dùng **lan truyền ngược (*Backpropagation*)** và bộ tối ưu (như `Adam`) để cập nhật trọng số nhằm giảm sai số.

### 8.6.3. Quy trình chống rò rỉ dữ liệu và đánh giá mô hình

Hình 8.2 tóm lược bốn công đoạn bắt buộc của một quy trình huấn luyện `MLPClassifier` hợp chuẩn kỹ thuật:

<p align="center"><img src="../assets/ch08/fig08_02_quy_trinh_ml_mlp_va_chong_ro_ri_du_lieu.png" alt="Quy trình 4 bước huấn luyện MLPClassifier và nguyên tắc chống rò rỉ dữ liệu" width="780"/></p>
<p align="center"><em>Hình 8.2: Quy trình huấn luyện mạng <code>MLPClassifier</code> (<code>3 → 16 → 8 → 2</code>) trên dữ liệu cảm biến và ba nguyên tắc chống rò rỉ dữ liệu.</em></p>

1. **Chống rò rỉ nhãn (*Label Leakage*):** Tuyệt đối không đưa cột `Status` vào tập đặc trưng `X`.
2. **Chia tập trước khi chuẩn hóa:** Gọi `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)` trước, sau đó chỉ gọi `scaler.fit_transform(X_train)` trên tập huấn luyện và `scaler.transform(X_test)` trên tập kiểm tra (tuyệt đối không `fit` trên tập kiểm tra hoặc toàn bộ dữ liệu).
3. **Đánh giá gắn với bài toán giám sát:** Bên cạnh `Accuracy`, bắt buộc xem **Ma trận nhầm lẫn (*Confusion Matrix*)**, `Precision`, `Recall` và `F1-score` — đặc biệt là số mẫu `Warning` bị dự đoán nhầm thành `Normal` (bỏ sót cảnh báo).

---

## 8.7. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 8.1: Quy trình khép kín phân loại trạng thái cảm biến bằng `Pandas` + `MLPClassifier`

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv("data/sensor_ml.csv")
X = df[["Temperature_C", "Voltage_V", "Humidity_pct"]]
y = df["Status"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = MLPClassifier(
    hidden_layer_sizes=(16, 8),
    activation="relu",
    solver="adam",
    max_iter=1000,
    random_state=42,
)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)
print(f"Độ chính xác (Accuracy): {accuracy_score(y_test, y_pred):.4f}")
print("Ma trận nhầm lẫn [Normal, Warning]:\n", confusion_matrix(y_test, y_pred, labels=["Normal", "Warning"]))
```

---

## 8.8. Phân tích kết quả và giới hạn khoa học của mô hình

- Khi dự đoán dữ liệu mới (`new_sensor_data.csv`), ta phải tái sử dụng **chính đối tượng `scaler` và `model` đã huấn luyện** (`scaler.transform(X_new)` → `model.predict(...)`), không tạo `StandardScaler` mới.
- **Nhận thức giới hạn của dữ liệu mô phỏng:** Nếu nhãn `Status` trong bộ dữ liệu học thuật được sinh từ quy tắc `(Temperature_C > 32) | (Voltage_V > 2.8)`, thì `Accuracy` cao chỉ chứng minh mạng `MLP` tái tạo tốt quy tắc mô phỏng đó trên tập mẫu đã cho, **không chứng minh mô hình có thể chẩn đoán hư hỏng phần cứng thực tế** khi chưa được thu thập và kiểm định trên dữ liệu đo thực nghiệm.

---

## 8.9. Các bước triển khai sản phẩm tích hợp cuối học phần

Sản phẩm tích hợp cuối kỳ kết nối toàn bộ 8 Chương kiến thức theo bảy bước:
1. Đọc tệp dữ liệu đo `CSV` bằng `Pandas`.
2. Kiểm tra kiểu dữ liệu, giá trị thiếu và giá trị ngoài miền kỹ thuật.
3. Lọc, chọn đặc trưng và tính thống kê mô tả bằng `NumPy` và `Pandas`.
4. Trực quan hóa phân bố và ngưỡng cảnh báo bằng `Matplotlib`.
5. Tách `X`, `y`, chia `Train/Test` phân tầng (`stratify=y`) và chuẩn hóa bằng `StandardScaler`.
6. Huấn luyện mô hình `MLPClassifier` và thử nghiệm so sánh cấu hình lớp ẩn.
7. Đánh giá bằng `Accuracy`, `Confusion Matrix`, `Precision/Recall/F1` và dự đoán trên tệp dữ liệu mới.

---

## 8.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Biểu đồ thiếu đơn vị, thiếu chú thích hoặc ẩn mẫu lỗi | Quên `xlabel/ylabel/legend` hoặc vẽ sau khi xóa mẫu ngoài miền | Giữ dữ liệu gốc, vẽ riêng nhóm cảnh báo/ngoài miền bằng `scatter` |
| Tự ý thay giá trị thiếu `NaN` bằng `0` (`fillna(0)`) | Nhầm dữ liệu thiếu với giá trị đo `0 °C` hoặc `0 V` | Dùng `dropna(subset=[...])` chỉ trên cột cần tính |
| Rò rỉ nhãn (*Label Leakage*) | Đưa cột `Status` vào tập đặc trưng `X` | Tách chặt `X` chỉ gồm các cột đặc trưng đầu vào |
| Rò rỉ tập kiểm tra (*Data Leakage*) | Gọi `scaler.fit_transform(X)` trước khi chia tập hoặc trên `X_test` | Chỉ `fit_transform(X_train)`, sau đó `transform(X_test)` và `transform(X_new)` |
| Chỉ báo cáo `Accuracy` khi đánh giá hệ thống cảnh báo | Bỏ qua số mẫu `Warning` bị đoán nhầm thành `Normal` | Luôn đọc thêm `confusion_matrix` và `Recall` của lớp `Warning` |

---

## 8.11. Tổng kết kiến thức toàn học phần

Kết thúc Chương 8, sinh viên đã đi trọn chuỗi năng lực lập trình Python cho kỹ thuật Điện – Điện tử: từ biến, điều kiện, vòng lặp, chuỗi, danh sách, tệp `TXT/CSV`, hàm và `Dictionary` (Chương 1–6) đến hệ sinh thái dữ liệu khoa học `NumPy`, `Matplotlib`, `Pandas` và nhập môn `Scikit-learn / MLP` (Chương 7–8).

---

## 8.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Khi nào nên chọn biểu đồ đường (`plot`), biểu đồ phân tán (`scatter`) và biểu đồ cột (`bar`)?
2. Phân biệt `df["Temperature_C"]` và `df[["Temperature_C"]]`; phân biệt `count()` và `size` trong `groupby()`.
3. Vì sao không nên gọi `df.fillna(0)` cho cột nhiệt độ hoặc điện áp bị thiếu?
4. Rò rỉ nhãn (*Label Leakage*) là gì và vì sao không được gọi `scaler.fit_transform(X_test)`?
5. Trong hệ thống giám sát cảm biến, vì sao cần đặc biệt quan tâm đến ô `(Thực tế = Warning, Dự đoán = Normal)` trong Ma trận nhầm lẫn?
6. Vì sao `Accuracy` cao trên bộ dữ liệu mô phỏng chưa đủ để khẳng định mô hình chẩn đoán đúng lỗi cảm biến ngoài thực tế?

---

## 8.13. Bài tập vận dụng và Thực hành tương ứng

- **Buổi 10 (`Thuc_Hanh/Buoi_10/`):** `BT10.1`–`BT10.5` & `HW10.1`–`HW10.3` (vẽ `Line`, `Scatter`, `Bar`, ngưỡng cảnh báo `35 °C`, đánh dấu mẫu ngoài miền và chương trình giám sát).
- **Buổi 11 (`Thuc_Hanh/Buoi_11/`):** `BT11.1`–`BT11.5` & `HW11.1`–`HW11.3` (xử lý `measurements.csv`, `dropna(subset=...)`, `groupby().agg()`, xuất `temperature_warning.csv`, `sensor_summary.csv` và tạo `sensor_dataset.csv`).
- **Buổi 12 (`Thuc_Hanh/Buoi_12/`):** `BT12.1`–`BT12.5` & `HW12.1`–`HW12.3` (khảo sát `sensor_ml.csv`, tách `X/y`, chia tập, `StandardScaler`, huấn luyện `MLPClassifier(16, 8)`, đánh giá `Confusion Matrix` và dự đoán `new_sensor_data.csv`).

---

## 8.14. Tài liệu tham khảo

1. Matplotlib Development Team, *Pyplot Tutorial & Quick Start Guide*, https://matplotlib.org/stable/tutorials/index.html.
2. Pandas Development Team, *10 Minutes to Pandas — Official Documentation*, https://pandas.pydata.org/docs/user_guide/10min.html.
3. Scikit-learn Developers, *Supervised Learning — Neural Network Models (`MLPClassifier`) & Model Evaluation*, https://scikit-learn.org/stable/modules/neural_networks_supervised.html.
