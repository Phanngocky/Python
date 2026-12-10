# THỰC HÀNH BUỔI 02: CẤU TRÚC ĐIỀU KHIỂN VÀ KIỂM TRA DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết (45 phút) + 3 tiết thực hành (150 phút)
- **Liên kết lý thuyết:** [Chương 2 – Cấu trúc điều khiển và kiểm tra dữ liệu](../../Ly_Thuyet/Chuong_02_Cau_Truc_Dieu_Khien_Va_Kiem_Tra_Du_Lieu/Chuong_02_Cau_Truc_Dieu_Khien_Va_Kiem_Tra_Du_Lieu.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra viết chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.
- **Giới hạn kiến thức:** Không sử dụng `list`, `dict`, `split()`, hàm `def` hay đọc/ghi tệp trong các bài bắt buộc.

---

## Phần A – Bài tập thực hành trên lớp (`03_Class_Exercises.docx`)

### Bài 1 (BT2.1) – Phân loại nhiệt độ cảm biến *(15 phút)*

Viết chương trình đọc nhiệt độ (°C) và phân loại theo bốn mức: $T < 20$ (`LOW`), $20 \le T \le 30$ (`NORMAL`), $30 < T \le 40$ (`WARNING`), $T > 40$ (`HIGH`). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập nhiệt độ (°C): <b>19.9</b>
Nhiệt độ: 19.90 °C
Trạng thái: LOW

Nhập nhiệt độ (°C): <b>30</b>
Nhiệt độ: 30.00 °C
Trạng thái: NORMAL

Nhập nhiệt độ (°C): <b>30.1</b>
Nhiệt độ: 30.10 °C
Trạng thái: WARNING

Nhập nhiệt độ (°C): <b>40.1</b>
Nhiệt độ: 40.10 °C
Trạng thái: HIGH
</pre>

**Hàm / cú pháp gợi ý:** `input`, `float`, `if`, `elif`, `else`, toán tử so sánh (`<`, `<=`), `print`, `f-string (:.2f)`

---

### Bài 2 (BT2.2) – Kiểm tra miền giá trị ADC 12 bit *(25 phút)*

Viết chương trình đọc một giá trị ADC nguyên và kiểm tra miền hợp lệ `0–4095`. Nếu hợp lệ, tính điện áp $V = ADC / 4095 \times 3.3$ (3 chữ số thập phân); nếu ngoài miền, thông báo không hợp lệ và không tính điện áp. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập giá trị ADC: <b>2500</b>
Giá trị ADC hợp lệ
ADC: 2500
Điện áp: 2.015 V

Nhập giá trị ADC: <b>4096</b>
Giá trị ADC không hợp lệ

Nhập giá trị ADC: <b>-1</b>
Giá trị ADC không hợp lệ
</pre>

**Hàm / cú pháp gợi ý:** `input`, `int`, `if`, `else`, `and`, toán tử so sánh (`>=`, `<=`), `print`, `f-string (:.3f)`

---

### Bài 3 (BT2.3) – Thống kê N phép đo nhiệt độ *(35 phút)*

Viết chương trình nhập số lượng mẫu $N > 0$, dùng vòng lặp `for` nhập lần lượt $N$ nhiệt độ (°C), tính tổng, trung bình và đếm số mẫu lớn hơn `30 °C`. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập số lượng phép đo: <b>5</b>
Nhập nhiệt độ 1 (°C): <b>24.5</b>
Nhập nhiệt độ 2 (°C): <b>25.0</b>
Nhập nhiệt độ 3 (°C): <b>31.2</b>
Nhập nhiệt độ 4 (°C): <b>28.5</b>
Nhập nhiệt độ 5 (°C): <b>35.0</b>
Tổng: 144.20 °C
Trung bình: 28.84 °C
Số mẫu lớn hơn 30 °C: 2
</pre>

**Hàm / cú pháp gợi ý:** `input`, `int`, `float`, `for`, `range`, `if`, biến đếm, biến tích lũy, `print`, `f-string (:.2f)`

---

### Bài 4 (BT2.4) – Nhập chuỗi ADC đến khi gặp tín hiệu kết thúc *(30 phút)*

Viết chương trình đọc liên tục các giá trị ADC nguyên cho đến khi nhập `-1` (*sentinel*). Loại bỏ giá trị ngoài miền `0–4095`; thống kê số mẫu hợp lệ, tổng và trung bình (bảo vệ trường hợp không có mẫu hợp lệ). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập giá trị ADC (-1 để dừng): <b>1000</b>
Nhập giá trị ADC (-1 để dừng): <b>2000</b>
Nhập giá trị ADC (-1 để dừng): <b>5000</b>
Giá trị ADC ngoài miền hợp lệ
Nhập giá trị ADC (-1 để dừng): <b>3000</b>
Nhập giá trị ADC (-1 để dừng): <b>-1</b>
Số mẫu hợp lệ: 3
Tổng ADC: 6000
ADC trung bình: 2000.00

Nhập giá trị ADC (-1 để dừng): <b>-1</b>
Không có mẫu hợp lệ
</pre>

**Hàm / cú pháp gợi ý:** `while True`, `input`, `int`, `if`, `else`, `break`, biến đếm/tích lũy, `print`, `f-string`

---

### Bài 5 (BT2.5) – Thống kê ADC hợp lệ và xử lý dữ liệu nhập sai *(35 phút)*

Mở rộng Bài 4: bắt lỗi nhập chữ bằng `try-except ValueError`, bỏ qua giá trị ngoài miền `0–4095`, dừng khi gặp `-1` và đếm thêm số mẫu hợp lệ lớn hơn nghiêm ngặt `3000`. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập giá trị ADC (-1 để dừng): <b>1000</b>
Nhập giá trị ADC (-1 để dừng): <b>abc</b>
Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.
Nhập giá trị ADC (-1 để dừng): <b>2000</b>
Nhập giá trị ADC (-1 để dừng): <b>5000</b>
Giá trị ADC nằm ngoài miền 0-4095.
Nhập giá trị ADC (-1 để dừng): <b>3500</b>
Nhập giá trị ADC (-1 để dừng): <b>3000</b>
Nhập giá trị ADC (-1 để dừng): <b>-1</b>
Số mẫu hợp lệ: 4
Tổng ADC: 9500
ADC trung bình: 2375.00
Số mẫu lớn hơn 3000: 1
</pre>

**Hàm / cú pháp gợi ý:** `while True`, `try`, `except ValueError`, `if`, `or`, `break`, `continue`, biến đếm/tích lũy, `print`, `f-string`

---

## Phần B – Bài tập về nhà (`04_Homework.docx`)

### Bài 1 (HW2.1 – Củng cố) – Thống kê điện áp từ nhiều phép đo

Nhập liên tục điện áp (miền `0–3.3 V`) cho đến khi nhập `-1`; tính số mẫu hợp lệ, tổng, trung bình và số mẫu lớn hơn `2.5 V`. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập điện áp (-1 để dừng): <b>0.5</b>
Nhập điện áp (-1 để dừng): <b>1.2</b>
Nhập điện áp (-1 để dừng): <b>2.8</b>
Nhập điện áp (-1 để dừng): <b>3.0</b>
Nhập điện áp (-1 để dừng): <b>3.5</b>
Điện áp không hợp lệ
Nhập điện áp (-1 để dừng): <b>-0.2</b>
Điện áp không hợp lệ
Nhập điện áp (-1 để dừng): <b>2.0</b>
Nhập điện áp (-1 để dừng): <b>-1</b>
Số mẫu hợp lệ: 5
Tổng điện áp: 9.50 V
Điện áp trung bình: 1.90 V
Số mẫu lớn hơn 2.5 V: 2
</pre>

**Hàm / cú pháp gợi ý:** `while True`, `input`, `float`, `if`, `or`, `break`, `continue`, `print`, `f-string (:.2f)`

---

### Bài 2 (HW2.2 – Vận dụng) – Phân loại và thống kê 10 phép đo nhiệt độ

Dùng `for` nhập 10 nhiệt độ (°C), phân loại 3 mức (`<20`: `LOW`, `20–30`: `NORMAL`, `>30`: `HIGH`), đếm từng nhóm và tính trung bình. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập nhiệt độ 1 (°C): <b>24.5</b>
Nhập nhiệt độ 2 (°C): <b>25.0</b>
Nhập nhiệt độ 3 (°C): <b>31.2</b>
Nhập nhiệt độ 4 (°C): <b>28.5</b>
Nhập nhiệt độ 5 (°C): <b>35.0</b>
Nhập nhiệt độ 6 (°C): <b>29.0</b>
Nhập nhiệt độ 7 (°C): <b>32.5</b>
Nhập nhiệt độ 8 (°C): <b>26.0</b>
Nhập nhiệt độ 9 (°C): <b>38.0</b>
Nhập nhiệt độ 10 (°C): <b>27.5</b>
Trung bình: 29.72 °C
LOW: 0
NORMAL: 6
HIGH: 4
</pre>

**Hàm / cú pháp gợi ý:** `for`, `range(10)`, `input`, `float`, `if`, `elif`, `else`, biến đếm/tích lũy, `print`, `f-string`

---

### Bài 3 (HW2.3 – Cầu nối sang Buổi 3) – Nhận diện lỗi trong bản ghi cảm biến

Phân tích 6 bản ghi dạng `sensor_id,temperature,adc` (`ST01,25.6,2500`; `ST02,27.1`; `ST03,abc,2500`; `ST04,25.0,5000`; `ST05,,2500`; `ST06,24.5,2500`): xác định số trường, nhận diện thiếu trường / trường rỗng / sai kiểu / sai miền và mô tả trình tự kiểm tra bằng lời (chưa dùng `split()` hay `list`).
