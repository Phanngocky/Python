# BUỔI 12: ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md)
- **Mục tiêu trọng tâm:** Xây dựng quy trình phân tích tích hợp hoàn chỉnh cho hệ thống 12 trạm: kết hợp bảng `stations.csv` với dữ liệu đo (`merge` có kiểm tra khóa), phân tích 3 góc nhìn (theo trạm, theo thời gian, toàn hệ thống), làm mượt bằng trung bình trượt (`rolling`), dự báo minh họa bằng hồi quy tuyến tính đơn giản (chia `18/6` theo trình tự thời gian, đánh giá `MAE`) và bài toán mở rộng **Dijkstra** tìm đường đi ngắn nhất giữa 2 trạm.
- **Lưu ý phạm vi:** Không yêu cầu tối ưu siêu tham số hay huấn luyện mạng học sâu (*Deep Learning*).
- **Tệp dữ liệu chuẩn:** `stations.csv`, `measurements.csv`, `measurements_missing.csv`, `station_graph.csv` trong [`data/He_12_Tram/`](data/He_12_Tram/).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT12.1) – Kết hợp dữ liệu nhiều nguồn (`merge`) và kiểm tra khóa không khớp [25 phút]

Đọc `measurements_missing.csv` (`290` dòng) và `stations.csv` (`12` dòng). Thực hiện phép ghép bảng có kiểm định:
```python
merged = pd.merge(df_miss, df_st, on="Station_ID", how="outer", indicator=True)
```
1. Thống kê số dòng theo từng trạng thái `_merge` (`both`, `left_only`, `right_only`).
2. Phát hiện và in ra các bản ghi `left_only` có mã trạm không tồn tại trong danh mục (`2` dòng có `Station_ID == "S99"`, `Sample_ID = [289, 290]`).
3. Tách tập hợp lệ (`_merge == "both"`) để sử dụng cho các bước phân tích tiếp theo.

> **Hàm / cú pháp gợi ý:** `pd.merge(..., on="Station_ID", how="outer", indicator=True)`, `.value_counts()`

### Bài 2 (BT12.2) – Phân tích tổng hợp 3 góc nhìn và kiểm tra tỷ số dòng `K_I` [30 phút]

Ghép `measurements.csv` với `stations.csv` theo `Station_ID` (`288` dòng × `13` cột). Tính cột `Power_W = Pump_Voltage_V * Pump_Current_A` và `K_I = Pump_Current_A / Pump_RatedCurrent_A`. Thực hiện phân tích theo **3 góc nhìn**:
1. **Theo trạm:** Bảng 12 trạm gồm tọa độ `(X_m, Y_m)`, `Pump_ID`, độ ẩm đất TB, số giờ `ON`, công suất TB khi `ON` và `K_I` lớn nhất.
2. **Theo thời gian (24 giờ):** Chuỗi nhiệt độ TB, độ ẩm đất TB và tổng công suất tức thời của cả 12 máy bơm theo từng giờ.
3. **Toàn hệ thống:** Tổng số bản ghi `ON` (`61/288`), nhiệt độ TB (`27.51 °C`), độ ẩm đất TB (`36.07%`), công suất TB khi có bơm chạy (`17.95 W`).

> **Hàm / cú pháp gợi ý:** `pd.merge()`, `pd.to_datetime()`, `.groupby("Station_ID")`, `.groupby("Hour")`

### Bài 3 (BT12.3) – Làm mượt chuỗi thời gian bằng trung bình trượt (`Moving Average`) [25 phút]

Trích xuất chuỗi 24 giờ `SoilMoisture_pct` (và `Temperature_C`) của trạm `S01` từ `measurements.csv`:
1. Tính đường trung bình trượt cửa sổ 3 giờ bằng `.rolling(window=3, min_periods=1).mean()`.
2. Vẽ trên cùng một biểu đồ: chuỗi dữ liệu gốc (nét mảnh, có đánh dấu điểm) và đường trung bình trượt 3 giờ (nét đậm).
3. Nhận xét vai trò của trung bình trượt trong việc làm rõ xu hướng biến thiên khi tín hiệu cảm biến có dao động nhỏ.

> **Hàm / cú pháp gợi ý:** `.rolling(window=3, min_periods=1).mean()`, `plt.plot()`, `plt.legend()`

### Bài 4 (BT12.4) – Dự báo xu hướng bằng hồi quy tuyến tính đơn giản và đánh giá `MAE` [35 phút]

> **Nguyên tắc chuỗi thời gian:** Phải chia tập huấn luyện và tập kiểm tra **theo trình tự thời gian** (không trộn ngẫu nhiên `shuffle`).

Trên chuỗi 24 giờ của trạm `S01` (`t = 0, 1, ..., 23`):
1. Chia dữ liệu thành **18 giờ đầu (`00:00 – 17:00`)** để ước lượng đường thẳng hồi quy `y_hat = a * t + b` (dùng `np.polyfit(t_train, y_train, 1)` hoặc `LinearRegression` của `scikit-learn`) và **6 giờ cuối (`18:00 – 23:00`)** để kiểm thử.
2. Tính sai số tuyệt đối trung bình `MAE = mean(|y_test - y_pred|)` trên 6 giờ cuối cho hai chuỗi:
   - Chuỗi `Temperature_C`: `a = 0.7331`, `b = 21.18`, `MAE = 9.70 °C`.
   - Chuỗi `SoilMoisture_pct`: `a = 0.1260`, `b = 34.22`, `MAE = 4.55 %`.
3. Vẽ đồ thị đối chiếu giá trị thực tế và đường dự báo trên đoạn `18:00 – 23:00`, đồng thời giải thích **giới hạn của mô hình tuyến tính** khi dữ liệu biến thiên theo chu kỳ ngày đêm hoặc chịu tác động đóng/ngắt máy bơm.

> **Hàm / cú pháp gợi ý:** `np.polyfit(x, y, 1)`, `np.mean(np.abs(y_true - y_pred))`, `plt.axvline(17.5)`

### Bài 5 (BT12.5) – Tổng hợp báo cáo kỹ thuật tích hợp và biểu đồ đa góc nhìn [35 phút]

Viết chương trình chính `final_pipeline.py` (tổ chức rõ thành các hàm: đọc & kiểm định → ghép bảng & phân tích → vẽ bảng điều khiển `dashboard_12_stations.png` gồm 2 × 2 biểu đồ con → xuất báo cáo tổng hợp `final_report.csv` và `final_summary.txt`):
- Biểu đồ `(1,1)`: Nhiệt độ và độ ẩm đất trung bình toàn hệ thống theo 24 giờ (dùng `twinx()` hoặc tách rõ đơn vị).
- Biểu đồ `(1,2)`: So sánh độ ẩm đất trung bình 12 trạm (`Bar`) kèm ngưỡng `30%`.
- Biểu đồ `(2,1)`: Chuỗi `SoilMoisture_pct` + trung bình trượt 3 giờ của trạm khô nhất (`S11`).
- Biểu đồ `(2,2)`: Đối chiếu thực tế và dự báo hồi quy tuyến tính 6 giờ cuối của `S01` kèm giá trị `MAE`.

> **Hàm / cú pháp gợi ý:** `plt.subplots(2, 2, figsize=(12, 8))`, `plt.tight_layout()`, `plt.savefig()`

---

### Bài mở rộng (BT12.6 – Không bắt buộc, điểm cộng) – Thuật toán Dijkstra tìm đường đi ngắn nhất giữa hai trạm

> **Làm rõ bản chất thuật toán:** Thuật toán **Dijkstra** tìm **đường đi ngắn nhất giữa hai nút xác định** trên đồ thị có trọng số không âm (ví dụ tìm tuyến cáp ngắn nhất từ tủ nguồn tại `S01` đến trạm `S12`); đây **không phải** thuật toán bố trí vị trí trạm tối ưu hay bài toán đi qua tất cả các trạm.

Đọc tệp `data/He_12_Tram/station_graph.csv` (21 cạnh vô hướng, trọng số `Distance_m > 0`) và cài đặt hàm `dijkstra(graph, start, end)` bằng hàng đợi ưu tiên `heapq`. Kiểm thử tìm đường đi ngắn nhất từ `S01` đến `S12`:

<pre>
Đường đi ngắn nhất từ S01 đến S12: S01 -> S06 -> S07 -> S12
Tổng chiều dài tuyến cáp ngắn nhất: 38.28 m
</pre>

> **Hàm / cú pháp gợi ý:** `import heapq`, `heapq.heappush`, `heapq.heappop`, từ điển danh sách kề

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU & CHUẨN BỊ ĐỒ ÁN CUỐI KỲ)

### Bài tập về nhà 1 (HW12.1 – Phần bắt buộc của sản phẩm cuối kỳ) – Hoàn thiện quy trình xử lý và nhận xét kỹ thuật

Chạy toàn bộ quy trình từ `measurements_missing.csv` + `stations.csv`: kiểm định đầy đủ (thiếu, `S99`, ngoài miền, bất đồng bộ `ON/OFF`), thống kê 12 trạm, xuất tối thiểu 2 biểu đồ trực quan và viết báo cáo nhận xét kỹ thuật (tối đa 1 trang) nêu rõ các trạm cần ưu tiên bảo trì hoặc kiểm tra nguồn/máy bơm.

> **Hàm / cú pháp gợi ý:** Tích hợp `Pandas`, `NumPy`, `Matplotlib`

### Bài tập về nhà 2 (HW12.2 – Phần vận dụng mở rộng) – Đánh giá sai số dự báo trên 3 trạm khác nhau

Áp dụng hàm hồi quy tuyến tính (chia `18/6` theo thời gian) ở BT12.4 cho 3 trạm `S01`, `S06`, `S12`. Lập bảng so sánh `MAE` của 3 trạm và giải thích vì sao trạm có chu kỳ bật/tắt bơm mạnh hơn lại có sai số dự báo tuyến tính lớn hơn.

> **Hàm / cú pháp gợi ý:** Vòng lặp qua `["S01", "S06", "S12"]`, `np.polyfit`, bảng so sánh `MAE`

### Bài tập về nhà 3 (HW12.3 – Chuẩn bị báo cáo đồ án) – Hoàn thiện mã nguồn và tài liệu nộp LMS

Kiểm tra lại toàn bộ thư mục dự án cá nhân trước khi nộp lên LMS để đủ điều kiện dự thi cuối kỳ: mã nguồn chạy không lỗi trên dữ liệu chuẩn, các biểu đồ xuất ảnh rõ nét, có chú thích đầy đủ và không chứa mã thử nghiệm thừa.

> **Hàm / cú pháp gợi ý:** Kiểm thử lại toàn bộ kịch bản từ đầu (`Run All`)
