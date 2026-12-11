# BUỔI 07: XỬ LÝ DỮ LIỆU BẰNG PYTHON THUẦN

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 8 – Xử lý dữ liệu bằng Python thuần](../Ly_Thuyet/Chuong_08_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md)
- **Mục tiêu trọng tâm:** Tổng hợp các kỹ năng Python thuần (`list`, `dict`, `def`, `csv`, vòng lặp, `sorted`) để duyệt, lọc, tìm kiếm, sắp xếp và thống kê toàn bộ 12 trạm trên `measurements.csv` (288 bản ghi), tạo nền tảng đối chiếu trực tiếp với `NumPy` và `Pandas` ở các buổi sau.
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/stations.csv`](data/He_12_Tram/stations.csv) và [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) (không sử dụng NumPy hay Pandas trong buổi này).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT7.1) – Duyệt và truy xuất thông tin đồng bộ của 12 trạm [20 phút]

Viết chương trình dùng `csv.DictReader` đọc `stations.csv` và `measurements.csv`, xây dựng cấu trúc dữ liệu `stations_db` (kế thừa từ BT6.5). In bảng tổng quan 12 trạm gồm: `Station_ID`, tọa độ `(X_m, Y_m)`, `Pump_ID`, số mẫu đo (`24`), giá trị độ ẩm đất ở giờ đầu (`00:00`) và giờ cuối (`23:00`).

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, Nested Dictionary, vòng lặp `for`, `f-string` căn cột

### Bài 2 (BT7.2) – Lọc các bản ghi và trạm có độ ẩm đất `<= 30%` [25 phút]

Từ `measurements.csv` (288 bản ghi), viết hàm `filter_dry_records(records, threshold=30.0)` dùng Python thuần lọc ra toàn bộ bản ghi có `SoilMoisture_pct <= 30.0`. Chương trình in ra:
1. Tổng số bản ghi khô (`20` / `288` bản ghi).
2. Danh sách các mã trạm từng xuất hiện tình trạng đất khô (`<= 30%`) trong ngày (không lặp mã).
3. Kiểm tra xác nhận: tất cả các bản ghi có `SoilMoisture_pct <= 30.0` đều có `Pump_Command == "ON"`.

> **Hàm / cú pháp gợi ý:** List comprehension hoặc `for + if`, `set` (hoặc kiểm tra `not in`), `all()`

### Bài 3 (BT7.3) – Tìm kiếm và sắp xếp 12 trạm theo tiêu chí kỹ thuật [30 phút]

Tính cho từng trạm trong 12 trạm: `Temp_Mean` (nhiệt độ trung bình), `Moist_Mean` (độ ẩm đất trung bình) và `ON_Hours` (số giờ bơm `ON`). Dùng hàm `sorted(..., key=lambda ..., reverse=...)` để:
1. Sắp xếp 12 trạm theo **độ ẩm đất trung bình tăng dần** (tìm trạm khô nhất: `S11` với `34.23%`; ẩm nhất: `S07` với `38.02%`).
2. Sắp xếp 12 trạm theo **số giờ bơm `ON` giảm dần** (trạm bật bơm nhiều nhất: `S06` với `7` giờ).
3. In Top 3 trạm có nhu cầu tưới cao nhất.

> **Hàm / cú pháp gợi ý:** `sorted()`, `key=lambda`, `reverse=True`, cắt lát `[:3]`

### Bài 4 (BT7.4) – Thống kê thông số điện máy bơm riêng từng trạm [35 phút]

Viết hàm `station_pump_stats(records)` tính riêng cho từng trạm (chỉ xét các bản ghi có `Pump_Command == "ON"`):
- Số giờ `ON`.
- Điện áp trung bình khi `ON` (`V`).
- Dòng điện trung bình và lớn nhất khi `ON` (`A`).
- Công suất tức thời trung bình khi `ON` (`W`, tính theo `P = U × I`).

Lưu ý xử lý trường hợp an toàn nếu một trạm có `0` giờ `ON` (tránh chia cho 0). In bảng kết quả cho cả 12 trạm.

> **Hàm / cú pháp gợi ý:** `def`, lọc theo `Pump_Command == "ON"`, `sum`, `max`, kiểm tra `len > 0`

### Bài 5 (BT7.5) – Chương trình tổng hợp báo cáo vận hành 12 trạm bằng Python thuần [40 phút]

Kết hợp các hàm ở BT7.1–BT7.4 thành một chương trình hoàn chỉnh đọc `stations.csv` và `measurements.csv`, thực hiện:
1. Tính tổng hợp toàn hệ thống: tổng số bản ghi (`288`), tổng số bản ghi `ON` (`61`) và `OFF` (`227`), nhiệt độ TB (`27.51 °C`), độ ẩm đất TB (`36.07%`).
2. Xếp hạng 12 trạm theo độ ẩm đất trung bình tăng dần.
3. Xuất toàn bộ bảng tổng hợp 12 trạm ra tệp `pure_python_summary.csv`.

> **Hàm / cú pháp gợi ý:** Tổ chức chương trình nhiều hàm `def`, `csv.DictWriter`, `if __name__ == "__main__":`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW7.1 – Củng cố) – Tìm kiếm bản ghi theo khoảng thời gian và mã trạm

Viết hàm `query_records(records, station_id, start_hour, end_hour)` lọc các bản ghi của một trạm cụ thể trong khoảng giờ `[start_hour, end_hour]` (ví dụ `S01` từ `08:00` đến `16:00`) và in bảng nhiệt độ, độ ẩm đất, lệnh bơm theo từng giờ.

> **Hàm / cú pháp gợi ý:** Tách giờ từ chuỗi `Timestamp` (`int(ts[11:13])`), `for`, `if`

### Bài tập về nhà 2 (HW7.2 – Mở rộng tùy chọn) – Tính tổng chiều dài tuyến cáp kết nối theo thứ tự lưới

Đọc tọa độ `(X_m, Y_m)` từ `stations.csv`, tính tổng chiều dài đoạn thẳng nối lần lượt các trạm theo hàng ngang (`S01->S02->S03->S04`, `S05->...->S08`, `S09->...->S12`) cộng các đoạn nối dọc giữa 3 hàng. Bài tập này minh họa bài toán hình học lưới trạm trước khi tiếp cận đồ thị đường đi ngắn nhất ở Buổi 12.

> **Hàm / cú pháp gợi ý:** `math.hypot(x2 - x1, y2 - y1)`, vòng lặp `for`

### Bài tập về nhà 3 (HW7.3 – Cầu nối sang Buổi 08) – So sánh số vòng lặp khi tính công suất 288 mẫu

Ở BT7.4, để tính mảng công suất `P = U * I` và tỷ số `K_I = I / 1.5` trên 288 bản ghi bằng Python thuần, người lập trình phải viết vòng lặp `for` duyệt từng phần tử. Hãy thử cài đặt nhanh phép nhân hai mảng `u * i` bằng thư viện `numpy` trên 5 mẫu đầu tiên và ghi nhận sự khác biệt về độ ngắn gọn của mã nguồn.

> **Hàm / cú pháp gợi ý:** `import numpy as np`, `np.array(...)`
