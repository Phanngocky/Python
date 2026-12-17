# BUỔI 12: ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md)
- **Vị trí trong tiến trình 12 buổi:** Buổi tổng hợp cuối học phần – kết nối trọn vẹn `Python thuần + NumPy + Matplotlib + Pandas` thành một **chương trình phân tích hệ thống 12 trạm hoàn chỉnh**.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Kết hợp bảng cấu hình (`stations.csv`) và dữ liệu đo (`measurements_missing.csv` / `measurements.csv`) bằng `pd.merge(..., how="outer", indicator=True)` để phát hiện mã trạm không khớp (`S99`).
2. Phân tích dữ liệu đồng thời theo **3 góc nhìn** (theo trạm, theo thời gian 24 giờ, toàn hệ thống) và tính các đại lượng dẫn xuất `Power_W`, `K_I`.
3. Làm mượt chuỗi thời gian bằng trung bình trượt (`rolling(3)`) và thực hiện dự báo minh họa bằng hồi quy tuyến tính đơn giản (chia `18/6` theo đúng trình tự thời gian, đánh giá bằng `MAE`).
4. Xây dựng được **sản phẩm tích hợp cuối buổi (`final_pipeline.py`)** tự động chạy từ đầu đến cuối: đọc → kiểm định → ghép bảng → thống kê → trực quan hóa → xuất báo cáo kỹ thuật có căn cứ.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| `pd.merge()`, trung bình trượt `rolling()`, hồi quy tuyến tính chia theo thời gian, `MAE`, thuật toán Dijkstra (Chương 12) | `DataFrame`, lọc, xử lý thiếu, `groupby().agg()` (Buổi 11); vẽ `Subplots` (Buổi 10); kiểm tra bất thường (Buổi 09) | Ghép nối toàn quy trình phân tích tích hợp thành một chương trình hoàn chỉnh |

> **Giới hạn phạm vi bắt buộc:** Không yêu cầu tối ưu siêu tham số, chọn mô hình học máy phức tạp hay huấn luyện mạng học sâu (*Deep Learning*). Thuật toán **Dijkstra** là **bài mở rộng không bắt buộc**.

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `pandas`, `numpy`, `matplotlib` (và `heapq` cho bài mở rộng Dijkstra).
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** `stations.csv`, `measurements.csv` (288 dòng), `measurements_missing.csv` (288 dòng), `station_graph.csv` (21 cạnh) tại [`data/He_12_Tram/`](data/He_12_Tram/).

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_12.1 – Kết hợp dữ liệu nhiều nguồn (`merge`) và kiểm tra mã trạm không khớp `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Dữ liệu đo từ thực địa (`measurements_missing.csv`) cần được đối chiếu với danh mục trạm chuẩn (`stations.csv`) để bổ sung tọa độ `(X_m, Y_m)` và thông số máy bơm định mức, đồng thời phát hiện ngay mã trạm lạ (`S99`).
- **Mục tiêu:** Dùng `pd.merge(..., how="outer", indicator=True)` để kiểm định khóa ghép `Station_ID` trước khi phân tích.
- **Kiến thức và cú pháp sử dụng:** `pd.merge()`, `how="outer"`, `indicator=True`, `.value_counts()`.
- **Dữ liệu đầu vào:** `measurements_missing.csv` (288 dòng) và `stations.csv` (12 dòng).
- **Yêu cầu thực hiện:**
  1. Đọc hai tệp CSV bằng `pd.read_csv()` và kiểm tra tính duy nhất của khóa trạm `assert df_st["Station_ID"].is_unique` trước khi ghép.
  2. Thực hiện `merged = pd.merge(df_miss, df_st, on="Station_ID", how="outer", indicator=True, validate="many_to_one")`.
  3. In bảng đếm trạng thái `_merge` (`both=286`, `left_only=2`, `right_only=0`).
  4. Lọc và in riêng danh sách `left_only` (`Station_ID == "S99"`, `Sample_ID = [145, 277]`), kiểm tra `S01` còn `22` bản ghi, và tách `valid_data = merged.loc[merged["_merge"] == "both"].copy()` (`assert len(valid_data) == 286`) để phân tích tiếp (không xóa `S99` khỏi tệp gốc).
- **Kết quả đầu ra & Kiểm thử:**
  - `_merge == "both"`: `286` dòng; `_merge == "left_only"`: `2` dòng (`Sample_ID = 145, 277`); `_merge == "right_only"`: `0` dòng.
- **Câu hỏi nhận xét:** Nếu dùng `how="inner"` ngay từ đầu thay vì `how="outer", indicator=True`, rủi ro kỹ thuật gì có thể xảy ra?
- **Bảng kiểm chất lượng thực hiện:** Dùng đúng `outer + indicator=True` (3đ), phát hiện chính xác 2 dòng `S99` và tình trạng thiếu 2 dòng của `S01` (4đ), tách đúng tập hợp lệ (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `pd.merge(..., on="Station_ID", how="outer", indicator=True)`, `.value_counts()`

### BT_TL_12.2 – Phân tích tổng hợp 3 góc nhìn và kiểm tra tỷ số dòng `K_I` `[M3 – Kết hợp | 25 phút]`
- **Bối cảnh kỹ thuật:** Một báo cáo vận hành hệ thống cần đồng thời trả lời: trạm nào khô nhất, khung giờ nào nóng nhất và tổng thể hệ thống tiêu thụ công suất tức thời ra sao.
- **Mục tiêu:** Ghép `measurements.csv` với `stations.csv`, tính `Power_W` và `K_I` rồi tổng hợp đủ 3 góc nhìn.
- **Kiến thức và cú pháp sử dụng:** `pd.merge()`, `pd.to_datetime()`, `.dt.hour`, `.groupby().agg()`.
- **Dữ liệu đầu vào:** `measurements.csv` (288 dòng) và `stations.csv` (12 dòng).
- **Yêu cầu thực hiện:**
  1. Ghép bảng (`288 × 13` cột), tính công suất tức thời `Power_W = Pump_Voltage_V * Pump_Current_A` (không suy diễn thành điện năng tiêu thụ `Wh`), `Power_ON_W = df["Power_W"].where(df["Pump_Command"] == "ON")` (lọc theo đúng trạng thái lệnh `ON`, không dùng `Power_W > 0`), và tỷ số dòng `K_I = Pump_Current_A / Pump_RatedCurrent_A` lấy từ dữ liệu cấu hình từng trạm.
  2. *Góc nhìn 1 – Theo trạm (12 dòng):* `X_m`, `Y_m`, `Pump_ID`, `Moist_Mean`, `ON_Samples`, `Power_ON_Mean` (để `NaN` nếu trạm không có mẫu `ON`), `K_I_Max`.
  3. *Góc nhìn 2 – Theo thời gian (24 dòng):* nhiệt độ TB, độ ẩm đất TB và `Total_Power_W` (tổng công suất tức thời của cả 12 máy bơm tại cùng thời điểm lấy mẫu, không phải điện năng Wh) theo từng giờ `00–23`.
  4. *Góc nhìn 3 – Toàn hệ thống:* tổng mẫu `ON` (`61/288`), nhiệt độ TB (`27.51 °C`), độ ẩm đất TB (`36.07%`), công suất TB khi có bơm chạy (`17.95 W`).
- **Kết quả đầu ra & Kiểm thử:** Khớp trạm khô nhất `S11` (`34.23%`), hai trạm có `ON_Samples` lớn nhất đồng hạng là `S06` và `S12` (`7` mẫu), toàn hệ thống `61` mẫu `ON`.
- **Câu hỏi nhận xét:** Vì sao khi tính `Power_ON_Mean` theo từng trạm ta phải lọc riêng các mẫu `Pump_Command == "ON"` thay vì lấy trung bình cả 24 giờ?
- **Bảng kiểm chất lượng thực hiện:** Ghép bảng và tính đúng `Power_W`, `K_I` (3đ), đủ 3 góc nhìn khớp số liệu đối chiếu (5đ), trình bày bảng rõ đơn vị và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `pd.merge()`, `pd.to_datetime()`, `.dt.hour`, `.groupby().agg()`

### BT_TL_12.3 – Làm mượt chuỗi thời gian bằng trung bình trượt (`Moving Average`) `[M3 – Kết hợp | 25 phút]`
- **Bối cảnh kỹ thuật:** Dữ liệu cảm biến theo giờ có dao động nhỏ; trung bình trượt giúp quan sát xu hướng biến thiên mượt hơn.
- **Mục tiêu:** Áp dụng trung bình trượt cốt lõi `.rolling(window=3).mean()` (và so sánh tùy chọn mở rộng `min_periods=1`) trên chuỗi 24 giờ của trạm `S01`, rồi đối chiếu trực quan với dữ liệu gốc.
- **Kiến thức và cú pháp sử dụng:** `.sort_values("Timestamp")`, `.rolling(window=3, min_periods=1).mean()`, `plt.plot()`.
- **Dữ liệu đầu vào:** Chuỗi 24 giờ `SoilMoisture_pct` của `S01` từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Lọc `S01` và sắp xếp tăng dần theo `Timestamp` (xác nhận đủ 24 điểm).
  2. Tính cột cốt lõi `Moist_MA3 = s01["SoilMoisture_pct"].rolling(window=3).mean()` (**trung bình trượt lùi** trên cửa sổ đủ 3 mẫu, nên 2 mốc đầu là `NaN`); sau đó thử thêm tùy chọn mở rộng `min_periods=1` nếu chấp nhận cửa sổ chưa đủ 3 mẫu ở đầu chuỗi.
  3. Vẽ trên cùng một biểu đồ: đường gốc (nét mảnh, đánh dấu điểm) và đường `Moist_MA3` (nét đậm), kèm 2 vạch ngưỡng `30%` và `40%`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Cốt lõi (`rolling(window=3).mean()`):* 2 điểm đầu tiên (`00:00`, `01:00`) là `NaN`, điểm thứ 3 (`02:00`) bằng `35.20%`.
  - *Mở rộng (`min_periods=1`):* 2 điểm đầu không bị `NaN` (`36.00%`, `35.58%`, `35.20%`).
- **Câu hỏi nhận xét:** Nếu tăng cửa sổ trượt từ `3` giờ lên `8` giờ thì đường mượt hơn nhưng xảy ra hạn chế gì về độ trễ phản ứng?
- **Bảng kiểm chất lượng thực hiện:** Lọc và sắp xếp đúng thứ tự thời gian (2đ), tính đúng `rolling(3)` không `NaN` đầu chuỗi (3đ), biểu đồ đủ nhãn/đơn vị/chú giải (3đ), nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `.sort_values("Timestamp")`, `.rolling(window=3, min_periods=1).mean()`, `plt.plot()`

### BT_TL_12.4 – Dự báo xu hướng bằng hồi quy tuyến tính đơn giản và đánh giá `MAE` `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Xây dựng mô hình hồi quy tuyến tính **minh họa** quy trình chia tập theo thời gian và đánh giá sai số bằng `MAE` (không phải mô hình dự báo vận hành đáng tin cậy cho chuỗi chu kỳ phi tuyến).
- **Mục tiêu:** Chia tập huấn luyện/kiểm tra `18/6` theo đúng trình tự thời gian (không trộn ngẫu nhiên), khớp đường thẳng hồi quy `y_hat = a * t + b` và tính `MAE`.
- **Kiến thức và cú pháp sử dụng:** `np.polyfit(t_train, y_train, 1)`, `np.mean(np.abs(y_test - y_pred))`, `plt.axvline(17.5)`.
- **Dữ liệu đầu vào:** Chuỗi 24 giờ `Temperature_C` và `SoilMoisture_pct` của `S01` (`t = 0..23`).
- **Yêu cầu thực hiện:**
  1. Đọc `t_train`, `t_test` sau khi kiểm tra đủ `24` mẫu (`assert len(t_train) == 18 and len(t_test) == 6`).
  2. Ước lượng `a, b` bằng `np.polyfit(..., 1)` trên 18 giờ đầu và dự báo cho 6 giờ cuối.
  3. Tính `MAE` trên đúng `6` mẫu kiểm tra cho cả hai chuỗi và vẽ biểu đồ phân biệt đường thực tế, đường dự báo cùng vạch `axvline(17.5)`.
- **Kết quả đầu ra & Kiểm thử (đối chiếu chính xác trên `S01`):**
  - `Temperature_C`: `a = 0.7331`, `b = 21.18`, `MAE = 9.70 °C`.
  - `SoilMoisture_pct`: `a = 0.1260`, `b = 34.22`, `MAE = 4.55 %`.
- **Câu hỏi nhận xét:** Vì sao mô hình đường thẳng lại cho sai số `MAE` đáng kể khi dự báo nhiệt độ buổi tối (`18:00–23:00`) từ xu hướng tăng của ban ngày (`00:00–17:00`)?
- **Bảng kiểm chất lượng thực hiện:** Chia đúng `18/6` theo thời gian (3đ), tính đúng hệ số và `MAE` khớp đối chiếu (3đ), vẽ đồ thị phân tách rõ vùng train/test (2đ), phân tích đúng giới hạn mô hình tuyến tính (2đ).

> **Hàm / cú pháp gợi ý:** `np.polyfit(t_train, y_train, 1)`, `np.mean(np.abs(y_test - y_pred))`, `plt.axvline(17.5)`

### BT_TL_12.5 (Sản phẩm tích hợp cuối học phần) – Chương trình phân tích hoàn chỉnh hệ thống 12 trạm `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Đây là sản phẩm chứng minh sinh viên kết nối được toàn bộ kiến thức 12 buổi thành một công cụ phân tích dữ liệu kỹ thuật hoàn chỉnh.
- **Mục tiêu:** Xây dựng tệp chương trình `final_pipeline.py` tổ chức thành các hàm rõ ràng, thực thi khép kín 6 bước từ tệp thô đến báo cáo và bảng điều khiển trực quan.
- **Kiến thức và cú pháp sử dụng:** Tích hợp `def`, `pandas`, `numpy`, `matplotlib`, `with open`.
- **Dữ liệu đầu vào:** `stations.csv`, `measurements.csv` và `measurements_missing.csv`.
- **Yêu cầu thực hiện (6 bước bắt buộc trong `final_pipeline.py`):**
  1. `audit_raw_data(miss_path, st_path)`: đọc `measurements_missing.csv` bằng `keep_default_na=False, na_values=[""]` để tách đúng **5 nhóm lỗi** (tổng `22` bản ghi): ô trống thực (`8`: `[15, 29, 42, 55, 140, 175, 190, 225]`), sai kiểu (`2`: `[68, 210]`), ngoài miền `[0, 50] °C` / `[0, 100]%` (`3`: `[80, 152, 235]`), mã trạm `S99` (`2`: `[145, 277]`), bất đồng bộ lệnh–điện (`7`: `[16, 23, 36, 58, 92, 143, 161]`), lưu cả số lượng và danh sách `Sample_ID` từng nhóm.
  2. `load_and_merge(meas_path, st_path)`: nạp và ghép dữ liệu chuẩn `measurements.csv` với `stations.csv` (`validate="many_to_one"`), tạo cột `Power_W`, `Power_ON_W` (`where(Pump_Command == "ON")`), `K_I`.
  3. `compute_summaries(df)`: trả về `(st_summary, hourly_summary)` gồm bảng 12 trạm (`Station_ID`, `X_m`, `Y_m`, `Pump_ID`, `Moist_Mean`, `ON_Samples`, `Power_ON_Mean`, `K_I_Max`) và bảng 24 giờ (`Hour`, `Temp_Mean`, `Moist_Mean`, `Total_Power_W`).
  4. `run_forecast_demo(df, station_id="S01")`: kiểm tra đủ `24` mẫu, chạy hồi quy tuyến tính `18/6` (`np.polyfit`) và trả về `dict` chứa `y_test`, `y_pred`, `mae`, `a`, `b`.
  5. `export_dashboard(df, st_summary, hourly_summary, forecast_info, out_png="output/dashboard_12_stations.png")`: vẽ bảng điều khiển `2 × 2` (`figsize=(12, 8)`, `dpi=150`), đóng hình `plt.close(fig)` sau khi lưu.
  6. `export_reports(st_summary, hourly_summary, audit_info, forecast_info)`: xuất `output/final_station_report.csv` (12 trạm) và `output/final_summary.txt` (thống kê 5 nhóm lỗi, số mẫu `ON`, nhiệt độ/độ ẩm TB hệ thống, trạm khô nhất, trạm `ON` cao nhất, `MAE` và 2–3 khuyến nghị kỹ thuật).
  - *Mã khung chuẩn `final_pipeline.py` (tại lớp sinh viên hoàn thiện 2–3 hàm trọng tâm trong 40 phút; các hàm còn lại hoàn thiện ở nhà làm cầu nối sang Project cuối kỳ):*

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def audit_raw_data(miss_path, st_path):
    # TODO: Trả về dict thống kê 5 nhóm lỗi (số lượng + danh sách Sample_ID)
    pass

def load_and_merge(meas_path, st_path):
    # TODO: Đọc, kiểm tra is_unique, merge(validate="many_to_one"), tính Power_W, Power_ON_W, K_I
    pass

def compute_summaries(df):
    # TODO: Trả về (st_summary 12 dòng, hourly_summary 24 dòng)
    pass

def run_forecast_demo(df, station_id="S01"):
    # TODO: Chia 18/6 theo thời gian, np.polyfit, trả về dict (y_test, y_pred, mae, a, b)
    pass

def export_dashboard(df, st_summary, hourly_summary, forecast_info, out_png="output/dashboard_12_stations.png"):
    # TODO: Vẽ subplots 2x2 độc lập đơn vị, lưu dpi=150 và plt.close(fig)
    pass

def export_reports(st_summary, hourly_summary, audit_info, forecast_info):
    # TODO: Xuất output/final_station_report.csv và output/final_summary.txt
    pass

def main():
    audit_info = audit_raw_data("data/measurements_missing.csv", "data/stations.csv")
    df = load_and_merge("data/measurements.csv", "data/stations.csv")
    st_summary, hourly_summary = compute_summaries(df)
    forecast_info = run_forecast_demo(df, station_id="S01")
    export_dashboard(df, st_summary, hourly_summary, forecast_info)
    export_reports(st_summary, hourly_summary, audit_info, forecast_info)

if __name__ == "__main__":
    main()
```
- **Kết quả đầu ra & Kiểm thử:** Chạy một lệnh `python final_pipeline.py` không lỗi, sinh đủ 3 tệp sản phẩm (`dashboard_12_stations.png`, `final_station_report.csv`, `final_summary.txt`).
- **Câu hỏi nhận xét:** Dựa trên kết quả chạy `final_pipeline.py`, hãy nêu 2 khuyến nghị kỹ thuật cụ thể (trạm nào cần ưu tiên kiểm tra tưới/bảo trì, và dấu hiệu bất thường nào trong `measurements_missing.csv` cần kiểm tra thực địa trước tiên).
- **Bảng kiểm chất lượng thực hiện:** Tổ chức chương trình mô-đun rõ 6 bước (2đ), kiểm định & thống kê chính xác (3đ), biểu đồ `2 × 2` đúng kỹ thuật không trộn đơn vị (2.5đ), xuất đủ tệp báo cáo chạy không lỗi (1.5đ), nhận xét kỹ thuật có căn cứ số liệu (1đ).


> **Hàm / cú pháp gợi ý:** `def`, `pandas`, `numpy`, `plt.subplots(2, 2)`, `plt.savefig(..., dpi=150)`, `.to_csv()`

### BT_TL_12.6 (Mở rộng – Không bắt buộc, điểm cộng) – Thuật toán Dijkstra tìm đường đi ngắn nhất giữa hai trạm `[M5 – Mở rộng]`
- **Bản chất kỹ thuật:** Thuật toán **Dijkstra** tìm **đường đi ngắn nhất giữa hai nút xác định** trên đồ thị có trọng số không âm (`Distance_m > 0`); đây **không phải** thuật toán bố trí vị trí trạm tối ưu hay bài toán đi qua tất cả 12 trạm.
- **Yêu cầu & Kiểm thử:** Khởi tạo đủ 12 nút từ `stations.csv` trước khi thêm 21 cạnh **vô hướng** từ `data/He_12_Tram/station_graph.csv` (không tính lại hay làm tròn trọng số trước khi chạy), cài đặt `dijkstra(graph, start, end)` bằng `heapq` có xử lý đủ các trường hợp biên: mã trạm không tồn tại, `start == end`, và không có đường đi. Kiểm thử `S01 -> S12` → tổng chiều dài **`38.28 m`** theo trọng số `Distance_m` trong tệp (có **2 tuyến đồng ngắn nhất**: `S01 -> S06 -> S07 -> S12` và `S01 -> S06 -> S11 -> S12`); kiểm thử biên `S01 -> S01` → `0.00 m`.

> **Hàm / cú pháp gợi ý:** `import heapq`, `heapq.heappush()`, `heapq.heappop()`, từ điển danh sách kề


---

## 6. Bài tập về nhà (Chuẩn bị đồ án cuối kỳ)

### BT_VN_12.1 (Bài A – Củng cố / Phần bắt buộc cuối kỳ) – Hoàn thiện báo cáo kỹ thuật 1 trang
- **Mục tiêu:** Rèn kỹ năng trình bày kết quả phân tích dữ liệu thành kết luận kỹ thuật ngắn gọn, có dẫn chứng số liệu.
- **Yêu cầu:** Từ kết quả của `final_pipeline.py`, viết báo cáo nhận xét tối đa 1 trang gồm 4 phần: (1) chất lượng dữ liệu (số bản ghi, 5 nhóm lỗi, danh sách `Sample_ID` cần kiểm tra), (2) xếp hạng 3 trạm khô nhất (`st_summary.nsmallest(3, "Moist_Mean")`), (3) đánh giá tình trạng máy bơm (`ON`, `Power_ON_Mean`, `K_I_Max`, dấu hiệu bất thường), (4) 2–3 khuyến nghị kiểm tra kỹ thuật có dẫn chứng số liệu (không kết luận chắc chắn thiết bị hỏng chỉ từ dữ liệu mô phỏng).

> **Hàm / cú pháp gợi ý:** Tích hợp `Pandas`, `NumPy`, `Matplotlib`, báo cáo kỹ thuật có dẫn chứng

### BT_VN_12.2 (Bài B – Mở rộng (khuyến khích)) – So sánh sai số dự báo `MAE` trên 3 trạm `S01`, `S06`, `S12`
- **Mục tiêu:** Thấy rõ độ nhạy của hồi quy tuyến tính trước đặc trưng dao động của từng trạm.
- **Yêu cầu & Kiểm thử:** Sau khi hoàn thiện `run_forecast_demo()`, gọi lại hàm cho 3 trạm `S01`, `S06`, `S12` trên cả `Temperature_C` và `SoilMoisture_pct`, lập bảng `Station_ID | MAE_Temperature | MAE_Moisture` và giải thích nguyên nhân chênh lệch dựa trên đặc điểm biến thiên dữ liệu.

> **Hàm / cú pháp gợi ý:** Vòng lặp qua `["S01", "S06", "S12"]`, `run_forecast_demo()`, bảng so sánh `MAE`

### BT_VN_12.3 (Bài C – Hoàn thiện sản phẩm nộp LMS (bắt buộc)) – Đóng gói và kiểm thử toàn bộ mã nguồn đồ án
- **Mục tiêu:** Bảo đảm sản phẩm cuối kỳ chạy lặp lại ổn định trên máy chấm của giảng viên.
- **Yêu cầu:** Quy ước đường dẫn theo thư mục làm việc (`data/stations.csv` nếu chạy từ `Buoi_12/`, `data/He_12_Tram/stations.csv` nếu chạy từ `Thuc_Hanh/`), tự tạo thư mục đầu ra nếu chưa có, chạy lại từ đầu (`Run All` / `python final_pipeline.py`) không lỗi, không dùng đường dẫn tuyệt đối.

> **Hàm / cú pháp gợi ý:** Đường dẫn tương đối `data/He_12_Tram/...`, chạy kiểm thử từ đầu (`Run All`)


---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK01–SK11):** Nhận một tập dữ liệu đo thực tế, tự lựa chọn công cụ Python phù hợp, kiểm định chất lượng dữ liệu, phân tích đa góc nhìn, trực quan hóa chuẩn kỹ thuật và trình bày kết luận có căn cứ.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Hoàn thiện sản phẩm)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 12 / Sản phẩm tích hợp (thang 10 điểm):**
  - Đọc, kiểm định đầy đủ lỗi và ghép bảng có kiểm tra khóa (`S99`): `2.0 đ`
  - Tính toán, thống kê 3 góc nhìn và dự báo `18/6 + MAE` chính xác: `3.0 đ`
  - Biểu đồ `dashboard` tách trục đơn vị, rõ ràng, đúng mục đích: `2.0 đ`
  - Cấu trúc mã nguồn mô-đun (`final_pipeline.py`) chạy khép kín không lỗi: `1.5 đ`
  - Nhận xét kỹ thuật và giới hạn mô hình có căn cứ số liệu: `1.5 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_12.1–BT_TL_12.3) | *Khá* (BT_TL_12.4) | *Tốt* (BT_TL_12.5 chạy khép kín + báo cáo có căn cứ) | *Mở rộng* (BT_TL_12.6 Dijkstra + BT_VN_12.2).
- **Đánh giá bảo vệ Project cuối kỳ:** Thực hiện chấm điểm theo [Rubric đánh giá Project cuối kỳ](README.md#rubric-đánh-giá-project-cuối-kỳ) (`P = (P1 + P2) / 2`, gồm Sản phẩm `P1 = 10`, Vấn đáp `P2.1 = 8` và Sáng tạo/mở rộng `P2.2 = 2`).
