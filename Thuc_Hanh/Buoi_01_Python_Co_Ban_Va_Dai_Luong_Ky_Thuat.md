# BUỔI 01: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 1–2 – Tổng quan Python, Biến, Kiểu dữ liệu & Nhập/xuất](../Ly_Thuyet/Chuong_02_Bien_Kieu_Du_Lieu_Bieu_Thuc_Va_Nhap_Xuat.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Python cơ bản và các đại lượng kỹ thuật | Thời lượng: 3 tiết (150 phút)

> **Lưu ý chung:** Toàn bộ các bài dưới đây viết theo cấu trúc chương trình tuần tự (không sử dụng if, vòng lặp, danh sách, từ điển, hàm def hay try-except). Trong các nhật ký chạy mẫu bên dưới, phần chương trình in ra viết chữ thường còn phần người dùng nhập (dữ liệu người dùng nhập được in đậm).


### Bài 1 (BT1.1) – Nhập và hiển thị thông tin cảm biến [15 phút]

Viết chương trình Python đọc mã cảm biến (chuỗi) và nhiệt độ đo được (số thực, đơn vị °C) từ bàn phím, sau đó hiển thị lại thông tin cảm biến với nhiệt độ làm tròn đến 2 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập mã cảm biến: <b>ST01</b>
Nhập nhiệt độ (°C): <b>25.6</b>
Cảm biến: ST01
Nhiệt độ: 25.60 °C

Nhập mã cảm biến: <b>ST04</b>
Nhập nhiệt độ (°C): <b>24.85</b>
Cảm biến: ST04
Nhiệt độ: 24.85 °C
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`


### Bài 2 (BT1.2) – Chuyển đổi giá trị ADC 12 bit sang điện áp [25 phút]

Một vi điều khiển sử dụng bộ ADC 12 bit (giá trị nguyên từ 0 đến 4095) với điện áp tham chiếu V_ref = 3.3 V. Viết chương trình đọc một giá trị ADC từ bàn phím, tính điện áp tương ứng theo công thức lý tưởng V = ADC / 4095 × 3.3 và hiển thị kết quả đến 3 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập giá trị ADC: <b>0</b>
Giá trị ADC: 0
Điện áp: 0.000 V

Nhập giá trị ADC: <b>1000</b>
Giá trị ADC: 1000
Điện áp: 0.806 V

Nhập giá trị ADC: <b>2500</b>
Giá trị ADC: 2500
Điện áp: 2.015 V

Nhập giá trị ADC: <b>4095</b>
Giá trị ADC: 4095
Điện áp: 3.300 V
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, `toán tử số học (/`, `*)`


### Bài 3 (BT1.3) – Tính dòng điện theo định luật Ohm [25 phút]

Viết chương trình đọc điện áp V (đơn vị V) và điện trở R (đơn vị ohm, giả định R > 0) từ bàn phím, tính cường độ dòng điện theo định luật Ohm I = V / R và hiển thị kết quả theo cả đơn vị A (4 chữ số thập phân) và mA (2 chữ số thập phân). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập điện áp (V): <b>5</b>
Nhập điện trở (ohm): <b>1000</b>
Dòng điện: 0.0050 A
Dòng điện: 5.00 mA

Nhập điện áp (V): <b>3.3</b>
Nhập điện trở (ohm): <b>330</b>
Dòng điện: 0.0100 A
Dòng điện: 10.00 mA
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.4f`, `:.2f)`, `toán tử số học (/`, `*)`


### Bài 4 (BT1.4) – Tính tổng và trung bình năm phép đo nhiệt độ [35 phút]

Viết chương trình đọc lần lượt năm giá trị nhiệt độ (số thực, đơn vị °C) từ bàn phím bằng năm biến riêng biệt, sau đó tính tổng và giá trị trung bình của năm phép đo (hiển thị 2 chữ số thập phân). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập phép đo 1 (°C): <b>24.5</b>
Nhập phép đo 2 (°C): <b>25.0</b>
Nhập phép đo 3 (°C): <b>25.5</b>
Nhập phép đo 4 (°C): <b>26.0</b>
Nhập phép đo 5 (°C): <b>24.0</b>
Tổng: 125.00 °C
Trung bình: 25.00 °C
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, `dấu ngoặc ()`, `toán tử số học (+`, `/)`


### Bài 5 (BT1.5) – Tổng hợp thông tin ba cảm biến [35 phút]

Viết chương trình đọc mã và nhiệt độ (°C) của ba cảm biến bằng các biến tường minh, tính nhiệt độ trung bình của cả ba cảm biến và hiển thị thành bảng kết quả. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập mã cảm biến 1: <b>ST01</b>
Nhập nhiệt độ cảm biến 1 (°C): <b>24.5</b>
Nhập mã cảm biến 2: <b>ST02</b>
Nhập nhiệt độ cảm biến 2 (°C): <b>25.1</b>
Nhập mã cảm biến 3: <b>ST03</b>
Nhập nhiệt độ cảm biến 3 (°C): <b>26.3</b>
BẢNG ĐO CẢM BIẾN
------------------------------
ST01: 24.50 °C
ST02: 25.10 °C
ST03: 26.30 °C
------------------------------
Nhiệt độ trung bình: 25.30 °C
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, `toán tử số học (+`, `/)`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố (HW1.1) · Vận dụng (HW1.2) · Cầu nối sang Buổi 2 (HW1.3)


### Bài 1 (HW1.1 – Củng cố) – Tính điện áp và điện áp trung bình từ năm giá trị ADC

Viết chương trình nhập riêng đúng năm giá trị ADC 12 bit (V_ref = 3.3 V) từ bàn phím (không dùng vòng lặp hoặc danh sách), tính điện áp tương ứng cho từng mẫu và điện áp trung bình, hiển thị đến 3 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập giá trị ADC 1: <b>500</b>
Nhập giá trị ADC 2: <b>1200</b>
Nhập giá trị ADC 3: <b>2000</b>
Nhập giá trị ADC 4: <b>2800</b>
Nhập giá trị ADC 5: <b>3500</b>
Mẫu 1 (ADC = 500): 0.403 V
Mẫu 2 (ADC = 1200): 0.967 V
Mẫu 3 (ADC = 2000): 1.612 V
Mẫu 4 (ADC = 2800): 2.256 V
Mẫu 5 (ADC = 3500): 2.821 V
Điện áp trung bình: 1.612 V
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, `toán tử số học (+`, `/`, `*)`


### Bài 2 (HW1.2 – Vận dụng) – Phân tích chuỗi năm phép đo nhiệt độ

Viết chương trình nhập riêng năm giá trị nhiệt độ (°C) từ bàn phím (không dùng vòng lặp hoặc danh sách), tính tổng, trung bình và độ chênh lệch giữa mẫu đo thứ năm và mẫu đo thứ nhất (t5 - t1). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập nhiệt độ 1 (°C): <b>23.8</b>
Nhập nhiệt độ 2 (°C): <b>24.2</b>
Nhập nhiệt độ 3 (°C): <b>24.5</b>
Nhập nhiệt độ 4 (°C): <b>25.1</b>
Nhập nhiệt độ 5 (°C): <b>24.9</b>
Tổng: 122.50 °C
Trung bình: 24.50 °C
Chênh lệch (mẫu 5 - mẫu 1): 1.10 °C
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, `toán tử số học (+`, `-`, `/)`


### Bài 3 (HW1.3 – Cầu nối sang Buổi 2) – Nhận diện dữ liệu nhập không phù hợp

Xét chương trình đọc giá trị ADC 12 bit (miền hợp lệ 0–4095) ở Bài 2 khi người dùng nhập lần lượt năm chuỗi sau. Hoàn thành bảng phân tích và trả lời câu hỏi bên dưới (chưa cần viết mã kiểm tra lỗi):


| Tình huống | Dữ liệu nhập | Chuyển sang int được không? | Hợp lệ miền 0–4095? | Phân loại (Hợp lệ / Lỗi kiểu / Lỗi miền) |
| --- | --- | --- | --- | --- |
| 1 | 2500 |  |  |  |
| 2 | abc |  |  |  |
| 3 | -10 |  |  |  |
| 4 | 5000 |  |  |  |
| 5 | 2500.5 |  |  |  |

Yêu cầu trả lời ngắn: (1) Phân biệt lỗi kiểu dữ liệu và lỗi miền giá trị; (2) Đề xuất bằng lời hai bước chương trình cần kiểm tra trước khi tính điện áp từ giá trị nhập.


> **Hàm / cú pháp gợi ý:** `Tư duy phân loại dữ liệu (chuẩn bị cho if và try-except ở Buổi 2)`
