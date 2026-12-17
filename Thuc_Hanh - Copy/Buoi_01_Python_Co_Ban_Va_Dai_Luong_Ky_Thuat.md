# BUỔI 01: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng (50 phút) + 3 tiết thực hành tại lớp (150 phút: 145 phút làm 5 bài tập + 5 phút kiểm tra và nộp bài)
- **Liên kết lý thuyết:** [Chương 1 – Tổng quan về Python và môi trường lập trình](../Ly_Thuyet/Chuong_01_Tong_Quan_Python_Va_Moi_Truong_Lap_Trinh.md) & [Chương 2 – Biến, kiểu dữ liệu, biểu thức và nhập/xuất dữ liệu](../Ly_Thuyet/Chuong_02_Bien_Kieu_Du_Lieu_Bieu_Thuc_Va_Nhap_Xuat.md) *(Chương 1 cung cấp nền tảng môi trường & cơ chế thực thi; Chương 2 cung cấp cú pháp biến, kiểu dữ liệu, nhập/xuất và biểu thức cho các bài thực hành dưới đây)*
- **Vị trí trong tiến trình 12 buổi:** Buổi mở đầu – hình thành năng lực biểu diễn, chuyển đổi và tính toán các đại lượng kỹ thuật cơ bản bằng chương trình Python tuần tự.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Khai báo biến, phân biệt kiểu dữ liệu (`int`, `float`, `str`, `bool`) và đặt tên biến rõ nghĩa cho các đại lượng đo lường.
2. Nhập dữ liệu từ bàn phím bằng `input()`, chuyển đổi kiểu dữ liệu bằng `int()`, `float()` và xuất kết quả định dạng chuẩn đơn vị bằng `f-string`.
3. Chuyển đổi giá trị `ADC` 12 bit sang điện áp ngõ ra cảm biến (`0 – 3.3 V`) và phân biệt rõ với điện áp nguồn cấp máy bơm (`12 V`).
4. Tính công suất điện tức thời `P = U × I` (`W`) và tỷ số dòng điện `K_I = I / I_rated` với dòng định mức giả định mô phỏng `1.5 A`.

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Biến, kiểu dữ liệu, biểu thức số học, nhập/xuất cơ bản (Chương 1–2) | Kiến thức nền lập trình C đã học trước đó (khái niệm biến, biểu thức tuần tự) | Cú pháp Python: `input()`, `int()`, `float()`, `print()`, `f-string`, phép toán `/`, `//`, `%`, `**` |

> **Giới hạn bắt buộc của Buổi 01:** Toàn bộ 5 bài tại lớp viết theo cấu trúc **tuần tự**; **không** yêu cầu dùng `if`, vòng lặp `for/while`, `list`, `dict`, `def` hay `try-except`.

## 4. Công cụ và dữ liệu sử dụng
- **Công cụ:** `Python 3.11+` (`VS Code` cục bộ hoặc `Google Colab` trực tuyến).
- **Dữ liệu:** Nhập trực tiếp từ bàn phím theo mô hình hệ thống 12 trạm giám sát độ ẩm đất và 12 máy bơm DC 12 V riêng.
- **Lưu ý kỹ thuật khóa chặt:**
  - Giá trị dòng định mức `1.5 A` chỉ là **thông số cấu hình giả định mô phỏng** phục vụ học tập, không phải thông số của một mẫu máy bơm thực tế cụ thể.
  - Không tính điện năng tiêu thụ (`Wh`) từ một mẫu đo tức thời nếu không biết thời gian máy bơm chạy thực tế.

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_1.1 – Khai báo và hiển thị thông tin một trạm và máy bơm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Mỗi trạm trong mạng lưới gồm mã trạm, tọa độ đặt trạm và 1 máy bơm DC 12 V riêng có thông số cấu hình cố định.
- **Mục tiêu:** Nhập, lưu trữ đúng kiểu dữ liệu và xuất bảng thông tin cấu hình của 1 trạm kèm công suất định mức lý thuyết.
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, `print()`, `f-string (:.2f)`, phép nhân `*`.
- **Dữ liệu đầu vào:** Nhập từ bàn phím gồm `Station_ID` (`str`), `X_m` (`float`, `m`), `Y_m` (`float`, `m`), `Pump_ID` (`str`), `Pump_RatedVoltage_V` (`float`, `V`), `Pump_RatedCurrent_A` (`float`, `A`).
- **Yêu cầu thực hiện:**
  1. Tạo tệp `BT1_1.py` trong thư mục thực hành, viết chương trình đọc 6 thông số đầu vào và chuyển đổi đúng kiểu dữ liệu.
  2. Tính công suất định mức lý thuyết `P_rated = Pump_RatedVoltage_V * Pump_RatedCurrent_A` (`W`).
  3. Chạy tệp từ VS Code hoặc Terminal (`python BT1_1.py`), thử đủ 2 bộ dữ liệu mẫu (bình thường và biên) rồi đối chiếu phiếu thông tin trạm đầy đủ đơn vị, làm tròn 2 chữ số thập phân.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `S01`, `(10, 10)`, `P01`, `12.0 V`, `1.5 A` → `18.00 W`.
  - *Trường hợp biên:* tọa độ biên `(40, 30)` (`S12`) hoặc dòng `0.0 A` → `0.00 W`.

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

- **Câu hỏi nhận xét:** Vì sao `Station_ID` và `Pump_ID` phải lưu ở kiểu `str` thay vì `int`, còn `Pump_RatedCurrent_A` phải chuyển sang `float`?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 6 biến (2đ), chuyển kiểu chính xác (2đ), tính đúng `P_rated` (3đ), trình bày đúng đơn vị và định dạng `:.2f` (2đ), trả lời câu hỏi nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, `print()`, `f-string (:.2f)`, toán tử `*`

### BT_TL_1.2 – Chuyển đổi giá trị ADC 12 bit sang điện áp ngõ ra cảm biến `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Khối cảm biến độ ẩm đất xuất tín hiệu tương tự vào bộ ADC 12 bit (`0–4095`, `V_ref = 3.3 V`). Cần phân biệt rõ ba đại lượng khác bản chất, không dùng thay thế nhau: mã số `ADC_Value` (`0–4095`), điện áp tín hiệu cảm biến `Sensor_Output_V` (`0–3.3 V`) và điện áp nguồn cấp máy bơm `Pump_Voltage_V` (`0 V` hoặc xấp xỉ `12 V`).
- **Mục tiêu:** Áp dụng công thức quy đổi ADC 12 bit sang điện áp ngõ ra cảm biến bằng biểu thức số học Python.
- **Kiến thức và cú pháp sử dụng:** `input()`, `int()`, phép toán `/`, `*`, `f-string (:.4f)`.
- **Dữ liệu đầu vào:** `ADC_Value` (`int`, không đơn vị, khoảng hợp lệ `0 – 4095`).
- **Yêu cầu thực hiện:**
  1. Khai báo hằng số `V_REF = 3.3` và `ADC_MAX = 4095`.
  2. Đọc `ADC_Value` từ bàn phím bằng `int(input(...))`.
  3. Tính `Sensor_Output_V = ADC_Value / ADC_MAX * V_REF` (đơn vị `V`) và in kết quả với 4 chữ số thập phân. *(Lưu ý: Công thức trên là mô hình quy đổi lý tưởng theo quy ước của học phần, với `ADC = 0` tương ứng `0 V` và `ADC = 4095` tương ứng `3,3 V`; chưa xét sai số lượng tử, sai số điện áp tham chiếu và sai số mạch đo thực tế).*
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp biên dưới:* `ADC_Value = 0` → `0.0000 V`.
  - *Trường hợp bình thường:* `ADC_Value = 2048` → `1.6504 V`.
  - *Trường hợp biên trên:* `ADC_Value = 4095` → `3.3000 V`.

<pre>
Nhập giá trị ADC (0-4095): <b>2048</b>
ADC_Value = 2048 -> Sensor_Output_V = 1.6504 V
</pre>

- **Câu hỏi nhận xét:** Nếu dùng phép chia nguyên `//` thay cho phép chia thực `/` trong công thức `ADC_Value / 4095 * 3.3`, kết quả với `ADC_Value = 2048` sẽ sai như thế nào?
- **Bảng kiểm chất lượng thực hiện:** Khai báo hằng số rõ ràng (2đ), công thức đúng thứ tự ưu tiên (3đ), kiểm thử đủ 3 giá trị `0 / 2048 / 4095` (3đ), định dạng `:.4f` và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `int()`, hằng số `V_REF = 3.3`, toán tử `/`, `*`, `f-string (:.4f)`

### BT_TL_1.3 – Tính công suất tức thời và tỷ số dòng điện của máy bơm DC `[M2 – Thực hiện | 30 phút]`
- **Bối cảnh kỹ thuật:** Khối giám sát điện đo điện áp `Pump_Voltage_V` (`V`) và dòng điện `Pump_Current_A` (`A`) ngay tại đầu vào máy bơm DC 12 V (sau khối đóng/ngắt công suất).
- **Mục tiêu:** Tính hai đại lượng dẫn xuất `P = U × I` (`W`) và `K_I = I / I_rated` (với `I_rated = 1.5 A` giả định mô phỏng).
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, phép nhân `*`, chia `/`, định dạng phần trăm `:.1%`.
- **Dữ liệu đầu vào:** `Pump_Voltage_V` (`float`, `V`, `>= 0`) và `Pump_Current_A` (`float`, `A`, `>= 0`).
- **Yêu cầu thực hiện:**
  1. Gán hằng số `I_RATED_A = 1.5` (dòng định mức giả định trong mô hình, không phải thông số của một máy bơm thương mại cụ thể).
  2. Đọc `Pump_Voltage_V` và `Pump_Current_A` từ bàn phím.
  3. Tính `power_w = u * i` và `k_i = i / I_RATED_A`. *(Giả định dữ liệu nhập vào không âm; việc kiểm tra điều kiện đầu vào bằng `if` sẽ học ở Buổi 02).*
  4. In công suất (`W`, 2 chữ số thập phân) và tỷ số dòng điện (`K_I` và `%` định mức).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `U = 12.0 V`, `I = 1.50 A` → `P = 18.00 W`, `K_I = 1.00 (100.0%)`.
  - *Trường hợp biên (máy bơm tắt `OFF`):* `U = 0.0 V`, `I = 0.00 A` → `P = 0.00 W`, `K_I = 0.00 (0.0%)`.
  - *Trường hợp dòng cao:* `U = 11.8 V`, `I = 1.65 A` → `P = 19.47 W`, `K_I = 1.10 (110.0%)`.

<pre>
Nhập điện áp máy bơm (V): <b>11.8</b>
Nhập dòng điện máy bơm (A): <b>1.65</b>
Công suất tức thời P = 19.47 W
Tỷ số dòng điện K_I = 1.10 (110.0% định mức giả định 1.5 A)
</pre>

- **Câu hỏi nhận xét:** Vì sao giá trị `P = 19.47 W` chỉ là công suất tức thời tại thời điểm đo chứ không thể trực tiếp nhân với 1 giờ để kết luận điện năng tiêu thụ trong 1 giờ là `19.47 Wh`?
- **Bảng kiểm chất lượng thực hiện:** Đúng công thức `P` và `K_I` (4đ), kiểm thử đủ 3 trường hợp kể cả biên `0 V / 0 A` (3đ), định dạng đẹp đủ đơn vị (2đ), trả lời đúng câu hỏi nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, hằng số `I_RATED_A = 1.5`, `f-string (:.2f, :.1%)`

### BT_TL_1.4 – Tính nhiệt độ trung bình từ 5 mẫu đo liên tiếp `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Tại một trạm cảm biến, hệ thống ghi nhận 5 mẫu nhiệt độ môi trường liên tiếp (chu kỳ lấy mẫu 1 giờ/mẫu) để theo dõi mức nền nhiệt độ trong buổi sáng.
- **Mục tiêu:** Thực hành quản lý nhiều biến số đo cùng loại, tính tổng và trung bình cộng bằng biểu thức có dấu ngoặc đúng thứ tự ưu tiên.
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, dấu ngoặc `(...)`, phép cộng `+`, chia `/`, `f-string (:.2f)`.
- **Dữ liệu đầu vào:** 5 giá trị `t1..t5` (`float`, đơn vị `°C`).
- **Yêu cầu thực hiện:**
  1. Đọc 5 giá trị nhiệt độ bằng 5 lệnh `input()` riêng biệt.
  2. Tính `tong = t1 + t2 + t3 + t4 + t5` và `trung_binh = tong / 5`.
  3. In tổng và giá trị trung bình (2 chữ số thập phân, kèm đơn vị `°C`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `26.2, 27.0, 28.4, 29.1, 28.8` → Tổng `139.50 °C`, TB `27.90 °C`.
  - *Trường hợp biên (5 mẫu giống nhau):* `25.0` × 5 → TB `25.00 °C`.

<pre>
Mẫu 1 (°C): <b>26.2</b>
Mẫu 2 (°C): <b>27.0</b>
Mẫu 3 (°C): <b>28.4</b>
Mẫu 4 (°C): <b>29.1</b>
Mẫu 5 (°C): <b>28.8</b>
Tổng 5 mẫu nhiệt độ: 139.50 °C
Nhiệt độ trung bình: 27.90 °C
</pre>

- **Câu hỏi nhận xét:** (1) Nếu viết `t1 + t2 + t3 + t4 + t5 / 5` (quên dấu ngoặc đơn) thì chương trình tính ra giá trị gì và vì sao sai? (2) Nếu số phép đo tăng từ `5` lên `100`, việc khai báo từng biến riêng biệt có còn phù hợp không và vì sao? *(Câu hỏi định hướng sang cấu trúc `List` ở Chương 4, chưa yêu cầu dùng `List` tại Buổi 01).*
- **Bảng kiểm chất lượng thực hiện:** Nhập đủ 5 biến (2đ), tính tổng và trung bình đúng thứ tự phép toán (4đ), kiểm thử 2 trường hợp (2đ), trình bày và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, dấu ngoặc `(...)`, toán tử `+`, `/`, `f-string (:.2f)`

### BT_TL_1.5 – Xuất báo cáo tóm tắt một bản ghi đo hoàn chỉnh tại trạm `[M4 – Phân tích | 40 phút]`
- **Bối cảnh kỹ thuật:** Một bản ghi giám sát đầy đủ của trạm gồm 3 lớp thông tin: điều kiện môi trường (`Temperature_C`, `SoilMoisture_pct`), lệnh điều khiển (`Pump_Command`) và số đo điện (`Pump_Voltage_V`, `Pump_Current_A`).
- **Mục tiêu:** Kết hợp nhập nhiều kiểu dữ liệu, tính các đại lượng dẫn xuất và trình bày báo cáo kỹ thuật rõ ràng, chuẩn đơn vị.
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, `print()`, `f-string` căn lề cột.
- **Dữ liệu đầu vào:** `Station_ID` (`str`), `Timestamp` (`str`), `Temperature_C` (`float`, `°C`), `SoilMoisture_pct` (`float`, `%`), `Pump_Command` (`str`, `ON/OFF`), `Pump_Voltage_V` (`float`, `V`), `Pump_Current_A` (`float`, `A`).
- **Yêu cầu thực hiện:** *(Giảng viên trình bày trước ví dụ mẫu VD1.5 gồm nhập 1 bản ghi, tính 2 đại lượng dẫn xuất và in báo cáo phân nhóm để sinh viên nắm bố cục trước khi triển khai).*
  1. Đọc 7 trường dữ liệu của một bản ghi đo.
  2. Tính `Power_W = Pump_Voltage_V * Pump_Current_A` và `K_I = Pump_Current_A / I_RATED_A` (hằng số giả định `I_RATED_A = 1.5 A`). Lưu ý đây là phiếu đo giản lược dùng cho thực hành nhập xuất; trường `Sample_ID` sẽ do hệ thống ghi dữ liệu tự tạo trong tệp CSV ở các buổi sau.
  3. Xuất báo cáo dạng phiếu đo căn thẳng cột, tách rõ 3 nhóm thông tin: Môi trường, Điều khiển và Giám sát điện.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường (`ON`):* `S04`, `2026-01-01 12:00:00`, `31.8 °C`, `28.5%`, `ON`, `12.1 V`, `1.52 A` → `P = 18.39 W`, `K_I = 1.01`.
  - *Trường hợp biên (`OFF`):* `S01`, `2026-01-01 00:00:00`, `22.9 °C`, `36.0%`, `OFF`, `0.0 V`, `0.0 A` → `P = 0.00 W`, `K_I = 0.00`.

<pre>
========================================
BÁO CÁO GIÁM SÁT TRẠM S04
Thời điểm        : 2026-01-01 12:00:00
[Môi trường]     Nhiệt độ: 31.80 °C | Độ ẩm đất: 28.50 %
[Điều khiển]     Lệnh máy bơm: ON
[Giám sát điện]  U = 12.10 V | I = 1.52 A | P = 18.39 W | K_I = 1.01
========================================
</pre>

- **Câu hỏi nhận xét:** Nếu nhập `Pump_Command = ON` nhưng `Pump_Voltage_V = 0.0` và `Pump_Current_A = 0.0`, chương trình ở Buổi 01 có tự phát hiện được dấu hiệu bất thường không? Cần cấu trúc lệnh gì ở Buổi 02 để xử lý?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 7 trường (2đ), tính đúng `P` và `K_I` (3đ), bố cục phiếu báo cáo tách rõ 3 lớp thông tin và đơn vị (3đ), kiểm thử `ON/OFF` và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, `print()`, `f-string` căn lề cột


---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_1.1 (Bài A – Củng cố (bắt buộc)) – Tính khoảng cách thẳng giữa hai trạm cảm biến
- **Mục tiêu:** Củng cố nhập số thực và tính toán công thức hình học Euclide trên lưới tọa độ 4 × 3.
- **Dữ liệu đầu vào:** Tọa độ `(x1, y1)` và `(x2, y2)` (`float`, `m`).
- **Yêu cầu & Kiểm thử:** Tính `d = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5` làm tròn 2 chữ số thập phân. Kiểm thử với `S01 (10, 10)` và `S06 (20, 20)` → `14.14 m`; trường hợp biên hai trạm trùng nhau `(10, 10)` và `(10, 10)` → `0.00 m`.
- **Câu hỏi nhận xét:** Khoảng cách tính được đại diện cho khoảng cách đường thẳng; trong thực tế đi dây cáp dọc theo luống cây thì chiều dài dây có nhỏ hơn giá trị này được không?

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, toán tử `** 0.5` *(ưu tiên dùng `** 0.5` để giữ giới hạn kiến thức Buổi 01; nếu dùng `math.sqrt()` cần thêm `import math`)*, `f-string (:.2f)`

### BT_VN_1.2 (Bài B – Mở rộng (khuyến khích)) – Tính điện năng tiêu thụ khi biết rõ thời gian máy bơm chạy
- **Mục tiêu:** Phân biệt chính xác giữa công suất tức thời (`W`) và điện năng tiêu thụ (`Wh`).
- **Dữ liệu đầu vào:** `U` (`V`), `I` (`A`), và **thời gian máy bơm thực sự chạy** `t_phut` (`phút`).
- **Yêu cầu & Kiểm thử:** Tính `P = U * I` (`W`), đổi `t_gio = t_phut / 60`, tính `E = P * t_gio` (`Wh`). Kiểm thử với `12.0 V, 1.5 A, 20 phút` → `P = 18.00 W, E = 6.00 Wh`; biên `t_phut = 0` → `E = 0.00 Wh`.
- **Câu hỏi nhận xét:** Vì sao đề bài phải cung cấp thêm `t_phut` thay vì mặc định máy bơm chạy đủ 60 phút mỗi khi bản ghi theo giờ báo `ON`?

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, toán tử `*`, `/`, `f-string (:.2f)`

### BT_VN_1.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 02) – Làm quen biểu thức logic so sánh ngưỡng độ ẩm đất
- **Mục tiêu:** Làm quen có hướng dẫn (*M1*) với kiểu `bool` và hai ngưỡng `30% / 40%` trước khi học chính thức `if – elif – else` ở Buổi 02 (chưa yêu cầu sinh viên tự viết cấu trúc điều kiện trong buổi này).
- **Yêu cầu & Kiểm thử:** Chạy đoạn mã dưới đây với 3 giá trị `28.0`, `35.0`, `42.0` và giải thích ý nghĩa kết quả `True / False`:

```python
soil_moisture = float(input("Nhập độ ẩm đất (%): "))
need_pump_on = soil_moisture <= 30.0
need_pump_off = soil_moisture >= 40.0
print("Đạt ngưỡng bật (<= 30%):", need_pump_on)
print("Đạt ngưỡng tắt (>= 40%):", need_pump_off)
```

- **Câu hỏi nhận xét:** Khi nhập `35.0`, cả hai biểu thức đều trả về `False` — khi đó chỉ nhìn giá trị `35.0` mà không biết trạng thái trước đó thì có quyết định được lệnh `ON` hay `OFF` không?

> **Hàm / cú pháp gợi ý:** `float()`, `bool`, toán tử so sánh `<=`, `>=`


---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK01, SK03):** Phân biệt được dữ liệu cấu hình và dữ liệu đo; chuyển đổi đúng ADC 12 bit sang `Sensor_Output_V`; tính đúng `P` và `K_I` có đơn vị chuẩn.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 01 (thang 10 điểm):**
  - Hiểu đúng yêu cầu và xác định đúng kiểu dữ liệu, đơn vị: `1.5 đ`
  - Sử dụng đúng cú pháp Python tuần tự (`input`, ép kiểu, `f-string`): `2.5 đ`
  - Công thức và thứ tự ưu tiên phép toán chính xác: `3.0 đ`
  - Kiểm thử đủ trường hợp bình thường và trường hợp biên: `1.5 đ`
  - Trình bày mã rõ ràng và trả lời câu hỏi nhận xét: `1.5 đ`
- **Phân hóa mức độ:** *Cơ bản* (đúng BT_TL_1.1–BT_TL_1.4) | *Khá* (hoàn thành đủ BT_TL_1.5 và kiểm thử biên) | *Tốt* (trả lời chặt chẽ các câu hỏi nhận xét kỹ thuật) | *Mở rộng* (hoàn thành đầy đủ BT_VN_1.1–BT_VN_1.3).
- **Định hướng Project cuối kỳ:** Xem trước [Rubric đánh giá Project cuối kỳ (công bố từ đầu học phần)](README.md#rubric-đánh-giá-project-cuối-kỳ) để chủ động lập kế hoạch học tập xuyên suốt 12 buổi.
