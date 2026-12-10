# CHƯƠNG 3: CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 02 (`Thuc_Hanh/Buoi_02/`)  
> **Ngữ cảnh xuyên suốt:** Kiểm tra miền hợp lệ của điện áp/ADC, phân loại trạng thái cảm biến theo ngưỡng kỹ thuật (Thấp – Bình thường – Cảnh báo) và xử lý chặt các trường hợp biên.

---

## 3.1. Giới thiệu chương

Chương trình tính toán tuần tự ở Chương 2 chỉ thực hiện một nhánh duy nhất nên không thể tự cảnh báo khi nhiệt độ tăng vượt ngưỡng hay điện áp nguồn tụt xuống dưới mức an toàn. Chương 3 trình bày tư duy logic đúng/sai và cấu trúc rẽ nhánh `if`, `if-else`, `if-elif-else`, giúp chương trình đưa ra quyết định tự động dựa trên các ngưỡng kỹ thuật.

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:
1. Xây dựng đúng biểu thức so sánh (`<`, `<=`, `>`, `>=`, `==`, `!=`) và kết hợp điều kiện bằng `and`, `or`, `not`.
2. Phân biệt và sử dụng chính xác `if`, `if-else`, `if-elif-else` và điều kiện lồng nhau.
3. Kiểm tra đầy đủ các **giá trị biên** (đúng tại ngưỡng `0`, `25`, `32`, `4095`) để tránh khoảng hở hoặc chồng lấn miền điều kiện.
4. Viết chương trình kiểm tra đầu vào hợp lệ và phân loại trạng thái cảm biến theo nhiều điều kiện kỹ thuật.

## 3.3. Kiến thức tiên quyết

- Biến, kiểu `bool`, chuyển đổi kiểu và định dạng `f-string` (Chương 2).

---

## 3.4. Toán tử so sánh và toán tử logic

### 3.4.1. Sáu toán tử so sánh

Phép so sánh đối chiếu hai giá trị và luôn trả về một giá trị luận lý kiểu `bool` (`True` hoặc `False`). Bảng 2.1 tổng hợp sáu toán tử so sánh trong Python.

| Toán tử | Ý nghĩa | Ví dụ kỹ thuật | Kết quả (với `adc = 2500`, `T = 32.5`) |
| :-: | :--- | :--- | :-: |
| `==` | Bằng nhau | `adc == 4095` | `False` |
| `!=` | Khác nhau | `adc != 0` | `True` |
| `>` | Lớn hơn nghiêm ngặt | `T > 30` | `True` |
| `<` | Nhỏ hơn nghiêm ngặt | `T < 20` | `False` |
| `>=` | Lớn hơn hoặc bằng | `adc >= 0` | `True` |
| `<=` | Nhỏ hơn hoặc bằng | `adc <= 4095` | `True` |

**Lưu ý phân biệt `=` và `==`:** Dấu `=` là phép gán giá trị vào biến (`adc = 2500`), còn `==` là phép so sánh hai vế (`adc == 2500`).

### 3.4.2. Ba toán tử logic (`and`, `or`, `not`)

Toán tử logic dùng để ghép nhiều điều kiện so sánh thành một biểu thức điều kiện duy nhất:
- `and`: chỉ trả về `True` khi **cả hai** điều kiện cùng đúng (ví dụ kiểm tra miền hợp lệ `adc_value >= 0 and adc_value <= 4095`, Python cũng cho phép viết gọn thành `0 <= adc_value <= 4095`).
- `or`: trả về `True` khi **ít nhất một** trong hai điều kiện đúng (ví dụ phát hiện giá trị ngoài miền `adc_value < 0 or adc_value > 4095`).
- `not`: đảo ngược giá trị luận lý (`not True` cho `False`).

---

## 3.5. Cấu trúc rẽ nhánh (`if`, `if-else`, `if-elif-else`)

### 3.5.1. Cú pháp và quy tắc thụt lề

Python không dùng dấu ngoặc nhọn `{}` để bao khối lệnh mà dùng **dấu hai chấm `:`** kết hợp **thụt lề thống nhất (4 khoảng trắng)**.

```python
if dieu_kien_1:
    khoi_lenh_1
elif dieu_kien_2:
    khoi_lenh_2
else:
    khoi_lenh_con_lai
```

Khi thực thi chuỗi `if-elif-else`, trình thông dịch kiểm tra các điều kiện **tuần tự từ trên xuống dưới**, thực hiện đúng **nhánh đầu tiên thỏa mãn** rồi bỏ qua tất cả các nhánh còn lại. Do đó, thứ tự sắp xếp các ngưỡng quyết định trực tiếp tính đúng đắn của chương trình.

### 3.5.2. Phân loại ngưỡng nhiệt độ và kiểm tra miền ADC

Trong bài toán giám sát nhiệt độ cảm biến, ta áp dụng quy ước bốn mức chuẩn:
- $T < 20.0\text{ }^\circ\text{C}$ → `LOW`
- $20.0 \le T \le 30.0\text{ }^\circ\text{C}$ → `NORMAL`
- $30.0 < T \le 40.0\text{ }^\circ\text{C}$ → `WARNING`
- $T > 40.0\text{ }^\circ\text{C}$ → `HIGH`

Hình 3.1 tóm tắt cơ chế rẽ nhánh bốn mức nhiệt độ, điều kiện kiểm tra miền ADC 12 bit và sự khác biệt giữa phép gán với phép so sánh.

<p align="center"><img src="assets/ch02/fig02_01_phan_loai_nguong_nhiet_do_va_adc.png" alt="Phân loại ngưỡng nhiệt độ 4 mức và kiểm tra miền ADC 12 bit" width="780"/></p>
<p align="center"><em>Hình 3.1: Phân loại ngưỡng nhiệt độ bốn mức bằng <code>if-elif-else</code>, kiểm tra miền ADC 12 bit và phân biệt <code>=</code> với <code>==</code>.</em></p>

#### Ví dụ 3.1: Phân loại trạng thái nhiệt độ cảm biến

```python
temperature = 32.5

if temperature < 20:
    status = "LOW"
elif temperature <= 30:
    status = "NORMAL"
elif temperature <= 40:
    status = "WARNING"
else:
    status = "HIGH"

print(f"Nhiệt độ: {temperature:.2f} °C")
print(f"Trạng thái: {status}")
```

**Kết quả thực thi:**

```text
Nhiệt độ: 32.50 °C
Trạng thái: WARNING
```

**Phân tích điểm biên:** Khi `temperature = 30.0`, nhánh `elif temperature <= 30` đúng nên kết quả là `NORMAL`; khi `temperature = 30.1`, nhánh đó sai và chuyển sang `elif temperature <= 40` cho kết quả `WARNING`.

#### Ví dụ 3.2: Kiểm tra miền hợp lệ của giá trị ADC 12 bit

```python
adc_value = int(input("Nhập giá trị ADC: "))

if adc_value >= 0 and adc_value <= 4095:
    voltage = adc_value / 4095 * 3.3
    print("Giá trị ADC hợp lệ")
    print(f"Điện áp: {voltage:.3f} V")
else:
    print("Giá trị ADC không hợp lệ")
```

**Phân tích:** Với đầu vào `4200`, điều kiện `adc_value <= 4095` sai nên chương trình đi vào nhánh `else` và không thực hiện phép tính điện áp vô nghĩa. Lưu ý: ví dụ này chưa xử lý trường hợp người dùng nhập chữ (`"abc"`), nội dung đó được giải quyết ở Mục 2.8.

---



## 3.6. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Nhầm dấu gán `=` với phép so sánh `==` | Viết `if adc = 4095:` gây `SyntaxError` | Luôn dùng `==` khi so sánh bằng |
| Hở hoặc chồng lấn giá trị tại đúng biên ngưỡng | Viết `t < 25` và `t > 25` làm bỏ sót đúng `t == 25` | Kiểm thử tường minh mọi giá trị biên (`t == 25`, `t == 32`) |
| Sai thứ tự nhánh `elif` | Đặt điều kiện rộng (`t > 25`) trước điều kiện hẹp (`t > 35`) | Sắp xếp ngưỡng tăng dần hoặc giảm dần nhất quán |

## 3.7. Tóm tắt chương, câu hỏi ôn tập và thực hành

- Khối `if-elif-else` thực thi **tối đa một nhánh đầu tiên đúng**; mọi miền phân loại phải đầy đủ và không chồng lấn.
- **Câu hỏi ôn tập:** (1) Phân biệt 2 câu lệnh `if` độc lập với cấu trúc `if-elif`? (2) Vì sao cần kiểm thử các giá trị nằm đúng trên biên ngưỡng?
- **Thực hành tương ứng:** Buổi 02 (`Thuc_Hanh/Buoi_02/` – `BT2.1` đến `BT2.5` & `HW2.1`–`HW2.3`).
