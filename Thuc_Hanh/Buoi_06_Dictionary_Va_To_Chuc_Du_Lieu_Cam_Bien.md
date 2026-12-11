# BUỔI 06: DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU CẢM BIẾN

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 7 – Dictionary và tổ chức dữ liệu nhiều đối tượng](../Ly_Thuyet/Chuong_07_Dictionary_Va_To_Chuc_Du_Lieu_Nhieu_Doi_Tuong.md)
- **Mục tiêu trọng tâm:** Làm chủ `Dictionary`, `List of Dictionaries` và `Nested Dictionary` để tổ chức, truy vấn, cập nhật và quản lý dữ liệu của 12 trạm giám sát độ ẩm đất và 12 máy bơm DC 12 V (chưa dùng NumPy/Pandas).
- **Tệp dữ liệu chuẩn:** [`data/He_12_Tram/stations.csv`](data/He_12_Tram/stations.csv) và [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv).

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT6.1) – Tạo và truy xuất Dictionary cho một trạm và máy bơm [20 phút]

Khởi tạo một từ điển `station_s01` lưu đầy đủ thông tin của trạm `S01` gồm các khóa: `"Station_ID"`, `"X_m"`, `"Y_m"`, `"Pump_ID"`, `"Pump_RatedVoltage_V"`, `"Pump_RatedCurrent_A"`, `"SoilMoisture_pct"`, `"Pump_Command"`. Viết chương trình:
1. In toàn bộ các cặp `key : value` bằng `.items()`.
2. Truy xuất an toàn bằng `.get()` cho khóa có sẵn (`"Pump_ID"`) và khóa chưa có (`"Last_Maintenance"`, trả về mặc định `"Chưa ghi nhận"`).
3. Tính và thêm khóa mới `"Rated_Power_W"` bằng tích điện áp định mức và dòng điện định mức.

Nhật ký chạy mẫu:

<pre>
Station_ID: S01 | Máy bơm: P01 | Tọa độ: (10, 10) m
Bảo trì gần nhất: Chưa ghi nhận
Công suất định mức bổ sung: 18.00 W
</pre>

> **Hàm / cú pháp gợi ý:** `dict`, `.items()`, `.get(key, default)`, gán khóa mới `d[key] = value`

### Bài 2 (BT6.2) – Truy vấn và cập nhật trạng thái trạm theo dữ liệu đo mới [25 phút]

Viết chương trình nhận vào từ điển `station_s01` ở BT6.1 và cập nhật liên tiếp 2 bản ghi đo mới từ bàn phím (`Temperature_C`, `SoilMoisture_pct`, `Pump_Voltage_V`, `Pump_Current_A`). Sau mỗi lần cập nhật:
- Tự động cập nhật khóa `"Pump_Command"` theo quy tắc vùng trễ `30% / 40%`.
- Tính và cập nhật khóa `"Power_W" = U × I`.
- In lại trạng thái mới nhất của trạm.

Nhật ký chạy mẫu:

<pre>
--- CẬP NHẬT LẦN 1 ---
Độ ẩm đất (%): <b>28.5</b>
Điện áp bơm (V): <b>12.0</b>
Dòng điện bơm (A): <b>1.52</b>
-> S01: SoilMoisture = 28.5% | Pump_Command = ON | Power = 18.24 W
</pre>

> **Hàm / cú pháp gợi ý:** `dict` cập nhật khóa, hàm `next_pump_command`, `f-string`

### Bài 3 (BT6.3) – Quản lý thêm, sửa, xóa trạm trong từ điển nhiều trạm [30 phút]

Tạo từ điển `network` gồm 3 trạm ban đầu (`S01`, `S02`, `S03`) ánh xạ `Station_ID -> dict thông tin trạm`. Viết các thao tác quản lý:
1. **Thêm trạm mới** `S04` (kiểm tra trước để không ghi đè nếu đã tồn tại).
2. **Sửa thông số** tọa độ hoặc dòng định mức của trạm `S02`.
3. **Xóa trạm tạm** `S03` bằng `.pop("S03", None)` và kiểm tra an toàn khi xóa một mã không tồn tại (`S99`).
4. In danh sách các mã trạm còn lại bằng `list(network.keys())`.

> **Hàm / cú pháp gợi ý:** `in`, `not in`, `.pop(key, None)`, `.keys()`

### Bài 4 (BT6.4) – Tổ chức dữ liệu nhiều trạm bằng List of Dictionaries [35 phút]

Viết chương trình đọc tệp `data/He_12_Tram/stations.csv` thành một **List of Dictionaries** `stations_list` (12 phần tử, mỗi phần tử là một `dict` mô tả 1 trạm với các giá trị số đã chuyển sang `int`/`float`). Thực hiện:
1. Duyệt `stations_list` để in danh sách các trạm nằm ở hàng `Y_m == 20` (`S05`, `S06`, `S07`, `S08`).
2. Viết hàm `find_station(stations_list, station_id)` tìm kiếm một trạm theo mã và in thông tin máy bơm tương ứng.
3. So sánh ngắn gọn ưu điểm truy xuất theo khóa của `dict` so với duyệt tuần tự trên `list`.

> **Hàm / cú pháp gợi ý:** `csv.DictReader`, `list` của `dict`, `for`, `if`

### Bài 5 (BT6.5) – Nested Dictionary quản lý trọn vẹn 12 trạm và chuỗi 24 giờ đo [40 phút]

Viết chương trình đọc đồng thời `data/He_12_Tram/stations.csv` và `data/He_12_Tram/measurements.csv` để xây dựng một **Nested Dictionary** `stations_db` có cấu trúc:

```python
stations_db["S01"] = {
    "X_m": 10,
    "Y_m": 10,
    "Pump_ID": "P01",
    "Pump_RatedVoltage_V": 12.0,
    "Pump_RatedCurrent_A": 1.5,
    "records": [
        # danh sách 24 bản ghi đo (mỗi bản ghi là 1 dict) của trạm S01
    ]
}
```

Sau khi nạp xong, cho người dùng nhập một mã trạm bất kỳ (`S01`–`S12`) và in ra: tọa độ, mã máy bơm, số bản ghi đo (`24`), nhiệt độ trung bình, độ ẩm đất trung bình và số giờ máy bơm `ON` của trạm đó.

> **Hàm / cú pháp gợi ý:** Nested Dictionary, `csv.DictReader`, `append`, kiểm tra `sid in stations_db`

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW6.1 – Củng cố) – Đếm tần suất trạng thái bơm theo từng trạm

Từ `measurements.csv`, tạo từ điển `pump_on_counts` có dạng `{"S01": ..., "S02": ..., ..., "S12": ...}` lưu số giờ máy bơm có lệnh `ON` của từng trạm trong 24 giờ. Tìm trạm có số giờ bật bơm nhiều nhất và ít nhất.

> **Hàm / cú pháp gợi ý:** `dict.get(sid, 0) + 1`, `max(..., key=...)`, `min(..., key=...)`

### Bài tập về nhà 2 (HW6.2 – Vận dụng) – Xây dựng từ điển tra cứu ngược theo mã máy bơm

Đọc `stations.csv` và tạo từ điển ánh xạ ngược `pump_to_station` từ `Pump_ID` (`P01`–`P12`) sang `(Station_ID, X_m, Y_m)` để khi có cảnh báo sự cố máy bơm (ví dụ `P07`), người vận hành tra cứu ngay được mã trạm và tọa độ cần kiểm tra.

> **Hàm / cú pháp gợi ý:** Dictionary comprehension hoặc vòng lặp `for`, `tuple`

### Bài tập về nhà 3 (HW6.3 – Cầu nối sang Buổi 07) – Xuất bảng tóm tắt 12 trạm từ `stations_db`

Từ cấu trúc `stations_db` ở BT6.5, viết hàm `build_summary_dict(stations_db)` trả về một từ điển tóm tắt gồm `temp_avg`, `moist_avg`, `on_hours`, `max_power_w` cho cả 12 trạm. Cấu trúc này sẽ được dùng trực tiếp để lọc và sắp xếp ở Buổi 07.

> **Hàm / cú pháp gợi ý:** Nested Dictionary, `def`, `return`
