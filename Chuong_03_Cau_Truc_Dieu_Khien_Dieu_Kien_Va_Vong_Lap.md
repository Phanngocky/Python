# CHƯƠNG 3: CẤU TRÚC ĐIỀU KHIỂN – ĐIỀU KIỆN, VÒNG LẶP VÀ XỬ LÝ NGOẠI LỆ

> **Phần I:** Nền tảng lập trình Python  
> **Thời lượng:** 2 buổi trên lớp (mỗi buổi gồm **1 tiết lý thuyết định hướng + 3 tiết thực hành** = 150 phút) / **3 giờ tự học trước ở nhà** theo mô hình lớp học đảo ngược  
> **Liên kết thực hành:** Buổi 02 ([`Buoi_02`](../Thuc_Hanh/Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md)) & Buổi 03 ([`Buoi_03`](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md)) *(tích hợp đầy đủ tại Mục 3.13 và Mục 3.14 bên dưới)*  
> **Ngữ cảnh xuyên suốt:** Phân loại ngưỡng nhiệt độ và độ ẩm đất, kiểm tra miền giá trị ADC 12 bit (`0–4095`), mô phỏng điều khiển vùng trễ `30% / 40%`, thống kê chuỗi phép đo bằng vòng lặp (`for`, `while`, `range()`, `break`, `continue`) và giới thiệu bắt lỗi chuyển kiểu `ValueError`.

---

## 3.1. Giới thiệu chương

Ở Chương 2, mọi chương trình đều thực thi tuần tự từ trên xuống dưới: nhận dữ liệu, tính theo công thức và hiển thị kết quả. Cách làm này bộc lộ hai hạn chế lớn trong bài toán đo lường thực tế: chương trình không thể tự phân loại trạng thái cảm biến hay từ chối giá trị ngoài miền (`-10`, `5000`), và cũng không thể xử lý hàng chục hay hàng trăm phép đo mà không lặp lại mã nguồn.

Chương 3 trang bị hai nhóm công cụ điều khiển luồng cốt lõi là **cấu trúc rẽ nhánh** (`if`, `if-else`, `if-elif-else`, điều kiện lồng nhau) và **cấu trúc lặp** (`for`, `while`, `range()`, `break`, `continue`), kèm phần **giới thiệu xử lý ngoại lệ cơ bản** (`try-except ValueError`), từ đó xây dựng quy trình kiểm tra và thống kê nhiều mẫu đo tin cậy trước khi học cấu trúc lưu trữ `String` và `List` ở Chương 4.

---

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:

1. Trình bày vai trò của cấu trúc rẽ nhánh và cấu trúc lặp trong điều khiển luồng chương trình và xử lý dữ liệu cảm biến.
2. Sử dụng thành thạo sáu toán tử so sánh (`==`, `!=`, `>`, `<`, `>=`, `<=`) và ba toán tử logic (`and`, `or`, `not`).
3. Xây dựng cấu trúc `if`, `if-else`, `if-elif-else` và điều kiện lồng nhau để phân loại trạng thái nhiệt độ, độ ẩm đất, kiểm tra miền hợp lệ của ADC 12 bit và mô phỏng điều khiển vùng trễ có xét trạng thái trước đó.
4. Vận dụng vòng lặp `for` với `range()` kết hợp biến đếm, biến tích lũy và cập nhật `min`/`max` để thống kê $N$ phép đo xác định.
5. Vận dụng vòng lặp `while`, giá trị kết thúc (*sentinel* `-1`), `break` và `continue` để xử lý chuỗi phép đo chưa biết trước số lượng và bảo vệ phép chia trung bình khỏi lỗi chia cho `0`.
6. Nhận biết cơ chế `try-except ValueError` (mức giới thiệu có mã khung) để ngăn lỗi dừng đột ngột khi nhập dữ liệu sai kiểu.

---

## 3.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `input()`, `print()`, chuyển kiểu `int()`/`float()`, toán tử số học và `f-string` (Chương 2).
- **Phạm vi và giới hạn kiến thức của Chương 3:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 3 |
| :--- | :--- | :--- |
| **Ôn tập** | Biến, kiểu dữ liệu, `input()`, `print()`, `f-string`, công thức ADC 12 bit, `P = U × I` | Vận dụng kế thừa từ Chương 2 |
| **Kiến thức chính thức (bắt buộc)** | Toán tử so sánh, toán tử logic (`and`, `or`, `not`), `if`, `if-else`, `if-elif-else`, điều kiện lồng nhau, `for`, `range()`, biến đếm/tích lũy/min/max, `while`, `break`, `continue` | Hiểu bản chất, tự viết, kiểm thử điểm biên và xử lý nhiều mẫu đo tuần tự |
| **Giới thiệu (chưa bắt buộc)** | `try-except ValueError`, xem trước chỉ số với `enumerate()` | Đọc hiểu và vận dụng theo mã khung; **không** mặc nhiên bắt buộc sinh viên tự viết `try-except` trong bài tập cơ bản |
| **Kiến thức chưa học** | Phương thức chuỗi (`strip()`, `split()`, `upper()`), `list` (`append()`, `List comprehension`), `dict`, hàm `def`, đọc/ghi tệp | **Không sử dụng** trong phần bắt buộc của Buổi 02 và Buổi 03; sẽ được giảng dạy hệ thống ở **Chương 4 – Buổi 04** |

---

## 3.4. Toán tử so sánh và toán tử logic

### 3.4.1. Sáu toán tử so sánh

Phép so sánh đối chiếu hai giá trị và luôn trả về một giá trị luận lý kiểu `bool` (`True` hoặc `False`). Bảng 3.1 tổng hợp sáu toán tử so sánh trong Python.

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
- `and`: chỉ trả về `True` khi **cả hai** điều kiện cùng đúng (ví dụ kiểm tra miền hợp lệ `adc_value >= 0 and adc_value <= 4095`; Python cũng cho phép viết gọn thành so sánh kép `0 <= adc_value <= 4095`).
- `or`: trả về `True` khi **ít nhất một** trong hai điều kiện đúng (ví dụ phát hiện giá trị ngoài miền `adc_value < 0 or adc_value > 4095`).
- `not`: đảo ngược giá trị luận lý (`not True` cho `False`).

---

## 3.5. Cấu trúc rẽ nhánh (`if`, `if-else`, `if-elif-else` và điều kiện lồng nhau)

### 3.5.1. Cú pháp và quy tắc thụt lề

Python không dùng dấu ngoặc nhọn `{}` để bao khối lệnh mà dùng **dấu hai chấm `:`** kết hợp **thụt lề thống nhất (4 khoảng trắng)**.

```python
# 1. Dạng if đơn: chỉ thực hiện khi điều kiện đúng
if dieu_kien:
    khoi_lenh

# 2. Dạng if-else: chọn một trong hai nhánh
if dieu_kien:
    khoi_lenh_dung
else:
    khoi_lenh_sai

# 3. Dạng if-elif-else: phân loại nhiều mức
if dieu_kien_1:
    khoi_lenh_1
elif dieu_kien_2:
    khoi_lenh_2
else:
    khoi_lenh_con_lai
```

Khi thực thi chuỗi `if-elif-else`, trình thông dịch kiểm tra các điều kiện **tuần tự từ trên xuống dưới**, thực hiện đúng **nhánh đầu tiên thỏa mãn** rồi bỏ qua tất cả các nhánh còn lại. Do đó, thứ tự sắp xếp các ngưỡng quyết định trực tiếp tính đúng đắn của chương trình. Khi một điều kiện phụ thuộc vào kết quả của một điều kiện lớn hơn (ví dụ kiểm tra thông số điện *sau khi* xác nhận lệnh đang `ON` hoặc `OFF`), ta sử dụng **điều kiện lồng nhau** (đặt một khối `if` thụt lề bên trong nhánh `if` ngoài).

### 3.5.2. Phân loại ngưỡng nhiệt độ và kiểm tra miền ADC

Trong bài toán giám sát nhiệt độ cảm biến, ta áp dụng quy ước bốn mức chuẩn:
- $T < 20.0\text{ }^\circ\text{C}$ → `LOW`
- $20.0 \le T \le 30.0\text{ }^\circ\text{C}$ → `NORMAL`
- $30.0 < T \le 40.0\text{ }^\circ\text{C}$ → `WARNING`
- $T > 40.0\text{ }^\circ\text{C}$ → `HIGH`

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

**Phân tích:** Với đầu vào `4200`, điều kiện `adc_value <= 4095` sai nên chương trình đi vào nhánh `else` và không thực hiện phép tính điện áp vô nghĩa. Lưu ý: ví dụ này giả sử người dùng nhập đúng số nguyên; trường hợp nhập chữ (`"abc"`) gây `ValueError` được giới thiệu ở **Mục 3.8**.

---

## 3.6. Vòng lặp `for`, hàm `range()`, biến đếm và biến tích lũy

### 3.6.1. Vòng lặp `for` với `range()`

Vòng lặp `for` phù hợp khi **đã biết trước số lần lặp** (ví dụ đọc đúng $N$ mẫu đo). Hàm `range()` sinh dãy số nguyên cho biến chạy:
- `range(stop)`: sinh các số từ `0` đến `stop - 1` (ví dụ `range(5)` tạo `0, 1, 2, 3, 4` — lặp đúng 5 lần).
- `range(start, stop)`: sinh các số từ `start` đến `stop - 1` (ví dụ `range(1, 6)` tạo `1, 2, 3, 4, 5`).

### 3.6.2. Biến đếm, biến tích lũy và cập nhật cực trị (`min`/`max`)

Để thống kê trực tiếp trong quá trình lặp mà **chưa cần lưu danh sách (`list`)**, ta sử dụng các biến đơn cập nhật qua từng lượt lặp:
- **Biến tích lũy** (*accumulator*, ví dụ `total = 0.0`): khởi tạo bằng `0.0` **trước vòng lặp**, cộng dồn từng giá trị mới trong vòng lặp (`total = total + value`).
- **Biến đếm** (*counter*, ví dụ `count_high = 0`): khởi tạo bằng `0` **trước vòng lặp**, chỉ tăng thêm `1` khi mẫu đo thỏa điều kiện (`count_high = count_high + 1`).
- **Biến cực trị (`t_min`, `t_max`):** ở lượt lặp đầu tiên (`i == 0`), gán `t_min = temperature` và `t_max = temperature`; từ lượt sau trở đi so sánh để cập nhật nếu gặp giá trị nhỏ hơn hoặc lớn hơn.

#### Ví dụ 3.3: Thống kê trung bình và đếm mẫu nhiệt độ vượt ngưỡng

**Yêu cầu:** Nhập số lượng mẫu $N > 0$ và nhập $N$ giá trị nhiệt độ (`24.5, 25.0, 31.2, 28.5, 35.0`). Tính nhiệt độ trung bình và đếm số mẫu lớn hơn `30 °C`.

```python
n = int(input("Nhập số lượng phép đo: "))

total = 0.0
count_high = 0

for i in range(n):
    temperature = float(input(f"Nhập nhiệt độ {i + 1} (°C): "))
    total = total + temperature
    if temperature > 30:
        count_high = count_high + 1

if n > 0:
    average = total / n
    print(f"Nhiệt độ trung bình: {average:.2f} °C")
    print(f"Số mẫu lớn hơn 30 °C: {count_high}")
else:
    print("Số lượng mẫu phải lớn hơn 0")
```

**Theo dõi từng bước lặp với 5 mẫu trên:**

| Lượt `i` | Đầu vào `temperature` | `total` sau lượt | `temperature > 30` | `count_high` sau lượt |
| :-: | :-: | :-: | :-: | :-: |
| `0` | `24.5` | `24.5` | `False` | `0` |
| `1` | `25.0` | `49.5` | `False` | `0` |
| `2` | `31.2` | `80.7` | `True` | `1` |
| `3` | `28.5` | `109.2` | `False` | `1` |
| `4` | `35.0` | `144.2` | `True` | `2` |

**Kết quả sau vòng lặp:** Tổng = `144.20`, trung bình = `28.84 °C`, số mẫu lớn hơn `30 °C` là `2` (`31.2` và `35.0`).

### 3.6.3. Đánh số thứ tự mẫu đo bằng `range()` (và xem trước `enumerate()`)

Trong phạm vi Chương 3 (khi chưa học `list`), ta dùng trực tiếp biến chạy `hour` của `for hour in range(24):` để biết thứ tự mốc giờ `0..23` của từng mẫu đo nhập vào:

```python
for hour in range(3):
    moisture = float(input(f"Giờ {hour:02d} - Nhập độ ẩm đất (%): "))
    print(f"Giờ {hour:02d}: Độ ẩm đất = {moisture:.1f}%")
```

*(Ghi chú mở rộng sang Chương 4: Khi dữ liệu được lưu sẵn trong một danh sách `list` ở Buổi 04, Python cung cấp hàm `enumerate(iterable, start=0)` để lấy đồng thời cặp `(chỉ_số, giá_trị)`. Phần này chỉ giới thiệu ở mức xem trước, chưa yêu cầu sử dụng trước Buổi 04.)*

---

## 3.7. Vòng lặp `while`, giá trị kết thúc (*sentinel*), `break` và `continue`

### 3.7.1. So sánh `for` và `while`

Khi **chưa biết trước số lượng phép đo** (người dùng nhập liên tục cho đến khi gửi tín hiệu dừng), ta dùng vòng lặp `while`. Điều kiện tiếp tục được kiểm tra trước mỗi lượt; nếu điều kiện luôn đúng và trong thân vòng lặp không có câu lệnh thoát `break`, chương trình sẽ rơi vào vòng lặp vô hạn.

### 3.7.2. Giá trị kết thúc (*sentinel*), `break` và `continue`

- **Giá trị kết thúc (*sentinel*):** là một giá trị quy ước nằm ngoài miền đo bình thường (ví dụ `-1` đối với ADC `0–4095` hoặc điện áp `0–3.3 V`) để báo hiệu dừng nhập. Giá trị sentinel **không phải mẫu đo**, không được cộng vào tổng và không được tăng biến đếm.
- **`break`:** thoát ngay khỏi vòng lặp hiện tại khi gặp điều kiện dừng (ví dụ `if adc_value == -1: break`).
- **`continue`:** bỏ qua phần lệnh còn lại của lượt hiện tại và quay ngay lên đầu vòng lặp để nhập mẫu tiếp theo (rất gọn khi loại bỏ mẫu ngoài miền).

#### Ví dụ 3.4: Nhập chuỗi giá trị ADC đến khi gặp `-1` và kiểm tra miền

```python
total = 0
count = 0

while True:
    adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
    if adc_value == -1:
        break
    if adc_value < 0 or adc_value > 4095:
        print("Giá trị ADC ngoài miền hợp lệ, bỏ qua mẫu này.")
        continue
    total = total + adc_value
    count = count + 1

if count > 0:
    average = total / count
    print(f"Số mẫu hợp lệ: {count}")
    print(f"ADC trung bình: {average:.2f}")
else:
    print("Không có mẫu hợp lệ")
```

**Kết quả với chuỗi `1000, 2000, 5000, 3000, -1`:** `5000` bị loại bởi nhánh `continue`; `-1` kích hoạt `break` dừng vòng lặp; còn `3` mẫu hợp lệ (`1000, 2000, 3000`), tổng `6000`, trung bình `2000.00`. Nếu người dùng nhập ngay `-1`, `count` bằng `0` và nhánh `else` ngăn chặn lỗi chia cho `0` (`ZeroDivisionError`).

---

## 3.8. Giới thiệu xử lý ngoại lệ cơ bản với `try-except ValueError`

Khi người dùng nhập chuỗi không chuyển được thành số nguyên (như `"abc"` hoặc `"2500.5"`), lệnh `int(...)` phát sinh ngoại lệ `ValueError` làm dừng đột ngột chương trình. Khối `try-except` cho phép bắt ngoại lệ đó, thông báo và tiếp tục vòng lặp:

```python
try:
    adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
except ValueError:
    print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")
```

*(Lưu ý phạm vi: Trong các bài tập cơ bản của Buổi 02 và Buổi 03, dữ liệu nhập số được quy ước đúng định dạng để sinh viên tập trung vào logic điều kiện và vòng lặp; khối `try-except` chỉ áp dụng khi đề bài yêu cầu rõ và có cung cấp mã khung.)*

**Phân biệt ba tình huống dữ liệu đầu vào:**

| Tình huống | Ví dụ | Bản chất | Cách xử lý chuẩn |
| :--- | :-: | :--- | :--- |
| **Lỗi kiểu dữ liệu** | `"abc"`, `"2500.5"` | Không chuyển được sang `int` | Bắt bằng `except ValueError`, gọi `continue` |
| **Tín hiệu kết thúc (Sentinel)** | `-1` | Quy ước dừng nhập, không phải mẫu đo | Kiểm tra **trước kiểm tra miền**, gọi `break` |
| **Lỗi miền giá trị** | `-10`, `5000` | Là số nguyên nhưng ngoài `0–4095` | Kiểm tra bằng `if`, thông báo và bỏ qua (`continue`) |

---

## 3.9. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 3.5: Thống kê chuỗi ADC hợp lệ kết hợp bắt lỗi nhập và kiểm tra miền

**Bài toán và ý tưởng xử lý:** Khi thu thập một chuỗi giá trị ADC 12 bit chưa biết trước số lượng mẫu, người dùng có thể nhập nhầm ký tự chữ (`ValueError`), nhập số ngoài dải `0–4095`, hoặc dừng ngay bằng giá trị canh `-1` khi chưa có mẫu hợp lệ nào. Chương trình tách thành bốn bước nối tiếp trong vòng lặp `while True`: bọc `int()` bằng `try-except` để không dừng đột ngột, kiểm tra điều kiện dừng `-1` trước khi lọc miền, chỉ tích lũy các mẫu hợp lệ, và kiểm tra `count > 0` trước khi chia tính trung bình (Hình 3.2).

<p align="center"><img src="assets/ch02/fig02_02_luong_vong_lap_sentinel_va_try_except.png" alt="Luồng vòng lặp while kết hợp try-except, sentinel và kiểm tra miền ADC" width="780"/></p>
<p align="center"><em>Hình 3.2: Luồng xử lý bốn bước kết hợp <code>try-except ValueError</code>, kiểm tra sentinel <code>-1</code>, lọc miền <code>0–4095</code> và bảo vệ chia cho <code>0</code>.</em></p>

```python
total = 0
count = 0
count_high = 0

while True:
    try:
        adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
    except ValueError:
        print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")
        continue

    if adc_value == -1:
        break

    if adc_value < 0 or adc_value > 4095:
        print("Giá trị ADC nằm ngoài miền 0-4095.")
        continue

    total = total + adc_value
    count = count + 1
    if adc_value > 3000:
        count_high = count_high + 1

if count > 0:
    average = total / count
    print(f"Số mẫu hợp lệ: {count}")
    print(f"Tổng ADC: {total}")
    print(f"ADC trung bình: {average:.2f}")
    print(f"Số mẫu lớn hơn 3000: {count_high}")
else:
    print("Không có mẫu hợp lệ")
```

**Phân tích kết quả với chuỗi đầu vào `1000, abc, 2000, 5000, 3500, 3000, -1`:**
- `abc` bị bắt bởi `except ValueError` và bỏ qua.
- `5000` vượt miền `4095` nên bị loại.
- `-1` kết thúc vòng lặp, không tính vào tổng và biến đếm.
- Bốn mẫu hợp lệ được giữ lại là `1000, 2000, 3500, 3000`: tổng `9500`, trung bình `2375.00`.
- Chỉ có **`1` mẫu lớn hơn `3000`** (là `3500`); mẫu `3000` hợp lệ nhưng không thỏa điều kiện nghiêm ngặt `> 3000`.

---

## 3.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Dùng `=` thay cho `==` trong `if` | Nhầm ký hiệu gán với so sánh bằng | Luôn dùng `==` trong biểu thức điều kiện |
| Đặt `total = 0` bên trong vòng lặp | Mỗi lượt lặp lại xóa trắng tổng cũ | Khởi tạo biến tích lũy và biến đếm **trước** vòng lặp |
| Kiểm tra miền `0–4095` trước sentinel `-1` | `-1 < 0` bị báo ngoài miền và không dừng được vòng lặp | Luôn kiểm tra `if adc_value == -1: break` **trước** kiểm tra miền |
| Vòng lặp `while` chạy vô hạn | Điều kiện dừng không bao giờ sai hoặc quên `break` | Kiểm tra biến điều kiện có thay đổi trong vòng lặp và đặt nhánh `break` rõ ràng |
| Chia cho `0` (`ZeroDivisionError`) | Người dùng nhập ngay `-1` hoặc mọi mẫu đều sai (`count == 0`) | Bọc phép tính trung bình trong `if count > 0:` |
| Nhầm `>` với `>=` tại điểm biên | Đếm cả mẫu bằng đúng ngưỡng (ví dụ `3000`) khi đề yêu cầu lớn hơn | Đối chiếu chặt từ ngữ đề bài và kiểm thử đúng tại giá trị biên |

---

## 3.11. Tổng kết kiến thức và Liên kết kế thừa

- Cấu trúc `if-elif-else` kiểm tra điều kiện tuần tự từ trên xuống và thực hiện nhánh đúng đầu tiên; điều kiện lồng nhau giúp xử lý các lớp kiểm tra phụ thuộc nhau.
- Vòng lặp `for` + `range()` dùng cho số lần lặp xác định; vòng lặp `while` + `break`/`continue` dùng cho chuỗi lặp theo điều kiện dừng (*sentinel*).
- Quy trình kiểm tra dữ liệu chuẩn: **Ép kiểu (`try-except` khi yêu cầu) → Sentinel (`break`) → Miền kỹ thuật (`if`) → Tích lũy, đếm, cập nhật `min/max` & bảo vệ chia cho `0`**.
- **Bảng kế thừa sang Chương 4:**

| Năng lực đã đạt ở Chương 3 | Hạn chế khi mở rộng dữ liệu | Giải pháp ở Chương 4 (Buổi 04) |
| :--- | :--- | :--- |
| Kiểm tra và thống kê từng giá trị đo nhập tuần tự trong vòng lặp | Dữ liệu thực tế thường truyền theo chuỗi nhiều trường (`"S01,25.6,2500"`) và sau khi kết thúc vòng lặp không còn lưu lại toàn bộ mẫu để lọc lại hay sắp xếp | Xử lý chuỗi (`strip`, `split`, `upper`) và lưu trữ bằng danh sách (`list`) |

---

## 3.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Trình bày sự khác nhau giữa `=` và `==` trong Python.
2. Khi nào nên dùng vòng lặp `for` và khi nào nên dùng vòng lặp `while`?
3. Giải thích điều gì xảy ra nếu đặt câu lệnh `total = 0` vào bên trong thân vòng lặp `for`.
4. Phân biệt tác dụng của lệnh `break` và lệnh `continue` trong vòng lặp.
5. Trong bài toán đọc ADC `0–4095` với sentinel `-1`, vì sao bắt buộc kiểm tra `adc_value == -1` trước khi kiểm tra `adc_value < 0 or adc_value > 4095`?
6. Hai giá trị đầu vào `"abc"` và `5000` thuộc hai loại lỗi nào? Cơ chế nào trong Python xử lý từng loại?
7. Vì sao phải kiểm tra `if count > 0:` trước khi tính `average = total / count`?

---

## 3.13. Thực hành Buổi 02 – Cấu trúc điều kiện và Xử lý logic

### 3.13.1. Thông tin buổi học và giới hạn kiến thức
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (**150 phút**: 140 phút bài tập + 10 phút kiểm tra, nộp LMS).
- **Vị trí trong tiến trình 12 buổi:** Kế thừa các đại lượng kỹ thuật ở Buổi 01 để bổ sung logic kiểm tra miền hợp lệ, phân loại độ ẩm đất, mô phỏng điều khiển vùng trễ `30% / 40%` có xét trạng thái trước đó và kiểm tra đồng bộ 3 lớp thông tin.
- **Kiến thức sử dụng:** Biến, kiểu dữ liệu, ép kiểu, `if – elif – else`, điều kiện lồng nhau, toán tử so sánh, `and / or / not` (Chương 3).
- **Giới hạn phạm vi Buổi 02:** Chưa yêu cầu vòng lặp `for/while`, chưa yêu cầu phương thức chuỗi (`.strip()`, `.upper()`), chưa yêu cầu `list` và chưa bắt buộc `try-except`. Quy ước dữ liệu đầu vào là số hợp lệ và chuỗi lệnh nhập đúng `"ON"` hoặc `"OFF"`.
- **Quy ước kỹ thuật khóa chặt:**
  - *Quy tắc vùng trễ:* `<= 30% → ON`, `>= 40% → OFF`, `30% < m < 40% → giữ trạng thái trước đó`. Quy ước trạng thái khởi tạo ban đầu khi mẫu đầu tiên nằm trong vùng trễ: nếu đề bài cho `Prev_Command` ban đầu (ví dụ `OFF`) thì giữ theo trạng thái đó; nếu khởi tạo từ mẫu đầu `00:00`, áp dụng `<= 30% → ON`, `> 30% → OFF`.
  - *Khoảng mô phỏng bình thường khi `ON`:* điện áp `11.4 – 12.6 V`, dòng điện `1.20 – 1.80 A` (khoảng tạo dữ liệu mô phỏng, **không phải** giới hạn bảo vệ máy bơm). Khi `OFF`: `0.00 V` và `0.00 A`.

### 3.13.2. Nội dung bài tập thực hành tại lớp (5 bài)

#### BT_TL_2.1 – Phân loại độ ẩm đất theo hai ngưỡng điều khiển `[M1 – Nhận biết | 25 phút]`
- **Mục tiêu:** Kiểm tra miền hợp lệ `[0, 100]%` và phân loại chính xác 3 vùng kể cả hai điểm biên `30.0%` và `40.0%`.
- **Dữ liệu đầu vào:** `SoilMoisture_pct` (`float`, `%`, nhập từ bàn phím, đúng định dạng số).
- **Yêu cầu thực hiện:**
  1. Đọc `SoilMoisture_pct` từ bàn phím.
  2. Nếu giá trị `< 0` hoặc `> 100`, in cảnh báo ngoài miền hợp lệ.
  3. Nếu hợp lệ, phân loại: `<= 30.0` (`Đất khô – Yêu cầu bật bơm`), `< 40.0` (`Vùng trễ – Giữ trạng thái trước đó`), còn lại (`Đủ ẩm – Yêu cầu tắt bơm`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `35.5` → `Vùng trễ – Giữ trạng thái trước đó`.
  - *Biên:* `30.0` → `Đất khô – Yêu cầu bật bơm`; `40.0` → `Đủ ẩm – Yêu cầu tắt bơm`.
  - *Không hợp lệ:* `-5.0` và `115.0` → cảnh báo ngoài miền `[0, 100]`.
- **Câu hỏi nhận xét:** Nếu viết nhánh điều kiện `< 30.0` thay vì `<= 30.0`, giá trị biên `30.0%` sẽ bị xếp nhầm vào vùng nào?

#### BT_TL_2.2 – Kiểm tra giá trị ADC 12 bit và phân loại điện áp cảm biến `[M2 – Thực hiện | 25 phút]`
- **Mục tiêu:** Chặn giá trị ADC sai miền `[0, 4095]` và phân loại đầy đủ các mức tín hiệu ngõ ra cảm biến (`0 – 3.3 V`).
- **Dữ liệu đầu vào:** `ADC_Value` (`int`, nhập từ bàn phím, đúng định dạng số nguyên).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `0 <= adc <= 4095`; nếu sai thì báo lỗi và dừng xử lý quy đổi.
  2. Nếu hợp lệ, tính `v = adc / 4095 * 3.3` và phân loại đầy đủ 3 mức không bỏ sót biên: `< 0.50 V` (`Tín hiệu rất thấp – cần kiểm tra dây/cảm biến`), `0.50 <= v <= 3.00 V` (`Trong dải đo bình thường`), `> 3.00 V` (`Gần bão hòa ngõ ra`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `2048` → `1.6504 V` (`Trong dải đo bình thường`).
  - *Biên:* `0` → `0.0000 V` (`Tín hiệu rất thấp`); `4095` → `3.3000 V` (`Gần bão hòa`).
  - *Không hợp lệ:* `-1` và `4500` → báo lỗi `Giá trị ADC không hợp lệ (yêu cầu 0..4095)`.
- **Câu hỏi nhận xét:** Vì sao cần kiểm tra `0 <= adc <= 4095` trước khi tính `Sensor_Output_V` thay vì tính xong rồi mới kiểm tra?

#### BT_TL_2.3 – Đánh giá điện áp và dòng điện máy bơm theo khoảng mô phỏng `[M2 – Thực hiện | 25 phút]`
- **Mục tiêu:** Đánh giá độc lập hai thông số điện (`Pump_Voltage_V`, `Pump_Current_A`) và đưa ra kết luận tổng hợp ở mức *dấu hiệu bất thường trong dữ liệu mô phỏng* (cho phép hiển thị đồng thời nhiều cảnh báo nếu cả hai thông số cùng lệch khoảng).
- **Dữ liệu đầu vào:** `Pump_Voltage_V` (`float`, `V`), `Pump_Current_A` (`float`, `A`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra không cho phép số âm (`u < 0 or i < 0`).
  2. Đánh giá độc lập điện áp so với `[11.4, 12.6] V` (`Thấp`, `Trong khoảng mô phỏng`, `Cao`).
  3. Đánh giá độc lập dòng điện: `== 0` (`Không có dòng – dấu hiệu cần kiểm tra`), `< 1.20` (`Thấp hơn khoảng mô phỏng`), `1.20–1.80` (`Trong khoảng mô phỏng`), `> 1.80` (`Cao hơn khoảng mô phỏng`).
  4. In kết luận tổng hợp (`Phù hợp mô hình` nếu cả hai đạt, ngược lại `Có dấu hiệu bất thường cần kiểm tra`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `12.0 V, 1.50 A` → `Phù hợp mô hình`.
  - *Biên:* `11.4 V, 1.80 A` → `Phù hợp mô hình`.
  - *Bất thường / không hợp lệ:* `8.4 V, 1.50 A` → điện áp thấp, kết luận bất thường; `8.4 V, 2.45 A` → đồng thời cảnh báo điện áp thấp và dòng cao; `-1.0 V, 1.5 A` → báo dữ liệu âm không hợp lệ.
- **Câu hỏi nhận xét:** Tại sao khi `I = 2.45 A` (> 1.80 A), ta chỉ ghi nhận là dấu hiệu bất thường trong dữ liệu mô phỏng mà không khẳng định ngay đó là ngưỡng ngắt bảo vệ thực tế?

#### BT_TL_2.4 – Mô phỏng lệnh điều khiển máy bơm có vùng trễ (`Hysteresis`) `[M3 – Kết hợp | 30 phút]`
- **Mục tiêu:** Cài đặt đúng logic vùng trễ hai ngưỡng `30% / 40%` dựa vào `SoilMoisture_pct` và `Prev_Command` đã khởi tạo trước đó.
- **Dữ liệu đầu vào:** `SoilMoisture_pct` (`float`, `%`) và `Prev_Command` (`str`, nhập đúng `"ON"` hoặc `"OFF"`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `0 <= m <= 100` và `Prev_Command == "ON" or Prev_Command == "OFF"`.
  2. Áp dụng vùng trễ: `m <= 30.0 → "ON"`, `m >= 40.0 → "OFF"`, ngược lại giữ `Prev_Command`.
  3. In lệnh điều khiển mới kèm lý do (chuyển trạng thái hay giữ nguyên trong vùng trễ).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường (vùng trễ):* `(35.0, "ON") → "ON"`; `(35.0, "OFF") → "OFF"`.
  - *Biên:* `(30.0, "OFF") → "ON"`; `(40.0, "ON") → "OFF"`.
  - *Không hợp lệ:* `Prev_Command = "RUN"` → báo lỗi trạng thái đầu vào không hợp lệ.
- **Câu hỏi nhận xét:** Vì sao một câu lệnh điều kiện chỉ xét `SoilMoisture_pct` độc lập (không có `Prev_Command`) không thể mô phỏng đúng quy tắc vùng trễ?

#### BT_TL_2.5 – Kiểm tra tính đồng bộ giữa 3 lớp thông tin tại một bản ghi `[M4 – Phân tích | 35 phút]`
- **Mục tiêu:** Xây dựng bộ kiểm tra tính nhất quán giữa `Pump_Command`, `Pump_Voltage_V` và `Pump_Current_A` bằng điều kiện lồng nhau.
- **Dữ liệu đầu vào:** `Pump_Command` (`str`, nhập đúng `"ON"` hoặc `"OFF"`), `Pump_Voltage_V` (`float`, `V`), `Pump_Current_A` (`float`, `A`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra hợp lệ `Pump_Command` (`"ON"` hoặc `"OFF"`) và `u >= 0, i >= 0`.
  2. Nếu `Pump_Command == "ON"`: hợp lệ mô hình khi `11.4 <= u <= 12.6` và `1.20 <= i <= 1.80`; ngược lại kiểm tra độc lập các dấu hiệu (mất dòng `i == 0`, điện áp thấp/cao, dòng thấp/cao) theo thứ tự ưu tiên hoặc in tất cả dấu hiệu phát hiện được.
  3. Nếu `Pump_Command == "OFF"`: hợp lệ mô hình khi `u == 0` và `i == 0`; nếu `u > 0` hoặc `i > 0` thì báo `Dấu hiệu bất thường: Lệnh OFF nhưng vẫn ghi nhận điện áp/dòng điện`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `("ON", 12.0, 1.50)` → phù hợp; `("OFF", 0.0, 0.0)` → phù hợp.
  - *Bất thường:* `("ON", 12.0, 0.0)`, `("ON", 0.0, 0.0)`, `("ON", 8.4, 2.45)`, `("OFF", 12.1, 1.48)`, `("OFF", 12.1, 0.0)`, `("OFF", 0.0, 1.48)`.
- **Câu hỏi nhận xét:** Trong thực tế đo lường, khi thấy `Pump_Command = OFF` nhưng `U = 12.1 V, I = 1.48 A`, hãy nêu ít nhất hai khả năng cần kiểm tra thực địa (không kết luận một nguyên nhân duy nhất chỉ từ một bản ghi)?

### 3.13.3. Bài tập về nhà Buổi 02 (3 bài)
- **BT_VN_2.1 (Bài A – Củng cố, bắt buộc) – Phân loại nhiệt độ môi trường tại trạm:** Nhập `Temperature_C`, kiểm tra miền `[-10, 60] °C` trước (ngoài miền báo lỗi cảm biến); nếu hợp lệ phân loại `< 20` (`Lạnh`), `20–32` (`Bình thường`), `> 32` (`Nhiệt độ cao`). Kiểm thử `-15.0`, `20.0`, `32.0`, `99.5`.
- **BT_VN_2.2 (Bài B – Mở rộng, khuyến khích) – Phân loại mức tải máy bơm theo tỷ số `K_I`:** Nhập dòng đo `I` (`>= 0`) khi `ON`, tính `K_I = I / 1.5` và phân loại: `K_I == 0` (`Không có dòng`), `0 < K_I < 0.80` (`Dòng thấp`), `0.80 <= K_I <= 1.20` (`Trong khoảng mô phỏng`), `K_I > 1.20` (`Dòng cao`). Kiểm thử `0.0`, `1.20`, `1.80`, `2.45`.
- **BT_VN_2.3 (Bài C – Chuẩn bị Buổi 03, bắt buộc) – Cập nhật trạng thái vùng trễ qua 3 giờ liên tiếp:** Quy định trạng thái ban đầu trước giờ 1 là **`OFF`**, xét 3 mẫu độ ẩm liên tiếp `34.0%`, `29.0%`, `35.5%`. Cập nhật biến `cmd` tuần tự qua 3 bước (kết quả: `OFF → ON → ON`). Câu hỏi dẫn sang Buổi 03: *Nếu phải xử lý 24 giờ cho 12 trạm (288 mẫu), việc viết lặp lại thủ công khối `if` có khả thi không?*

---

## 3.14. Thực hành Buổi 03 – Vòng lặp và xử lý nhiều mẫu đo

### 3.14.1. Thông tin buổi học và giới hạn kiến thức
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (**150 phút**: 140 phút bài tập + 10 phút kiểm tra, nộp LMS).
- **Vị trí trong tiến trình 12 buổi:** Mở rộng từ xử lý 1 mẫu đơn lẻ (Buổi 01–02) sang nhập và xử lý tuần tự nhiều mẫu đo bằng vòng lặp `for`, `while`, `range()`, `break`, `continue`, kết hợp với cấu trúc điều kiện `if – elif – else`.
- **Giới hạn phạm vi Buổi 03 (bắt buộc):** Tập trung hoàn toàn vào **tư duy lặp và tích lũy trên biến đơn**. **Không** yêu cầu sinh viên tự tạo hay thao tác `list` (`.append()`, `List comprehension`), **không** yêu cầu phương thức chuỗi (`.strip()`, `.split()`, `.upper()`) và **không** bắt buộc `try-except`. Nội dung `String` và `List` sẽ được giảng dạy chính thức ở **Buổi 04**.

### 3.14.2. Nội dung bài tập thực hành tại lớp (5 bài)

#### BT_TL_3.1 – Nhập và thống kê `N` mẫu nhiệt độ môi trường bằng vòng lặp `for` `[M1 – Nhận biết | 25 phút]`
- **Bối cảnh kỹ thuật:** Tại trạm `S01`, người dùng cần thống kê nhanh chuỗi `N` phép đo nhiệt độ liên tiếp (trung bình, lớn nhất, nhỏ nhất và số mẫu vượt ngưỡng cảnh báo `> 30.0 °C`) mà không lưu toàn bộ mẫu vào danh sách.
- **Mục tiêu:** Thành thạo vòng lặp `for i in range(n):`, biến tích lũy, biến đếm và cập nhật `min`/`max` ngay trong vòng lặp.
- **Kiến thức và cú pháp sử dụng:** `for`, `range()`, `if`, biến tích lũy `total`, biến đếm `count_hot`, `t_min`, `t_max`.
- **Dữ liệu đầu vào:** Số nguyên dương `N` và `N` giá trị nhiệt độ `Temperature_C` (`float`, `°C`).
- **Yêu cầu thực hiện:**
  1. Nhập `N` (nếu `N <= 0` báo lỗi và kết thúc).
  2. Dùng vòng lặp `for i in range(N):` nhập từng mẫu `temp`, cộng dồn `total`, đếm mẫu `temp > 30.0` và cập nhật `t_min`, `t_max` (khởi tạo từ mẫu đầu tiên `i == 0`).
  3. Sau vòng lặp, tính `avg = total / N` và in tổng hợp kèm đơn vị `°C`.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `N = 5`, chuỗi `[24.5, 27.8, 31.2, 33.4, 26.1]` → TB `28.60 °C`, Min `24.50 °C`, Max `33.40 °C`, số mẫu `> 30.0 °C`: `2`.
  - *Biên:* `N = 1` với `25.0` → TB = Min = Max = `25.00 °C`, vượt ngưỡng: `0`; `N = 0` → thông báo không có mẫu để xử lý.
- **Câu hỏi nhận xét:** Vì sao khi tìm `t_min` và `t_max` ta nên khởi tạo bằng mẫu đo đầu tiên (`i == 0`) thay vì gán mặc định `t_min = 0`?

#### BT_TL_3.2 – Nhập chuỗi giá trị ADC bằng vòng lặp `while` và sentinel `-1` `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Khi thu thập chuỗi giá trị `ADC_Value` 12 bit mà chưa biết trước số lượng mẫu, chương trình cần lặp liên tục cho đến khi người dùng nhập `-1`, đồng thời bỏ qua các giá trị ngoài miền `[0, 4095]`.
- **Mục tiêu:** Vận dụng `while True`, `break` (khi gặp sentinel `-1`), `continue` (khi ngoài miền `[0, 4095]`) và bảo vệ phép chia cho `0`.
- **Kiến thức và cú pháp sử dụng:** `while True`, `if`, `break`, `continue`, công thức `Sensor_Output_V = adc / 4095 * 3.3`.
- **Dữ liệu đầu vào:** Chuỗi số nguyên `ADC_Value` nhập lần lượt (quy ước nhập số nguyên; `-1` để kết thúc).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `adc == -1` **trước** kiểm tra miền để gọi `break`.
  2. Nếu `adc < 0 or adc > 4095`: in cảnh báo ngoài miền, tăng `invalid_count` và gọi `continue`.
  3. Với mẫu hợp lệ: tính `v = adc / 4095 * 3.3`, in `Sensor_Output_V` (`:.4f`), cộng dồn `total_v` và tăng `valid_count`.
  4. Sau vòng lặp, nếu `valid_count > 0` in điện áp trung bình; ngược lại thông báo không có mẫu hợp lệ.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `1000, -5, 2048, 4500, 4095, -1` → `3` mẫu hợp lệ (`0.8059 V`, `1.6504 V`, `3.3000 V`), `2` mẫu loại bỏ, điện áp TB `1.9188 V`.
  - *Biên:* nhập ngay `-1` → `0` mẫu hợp lệ, không phát sinh lỗi `ZeroDivisionError`.
- **Câu hỏi nhận xét:** Điều gì xảy ra nếu đặt nhánh kiểm tra `if adc < 0 or adc > 4095:` lên trước `if adc == -1: break`?

#### BT_TL_3.3 – Xử lý tuần tự `N` cặp điện áp và dòng điện máy bơm `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT_TL_1.3 và BT_TL_2.3, cần thống kê công suất tức thời `P = U × I` của máy bơm khi `ON` qua `N` mẫu liên tiếp và phát hiện các mẫu có thông số điện lệch khỏi khoảng mô phỏng (`U` ngoài `[11.4, 12.6] V`, `I` ngoài `[1.20, 1.80] A`).
- **Mục tiêu:** Xử lý tuần tự từng cặp `(Pump_Voltage_V, Pump_Current_A)` bằng vòng lặp `for` mà không cần dùng nhiều `list` song song.
- **Kiến thức và cú pháp sử dụng:** `for`, `range()`, điều kiện `or`, biến tích lũy `total_p`, `p_min`, `p_max`, biến đếm `out_u`, `out_i`, `out_any`.
- **Dữ liệu đầu vào:** Số mẫu `N > 0` và `N` cặp `(u, i)` (`float`, `>= 0`).
- **Yêu cầu thực hiện:**
  1. Kiểm tra `N <= 0` thì báo lỗi và dừng.
  2. Trong vòng lặp `for k in range(N):`, nhập `u` và `i`, tính `p = u * i`, in công suất mẫu `k + 1` (`:.2f W`).
  3. Cập nhật `total_p`, `p_min`, `p_max`; đếm riêng số mẫu có `u` ngoài `[11.4, 12.6] V`, số mẫu có `i` ngoài `[1.20, 1.80] A` và tổng số mẫu có ít nhất một thông số ngoài khoảng mô phỏng.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `N = 3` với `(12.0, 1.50)`, `(11.2, 1.55)`, `(12.1, 1.95)` → công suất từng mẫu: `18.00 W`, `17.36 W`, `23.59 W`; công suất TB `19.65 W` (`Min = 17.36 W`, `Max = 23.59 W`); ngoài giới hạn áp: `1` mẫu (`11.2 V`), ngoài giới hạn dòng: `1` mẫu (`1.95 A`), tổng mẫu ngoài khoảng mô phỏng: `2`.
  - *Biên:* `N = 1` với `(11.4, 1.80)` → TB = Min = Max = `20.52 W`, ngoài khoảng mô phỏng: `0`.
- **Câu hỏi nhận xét:** Vì sao một mẫu có `U = 11.2 V` và `I = 1.95 A` đồng thời vi phạm cả hai điều kiện thì chỉ được tính là `1` mẫu bất thường trong biến `out_any`?

#### BT_TL_3.4 – Duyệt chuỗi 8 giờ độ ẩm đất mô phỏng điều khiển vùng trễ `[M4 – Phân tích | 35 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa BT_TL_2.4 và BT_VN_2.3, ta mô phỏng điều khiển máy bơm có vùng trễ `30% / 40%` qua 8 giờ liên tiếp tại trạm `S01` (mô hình rời rạc đơn giản hóa).
- **Mục tiêu:** Kết hợp vòng lặp `for` với biến trạng thái `cmd` để cập nhật quyết định phụ thuộc lịch sử và đếm tổng số mẫu ghi nhận lệnh `ON`.
- **Kiến thức và cú pháp sử dụng:** `for hour in range(8):`, `if – elif – else`, biến trạng thái `cmd`, biến đếm `on_count`.
- **Dữ liệu đầu vào:** Lần lượt nhập 8 giá trị `SoilMoisture_pct` theo giờ `00..07` (bộ kiểm thử chuẩn: `36.0, 34.2, 31.8, 29.4, 33.8, 38.5, 41.2, 37.9` `%`).
- **Yêu cầu thực hiện:**
  1. Với mẫu đầu tiên (`hour == 0`): khởi tạo `cmd = "ON"` nếu `m <= 30.0`, ngược lại `cmd = "OFF"`.
  2. Từ mẫu thứ hai trở đi (`hour > 0`): `m <= 30.0 → "ON"`, `m >= 40.0 → "OFF"`, trong `(30.0, 40.0)` giữ nguyên `cmd`.
  3. In trạng thái từng giờ ngay trong vòng lặp và tổng số mẫu ghi nhận lệnh `ON` sau khi kết thúc.
- **Kết quả đầu ra & Kiểm thử:**
  - *Bộ kiểm thử 1 (8 mẫu):* `36.0, 34.2, 31.8, 29.4, 33.8, 38.5, 41.2, 37.9` → chuỗi lệnh `OFF, OFF, OFF, ON, ON, ON, OFF, OFF` (**`3 / 8` mẫu `ON`**).
  - *Bộ kiểm thử 2 (biên khởi đầu khô, 6 mẫu):* `28.0, 33.0, 37.0, 42.0, 36.0, 29.0` → `ON, ON, ON, OFF, OFF, ON` (**`4 / 6` mẫu `ON`**).
- **Câu hỏi nhận xét:** Tại giờ 04 (`33.8%`) và giờ 07 (`37.9%`), độ ẩm đất đều nằm trong `(30%, 40%)` nhưng lệnh bơm lại khác nhau (`ON` vs `OFF`) — giải thích ngắn gọn vì sao.

#### BT_TL_3.5 – Kiểm tra, phân loại và thống kê chuỗi `N` bản ghi đo cảm biến `[M4 – Phân tích | 25 phút]`
- **Bối cảnh kỹ thuật:** Trên thực địa, chuỗi mẫu nhận từ cảm biến theo giờ có thể lẫn giá trị ngoài miền vật lý (`Temperature_C` ngoài `[-10.0, 60.0] °C` hoặc `SoilMoisture_pct` ngoài `[0.0, 100.0]%`) cùng các mẫu cảnh báo nhiệt độ cao (`> 30.0 °C`) hoặc đất khô (`<= 30.0%`).
- **Mục tiêu:** Dùng vòng lặp `for` kết hợp `continue` và các biến đếm để tách mẫu lỗi, đếm mẫu cảnh báo và chỉ tính thống kê trung bình trên tập mẫu hợp lệ.
- **Kiến thức và cú pháp sử dụng:** `for`, `range()`, `if – elif – else`, `continue`, biến đếm và biến tích lũy.
- **Dữ liệu đầu vào:** Số lượng mẫu `N` và `N` cặp `(Temperature_C, SoilMoisture_pct)` nhập lần lượt.
- **Yêu cầu thực hiện:**
  1. Với mỗi mẫu, kiểm tra miền vật lý: nếu `temp < -10.0 or temp > 60.0 or moist < 0.0 or moist > 100.0`, tăng `invalid_count` và dùng `continue` bỏ qua mẫu lỗi.
  2. Với mẫu hợp lệ: tăng `valid_count`, cộng dồn `total_temp`, đếm số mẫu nóng (`temp > 30.0`) và số mẫu đất khô cần bật bơm (`moist <= 30.0`).
  3. Sau vòng lặp, in tổng số mẫu, số mẫu hợp lệ, số mẫu lỗi, số mẫu cảnh báo và nhiệt độ trung bình của các mẫu hợp lệ (bảo vệ trường hợp `valid_count == 0`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Bình thường:* `N = 6` với `(25.5, 35.0)`, `(32.4, 28.0)`, `(99.5, 40.0)`, `(28.0, -5.0)`, `(31.5, 29.0)`, `(24.6, 42.0)` → Hợp lệ: `4`, Lỗi ngoài miền: `2` (`99.5 °C` và `-5.0%`), Nóng (`> 30 °C`): `2`, Đất khô (`<= 30%`): `2`, Nhiệt độ TB hợp lệ: `28.50 °C`.
  - *Biên:* mọi mẫu đều lỗi (`valid_count == 0`) → thông báo không có mẫu hợp lệ để tính trung bình.
- **Câu hỏi nhận xét:** Vì sao cần dùng `continue` loại mẫu lỗi `99.5 °C` trước khi cộng vào `total_temp`?

### 3.14.3. Bài tập về nhà Buổi 03 (3 bài)
- **BT_VN_3.1 (Bài A – Củng cố, bắt buộc) – Nhập kiểm chứng `ADC_Value` bằng vòng lặp `while`:** Dùng `while True` yêu cầu nhập lại nếu `ADC_Value` ngoài `[0, 4095]`; khi hợp lệ mới `break`, tính và in `Sensor_Output_V = ADC_Value / 4095 * 3.3`. Kiểm thử nhập sai `-5`, `5000` rồi nhập đúng `2048` (`1.6504 V`).
- **BT_VN_3.2 (Bài B – Mở rộng, khuyến khích) – Lọc và thống kê mẫu nhiệt độ hợp lệ bằng vòng lặp:** Dùng vòng lặp nhập 8 mẫu nhiệt độ `25.4, 26.8, 99.5, 28.1, -15.0, 29.3, 30.2, 27.6`, dùng `continue` bỏ qua mẫu ngoài `[-10.0, 60.0] °C` ngay trong vòng lặp, tính `TB`, `Min`, `Max` trên các mẫu hợp lệ (kết quả: `6` mẫu hợp lệ, `TB = 27.90 °C`, `Min = 25.40 °C`, `Max = 30.20 °C`; so với trung bình trước lọc `31.49 °C`, xử lý an toàn nếu `0` mẫu hợp lệ).
- **BT_VN_3.3 (Bài C – Chuẩn bị Buổi 04, bắt buộc) – Nhận diện giới hạn biến đơn để dẫn sang `String` và `List`:** Sau khi chạy lại chương trình thống kê `N` mẫu ở `BT_TL_3.1` với `5` mẫu đo, hãy trả lời: *(1) Sau khi vòng lặp kết thúc, biến `temperature` còn giữ giá trị của mẫu đầu tiên hay chỉ giữ mẫu cuối cùng? (2) Nếu muốn lưu lại cả 5 giá trị để lọc lại theo ngưỡng mới hoặc sắp xếp, và muốn tách chuỗi bản ghi `"S01,28.5,3.25"` từ cảm biến, ta cần cấu trúc dữ liệu nào ở Buổi 04?*

### 3.14.4. Phân bổ thời gian và Rubric đánh giá Buổi 03
- **Phân bổ 150 phút:** Lý thuyết định hướng (30 phút) + `BT_TL_3.1` (25 phút) + `BT_TL_3.2` (25 phút) + `BT_TL_3.3` (25 phút) + `BT_TL_3.4` (25 phút) + `BT_TL_3.5` & kiểm tra/nộp LMS (20 phút).
- **Rubric đánh giá (thang 10 điểm):** Chọn đúng `for` / `while` và không lặp vô hạn (`2.5 đ`); dùng đúng biến đếm, biến tích lũy, cập nhật `min`/`max` (`2.5 đ`); mô phỏng đúng vùng trễ và lọc mẫu lỗi bằng `continue` (`3.0 đ`); kiểm thử đủ trường hợp biên/không hợp lệ (`1.0 đ`); trả lời câu hỏi nhận xét (`1.0 đ`).
- **Quy ước bài tập về nhà:** **Bài A (`BT_VN_3.1`)** và **Bài C (`BT_VN_3.3`)** là bắt buộc; **Bài B (`BT_VN_3.2`)** khuyến khích hoàn thành thêm.

---

## 3.15. Tài liệu tham khảo

1. Python Software Foundation, *More Control Flow Tools & Errors and Exceptions — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/controlflow.html.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
