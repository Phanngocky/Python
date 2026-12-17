# BUỔI 02: CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng (50 phút) + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md)
- **Vị trí trong tiến trình 12 buổi:** Kế thừa các đại lượng kỹ thuật ở Buổi 01 để bổ sung logic kiểm tra miền hợp lệ, phân loại độ ẩm đất, mô phỏng điều khiển vùng trễ `30% / 40%` có xét trạng thái trước đó và kiểm tra đồng bộ 3 lớp thông tin.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Vận dụng `if – elif – else`, toán tử so sánh và toán tử logic `and / or / not` để phân loại đại lượng đo và xử lý chặt các điểm biên.
2. Kiểm tra tính hợp lệ của giá trị `ADC_Value` (`0 – 4095`), `SoilMoisture_pct` (`0 – 100%`) và các thông số điện máy bơm theo khoảng mô phỏng.
3. Mô phỏng chính xác quy tắc điều khiển vùng trễ `30% / 40%` có xét trạng thái điều khiển trước đó (nhận thức rõ đây là mô hình rời rạc đơn giản hóa).
4. Đối chiếu lệnh điều khiển (`Pump_Command`) với số đo điện (`Pump_Voltage_V`, `Pump_Current_A`) để nhận diện dấu hiệu bất thường trong dữ liệu mô phỏng.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Cấu trúc `if – elif – else`, biểu thức logic `and/or/not`, điều kiện lồng nhau (Chương 3) | Biến, ép kiểu `int/float`, công thức ADC, `P = U * I`, `K_I = I / 1.5`, biểu thức so sánh `bool` (Buổi 01 & BT_VN_1.3) | Phân nhánh nhiều mức, kiểm tra miền hợp lệ, mô phỏng vùng trễ dựa vào trạng thái trước đó |

## 4. Công cụ và dữ liệu sử dụng
- **Công cụ:** `Python 3.11+` (`VS Code` hoặc `Google Colab`).
- **Quy ước kỹ thuật khóa chặt:**
  - *Quy tắc vùng trễ:* `<= 30% → ON`, `>= 40% → OFF`, `30% < m < 40% → giữ trạng thái trước đó`. Mẫu đầu tiên: `<= 30% → ON`, `> 30% → OFF`.
  - *Khoảng mô phỏng bình thường khi `ON`:* điện áp `11.4 – 12.6 V`, dòng điện `1.20 – 1.80 A` (khoảng tạo dữ liệu mô phỏng, **không phải** giới hạn bảo vệ máy bơm). Khi `OFF`: `0.00 V` và `0.00 A`.

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_2.1 – Phân loại độ ẩm đất theo hai ngưỡng điều khiển `[M1 – Nhận biết | 25 phút]`
- **Bối cảnh kỹ thuật:** Độ ẩm đất `SoilMoisture_pct` là căn cứ để hệ thống tưới xác định vùng khô, vùng trễ hoặc vùng đủ ẩm.
- **Mục tiêu:** Kiểm tra miền hợp lệ `[0, 100]%` và phân loại chính xác 3 vùng kể cả hai điểm biên `30.0%` và `40.0%` *(lưu ý: bài này mới phân loại vùng độ ẩm, chưa mô phỏng lệnh bật/tắt máy bơm vì trong vùng trễ cần biết trạng thái trước đó)*.
- **Kiến thức và cú pháp sử dụng:** `if`, `elif`, `else`, `or`, `<=`, `>=`.
- **Dữ liệu đầu vào:** `SoilMoisture_pct` (`float`, `%`, nhập từ bàn phím).
- **Yêu cầu thực hiện:**
  1. Đọc `SoilMoisture_pct` từ bàn phím.
  2. Nếu giá trị `< 0` hoặc `> 100`, in cảnh báo ngoài miền hợp lệ.
  3. Nếu hợp lệ, phân loại: `<= 30.0` (`Đất khô – Yêu cầu bật bơm`), `< 40.0` (`Vùng trễ – Giữ trạng thái trước đó`), còn lại (`Đủ ẩm – Yêu cầu tắt bơm`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `35.5` → `Vùng trễ – Giữ trạng thái trước đó`.
  - *Điểm biên đầy đủ:* `0.0` và `30.0` → `Đất khô`; `30.1` và `39.9` → `Vùng trễ`; `40.0` và `100.0` → `Đủ ẩm`.
  - *Không hợp lệ:* `-0.1`, `-5.0`, `100.1` và `115.0` → cảnh báo ngoài miền `[0, 100]`.

<pre>
Nhập độ ẩm đất (%): <b>30.0</b>
Phân loại: Đất khô – Yêu cầu bật bơm

Nhập độ ẩm đất (%): <b>-5.0</b>
Cảnh báo: Giá trị độ ẩm đất ngoài miền hợp lệ [0, 100]!
</pre>

- **Câu hỏi nhận xét:** Nếu viết nhánh điều kiện `< 30.0` thay vì `<= 30.0`, giá trị biên `30.0%` sẽ bị xếp nhầm vào vùng nào?
- **Bảng kiểm chất lượng thực hiện:** Kiểm tra miền hợp lệ trước (3đ), xử lý đúng 3 vùng và 2 điểm biên `30.0/40.0` (4đ), kiểm thử đủ 4 giá trị (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `input`, `float`, `if`, `elif`, `else`, `or`, `<=`, `>=`

### BT_TL_2.2 – Kiểm tra giá trị ADC 12 bit và phân loại điện áp cảm biến `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT_TL_1.2, trước khi quy đổi `ADC_Value` sang `Sensor_Output_V`, chương trình phải kiểm tra giá trị đọc được có thuộc dải 12 bit `[0, 4095]` hay không.
- **Mục tiêu:** Chặn giá trị ADC sai miền và phân loại mức tín hiệu ngõ ra cảm biến (`0 – 3.3 V`).
- **Kiến thức và cú pháp sử dụng:** So sánh kép `0 <= adc <= 4095`, `if – elif – else`.
- **Dữ liệu đầu vào:** `ADC_Value` (`int`, nhập từ bàn phím).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `0 <= adc <= 4095`; nếu sai thì báo lỗi và dừng xử lý quy đổi.
  2. Nếu hợp lệ, tính `v = adc / 4095 * 3.3` và phân loại theo ba khoảng không chồng lấn: `v < 0.50` (`Tín hiệu rất thấp`), `0.50 <= v <= 3.00` (`Trong dải mô phỏng bình thường`), `v > 3.00` (`Gần bão hòa ngõ ra`). *(Lưu ý quan trọng: việc làm tròn điện áp `:.4f` chỉ áp dụng khi hiển thị; chương trình phải sử dụng giá trị điện áp **chưa làm tròn** để so sánh với ngưỡng phân loại).*
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `2048` → `1.6504 V` (`Trong dải mô phỏng bình thường`).
  - *Biên & sát ngưỡng:* `0` (`0.0000 V`) và `620` (`0.4998 V`) → `Tín hiệu rất thấp`; `621` (`0.5004 V`) và `3721` (`2.9990 V`) → `Trong dải mô phỏng bình thường`; `3722` (`2.9998 V` chưa làm tròn → vẫn `<= 3.00`) và `4095` (`3.3000 V`) → `Gần bão hòa ngõ ra`.
  - *Không hợp lệ:* `-1`, `4096` và `4500` → báo lỗi `Giá trị ADC không hợp lệ`.

<pre>
Nhập ADC_Value: <b>4500</b>
Lỗi: Giá trị ADC không hợp lệ (yêu cầu 0..4095).
</pre>

- **Câu hỏi nhận xét:** Vì sao cần kiểm tra `0 <= adc <= 4095` trước khi tính `Sensor_Output_V` thay vì tính xong rồi mới kiểm tra?
- **Bảng kiểm chất lượng thực hiện:** Chặn đúng ADC ngoài `[0, 4095]` (3đ), tính đúng `Sensor_Output_V` và phân loại 3 mức (4đ), kiểm thử đủ bình thường/biên/lỗi (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `int`, `0 <= adc <= 4095`, `if`, `elif`, `else`, `f-string (:.4f)`

### BT_TL_2.3 – Đánh giá điện áp và dòng điện máy bơm theo khoảng mô phỏng `[M2 – Thực hiện | 30 phút]`
- **Bối cảnh kỹ thuật:** Khi máy bơm có lệnh `ON`, khối giám sát ghi nhận `Pump_Voltage_V` và `Pump_Current_A` tại đầu vào máy bơm để đối chiếu với khoảng mô phỏng bình thường (`11.4 – 12.6 V` và `1.20 – 1.80 A`, dòng định mức giả định `1.5 A`).
- **Mục tiêu:** Đánh giá độc lập hai thông số điện và đưa ra kết luận tổng hợp ở mức *dấu hiệu bất thường trong dữ liệu mô phỏng*.
- **Kiến thức và cú pháp sử dụng:** `if – elif – else`, `and`, `or`.
- **Dữ liệu đầu vào:** `Pump_Voltage_V` (`float`, `V`, `>= 0`) và `Pump_Current_A` (`float`, `A`, `>= 0`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra không cho phép số âm (`u < 0 or i < 0`).
  2. Đánh giá điện áp theo các khoảng không chồng lấn: `u < 11.4` (`Thấp hơn khoảng mô phỏng`), `11.4 <= u <= 12.6` (`Trong khoảng mô phỏng`), `u > 12.6` (`Cao hơn khoảng mô phỏng`).
  3. Đánh giá dòng điện: `i == 0` (`Không có dòng`), `0 < i < 1.20` (`Thấp hơn khoảng mô phỏng`), `1.20 <= i <= 1.80` (`Trong khoảng mô phỏng`), `i > 1.80` (`Cao hơn khoảng mô phỏng`).
  4. In kết luận tổng hợp: **chỉ** kết luận `Phù hợp mô hình` khi **cả điện áp và dòng điện** đều thuộc khoảng mô phỏng bình thường; nếu ít nhất một đại lượng nằm ngoài khoảng mô phỏng thì kết luận `Có dấu hiệu bất thường cần kiểm tra`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `12.0 V, 1.50 A` → `Phù hợp mô hình`.
  - *Biên:* `11.4 V, 1.80 A` → `Phù hợp mô hình`.
  - *Bất thường / không hợp lệ:* `12.0 V, 0.0 A` → `Có dấu hiệu bất thường`; `-1.0 V, 1.5 A` → báo dữ liệu âm không hợp lệ.

<pre>
Điện áp máy bơm (V): <b>8.4</b>
Dòng điện máy bơm (A): <b>1.50</b>
Điện áp  : Thấp hơn khoảng mô phỏng (< 11.4 V)
Dòng điện: Trong khoảng mô phỏng (1.20 - 1.80 A)
Kết luận : Có dấu hiệu bất thường cần kiểm tra
</pre>

- **Câu hỏi nhận xét:** Tại sao khi `I = 2.45 A` (> 1.80 A), ta chỉ ghi nhận là dấu hiệu bất thường trong dữ liệu mô phỏng mà không khẳng định ngay đó là ngưỡng ngắt bảo vệ thực tế?
- **Bảng kiểm chất lượng thực hiện:** Chặn giá trị âm (2đ), đánh giá đúng cả U và I (4đ), kiểm thử đủ trường hợp (2đ), dùng đúng thuật ngữ kỹ thuật và trả lời nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `float`, `if`, `elif`, `else`, `and`, `or`

### BT_TL_2.4 – Mô phỏng lệnh điều khiển máy bơm có vùng trễ (`Hysteresis`) `[M3 – Kết hợp | 35 phút]`
- **Bối cảnh kỹ thuật:** Trong mô hình điều khiển rời rạc theo mẫu (không mô phỏng đầy đủ động học tưới thực tế), chuỗi `"ON"` và `"OFF"` là dữ liệu trạng thái (kiểu `str`, không phải `bool`). Quy tắc phân tách hai trường hợp: ở lần đánh giá đầu tiên, nếu `m <= 30%` khởi tạo `"ON"`, nếu `m > 30%` khởi tạo `"OFF"`; từ lần thứ hai trở đi, khi độ ẩm nằm trong `(30%, 40%)` chương trình **bắt buộc phải dựa vào `Prev_Command`** để giữ nguyên trạng thái trước đó.
- **Mục tiêu:** Cài đặt đúng logic vùng trễ hai ngưỡng `30% / 40%` dựa vào `SoilMoisture_pct` và `Prev_Command` (chưa yêu cầu `try-except` ở Buổi 02).
- **Kiến thức và cú pháp sử dụng:** `.strip().upper()`, `if – elif – else`, kiểm tra chuỗi `"ON"` / `"OFF"`.
- **Dữ liệu đầu vào:** `SoilMoisture_pct` (`float`, `%`) và `Prev_Command` (`str`, `"ON"` hoặc `"OFF"`, chấp nhận khoảng trắng/chữ thường như `" on "` sau khi chuẩn hóa `.strip().upper()`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `0 <= m <= 100` và `Prev_Command in ("ON", "OFF")`.
  2. Áp dụng vùng trễ: `m <= 30.0 → "ON"`, `m >= 40.0 → "OFF"`, ngược lại giữ `Prev_Command`.
  3. In lệnh điều khiển mới kèm lý do (chuyển trạng thái hay giữ nguyên trong vùng trễ).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (vùng trễ):* `(35.0, "ON") → "ON"`; `(35.0, "OFF") → "OFF"`.
  - *Biên:* `(30.0, "OFF") → "ON"`; `(40.0, "ON") → "OFF"`.
  - *Không hợp lệ:* `Prev_Command = "RUN"` → báo lỗi trạng thái đầu vào không hợp lệ.

<pre>
Độ ẩm đất hiện tại (%): <b>35.0</b>
Trạng thái trước đó (ON/OFF): <b>ON</b>
Lệnh điều khiển mới: ON (giữ trạng thái trong vùng trễ 30% - 40%)
</pre>

- **Câu hỏi nhận xét:** Vì sao một câu lệnh điều kiện chỉ xét `SoilMoisture_pct` độc lập (không có `Prev_Command`) không thể mô phỏng đúng quy tắc vùng trễ?
- **Bảng kiểm chất lượng thực hiện:** Kiểm tra hợp lệ cả độ ẩm và `Prev_Command` (2đ), logic vùng trễ đúng mọi trường hợp kể cả biên (5đ), kiểm thử đủ 5 cặp giá trị (2đ), nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `.strip().upper()`, `in ("ON", "OFF")`, `if`, `elif`, `else`

### BT_TL_2.5 – Kiểm tra tính đồng bộ giữa 3 lớp thông tin tại một bản ghi `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Không được suy luận `Pump_Command = ON` chắc chắn đồng nghĩa máy bơm đang hoạt động bình thường; cần đối chiếu lệnh điều khiển với điện áp và dòng điện đo được.
- **Mục tiêu:** Xây dựng bộ kiểm tra tính nhất quán giữa `Pump_Command`, `Pump_Voltage_V` và `Pump_Current_A`.
- **Kiến thức và cú pháp sử dụng:** Điều kiện lồng nhau `if – elif – else`, `and`, `or`.
- **Dữ liệu đầu vào:** `Pump_Command` (`str`), `Pump_Voltage_V` (`float`, `V`), `Pump_Current_A` (`float`, `A`).
- **Yêu cầu thực hiện:** (1) Kiểm tra hợp lệ `Pump_Command` (`"ON"`/`"OFF"`) sau `.strip().upper()`; (2) kiểm tra `U >= 0` và `I >= 0`; (3) phân nhánh theo `Pump_Command`; (4) đánh giá điện áp, dòng điện theo bảng quyết định dưới đây; (5) đưa ra kết luận tổng hợp ở mức *dấu hiệu không nhất quán cần kiểm tra* (không khẳng định một nguyên nhân vật lý duy nhất chỉ từ một bản ghi):

| `Pump_Command` | Điều kiện đo (`U`, `I`) | Kết luận chuẩn |
| :-: | :--- | :--- |
| `ON` | `11.4 <= U <= 12.6` và `1.20 <= I <= 1.80` | Phù hợp mô hình |
| `ON` | `U == 0` và `I == 0` | Lệnh `ON` nhưng không ghi nhận điện áp và dòng điện |
| `ON` | `I == 0` (với `U > 0`) | Có dấu hiệu mất dòng |
| `ON` | `U < 11.4` hoặc `U > 12.6` | Điện áp ngoài khoảng mô phỏng |
| `ON` | `0 < I < 1.20` hoặc `I > 1.80` | Dòng điện ngoài khoảng mô phỏng |
| `OFF` | `U == 0` và `I == 0` | Phù hợp mô hình |
| `OFF` | `U > 0` hoặc `I > 0` | Lệnh `OFF` nhưng vẫn ghi nhận đại lượng điện |
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `("ON", 12.0, 1.50)` → phù hợp; `("OFF", 0.0, 0.0)` → phù hợp.
  - *Bất thường (kiểm thử đầy đủ):* `("ON", 12.0, 0.0)` (có áp nhưng mất dòng); `("ON", 0.0, 0.0)` (lệnh ON nhưng cả áp và dòng đều bằng 0); `("OFF", 12.1, 1.48)` (lệnh OFF vẫn có cả áp và dòng); `("OFF", 12.1, 0.0)` (lệnh OFF vẫn còn điện áp); `("OFF", 0.0, 1.48)` (lệnh OFF nhưng ghi nhận dòng khác 0).
- **Câu hỏi nhận xét:** Trong thực tế đo lường, khi thấy `Pump_Command = OFF` nhưng `U = 12.1 V, I = 1.48 A`, hãy nêu ít nhất hai khả năng cần kiểm tra thực địa (không kết luận một nguyên nhân duy nhất chỉ từ một bản ghi)?
- **Bảng kiểm chất lượng thực hiện:** Kiểm tra hợp lệ đầu vào (2đ), xử lý đầy đủ nhánh `ON` và `OFF` (5đ), kiểm thử 4 tình huống (2đ), nhận xét kỹ thuật đúng mức chứng cứ (1đ).

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else` lồng nhau, `and`, `or`, `.strip().upper()`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_2.1 (Bài A – Củng cố (bắt buộc)) – Phân loại nhiệt độ môi trường tại trạm
- **Mục tiêu:** Củng cố kiểm tra miền vật lý và phân nhánh nhiều khoảng.
- **Dữ liệu đầu vào:** `Temperature_C` (`float`, `°C`).
- **Yêu cầu & Kiểm thử:** Kiểm tra miền hợp lệ giả định của bài tập `[-10, 60] °C` (ngoài miền báo ngoài miền hợp lệ); nếu hợp lệ phân loại `< 20` (`Lạnh`), `20 <= T <= 32` (`Bình thường`), `> 32` (`Nhiệt độ cao`). Kiểm thử đủ các điểm biên: `-15.0`, `-10.0`, `19.9`, `20.0`, `32.0`, `32.1`, `60.0`, `60.1`.
- **Câu hỏi nhận xét:** Vì sao cần đặt nhánh kiểm tra ngoài miền `[-10, 60]` lên trên cùng của khối `if – elif – else`?

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, `or`

### BT_VN_2.2 (Bài B – Mở rộng (khuyến khích)) – Phân loại mức tải máy bơm theo tỷ số `K_I`
- **Mục tiêu:** Kết hợp công thức tỷ số dòng điện so với dòng định mức giả định của mô hình `K_I = I / 1.5` (Buổi 01) với cấu trúc phân nhánh (Buổi 02) *(không đánh đồng `K_I` với đánh giá mức tải vật lý đầy đủ của máy bơm)*.
- **Yêu cầu & Kiểm thử:** Nhập dòng đo `I` (`>= 0`) khi `ON`, tính `K_I = I / 1.5` và phân loại: `K_I == 0` (`Không có dòng`), `0 < K_I < 0.80` (`Dòng thấp`), `0.80 <= K_I <= 1.20` (`Trong khoảng mô phỏng`), `K_I > 1.20` (`Dòng cao`). Kiểm thử đủ điểm biên: `0.0`, `1.20` (`K_I = 0.80`), `1.80` (`K_I = 1.20`), `2.45`.
- **Câu hỏi nhận xét:** Khoảng `0.80 <= K_I <= 1.20` tương ứng với khoảng dòng điện nào tính theo Ampe khi `I_rated = 1.5 A`?

> **Hàm / cú pháp gợi ý:** `if`, `elif`, `else`, `f-string (:.2f)`

### BT_VN_2.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 03) – Cập nhật trạng thái vùng trễ qua 3 giờ liên tiếp
- **Mục tiêu:** Nhận thấy nhu cầu tất yếu của vòng lặp khi phải lặp lại logic điều kiện trên nhiều mẫu theo thời gian.
- **Yêu cầu & Kiểm thử:** Với trạng thái khởi tạo mẫu đầu theo quy tắc (`m0 <= 30 → ON`, ngược lại `OFF`), xét 3 mẫu liên tiếp `34.0%`, `29.0%`, `35.5%`. Cập nhật biến `cmd` tuần tự qua 3 bước và trình bày bảng theo dõi trạng thái (`1: 34.0% | Chưa có -> OFF [Khởi tạo]`; `2: 29.0% | OFF -> ON [<= 30%]`; `3: 35.5% | ON -> ON [Giữ trong vùng trễ]`).
- **Câu hỏi nhận xét:** Nếu phải xử lý 24 giờ cho 12 trạm (288 mẫu), việc viết lặp lại thủ công khối `if` có khả thi không?

> **Hàm / cú pháp gợi ý:** Biến trạng thái `cmd`, `if – elif – else`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK02, SK08, SK11):** Xây dựng đúng logic điều kiện, xử lý điểm biên, mô phỏng vùng trễ phụ thuộc trạng thái trước và đối chiếu 3 lớp thông tin đo lường.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 02 (thang 10 điểm):**
  - Xác định đúng miền hợp lệ và chặn dữ liệu sai: `2.0 đ`
  - Dùng đúng cú pháp `if – elif – else` và toán tử logic: `2.5 đ`
  - Cài đặt chính xác vùng trễ có xét `Prev_Command` và kiểm tra 3 lớp: `3.0 đ`
  - Kiểm thử đủ trường hợp bình thường, biên và lỗi: `1.5 đ`
  - Trình bày và trả lời câu hỏi nhận xét: `1.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_2.1–BT_TL_2.2) | *Khá* (BT_TL_2.3–BT_TL_2.4) | *Tốt* (BT_TL_2.5 hoàn chỉnh) | *Mở rộng* (đủ BT_VN_2.1–BT_VN_2.3).
