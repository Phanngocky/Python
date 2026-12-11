# BUỔI 02: CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md)
- **Mục tiêu trọng tâm:** Vận dụng `if – elif – else`, toán tử logic `and / or / not` và xử lý trường hợp biên để phân loại độ ẩm đất, kiểm tra ADC, kiểm tra thông số điện máy bơm và mô phỏng lệnh điều khiển có vùng trễ `30% / 40%`.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT2.1) – Phân loại độ ẩm đất theo hai ngưỡng điều khiển [25 phút]

Viết chương trình nhập giá trị độ ẩm đất `SoilMoisture_pct` (`%`) từ bàn phím. Trước hết kiểm tra giá trị có nằm trong miền hợp lệ `[0, 100]` hay không; nếu hợp lệ thì phân loại theo quy ước hệ thống tưới:
- `SoilMoisture_pct <= 30.0%`: `Đất khô – Cần bật máy bơm`
- `30.0% < SoilMoisture_pct < 40.0%`: `Vùng trễ – Giữ nguyên trạng thái bơm`
- `SoilMoisture_pct >= 40.0%`: `Đủ ẩm – Cần tắt máy bơm`

Kiểm thử bắt buộc cả các **điểm biên** `30.0` và `40.0`, cũng như giá trị lỗi `-5.0` và `115.0`. Nhật ký chạy mẫu:

<pre>
Nhập độ ẩm đất (%): <b>30.0</b>
Phân loại: Đất khô – Cần bật máy bơm

Nhập độ ẩm đất (%): <b>35.5</b>
Phân loại: Vùng trễ – Giữ nguyên trạng thái bơm

Nhập độ ẩm đất (%): <b>40.0</b>
Phân loại: Đủ ẩm – Cần tắt máy bơm

Nhập độ ẩm đất (%): <b>-5.0</b>
Cảnh báo: Giá trị độ ẩm đất ngoài miền hợp lệ [0, 100]!
</pre>

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, toán tử `<=`, `>=`, `<`, `or`

### Bài 2 (BT2.2) – Kiểm tra giá trị ADC 12 bit và quy đổi điện áp cảm biến [25 phút]

Viết chương trình nhập số nguyên `ADC_Value`. Nếu `ADC_Value` nằm ngoài đoạn `[0, 4095]`, báo lỗi `Giá trị ADC không hợp lệ`. Nếu hợp lệ, tính `Sensor_Output_V = ADC_Value / 4095 * 3.3` và phân loại mức tín hiệu ngõ ra cảm biến:
- `< 0.50 V`: `Cảnh báo đứt dây hoặc chập mass cảm biến`
- `0.50 V <= V <= 3.00 V`: `Tín hiệu cảm biến trong dải đo bình thường`
- `> 3.00 V`: `Cảnh báo bão hòa tín hiệu ngõ ra`

Nhật ký chạy mẫu:

<pre>
Nhập ADC_Value: <b>4500</b>
Lỗi: Giá trị ADC không hợp lệ (yêu cầu 0..4095).

Nhập ADC_Value: <b>2048</b>
Sensor_Output_V = 1.6504 V -> Tín hiệu cảm biến trong dải đo bình thường
</pre>

> **Hàm / cú pháp gợi ý:** `int`, `if`, `elif`, `else`, biểu thức so sánh kép `0 <= adc <= 4095`

### Bài 3 (BT2.3) – Kiểm tra điện áp và dòng điện máy bơm so với định mức [30 phút]

Máy bơm DC 12 V có điện áp định mức `12.0 V` (dải bình thường khi đang chạy: `11.4 – 12.6 V`) và dòng định mức `1.5 A` (dải bình thường khi đang chạy: `1.20 – 1.80 A`). Viết chương trình nhập `Pump_Voltage_V` và `Pump_Current_A` trong trạng thái máy bơm đang được cấp lệnh `ON`, sau đó đánh giá riêng điện áp (`Sụt áp` / `Bình thường` / `Quá áp`) và dòng điện (`Không có dòng – nghi đứt mạch` nếu `I == 0`, `Dòng thấp` nếu `0 < I < 1.20`, `Bình thường` nếu `1.20 <= I <= 1.80`, `Quá dòng – nghi kẹt bơm` nếu `I > 1.80`). Nhật ký chạy mẫu:

<pre>
Điện áp máy bơm (V): <b>8.4</b>
Dòng điện máy bơm (A): <b>1.50</b>
Đánh giá điện áp : Sụt áp (< 11.4 V)
Đánh giá dòng điện: Bình thường (1.20 - 1.80 A)
Kết luận chung   : CẦN KIỂM TRA NGUỒN CẤP

Điện áp máy bơm (V): <b>12.0</b>
Dòng điện máy bơm (A): <b>0.0</b>
Đánh giá điện áp : Bình thường (11.4 - 12.6 V)
Đánh giá dòng điện: Không có dòng – nghi đứt mạch
Kết luận chung   : CẦN KIỂM TRA MÁY BƠM / CẦU CHÌ
</pre>

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, `and`, `or`

### Bài 4 (BT2.4) – Mô phỏng lệnh điều khiển máy bơm có vùng trễ (Hysteresis) [35 phút]

Viết chương trình nhập độ ẩm đất hiện tại `SoilMoisture_pct` (`%`) và trạng thái lệnh bơm ở giờ trước `Prev_Command` (`ON` hoặc `OFF`). Chương trình xác định lệnh điều khiển mới `Pump_Command` theo quy tắc vùng trễ:
- Nếu `SoilMoisture_pct <= 30.0` → `Pump_Command = "ON"`
- Nếu `SoilMoisture_pct >= 40.0` → `Pump_Command = "OFF"`
- Nếu `30.0 < SoilMoisture_pct < 40.0` → `Pump_Command = Prev_Command`

Nhật ký chạy mẫu:

<pre>
Độ ẩm đất hiện tại (%): <b>35.0</b>
Trạng thái bơm trước đó (ON/OFF): <b>ON</b>
Lệnh điều khiển mới: ON (giữ trạng thái trong vùng trễ)

Độ ẩm đất hiện tại (%): <b>35.0</b>
Trạng thái bơm trước đó (ON/OFF): <b>OFF</b>
Lệnh điều khiển mới: OFF (giữ trạng thái trong vùng trễ)
</pre>

> **Hàm / cú pháp gợi ý:** `.strip().upper()`, `if`, `elif`, `else`

### Bài 5 (BT2.5) – Kiểm tra tính đồng bộ giữa lệnh điều khiển và số đo điện [35 phút]

Viết chương trình nhập `Pump_Command` (`ON`/`OFF`), `Pump_Voltage_V` (`V`) và `Pump_Current_A` (`A`). Kiểm tra tính nhất quán giữa lệnh điều khiển và số đo thực tế tại đầu vào máy bơm:
- Khi `Pump_Command == "ON"`: hợp lệ nếu `11.4 <= U <= 12.6` và `1.20 <= I <= 1.80`; ngược lại báo bất thường cụ thể (mất dòng `I == 0`, sụt áp, quá dòng...).
- Khi `Pump_Command == "OFF"`: hợp lệ nếu `U == 0` và `I == 0`; nếu `U > 0` hoặc `I > 0` thì báo `Bất thường: Lệnh OFF nhưng vẫn có điện áp/dòng điện (nghi dính tiếp điểm rơ-le)`.

Nhật ký chạy mẫu:

<pre>
Lệnh điều khiển (ON/OFF): <b>OFF</b>
Điện áp máy bơm (V): <b>12.1</b>
Dòng điện máy bơm (A): <b>1.48</b>
Trạng thái kiểm tra: BẤT THƯỜNG – Lệnh OFF nhưng vẫn có điện (nghi dính rơ-le)!
</pre>

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, `and`, `or`, cấu trúc điều kiện lồng nhau

---

## PHẦN B. BÀI TẬP VỀ NHÀ (TỰ NGHIÊN CỨU)

### Bài tập về nhà 1 (HW2.1 – Củng cố) – Phân loại nhiệt độ môi trường tại trạm

Viết chương trình nhập `Temperature_C` (`°C`). Kiểm tra miền vật lý `[-10, 60] °C` (nếu ngoài miền thì báo `Lỗi cảm biến nhiệt độ`). Nếu hợp lệ, phân loại: `< 20 °C` (`Lạnh`), `20 – 32 °C` (`Bình thường`), `> 32 °C` (`Nhiệt độ cao – tăng tốc độ bốc hơi đất`).

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`

### Bài tập về nhà 2 (HW2.2 – Vận dụng) – Cảnh báo sớm tải máy bơm theo tỷ số dòng điện `K_I`

Viết chương trình nhập dòng điện đo được `I` (`A`) khi `Pump_Command = ON`, tính tỷ số `K_I = I / 1.5` và phân loại:
- `K_I == 0`: `Mất tải / hở mạch`
- `0 < K_I < 0.80`: `Non tải`
- `0.80 <= K_I <= 1.20`: `Định mức bình thường`
- `K_I > 1.20`: `Quá tải – cần ngắt bảo vệ`

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, `f-string (:.2f)`

### Bài tập về nhà 3 (HW2.3 – Cầu nối sang Buổi 03) – Dự đoán trạng thái bơm qua 3 giờ liên tiếp

Từ bài BT2.4, giả sử trạng thái ban đầu là `OFF` và độ ẩm đất tại 3 giờ liên tiếp là `34.0%`, `29.0%`, `35.5%`. Không dùng vòng lặp, hãy viết chương trình cập nhật biến `cmd` tuần tự qua 3 bước và in ra lệnh bơm ở từng giờ (`OFF` → `ON` → `ON`), sau đó nhận xét lý do cần dùng vòng lặp khi xử lý chuỗi 24 giờ.

> **Hàm / cú pháp gợi ý:** Biến trạng thái `cmd`, `if – elif – else`
