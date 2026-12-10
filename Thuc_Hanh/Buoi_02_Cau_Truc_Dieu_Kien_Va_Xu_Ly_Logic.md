# BUỔI 02: CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Cấu trúc điều khiển và kiểm tra dữ liệu | Thời lượng: 3 tiết (150 phút)

> **Lưu ý chung:** Không sử dụng danh sách (List), từ điển (Dictionary), split(), hàm def hay đọc/ghi tệp trong các bài bắt buộc. Trong nhật ký chạy mẫu bên dưới, phần chương trình in ra viết chữ thường còn (dữ liệu người dùng nhập được in đậm).


### Bài 1 (BT2.1) – Phân loại nhiệt độ cảm biến [15 phút]

Viết chương trình đọc một giá trị nhiệt độ (số thực, °C) từ bàn phím và phân loại theo quy ước: T < 20 là LOW; 20 <= T <= 30 là NORMAL; 30 < T <= 40 là WARNING; T > 40 là HIGH. Hiển thị nhiệt độ đến 2 chữ số thập phân cùng trạng thái (chưa dùng vòng lặp hay try-except). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `input`, `float`, `if`, `elif`, `else`, `toán tử so sánh (<`, `<=)`, `print`, `f-string (:.2f)`


### Bài 2 (BT2.2) – Kiểm tra miền giá trị ADC 12 bit [25 phút]

Viết chương trình đọc một giá trị ADC nguyên từ bàn phím và kiểm tra xem giá trị có nằm trong miền hợp lệ 0–4095 không. Nếu hợp lệ, tính điện áp V = ADC / 4095 × 3.3 (3 chữ số thập phân); nếu không hợp lệ, thông báo lỗi và không tính điện áp (chưa yêu cầu bắt lỗi nhập chữ). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `input`, `int`, `if`, `else`, `and`, `toán tử so sánh (>=`, `<=)`, `print`, `f-string (:.3f)`


### Bài 3 (BT2.3) – Thống kê N phép đo nhiệt độ [35 phút]

Viết chương trình đọc số lượng phép đo N (nguyên dương), dùng vòng lặp for nhập lần lượt N giá trị nhiệt độ (°C), sau đó tính tổng, nhiệt độ trung bình và đếm số mẫu lớn hơn 30 °C (không dùng List). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `input`, `int`, `float`, `for`, `range`, `if`, `biến đếm`, `biến tích lũy`, `print`, `f-string (:.2f)`


### Bài 4 (BT2.4) – Nhập chuỗi ADC đến khi gặp tín hiệu kết thúc [30 phút]

Viết chương trình đọc liên tục các giá trị ADC nguyên cho đến khi người dùng nhập -1 (sentinel kết thúc). Giá trị nằm ngoài miền 0–4095 bị bỏ qua; chỉ cộng và đếm các mẫu hợp lệ. Sau vòng lặp, hiển thị số mẫu hợp lệ, tổng và giá trị trung bình (nếu không có mẫu nào thì thông báo 'Không có mẫu hợp lệ'). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `while True`, `input`, `int`, `if`, `else`, `break`, `biến đếm`, `biến tích lũy`, `print`, `f-string`


### Bài 5 (BT2.5) – Thống kê ADC hợp lệ và xử lý dữ liệu nhập sai [35 phút]

Mở rộng Bài 4: sử dụng try-except ValueError để bắt lỗi khi người dùng nhập chuỗi không phải số nguyên (báo lỗi và yêu cầu nhập tiếp), loại bỏ giá trị ngoài miền 0–4095, dừng khi gặp -1, đồng thời đếm số mẫu hợp lệ lớn hơn nghiêm ngặt 3000. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `while True`, `try`, `except ValueError`, `if`, `or`, `break`, `continue`, `biến đếm/tích lũy`, `print`, `f-string`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố (HW2.1) · Vận dụng (HW2.2) · Cầu nối sang Buổi 3 (HW2.3)


### Bài 1 (HW2.1 – Củng cố) – Thống kê điện áp từ nhiều phép đo

Viết chương trình nhập liên tục các giá trị điện áp (số thực, miền hợp lệ 0–3.3 V) cho đến khi nhập -1 (sentinel). Bỏ qua giá trị ngoài miền; tính số mẫu hợp lệ, tổng, điện áp trung bình và số mẫu lớn hơn 2.5 V. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `while True`, `input`, `float`, `if`, `or`, `break`, `continue`, `print`, `f-string (:.2f)`


### Bài 2 (HW2.2 – Vận dụng) – Phân loại và thống kê 10 phép đo nhiệt độ

Viết chương trình dùng vòng lặp for đọc 10 giá trị nhiệt độ (°C, không dùng List), phân loại theo quy ước 3 mức riêng của bài (T < 20: LOW; 20 <= T <= 30: NORMAL; T > 30: HIGH), đếm số mẫu mỗi nhóm và tính nhiệt độ trung bình. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `for`, `range(10)`, `input`, `float`, `if`, `elif`, `else`, `biến đếm`, `biến tích lũy`, `print`, `f-string`


### Bài 3 (HW2.3 – Cầu nối sang Buổi 3) – Nhận diện lỗi trong bản ghi cảm biến

Mỗi bản ghi cảm biến có cấu trúc chuẩn gồm 3 trường ngăn cách bởi dấu phẩy: sensor_id,temperature,adc (ví dụ ST01,25.6,2500). Hãy phân tích 6 bản ghi sau (chỉ lập bảng và mô tả bằng lời trình tự kiểm tra; chưa yêu cầu viết mã split() hay List):


| Bản ghi | Số trường | Trạng thái (Hợp lệ / Thiếu trường / Rỗng / Sai kiểu / Sai miền) | Giải thích |
| --- | --- | --- | --- |
| ST01,25.6,2500 |  |  |  |
| ST02,27.1 |  |  |  |
| ST03,abc,2500 |  |  |  |
| ST04,25.0,5000 |  |  |  |
| ST05,,2500 |  |  |  |
| ST06,24.5,2500 |  |  |  |


> **Hàm / cú pháp gợi ý:** `Tư duy phân tách và kiểm định bản ghi (chuẩn bị cho String`, `split() và List ở Buổi 3)`
