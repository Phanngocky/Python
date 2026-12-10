# THỰC HÀNH BUỔI 01 (LAB 1): PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết (45 phút) + 3 tiết thực hành (150 phút)
- **Liên kết lý thuyết:** [Chương 1 – Python cơ bản và các đại lượng kỹ thuật](../../Ly_Thuyet/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md)
- **Quy ước nhật ký chạy mẫu:** Trong các tệp Word (`03_Class_Exercises.docx`, `04_Homework.docx`), dữ liệu người dùng nhập được **in đậm và gạch chân**; trong Markdown dưới đây được đặt trong cặp **`<...>`** hoặc ghi chú rõ ngay trên dòng nhập.
- **Giới hạn kiến thức:** Chỉ viết chương trình **tuần tự**; không dùng `if`, vòng lặp, `list`, `dict`, `def` hay `try-except`.

---

## Phần A – Bài tập thực hành trên lớp (`03_Class_Exercises.docx`)

### Bài 1 (BT1.1) – Nhập và hiển thị thông tin cảm biến *(15 phút)*

Viết chương trình Python đọc mã cảm biến (chuỗi) và nhiệt độ đo được (số thực, °C), sau đó hiển thị lại thông tin với nhiệt độ làm tròn 2 chữ số thập phân.

```text
Enter sensor ID: ST01
Enter temperature (C): 25.6
Sensor: ST01
Temperature: 25.60 C

Enter sensor ID: ST04
Enter temperature (C): 24.85
Sensor: ST04
Temperature: 24.85 C
```

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`

---

### Bài 2 (BT1.2) – Chuyển đổi giá trị ADC 12 bit sang điện áp *(25 phút)*

Viết chương trình đọc giá trị ADC 12 bit (`0–4095`, $V_{\text{ref}} = 3.3\text{ V}$), tính điện áp theo công thức $V = \frac{ADC}{4095} \times 3.3$ và hiển thị kết quả đến 3 chữ số thập phân.

```text
Enter ADC value: 0
ADC: 0
Voltage: 0.000 V

Enter ADC value: 1000
ADC: 1000
Voltage: 0.806 V

Enter ADC value: 2500
ADC: 2500
Voltage: 2.015 V

Enter ADC value: 4095
ADC: 4095
Voltage: 3.300 V
```

**Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, toán tử số học (`/`, `*`)

---

### Bài 3 (BT1.3) – Tính dòng điện theo định luật Ohm *(25 phút)*

Viết chương trình đọc điện áp $V$ (V) và điện trở $R$ ($\Omega$, giả định $R > 0$), tính dòng điện $I = V / R$ và hiển thị theo cả đơn vị A (4 chữ số thập phân) và mA (2 chữ số thập phân).

```text
Enter voltage (V): 5
Enter resistance (ohm): 1000
Current: 0.0050 A
Current: 5.00 mA

Enter voltage (V): 3.3
Enter resistance (ohm): 330
Current: 0.0100 A
Current: 10.00 mA
```

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.4f, :.2f)`, toán tử số học (`/`, `*`)

---

### Bài 4 (BT1.4) – Tính tổng và trung bình năm phép đo nhiệt độ *(35 phút)*

Viết chương trình đọc lần lượt năm giá trị nhiệt độ (°C) bằng năm biến riêng biệt, sau đó tính và in tổng cùng giá trị trung bình (2 chữ số thập phân).

```text
Measurement 1 (C): 24.5
Measurement 2 (C): 25.0
Measurement 3 (C): 25.5
Measurement 4 (C): 26.0
Measurement 5 (C): 24.0
Total: 125.00 C
Average: 25.00 C
```

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, dấu ngoặc `()`, toán tử số học (`+`, `/`)

---

### Bài 5 (BT1.5) – Tổng hợp thông tin ba cảm biến *(35 phút)*

Viết chương trình đọc mã và nhiệt độ (°C) của ba cảm biến bằng các biến tường minh, tính nhiệt độ trung bình của ba cảm biến và hiển thị thành bảng kết quả.

```text
Sensor 1 ID: ST01
Sensor 1 temperature (C): 24.5
Sensor 2 ID: ST02
Sensor 2 temperature (C): 25.1
Sensor 3 ID: ST03
Sensor 3 temperature (C): 26.3
SENSOR MEASUREMENT
------------------------------
ST01: 24.50 C
ST02: 25.10 C
ST03: 26.30 C
------------------------------
Average temperature: 25.30 C
```

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, toán tử số học (`+`, `/`)

---

## Phần B – Bài tập về nhà (`04_Homework.docx`)

### Bài 1 (HW1.1 – Củng cố) – Tính điện áp và điện áp trung bình từ năm giá trị ADC

Viết chương trình nhập riêng đúng năm giá trị ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$), tính điện áp tương ứng cho từng mẫu và điện áp trung bình đến 3 chữ số thập phân.

```text
ADC 1: 500
ADC 2: 1200
ADC 3: 2000
ADC 4: 2800
ADC 5: 3500
ADC 1 (500): 0.403 V
ADC 2 (1200): 0.967 V
ADC 3 (2000): 1.612 V
ADC 4 (2800): 2.256 V
ADC 5 (3500): 2.821 V
Average voltage: 1.612 V
```

**Hàm / cú pháp gợi ý:** `input`, `int`, `print`, `f-string (:.3f)`, toán tử số học (`+`, `/`, `*`)

---

### Bài 2 (HW1.2 – Vận dụng) – Phân tích chuỗi năm phép đo nhiệt độ

Viết chương trình nhập riêng năm giá trị nhiệt độ (°C), tính tổng, trung bình và độ chênh lệch giữa mẫu thứ năm và mẫu thứ nhất ($t_5 - t_1$).

```text
Temperature 1 (C): 23.8
Temperature 2 (C): 24.2
Temperature 3 (C): 24.5
Temperature 4 (C): 25.1
Temperature 5 (C): 24.9
Total: 122.50 C
Average: 24.50 C
Difference (t5 - t1): 1.10 C
```

**Hàm / cú pháp gợi ý:** `input`, `float`, `print`, `f-string (:.2f)`, toán tử số học (`+`, `-`, `/`)

---

### Bài 3 (HW1.3 – Cầu nối sang Buổi 2) – Nhận diện dữ liệu nhập không phù hợp

Phân tích năm giá trị nhập vào bài toán ADC 12 bit (`2500`, `abc`, `-10`, `5000`, `2500.5`): phân loại thành *hợp lệ*, *lỗi kiểu dữ liệu* hay *lỗi miền giá trị*, và đề xuất bằng lời hai bước cần kiểm tra trước khi tính điện áp (chưa viết mã `if` hay `try-except`).
