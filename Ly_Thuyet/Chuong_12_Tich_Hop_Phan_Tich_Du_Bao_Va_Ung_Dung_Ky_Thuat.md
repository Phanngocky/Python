# CHƯƠNG 12: TÍCH HỢP QUY TRÌNH PHÂN TÍCH, DỰ BÁO VÀ ỨNG DỤNG KỸ THUẬT

> **Thời lượng học phần:** 1 tiết lý thuyết + 3 tiết thực hành tại lớp (sinh viên đọc trước tài liệu và chuẩn bị dữ liệu ngoài thời lượng lên lớp)  
> **Liên kết thực hành:** Buổi 12 ([`Buoi_12`](../Thuc_Hanh/Buoi_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Toi_Uu_Hoa.md))  
> **Ngữ cảnh xuyên suốt:** Xây dựng quy trình phân tích tích hợp khép kín cho hệ thống 12 trạm cảm biến (`stations.csv` + `measurements.csv` = 288 bản ghi): kết hợp bảng, phân tích ba góc nhìn, làm trơn trung bình trượt, dự báo hồi quy tuyến tính (chia 18/6 theo thời gian), bài mở rộng tìm đường đi ngắn nhất bằng `Dijkstra` và định hướng khái niệm Học sâu (*Deep Learning*).

---

## 12.1. Giới thiệu chương

Sau Chương 9 (`NumPy`), Chương 10 (`Matplotlib`) và Chương 11 (`Pandas`), người lập trình đã có đủ công cụ nền tảng. Tuy nhiên, trong hệ thống đo lường thực tế, dữ liệu hiếm khi nằm gọn trong một bảng duy nhất: thông tin vị trí trạm (`stations.csv`) thường lưu tách biệt với nhật ký đo theo giờ (`measurements.csv`); chuỗi đo theo thời gian luôn chứa dao động nhiễu ngắn hạn cần làm trơn trước khi nhận diện xu hướng; và kỹ sư thường cần ước lượng giá trị ở các thời điểm kế tiếp hoặc tìm tuyến đường kiểm tra ngắn nhất giữa các trạm.

Chương 12 tích hợp toàn bộ công cụ đã học thành **một quy trình phân tích kỹ thuật hoàn chỉnh gồm bốn bước cốt lõi** (`merge` → phân tích 3 góc nhìn → làm trơn trung bình trượt → dự báo tuyến tính & đánh giá `MAE`), kèm **một bài toán mở rộng riêng về đồ thị trọng số (`Dijkstra`)** và phần **định hướng khái niệm Học sâu (*Deep Learning*)**.

---

## 12.2. Mục tiêu học tập

Sau khi hoàn thành Chương 12, sinh viên có khả năng:

1. Kết hợp hai bảng dữ liệu bằng `pd.merge()` theo khóa `Station_ID` và kiểm tra đủ **ba trường hợp khớp khóa** (`both`, `left_only`, `right_only`).
2. Phân tích dữ liệu theo **ba góc nhìn độc lập**: theo từng trạm, theo từng thời điểm trong ngày và toàn hệ thống.
3. Làm trơn chuỗi thời gian bằng trung bình trượt `rolling(window=3).mean()` sau khi sắp xếp theo thời gian và giải thích ý nghĩa các mẫu đầu `NaN`.
4. Triển khai hồi quy tuyến tính đơn giản bằng **`np.polyfit()`** theo trình tự thời gian (**18 mẫu đầu huấn luyện / 6 mẫu cuối kiểm tra**, không xáo trộn), tính sai số tuyệt đối trung bình **`MAE`** và nhận xét đúng giới hạn khoa học của mô hình trên 24 mẫu (`sklearn.linear_model.LinearRegression` chỉ được giới thiệu ở mức mở rộng, không phải yêu cầu bắt buộc).
5. *(Mở rộng)* Mô hình hóa mạng kết nối 12 trạm thành đồ thị có trọng số không âm (tính khoảng cách Euclid từ tọa độ `X, Y`) và tìm đường đi ngắn nhất giữa hai trạm bằng **Dijkstra**.
6. Nhận biết khái niệm nền tảng của **Học sâu (*Deep Learning*)** và vai trò quyết định của chất lượng dữ liệu đầu vào.

---

## 12.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** `Dictionary` (Chương 7), `NumPy` (Chương 9), `Matplotlib` (Chương 10) và `Pandas` (Chương 11).
- **Phân cấp nội dung:**

| Nội dung | Phân cấp | Yêu cầu đối với sinh viên |
| :--- | :--- | :--- |
| Kết hợp bảng `merge()`, phân tích 3 góc nhìn, trung bình trượt `rolling(3)` | **Bắt buộc** | Tự viết và giải thích kết quả |
| Hồi quy tuyến tính bằng `np.polyfit()`, chia thời gian `18/6`, đánh giá `MAE` | **Bắt buộc (có hướng dẫn)** | Tự triển khai theo mẫu `np.polyfit()`, tính `MAE`, vẽ đồ thị và phân tích giới hạn (`sklearn.linear_model.LinearRegression` chỉ là phần mở rộng so sánh) |
| Đồ thị trọng số không âm & thuật toán **Dijkstra** | **Mở rộng riêng** | Không bắt buộc trong 3 tiết tại lớp; dành cho mở rộng / bài tập về nhà |
| Khái niệm **Deep Learning** (Features, Target, neuron/lớp) | **Định hướng** | Chỉ nắm khái niệm và vai trò dữ liệu sạch; **không huấn luyện mạng sâu** |

---

## 12.4. Quy trình tích hợp bốn công đoạn

Hình 12.1 tóm lược bốn công đoạn chính cùng nguyên tắc chống rò rỉ dữ liệu chuỗi thời gian:

<p align="center"><img src="assets/ch12/fig12_00_quy_trinh_tich_hop_4_cong_doan.png" alt="Quy trình tích hợp Chương 12: Kiểm định, merge, ba góc nhìn, rolling(3), hồi quy 18/6 và nhánh mở rộng Dijkstra" width="780"/></p>
<p align="center"><em>Hình 12.1: Quy trình phân tích tích hợp trên hệ thống 12 trạm cảm biến (288 bản ghi), hồi quy tuyến tính chia thời gian 18/6 và bài mở rộng Dijkstra.</em></p>

Từ Hình 12.1, quy trình phân tích tích hợp trên hệ thống `12` trạm (`288` bản ghi) gồm bốn công đoạn liên tiếp:
1. **Kiểm định và hợp nhất:** Làm sạch dữ liệu đầu vào rồi `merge` bảng cấu hình trạm với bảng đo theo khóa `Station_ID`.
2. **Phân tích và làm trơn:** Khảo sát theo ba góc nhìn và áp dụng trung bình trượt để giảm nhiễu ngắn hạn.
3. **Hồi quy chia thời gian `18/6`:** Dùng `18` mẫu đầu để huấn luyện, `6` mẫu cuối để kiểm tra nhằm tránh rò rỉ dữ liệu chuỗi thời gian.
4. **Nhánh mở rộng `Dijkstra`:** Mô hình hóa lưới trạm thành đồ thị có trọng số để tìm tuyến kết nối ngắn nhất.

---

## 12.5. Kết hợp bảng (`merge`) và phân tích dữ liệu theo ba góc nhìn

### 12.5.1. Kiểm tra ba trường hợp khớp khóa khi dùng `pd.merge()`

Khi ghép bảng đo `measurements_missing.csv` (trái) với bảng trạm `stations.csv` (phải) bằng khóa `Station_ID` với `how="outer", indicator=True`, cột `_merge` phân loại chính xác mọi bản ghi vào ba trường hợp:
1. **`both`:** Bản ghi đo có mã trạm tồn tại trong danh mục trạm. Với bộ dữ liệu `measurements_missing.csv` hiện tại, có **`286`** bản ghi khớp khóa `Station_ID`, tương ứng các trạm hợp lệ `S01`–`S12` (lưu ý: tổng số bản ghi đầu vào vẫn là `288`; `2` bản ghi `S99` không bị xóa mà giữ lại để phát hiện lỗi cấu hình, khiến `S01` còn `22` bản ghi khi xét theo khóa).
2. **`left_only`:** Mã trạm xuất hiện trong bảng đo nhưng **không tồn tại** trong danh mục trạm (ví dụ 2 bản ghi `S99` do lỗi cấu hình cảm biến).
3. **`right_only`:** Mã trạm có trong danh mục trạm nhưng **chưa ghi nhận bản ghi đo nào** (ví dụ trạm mới lắp chưa gửi dữ liệu).

### Ví dụ 12.1 (Khởi đầu đơn giản): Ghép hai bảng nhỏ 3 trạm bằng `pd.merge()`

Để nhìn thấy ngay cơ chế khớp khóa `Station_ID`, ta thử ghép một bảng danh mục 2 trạm (`S01`, `S02`) với một bảng đo 3 dòng (có chứa 1 mã lạ `S99`):

```python
import pandas as pd

st_mini = pd.DataFrame({"Station_ID": ["S01", "S02"], "X": [10, 20], "Y": [10, 10]})
ms_mini = pd.DataFrame({
    "Station_ID": ["S01", "S02", "S99"],
    "Temperature_C": [25.2, 26.1, 28.4],
})

mg_mini = pd.merge(ms_mini, st_mini, on="Station_ID", how="outer", indicator=True)
print(mg_mini)
```

**Kết quả thực thi:**
```text
  Station_ID  Temperature_C     X     Y     _merge
0        S01           25.2  10.0  10.0       both
1        S02           26.1  20.0  10.0       both
2        S99           28.4   NaN   NaN  left_only
```

Từ ví dụ 3 dòng này, ta thấy ngay dòng `S99` có `X, Y = NaN` và cột `_merge = left_only`. Áp dụng đúng cơ chế đó lên tệp đầy đủ 288 bản ghi ở Ví dụ 12.2:

### Ví dụ 12.2: Kết hợp `measurements_missing.csv` với `stations.csv` (288 bản ghi) và kiểm soát tính nhất quán

```python
import pandas as pd

st = pd.read_csv("data/He_12_Tram/stations.csv")
ms_m = pd.read_csv("data/He_12_Tram/measurements_missing.csv")

mg = pd.merge(ms_m, st, on="Station_ID", how="outer", indicator=True, validate="many_to_one")
print("Thống kê 3 trường hợp khớp khóa:\n", mg["_merge"].value_counts())

unmatched = mg[mg["_merge"] == "left_only"].drop(columns=["_merge"])
print("Các bản ghi không có trong stations.csv:\n", unmatched[["Sample_ID", "Timestamp", "Station_ID", "Temperature_C", "Pump_Command"]])
```

**Kết quả thực thi:**
```text
Thống kê 3 trường hợp khớp khóa:
both          286
left_only       2
right_only      0
Các bản ghi không có trong stations.csv:
     Sample_ID            Timestamp Station_ID Temperature_C Pump_Command
144        145  2026-01-01 12:00:00        S99         31.34          OFF
276        277  2026-01-01 23:00:00        S99         24.06          OFF
```

### 12.5.2. Phân biệt ba góc nhìn phân tích dữ liệu

### Ví dụ 12.3: Thống kê theo trạm, theo thời điểm và toàn hệ thống

```python
ms = pd.read_csv("data/He_12_Tram/measurements.csv")
df = pd.merge(ms, st, on="Station_ID", how="inner")

# Góc nhìn 1: Theo từng trạm (tổng hợp 24 giờ của mỗi trạm -> 12 dòng)
by_station = df.groupby("Station_ID")["Temperature_C"].agg(["mean", "min", "max"]).round(2)

# Góc nhìn 2: Theo từng thời điểm trong ngày (so sánh 12 trạm tại cùng 1 giờ -> 24 dòng)
by_time = df.groupby("Timestamp")["Temperature_C"].agg(["mean", "min", "max"]).round(2)

# Góc nhìn 3: Toàn hệ thống (tổng hợp cả 288 bản ghi)
print(f"Toàn hệ thống (288 mẫu): TB = {df['Temperature_C'].mean():.2f} °C | Max = {df['Temperature_C'].max():.1f} °C")
print("Trạm nóng nhất:", by_station["mean"].idxmax(), f"({by_station['mean'].max():.2f} °C)")
print("Khung giờ nóng nhất:", by_time["mean"].idxmax(), f"({by_time['mean'].max():.2f} °C)")
```

---

## 12.6. Làm trơn chuỗi thời gian bằng trung bình trượt (*Moving Average*)

Chuỗi đo thực tế thường có nhiễu ngẫu nhiên nhỏ giữa các thời điểm kế tiếp. **Trung bình trượt** (*Moving Average*) với kích thước cửa sổ $w$ thay mỗi giá trị tại thời điểm $t$ bằng trung bình cộng của $w$ mẫu gần nhất:
$$\bar{x}_t = \frac{1}{w} \sum_{i=0}^{w-1} x_{t-i}$$

**Ba lưu ý bắt buộc:** (1) Phải sắp xếp bảng tăng dần theo thời gian trước khi gọi `.rolling()`; (2) Với `rolling(window=3).mean()` (trung bình trượt lùi *trailing moving average* với `center=False`, chỉ dùng $x_t, x_{t-1}, x_{t-2}$ không dùng mẫu tương lai; cửa sổ `3` mẫu tương ứng `3` giờ trong dữ liệu lấy mẫu mỗi giờ), **2 mẫu đầu tiên** không đủ 3 phần tử nên mang giá trị `NaN` (`min_periods=1` chỉ là tùy chọn mở rộng); (3) Cửa sổ càng lớn đường càng mượt nhưng càng dễ làm trễ pha hoặc làm mờ biến động nhanh.

### Ví dụ 12.4: Tính trung bình trượt `window = 3` cho trạm `S01`

```python
s01 = df[df["Station_ID"] == "S01"].sort_values("Timestamp").reset_index(drop=True).copy()
s01["Moving_Average"] = s01["Temperature_C"].rolling(window=3).mean()

print(s01[["Timestamp", "Temperature_C", "Moving_Average"]].head(6))
```

**Kết quả thực thi:**
```text
             Timestamp  Temperature_C  Moving_Average
0  2026-01-01 00:00:00          23.02             NaN
1  2026-01-01 01:00:00          21.92             NaN
2  2026-01-01 02:00:00          22.14       22.360000
3  2026-01-01 03:00:00          22.05       22.036667
4  2026-01-01 04:00:00          22.63       22.273333
5  2026-01-01 05:00:00          23.72       22.800000
```

---

## 12.7. Dự báo xu hướng bằng Hồi quy tuyến tính đơn giản và đánh giá `MAE`

Mô hình **Hồi quy tuyến tính đơn giản** (*Simple Linear Regression*) tìm đường thẳng $\hat{y} = a \cdot t + b$ khớp nhất với chuỗi dữ liệu huấn luyện (tối thiểu hóa tổng bình phương sai số). Độ chính xác trên tập kiểm tra được đánh giá bằng **sai số tuyệt đối trung bình (`MAE` – *Mean Absolute Error*)**, có **cùng đơn vị** với đại lượng đo (`°C`):

$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i|$$

**Nguyên tắc bắt buộc cho chuỗi thời gian:** Phải chia tập huấn luyện (*Train*) và tập kiểm tra (*Test*) **theo đúng thứ tự thời gian** (ví dụ **18 mẫu đầu `00:00–17:00` để huấn luyện**, **6 mẫu cuối `18:00–23:00` để kiểm tra**). Tuyệt đối không xáo trộn ngẫu nhiên (`shuffle=True`) vì sẽ gây rò rỉ dữ liệu tương lai (*Data Leakage*).

### Ví dụ 12.5 (Khởi đầu đơn giản): Khớp đường thẳng hồi quy trên 5 điểm đo tăng đều bằng `np.polyfit`

Trước khi áp dụng lên chuỗi 24 giờ thực tế, ta thử `np.polyfit(t, y, 1)` (nội dung cốt lõi dùng trực tiếp `NumPy`, không cần cài thêm thư viện ngoài) trên 5 điểm đo nhiệt độ tăng gần tuyến tính (`~1 °C/giờ`):

```python
import numpy as np

t_small = np.array([0, 1, 2, 3, 4], dtype=float)
y_small = np.array([25.0, 26.0, 27.1, 28.0, 29.1])

a_small, b_small = np.polyfit(t_small, y_small, 1)
pred_h5 = a_small * 5 + b_small
print(f"Đường khớp: y = {a_small:.2f} * t + {b_small:.2f} | Dự báo giờ 5: {pred_h5:.2f} °C")
```

**Kết quả thực thi:** `y = 1.02 * t + 25.00 | Dự báo giờ 5: 30.10 °C`. (Mở rộng: khi dùng `sklearn.linear_model.LinearRegression`, quy trình `fit(X, y)` / `predict(X_new)` cho kết quả hệ số tương đương). Tiếp theo ta áp dụng lên chuỗi 24 giờ có chu kỳ ngày–đêm của trạm `S01` để quan sát giới hạn mô hình tuyến tính:

### Ví dụ 12.6 (Tích hợp): Hồi quy tuyến tính chia `18/6` trên 24 giờ trạm `S01` và phân tích giới hạn

```python
import numpy as np

t = np.arange(len(s01), dtype=float)
y = s01["Temperature_C"].to_numpy()

# Chia theo đúng trình tự thời gian: 18 mẫu đầu (Train), 6 mẫu cuối (Test)
t_train, t_test = t[:18], t[18:]
y_train, y_test = y[:18], y[18:]

a, b = np.polyfit(t_train, y_train, 1)
y_pred = a * t_test + b
mae = float(np.mean(np.abs(y_test - y_pred)))

print(f"Phương trình đường xu hướng: y = {a:.4f} * t + {b:.2f}")
print(f"Sai số tuyệt đối trung bình (MAE trên 6 giờ cuối): {mae:.2f} °C")
```

**Phân tích kết quả và giới hạn khoa học:**
- Trên chuỗi nhiệt độ 24 giờ của trạm `S01` (`He_12_Tram/measurements.csv`), `t = np.arange(len(s01), dtype=float)` là chỉ số thời gian tương đối `0..23` (phù hợp vì lấy mẫu đều mỗi giờ). `MAE = 9.70 °C` là trung bình độ lớn sai số tuyệt đối trên 6 mẫu kiểm tra (không phải sai số cố định ở từng giờ).
- **Giới hạn đánh giá:** 6 mẫu kiểm tra là quá ít để kết luận khả năng dự báo vận hành thực tế; 24 mẫu chỉ minh họa quy trình huấn luyện – dự báo – đánh giá và cho thấy mô hình tuyến tính không nắm bắt được chu kỳ ngày–đêm (`SoilMoisture_pct` của `S01`: `a = 0.1260`, `b = 34.22`, `MAE = 4.55%`). Cần đối chiếu thêm với mô hình cơ sở (*baseline*, ví dụ lấy giá trị giờ liền trước làm dự báo) trước khi đánh giá mô hình phức tạp hơn.

Hình 12.2 trực quan hóa trực tiếp hai công đoạn làm trơn chuỗi thời gian (`window = 3`, có 2 mẫu đầu `NaN`) và dự báo hồi quy tuyến tính chia `18/6` trên dữ liệu 24 giờ của trạm `S01`:

<p align="center"><img src="assets/ch12/fig12_01_lam_tron_va_hoi_quy_18_6.png" alt="Minh họa trung bình trượt window=3 và dự báo hồi quy tuyến tính chia 18/6 theo thời gian" width="780"/></p>
<p align="center"><em>Hình 12.2: Làm trơn chuỗi nhiệt độ 24 giờ bằng trung bình trượt <code>window = 3</code> (trái) và dự báo Hồi quy tuyến tính chia <code>18/6</code> theo thời gian cho thấy giới hạn tuyến tính trên dữ liệu chu kỳ (phải).</em></p>

Từ Hình 12.2, hai đồ thị trên chuỗi `24 giờ` của trạm `S01` cho thấy:
1. **Làm trơn bằng trung bình trượt (`window = 3`, trái):** Đường trung bình trượt làm dịu dao động cục bộ nhưng khuyết `2` giá trị đầu (`NaN`) do chưa đủ cửa sổ `3` mẫu.
2. **Hồi quy tuyến tính chia `18/6` (phải):** Đường thẳng khớp theo `18` mẫu đầu không bám được biến thiên chu kỳ ngày–đêm trên `6` mẫu kiểm tra cuối ngày.
3. **Ý nghĩa đánh giá mô hình:** Kết quả minh họa trực quan lý do phải đối chiếu sai số kiểm tra (`MAE`) và cân nhắc đặc tính chu kỳ trước khi tin cậy mô hình tuyến tính đơn giản.

---

## 12.8. Nội dung mở rộng: Đồ thị có trọng số và thuật toán `Dijkstra`

Mạng lưới 12 trạm (`stations.csv`) có tọa độ $(X, Y)$ và danh sách tuyến kết nối cho trước (`station_graph.csv`). Trọng số mỗi cạnh là khoảng cách Euclid không âm:
$$w(u, v) = \sqrt{(x_u - x_v)^2 + (y_u - y_v)^2} \ge 0$$

**Thuật toán Dijkstra** tìm **đường đi ngắn nhất giữa hai nút bất kỳ** (ví dụ từ `S01` đến `S12`) trong đồ thị có **trọng số không âm** bằng hàng đợi ưu tiên (`heapq`). Cần phân biệt rõ: Dijkstra **không phải** thuật toán tìm hành trình đi qua toàn bộ 12 trạm (bài toán người giao hàng – TSP) và cũng **không phải** thuật toán bố trí tối ưu vị trí trạm.

### Ví dụ 12.7 (Mở rộng): Đọc trọng số trực tiếp từ `station_graph.csv` và tìm tuyến ngắn nhất `S01 → S12`

```python
import heapq

st_df = pd.read_csv("data/He_12_Tram/stations.csv")
g_df = pd.read_csv("data/He_12_Tram/station_graph.csv")

# Khởi tạo đủ 12 nút từ stations.csv để nhận diện cả nút cô lập nếu có
graph = {sid.strip(): [] for sid in st_df["Station_ID"]}
for _, r in g_df.iterrows():
    u, v, w = r["Source"].strip(), r["Target"].strip(), float(r["Distance_m"])
    if w < 0:
        raise ValueError(f"Trọng số âm không hợp lệ cho Dijkstra: {u}-{v} ({w})")
    graph[u].append((v, w))
    graph[v].append((u, w))

def dijkstra(adj, start, end):
    if start not in adj or end not in adj:
        raise KeyError(f"Mã trạm không tồn tại trong đồ thị: {start} hoặc {end}")
    if start == end:
        return 0.0, [start]
    dist = {n: float("inf") for n in adj}
    prev = {n: None for n in adj}
    dist[start] = 0.0
    pq = [(0.0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        if u == end:
            break
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(pq, (d + w, v))
    if dist[end] == float("inf"):
        return float("inf"), []
    path, cur = [], end
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return round(dist[end], 2), path[::-1]

total_dist, route = dijkstra(graph, "S01", "S12")
print(f"Tuyến ngắn nhất S01 -> S12: {' -> '.join(route)} | Tổng chiều dài = {total_dist:.2f} m")
```

**Kết quả thực thi:**
```text
Tuyến ngắn nhất S01 -> S12: S01 -> S06 -> S07 -> S12 | Tổng chiều dài = 38.28 m
```
*(Ghi chú: Trên lưới 21 cạnh hiện tại có **2 tuyến đồng ngắn nhất** cùng tổng chiều dài **`38.28 m` theo trọng số `Distance_m` lưu trong `station_graph.csv`** — các cạnh chéo được lưu ở dạng xấp xỉ 2 chữ số thập phân như `14.14 m`, thuật toán dùng đúng trọng số đã lưu và không làm tròn trong quá trình tìm đường — là `S01 -> S06 -> S07 -> S12` và `S01 -> S06 -> S11 -> S12`.)*

Hình 12.3 biểu diễn trực quan sơ đồ lưới 12 trạm (`stations.csv`), toàn bộ 21 cạnh khoảng cách Euclid (`station_graph.csv`) và tuyến ngắn nhất do thuật toán `Dijkstra` tìm được:

<p align="center"><img src="assets/ch12/fig12_02_do_thi_dijkstra_12_tram.png" alt="Sơ đồ mạng lưới 12 trạm và tuyến đường ngắn nhất Dijkstra S01 -> S06 -> S07 -> S12 (38.28 m)" width="760"/></p>
<p align="center"><em>Hình 12.3: Sơ đồ mạng lưới 12 trạm cảm biến với trọng số khoảng cách Euclid và tuyến đường ngắn nhất <code>Dijkstra</code> (<code>S01 → S06 → S07 → S12 = 38.28 m</code>).</em></p>

Từ Hình 12.3, mô hình hóa mạng lưới `12` trạm bằng đồ thị có trọng số gồm ba yếu tố:
1. **Tập đỉnh (`12` trạm):** Bố trí `S01–S12` theo tọa độ mặt bằng từ `stations.csv`.
2. **Tập cạnh (`21` cạnh):** Mỗi cạnh nối giữa hai trạm mang trọng số khoảng cách Euclid `Distance_m` từ `station_graph.csv`.
3. **Tuyến ngắn nhất `Dijkstra`:** Đường đi tối ưu từ `S01` đến `S12` qua `S06 → S07` đạt tổng chiều dài `38.28 m`.

---

## 12.9. Giới thiệu định hướng về Học sâu (*Deep Learning*)

Trong các bài toán kỹ thuật phức tạp hơn (như dự báo tải điện nhiều ngày theo chu kỳ phi tuyến, phát hiện hư hỏng sớm của động cơ hay phân loại trạng thái thiết bị từ đồng thời nhiệt độ, điện áp và dòng điện), mô hình tuyến tính đơn giản không còn đủ sức biểu diễn. **Học sâu (*Deep Learning*)** sử dụng mạng nơ-ron nhiều lớp gồm:
- **Lớp đầu vào (*Input Layer*):** nhận các đặc trưng kỹ thuật (*Features*) phù hợp với mục tiêu bài toán — ví dụ dùng đặc trưng môi trường (`Temperature_C`, `SoilMoisture_pct`) nếu dự báo nhu cầu tưới trước khi cấp lệnh; chỉ đưa thêm `Pump_Voltage_V`, `Pump_Current_A` khi mục tiêu là **chẩn đoán tình trạng tải sau khi đã cấp điện** (nếu đưa đại lượng đo sau điều khiển vào bài toán dự báo `Pump_Command` sẽ gây **rò rỉ dữ liệu** – *Data Leakage*).
- **Các lớp ẩn (*Hidden Layers*):** kết hợp trọng số và hàm kích hoạt phi tuyến để học các quy luật phức tạp giữa nhiều đại lượng đo.
- **Lớp đầu ra (*Output Layer*):** trả về giá trị dự báo (*Target*) hoặc nhãn trạng thái (*Label*, ví dụ `Normal`/`Warning`).

Điều quan trọng nhất sinh viên cần mang theo từ học phần này sang các môn Học máy / Học sâu sau này là: **mọi mô hình AI chỉ tốt bằng chất lượng dữ liệu đầu vào**. Nếu dữ liệu còn chứa lỗi ADC ngoài `[0, 4095]`, ô thiếu `NaN` bị thay bừa bằng `0`, sai đơn vị hoặc bị rò rỉ tương lai khi chia tập, thì mạng nơ-ron sâu đến đâu cũng sẽ cho kết luận sai lệch.

---

## 12.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Bỏ sót mã trạm lỗi `S99` khi `merge()` | Dùng `how="inner"` mà không kiểm tra số dòng trước/sau ghép | Dùng `how="outer", indicator=True` để kiểm tra đủ 3 trường hợp khóa |
| Tính `rolling(3)` khi bảng chưa sắp theo thời gian | Trộn thứ tự giờ hoặc trộn nhiều trạm chung một chuỗi | Lọc riêng 1 trạm rồi `sort_values("Timestamp")` trước khi `.rolling(3).mean()` |
| Dùng `train_test_split(..., shuffle=True)` cho chuỗi thời gian | Làm rò rỉ dữ liệu tương lai vào tập huấn luyện | Cắt lát theo trình tự thời gian (`[:18]` và `[18:]`) |
| Áp dụng `Dijkstra` cho đồ thị có trọng số âm hoặc nhầm với bài toán qua mọi trạm | Chưa nắm điều kiện áp dụng thuật toán | Kiểm tra mọi $w \ge 0$; phân biệt đường ngắn nhất 2 nút (`Dijkstra`) với `TSP` |

---


### Thống nhất quy chuẩn thực thi Chương 12 (Ghép bảng, Trung bình trượt, Hồi quy `np.polyfit` và Dijkstra)

- **Ghép bảng `pd.merge(..., how="outer", indicator=True)` trên `measurements_missing.csv` (288 dòng) và `stations.csv` (12 dòng):** Kết quả kiểm chứng chuẩn gồm **`both = 286`**, **`left_only = 2`** (mã `S99` tại `Sample_ID = 145, 277`, làm trạm `S01` còn **`22`** bản ghi) và **`right_only = 0`**.
- **Trung bình trượt cửa sổ 3:** Dạng cốt lõi là `rolling(window=3).mean()` (tính đúng trên cửa sổ đủ 3 mẫu, 2 mẫu đầu là `NaN`); tham số `min_periods=1` là tùy chọn mở rộng khi chấp nhận cửa sổ chưa đủ 3 mẫu ở đầu chuỗi.
- **Hồi quy tuyến tính minh họa (chia `18/6` theo thời gian):** Nội dung bắt buộc dùng `np.polyfit(t_train, y_train, 1)` và tính `MAE = np.mean(np.abs(y_test - y_pred))` (không cần thêm thư viện ngoài; `sklearn.LinearRegression` giới thiệu ở mức mở rộng). Kết quả kiểm chứng trên trạm `S01`: `Temperature_C` cho **`MAE = 9.70 °C`**, `SoilMoisture_pct` cho **`MAE = 4.55%`**.
- **Thuật toán Dijkstra (mở rộng, không bắt buộc):** Đọc trực tiếp trọng số `Distance_m` từ `data/He_12_Tram/station_graph.csv` (21 cạnh vô hướng, thêm cả 2 chiều vào danh sách kề, không làm tròn trọng số trước khi chạy), kiểm tra `start` và `end` có trong đồ thị và xử lý trường hợp cùng nút hoặc không có đường đi (2 tuyến đồng ngắn nhất cùng bằng `38.28 m`: `S01 → S06 → S07 → S12` và `S01 → S06 → S11 → S12`).

## 12.11. Tổng kết toàn học phần

Kết thúc Chương 12, sinh viên đã đi trọn lộ trình từ lập trình Python cơ bản và xử lý tệp/Dictionary/Python thuần (Chương 1–8) đến xử lý mảng số `NumPy` (Chương 9), trực quan hóa `Matplotlib` (Chương 10), quản lý bảng `Pandas` (Chương 11) và tích hợp chuỗi thời gian – dự báo – tối ưu hóa đồ thị (Chương 12) trên cùng một hệ thống kỹ thuật 12 trạm cảm biến.

---

## 12.12. Câu hỏi ôn tập

1. Nêu ba trường hợp khớp khóa khi dùng `pd.merge(..., how="outer", indicator=True)`.
2. Phân biệt ba góc nhìn phân tích dữ liệu: theo trạm, theo thời điểm và toàn hệ thống.
3. Vì sao 2 mẫu đầu tiên của `rolling(window=3).mean()` mang giá trị `NaN`? Cửa sổ trượt quá lớn có nhược điểm gì?
4. Vì sao trong dự báo chuỗi thời gian phải chia `Train/Test` theo trình tự thời gian (18/6) thay vì chia ngẫu nhiên?
5. Giải thích vì sao hồi quy tuyến tính đơn giản cho sai số `MAE` lớn khi dự báo 6 giờ tối từ 18 giờ ban ngày.
6. Thuật toán `Dijkstra` yêu cầu điều kiện gì về trọng số cạnh và giải quyết bài toán nào?

---

## 12.13. Bài tập thực hành tương ứng

- **Thực hành tương ứng:** [**Buổi 12 – Ứng dụng Python trong phân tích, dự báo và giải quyết bài toán kỹ thuật**](../Thuc_Hanh/Buoi_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Toi_Uu_Hoa.md) (`BT_TL_12.1` → `BT_TL_12.6`, `BT_VN_12.1` → `BT_VN_12.3`) và [Rubric đánh giá Project cuối kỳ](../Thuc_Hanh/README.md#rubric-đánh-giá-project-cuối-kỳ).

---

## 12.14. Tài liệu tham khảo

1. Pandas Development Team, *Merge, join, concatenate and compare & Windowing operations*, https://pandas.pydata.org/docs/user_guide/merging.html.
2. Scikit-learn Developers, *Linear Models (`LinearRegression`) & Mean Absolute Error*, https://scikit-learn.org/stable/modules/linear_model.html.
3. Thomas H. Cormen et al., *Introduction to Algorithms* (4th Edition), Chapter 22: Single-Source Shortest Paths (Dijkstra's Algorithm), MIT Press, 2022.
