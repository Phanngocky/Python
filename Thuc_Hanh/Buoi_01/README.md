# THỰC HÀNH BUỔI 01: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết (45 phút) + 3 tiết thực hành (150 phút)
- **Liên kết lý thuyết:** [Chương 1 – Python cơ bản và các đại lượng kỹ thuật](../../Ly_Thuyet/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **<u>in đậm và gạch chân</u>**.
- **Giới hạn kiến thức:** Chỉ viết chương trình **tuần tự**; không sử dụng `if`, vòng lặp, danh sách, từ điển, hàm `def` hay `try-except`.

---

## Phần A – Bài tập thực hành trên lớp (`03_Class_Exercises.docx`)

### Bài 1 (BT1.1) – Nhập và hiển thị thông tin cảm biến *(15 phút)*

Viết chương trình Python đọc mã cảm biến (chuỗi) và nhiệt độ đo được (số thực, đơn vị °C) từ bàn phím, sau đó hiển thị lại thông tin cảm biến với nhiệt độ làm tròn đến 2 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập mã cảm biến: <b><u>ST01</u></b>
Nhập nhiệt độ (°C): <b><u>25.6</u></b>
Cảm biến: ST01
Nhiệt độ: 25.60 °C

Nhập mã cảm biến: <b><u>ST04</u></b>
Nhập nhiệt độ (°C): <b><u>24.85</u></b>
Cảm biến: ST04
Nhiệt độ: 24.85 °C
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`

---

### Bài 2 (BT1.2) – Chuyển đổi giá trị ADC 12 bit sang điện áp *(25 phút)*

Một vi điều khiển sử dụng bộ ADC 12 bit (giá trị nguyên từ `0` đến `4095`) với điện áp tham chiếu $V_{\text{ref}} = 3.3\text{ V}$. Viết chương trình đọc một giá trị ADC từ bàn phím, tính điện áp tương ứng theo công thức lý tưởng $V = \frac{ADC}{4095} \times 3.3$ và hiển thị kết quả đến 3 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập giá trị ADC: <b><u>0</u></b>
Giá trị ADC: 0
Điện áp: 0.000 V

Nhập giá trị ADC: <b><u>1000</u></b>
Giá trị ADC: 1000
Điện áp: 0.806 V

Nhập giá trị ADC: <b><u>2500</u></b>
Giá trị ADC: 2500
Điện áp: 2.015 V

Nhập giá trị ADC: <b><u>4095</u></b>
Giá trị ADC: 4095
Điện áp: 3.300 V
</pre>

**Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, toán tử số học (`/`, `*`)

---

### Bài 3 (BT1.3) – Tính dòng điện theo định luật Ohm *(25 phút)*

Viết chương trình đọc điện áp $V$ (đơn vị V) và điện trở $R$ (đơn vị ohm, giả định $R > 0$) từ bàn phím, tính cường độ dòng điện theo định luật Ohm $I = V / R$ và hiển thị kết quả theo cả đơn vị A (4 chữ số thập phân) và mA (2 chữ số thập phân). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập điện áp (V): <b><u>5</u></b>
Nhập điện trở (ohm): <b><u>1000</u></b>
Dòng điện: 0.0050 A
Dòng điện: 5.00 mA

Nhập điện áp (V): <b><u>3.3</u></b>
Nhập điện trở (ohm): <b><u>330</u></b>
Dòng điện: 0.0100 A
Dòng điện: 10.00 mA
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.4f, :.2f)`, toán tử số học (`/`, `*`)

---

### Bài 4 (BT1.4) – Tính tổng và trung bình năm phép đo nhiệt độ *(35 phút)*

Viết chương trình đọc lần lượt năm giá trị nhiệt độ (°C) từ bàn phím bằng năm biến riêng biệt, sau đó tính và hiển thị tổng cùng giá trị trung bình (2 chữ số thập phân). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập phép đo 1 (°C): <b><u>24.5</u></b>
Nhập phép đo 2 (°C): <b><u>25.0</u></b>
Nhập phép đo 3 (°C): <b><u>25.5</u></b>
Nhập phép đo 4 (°C): <b><u>26.0</u></b>
Nhập phép đo 5 (°C): <b><u>24.0</u></b>
Tổng: 125.00 °C
Trung bình: 25.00 °C
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, dấu ngoặc `()`, toán tử số học (`+`, `/`)

---

### Bài 5 (BT1.5) – Tổng hợp thông tin ba cảm biến *(35 phút)*

Viết chương trình đọc mã và nhiệt độ (°C) của ba cảm biến bằng các biến tường minh, tính nhiệt độ trung bình của ba cảm biến và hiển thị thành bảng kết quả. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập mã cảm biến 1: <b><u>ST01</u></b>
Nhập nhiệt độ cảm biến 1 (°C): <b><u>24.5</u></b>
Nhập mã cảm biến 2: <b><u>ST02</u></b>
Nhập nhiệt độ cảm biến 2 (°C): <b><u>25.1</u></b>
Nhập mã cảm biến 3: <b><u>ST03</u></b>
Nhập nhiệt độ cảm biến 3 (°C): <b><u>26.3</u></b>
BẢNG ĐO CẢM BIẾN
------------------------------
ST01: 24.50 °C
ST02: 25.10 °C
ST03: 26.30 °C
------------------------------
Nhiệt độ trung bình: 25.30 °C
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, toán tử số học (`+`, `/`)

---

## Phần B – Bài tập về nhà (`04_Homework.docx`)

### Bài 1 (HW1.1 – Củng cố) – Tính điện áp và điện áp trung bình từ năm giá trị ADC

Viết chương trình nhập riêng đúng năm giá trị ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$), tính điện áp tương ứng cho từng mẫu và điện áp trung bình đến 3 chữ số thập phân. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập giá trị ADC 1: <b><u>500</u></b>
Nhập giá trị ADC 2: <b><u>1200</u></b>
Nhập giá trị ADC 3: <b><u>2000</u></b>
Nhập giá trị ADC 4: <b><u>2800</u></b>
Nhập giá trị ADC 5: <b><u>3500</u></b>
Mẫu 1 (ADC = 500): 0.403 V
Mẫu 2 (ADC = 1200): 0.967 V
Mẫu 3 (ADC = 2000): 1.612 V
Mẫu 4 (ADC = 2800): 2.256 V
Mẫu 5 (ADC = 3500): 2.821 V
Điện áp trung bình: 1.612 V
</pre>

**Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, toán tử số học (`+`, `/`, `*`)

---

### Bài 2 (HW1.2 – Vận dụng) – Phân tích chuỗi năm phép đo nhiệt độ

Viết chương trình nhập riêng năm giá trị nhiệt độ (°C), tính tổng, trung bình và độ chênh lệch giữa mẫu thứ năm và mẫu thứ nhất ($t_5 - t_1$). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **<u>in đậm và gạch chân</u>**):

<pre>
Nhập nhiệt độ 1 (°C): <b><u>23.8</u></b>
Nhập nhiệt độ 2 (°C): <b><u>24.2</u></b>
Nhập nhiệt độ 3 (°C): <b><u>24.5</u></b>
Nhập nhiệt độ 4 (°C): <b><u>25.1</u></b>
Nhập nhiệt độ 5 (°C): <b><u>24.9</u></b>
Tổng: 122.50 °C
Trung bình: 24.50 °C
Chênh lệch (mẫu 5 - mẫu 1): 1.10 °C
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, toán tử số học (`+`, `-`, `/`)

---

### Bài 3 (HW1.3 – Cầu nối sang Buổi 2) – Nhận diện dữ liệu nhập không phù hợp

Phân tích năm giá trị nhập vào bài toán ADC 12 bit (`2500`, `abc`, `-10`, `5000`, `2500.5`): phân loại thành *hợp lệ*, *lỗi kiểu dữ liệu* hay *lỗi miền giá trị*, và đề xuất bằng lời hai bước cần kiểm tra trước khi tính điện áp (chưa viết mã `if` hay `try-except`).
