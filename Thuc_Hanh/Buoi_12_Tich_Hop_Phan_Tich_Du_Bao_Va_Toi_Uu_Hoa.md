# BUỔI 12: ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Phân bổ thực hành:** Tiết 1 (`BT12.1`) · Tiết 2 (`BT12.2`, `BT12.3`) · Tiết 3 (`BT12.4` tích hợp có hướng dẫn) · `BT12.5` mở rộng riêng ngoài thời lượng bắt buộc
- **Liên kết lý thuyết:** [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT12.1 – Bắt buộc) – Kết hợp thông tin trạm và dữ liệu đo (`merge`)

Đọc [`stations.csv`](data/He_12_Tram/stations.csv) (12 trạm) và [`measurements_missing.csv`](data/He_12_Tram/measurements_missing.csv) (290 bản ghi). Kết hợp hai bảng bằng `pd.merge(..., on="Station_ID", how="outer", indicator=True)` để kiểm tra đầy đủ ba trường hợp khóa (`both`, `left_only`, `right_only`) và xuất riêng các bản ghi không khớp (`S99`).

**Nhật ký chạy mẫu:**
<pre>
Khớp cả hai bảng (both)        : 288 bản ghi
Chỉ có ở bảng đo (left_only)   : 2 bản ghi (Station_ID = S99)
Chỉ có ở bảng trạm (right_only): 0 trạm
</pre>

> **Hàm / cú pháp hữu ích:** `pd.merge(..., on="Station_ID", how="outer", indicator=True)`, `value_counts()`

---

### Bài 2 (BT12.2 – Bắt buộc) – Phân tích dữ liệu theo ba góc nhìn

Trên bảng hợp nhất 288 bản ghi hợp lệ, thực hiện và so sánh ba góc nhìn thống kê:
1. **Theo trạm** (`groupby("Station_ID")`): nhiệt độ TB/min/max của 12 trạm, xác định trạm nóng nhất.
2. **Theo thời điểm** (`groupby("Timestamp")`): nhiệt độ TB tại 24 khung giờ, xác định giờ nóng nhất/mát nhất.
3. **Toàn hệ thống:** tổng hợp trên cả 288 bản ghi và vẽ đồ thị so sánh một số trạm đại diện.

---

### Bài 3 (BT12.3 – Bắt buộc) – Làm trơn chuỗi thời gian bằng trung bình trượt (`window = 3`)

Lọc 24 giờ của trạm `S01`, sắp xếp tăng dần theo `Timestamp`, tạo cột `Moving_Average = s01["Temperature_C"].rolling(window=3).mean()`, vẽ chung đường gốc và đường làm trơn trên cùng một đồ thị và giải thích vì sao 2 mẫu đầu là `NaN`.

> **Hàm / cú pháp hữu ích:** `sort_values("Timestamp")`, `.rolling(window=3).mean()`, `ax.plot()`

---

### Bài 4 (BT12.4 – Tích hợp có hướng dẫn) – Dự báo xu hướng bằng Hồi quy tuyến tính (`18/6`)

Trên chuỗi 24 giờ của trạm `S01` (đã sắp xếp theo thời gian), dùng chỉ số giờ `0..23` làm đầu vào `X` và `Temperature_C` làm đầu ra `y`. Chia **18 mẫu đầu (`00:00–17:00`) làm tập huấn luyện** và **6 mẫu cuối (`18:00–23:00`) làm tập kiểm tra** (không xáo trộn), huấn luyện `LinearRegression()`, tính sai số tuyệt đối trung bình **`MAE`**, vẽ so sánh thực tế với dự báo và nhận xét giới hạn của mô hình tuyến tính trên dữ liệu có chu kỳ ngày–đêm.

**Khung mã gợi ý:**
```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

X_train, X_test = X[:18], X[18:]
y_train, y_test = y[:18], y[18:]
model = LinearRegression().fit(X_train, y_train)
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
```

---

### Bài 5 (BT12.5 – Mở rộng riêng) – Tìm đường đi ngắn nhất giữa hai trạm (`Dijkstra`)

Đọc tọa độ `(X, Y)` từ `stations.csv` và danh sách cạnh kết nối từ [`station_graph.csv`](data/He_12_Tram/station_graph.csv), tính khoảng cách Euclid không âm cho từng cạnh, biểu diễn đồ thị bằng `Dictionary`, cài đặt **Dijkstra** (`heapq`) tìm đường đi ngắn nhất từ `S01` đến `S12` và vẽ lộ trình tối ưu trên sơ đồ 12 trạm.

**Nhật ký chạy mẫu:**
<pre>
Tuyến ngắn nhất S01 -> S12: S01 -> S06 -> S07 -> S12
Tổng chiều dài            : 38.28 m
</pre>

> **Lưu ý:** Đây là bài mở rộng ngoài 3 tiết bắt buộc; `Dijkstra` chỉ áp dụng cho trọng số không âm và giải bài toán đường ngắn nhất giữa **2 trạm** (không phải đi qua toàn bộ 12 trạm).

---

## PHẦN B. BÀI TẬP VỀ NHÀ

### Bài 1 (HW12.1 – Tổng hợp) – Báo cáo tổng hợp hệ thống 12 trạm
Đọc hai tệp `stations.csv` và `measurements_missing.csv`, `merge`, kiểm tra mã trạm, thống kê nhiệt độ theo trạm, tìm trạm có trung bình cao nhất và xuất CSV.

### Bài 2 (HW12.2 – Phân tích & dự báo) – So sánh dự báo trên trạm khác (`S05`)
Chọn trạm `S05`, vẽ nhiệt độ 24h, tính trung bình trượt `window = 3`, chạy hồi quy tuyến tính chia `18/6`, tính `MAE` và viết nhận xét hạn chế.

### Bài 3 (HW12.3 – Mở rộng đồ thị) – Tìm tuyến ngắn nhất cho cặp trạm mới
Tính trọng số cạnh từ tọa độ `(X, Y)`, tìm đường đi ngắn nhất từ `S01` đến `S08` (và thử tăng trọng số một cạnh bảo trì để quan sát sự đổi tuyến).
