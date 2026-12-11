# BUỔI 01: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 1–2 – Tổng quan Python, Biến, Kiểu dữ liệu & Nhập/xuất](../Ly_Thuyet/Chuong_02_Bien_Kieu_Du_Lieu_Bieu_Thuc_Va_Nhap_Xuat.md)
- **Bối cảnh xuyên suốt:** Hệ thống 12 trạm giám sát độ ẩm đất và điều khiển máy bơm tưới DC 12 V (giả định mô phỏng: mỗi trạm quản lý 1 máy bơm riêng `12.0 V`, dòng định mức `1.5 A`).
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

> **Lưu ý chung:** Toàn bộ các bài dưới đây viết theo cấu trúc chương trình tuần tự (chưa yêu cầu sử dụng `if`, vòng lặp, danh sách, từ điển, hàm `def` hay `try-except`). Không yêu cầu đấu nối phần cứng thực tế.

### Bài 1 (BT1.1) – Khai báo và hiển thị thông tin một trạm và máy bơm [20 phút]

Viết chương trình Python đọc mã trạm (`Station_ID`), tọa độ `X_m`, `Y_m` (đơn vị `m`), mã máy bơm (`Pump_ID`), điện áp định mức (`V`) và dòng điện định mức (`A`) từ bàn phím, sau đó in ra bảng tóm tắt thông tin của trạm với các số thực làm tròn đến 2 chữ số thập phân. Nhật ký chạy mẫu:

<pre>
Nhập mã trạm: <b>S01</b>
Nhập tọa độ X (m): <b>10</b>
Nhập tọa độ Y (m): <b>10</b>
Nhập mã máy bơm: <b>P01</b>
Nhập điện áp định mức (V): <b>12.0</b>
Nhập dòng điện định mức (A): <b>1.5</b>
--- THÔNG TIN TRẠM S01 ---
Vị trí: (10.00 m, 10.00 m)
Máy bơm: P01 | Định mức: 12.00 V - 1.50 A
Công suất định mức lý thuyết: 18.00 W
</pre>

> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`

### Bài 2 (BT1.2) – Chuyển đổi giá trị ADC 12 bit sang điện áp ngõ ra cảm biến [25 phút]

Khối cảm biến độ ẩm đất kết nối với bộ ADC 12 bit (giá trị nguyên từ `0` đến `4095`) có điện áp tham chiếu `V_ref = 3.3 V`. Viết chương trình đọc giá trị `ADC_Value` từ bàn phím, tính điện áp ngõ ra cảm biến `Sensor_Output_V = ADC_Value / 4095 × 3.3` và hiển thị kết quả với 4 chữ số thập phân. Lưu ý phân biệt điện áp ngõ ra cảm biến (`0 – 3.3 V`) với điện áp nguồn cấp máy bơm (`12 V`). Nhật ký chạy mẫu:

<pre>
Nhập giá trị ADC (0-4095): <b>0</b>
ADC_Value = 0 -> Sensor_Output_V = 0.0000 V

Nhập giá trị ADC (0-4095): <b>2048</b>
ADC_Value = 2048 -> Sensor_Output_V = 1.6504 V

Nhập giá trị ADC (0-4095): <b>4095</b>
ADC_Value = 4095 -> Sensor_Output_V = 3.3000 V
</pre>

> **Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.4f)`, toán tử `/`, `*`

### Bài 3 (BT1.3) – Tính công suất tức thời và tỷ số dòng điện của máy bơm DC [30 phút]

Tại đầu vào máy bơm DC 12 V (dòng định mức giả định `I_rated = 1.5 A`), khối giám sát đo được điện áp `Pump_Voltage_V` (`V`) và dòng điện `Pump_Current_A` (`A`). Viết chương trình đọc hai giá trị này từ bàn phím và tính:
- Công suất điện tức thời: `P = U × I` (đơn vị `W`).
- Tỷ số dòng điện so với định mức: `K_I = I / 1.5`.

Nhật ký chạy mẫu:

<pre>
Nhập điện áp máy bơm (V): <b>12.0</b>
Nhập dòng điện máy bơm (A): <b>1.50</b>
Công suất tức thời P = 18.00 W
Tỷ số dòng điện K_I = 1.00 (100.0% định mức)

Nhập điện áp máy bơm (V): <b>11.8</b>
Nhập dòng điện máy bơm (A): <b>1.65</b>
Công suất tức thời P = 19.47 W
Tỷ số dòng điện K_I = 1.10 (110.0% định mức)
</pre>

> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, `:.1%`

### Bài 4 (BT1.4) – Tính nhiệt độ trung bình từ 5 mẫu đo liên tiếp [30 phút]

Viết chương trình đọc 5 giá trị nhiệt độ môi trường (`Temperature_C`, đơn vị `°C`) đo liên tiếp tại một trạm bằng 5 lệnh `input()` riêng biệt, sau đó tính tổng và giá trị trung bình của 5 mẫu đo rồi in ra màn hình (làm tròn 2 chữ số thập phân). Nhật ký chạy mẫu:

<pre>
Mẫu 1 (°C): <b>26.2</b>
Mẫu 2 (°C): <b>27.0</b>
Mẫu 3 (°C): <b>28.4</b>
Mẫu 4 (°C): <b>29.1</b>
Mẫu 5 (°C): <b>28.8</b>
Tổng 5 mẫu nhiệt độ: 139.50 °C
Nhiệt độ trung bình: 27.90 °C
</pre>

> **Hàm / cú pháp gợi ý:** `input`, `float`, biểu thức cộng, chia `5`, `print`, `f-string (:.2f)`

### Bài 5 (BT1.5) – Xuất báo cáo tóm tắt một bản ghi đo tại trạm [35 phút]

Viết chương trình đọc từ bàn phím thông tin một bản ghi đo của trạm gồm: `Station_ID`, `Timestamp`, `Temperature_C`, `SoilMoisture_pct`, `Pump_Voltage_V`, `Pump_Current_A`. Chương trình tính công suất tức thời `P = U × I`, tỷ số dòng `K_I = I / 1.5` và in báo cáo dạng phiếu đo rõ ràng, thẳng hàng. Nhật ký chạy mẫu:

<pre>
Mã trạm: <b>S04</b>
Thời điểm đo: <b>2026-01-01 12:00:00</b>
Nhiệt độ (°C): <b>31.8</b>
Độ ẩm đất (%): <b>28.5</b>
Điện áp máy bơm (V): <b>12.1</b>
Dòng điện máy bơm (A): <b>1.52</b>
========================================
BÁO CÁO ĐO TẠI TRẠM S04
Thời điểm       : 2026-01-01 12:00:00
Nhiệt độ        : 31.80 °C
Độ ẩm đất       : 28.50 %
Điện áp máy bơm : 12.10 V
Dòng điện bơm   : 1.52 A (K_I = 1.01)
Công suất bơm   : 18.39 W
========================================
</pre>

> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string`, căn lề chuỗi

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW1.1 – Củng cố) – Tính khoảng cách thẳng giữa hai trạm cảm biến

Hai trạm cảm biến đặt tại tọa độ `(x1, y1)` và `(x2, y2)` (đơn vị `m`) trong khu vực hình chữ nhật. Viết chương trình nhập tọa độ hai trạm và tính khoảng cách Euclide `d = sqrt((x2 - x1)^2 + (y2 - y1)^2)`, hiển thị kết quả đến 2 chữ số thập phân. Kiểm thử với `S01 (10, 10)` và `S06 (20, 20)` (kết quả `14.14 m`).

> **Hàm / cú pháp gợi ý:** `input`, `float`, toán tử `** 0.5` hoặc `math.sqrt`, `f-string (:.2f)`

### Bài tập về nhà 2 (HW1.2 – Vận dụng) – Ước tính điện năng khi biết rõ thời gian máy bơm chạy

> **Lưu ý kỹ thuật:** Không được tự suy diễn điện năng tiêu thụ từ một mẫu đo tức thời mỗi giờ nếu không biết thời gian hoạt động thực tế của máy bơm.

Viết chương trình nhập điện áp máy bơm `U` (`V`), dòng điện `I` (`A`) và **thời gian máy bơm thực sự chạy** `t_phut` (đơn vị `phút`), sau đó tính:
- Công suất tức thời `P = U × I` (`W`).
- Thời gian chạy đổi sang giờ `t_gio = t_phut / 60`.
- Điện năng tiêu thụ `E = P × t_gio` (đơn vị `Wh`).

Kiểm thử với `U = 12.0 V`, `I = 1.5 A`, `t_phut = 20 phút` → `P = 18.00 W`, `E = 6.00 Wh`.

> **Hàm / cú pháp gợi ý:** `input`, `float`, toán tử `*`, `/`, `f-string (:.2f)`

### Bài tập về nhà 3 (HW1.3 – Cầu nối sang Buổi 02) – Đọc trước biểu thức so sánh ngưỡng

Chạy thử đoạn mã dưới đây với 3 giá trị độ ẩm đất `28.0`, `35.0`, `42.0` và ghi chú ngắn gọn ý nghĩa của kết quả `True` / `False` trả về (chưa cần viết `if`):

```python
soil_moisture = float(input("Nhập độ ẩm đất (%): "))
need_pump_on = soil_moisture <= 30.0
need_pump_off = soil_moisture >= 40.0
print("Cần bật bơm (<= 30%):", need_pump_on)
print("Cần tắt bơm (>= 40%):", need_pump_off)
```

> **Hàm / cú pháp gợi ý:** `bool`, toán tử so sánh `<=`, `>=`
