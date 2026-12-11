# CHƯƠNG 3: CẤU TRÚC ĐIỀU KHIỂN – ĐIỀU KIỆN, VÒNG LẶP VÀ XỬ LÝ NGOẠI LỆ

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 02 ([`Buoi_02`](../Thuc_Hanh/Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md) & [`Buoi_03`](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md)) và Buổi 03 (`Thuc_Hanh/Buoi_03/`)  
> **Ngữ cảnh xuyên suốt:** Phân loại ngưỡng nhiệt độ cảm biến, kiểm tra miền giá trị ADC 12 bit (`0–4095`), thống kê chuỗi phép đo với giá trị kết thúc (*sentinel* `-1`) và bắt lỗi chuyển kiểu `ValueError`.

---

## 3.1. Giới thiệu chương

Ở Chương 2, mọi chương trình đều thực thi tuần tự từ trên xuống dưới: nhận dữ liệu, tính theo công thức và hiển thị kết quả. Cách làm này bộc lộ hai hạn chế lớn trong bài toán đo lường thực tế: chương trình không thể tự phân loại trạng thái cảm biến hay từ chối giá trị ngoài miền (`-10`, `5000`), và cũng không thể xử lý hàng chục hay hàng trăm phép đo mà không lặp lại mã nguồn.

Chương 3 trang bị ba công cụ cốt lõi để chương trình biết **ra quyết định** (`if/elif/else`), **lặp lại quy trình xử lý** (`for`, `while`, `break`, `continue`) và **chủ động ngăn lỗi chuyển kiểu** (`try/except ValueError`), từ đó xây dựng được quy trình kiểm tra và thống kê dữ liệu đo tin cậy.

---

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:

1. Trình bày vai trò của cấu trúc rẽ nhánh và cấu trúc lặp trong xử lý dữ liệu cảm biến.
2. Sử dụng thành thạo sáu toán tử so sánh (`==`, `!=`, `>`, `<`, `>=`, `<=`) và ba toán tử logic (`and`, `or`, `not`).
3. Xây dựng cấu trúc `if`, `if-else`, `if-elif-else` để phân loại trạng thái nhiệt độ và kiểm tra miền hợp lệ của ADC 12 bit.
4. Vận dụng vòng lặp `for` với `range()` kết hợp biến đếm và biến tích lũy để thống kê $N$ phép đo xác định.
5. Vận dụng vòng lặp `while`, giá trị kết thúc (*sentinel* `-1`), `break` và `continue` để xử lý chuỗi phép đo chưa biết trước số lượng.
6. Sử dụng `try-except ValueError` ở mức cơ bản để xử lý dữ liệu nhập sai kiểu và bảo vệ phép chia trung bình khỏi lỗi chia cho `0`.

---

## 3.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `input()`, `print()`, chuyển kiểu `int()`/`float()`, toán tử số học và `f-string` (Chương 2).
- **Phạm vi và giới hạn kiến thức của Chương 3:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 3 |
| :--- | :--- | :--- |
| **Ôn tập** | Biến, kiểu dữ liệu, `input()`, `print()`, `f-string`, công thức ADC 12 bit | Vận dụng kế thừa từ Chương 2 |
| **Kiến thức chính thức** | Toán tử so sánh, toán tử logic (`and`, `or`, `not`), `if/elif/else`, `for`, `range()`, biến đếm/tích lũy, `while`, `break`, `continue`, `try-except ValueError` | Hiểu bản chất, tự viết, kiểm thử điểm biên và xử lý lỗi nhập |
| **Kiến thức chưa học** | `list`, `dict`, `split()`, hàm tự định nghĩa (`def`), đọc/ghi tệp | Không sử dụng trong phần bắt buộc; chỉ nhận diện cấu trúc bản ghi nhiều trường để chuẩn bị cho Chương 3 |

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

## 3.6. Vòng lặp `for`, hàm `range()`, biến đếm và biến tích lũy

### 3.6.1. Vòng lặp `for` với `range()`

Vòng lặp `for` phù hợp khi **đã biết trước số lần lặp** (ví dụ đọc đúng $N$ mẫu đo). Hàm `range()` sinh dãy số nguyên cho biến chạy:
- `range(stop)`: sinh các số từ `0` đến `stop - 1` (ví dụ `range(5)` tạo `0, 1, 2, 3, 4`).
- `range(start, stop)`: sinh các số từ `start` đến `stop - 1` (ví dụ `range(1, 6)` tạo `1, 2, 3, 4, 5`).

### 3.6.2. Biến đếm và biến tích lũy

Để thống kê trực tiếp trong quá trình lặp mà chưa cần lưu mảng dữ liệu, ta sử dụng hai mẫu biến chuẩn:
- **Biến tích lũy** (*accumulator*, ví dụ `total = 0`): khởi tạo bằng `0` **trước vòng lặp**, cộng dồn từng giá trị mới trong vòng lặp (`total = total + value`).
- **Biến đếm** (*counter*, ví dụ `count_high = 0`): khởi tạo bằng `0` **trước vòng lặp**, chỉ tăng thêm `1` khi mẫu đo thỏa điều kiện (`count_high = count_high + 1`).

#### Ví dụ 3.3: Thống kê trung bình và đếm mẫu nhiệt độ vượt ngưỡng

**Yêu cầu:** Nhập số lượng mẫu $N > 0$ và nhập $N$ giá trị nhiệt độ (`24.5, 25.0, 31.2, 28.5, 35.0`). Tính nhiệt độ trung bình và đếm số mẫu lớn hơn `30 °C`.

```python
n = int(input("Nhập số lượng phép đo: "))

total = 0
count_high = 0

for i in range(n):
    temperature = float(input(f"Nhập nhiệt độ {i + 1} (°C): "))
    total = total + temperature
    if temperature > 30:
        count_high = count_high + 1

average = total / n
print(f"Nhiệt độ trung bình: {average:.2f} °C")
print(f"Số mẫu lớn hơn 30 °C: {count_high}")
```

**Kết quả với 5 mẫu trên:** Tổng = `144.20 °C`, trung bình = `28.84 °C`, số mẫu lớn hơn `30 °C` là `2` (`31.2` và `35.0`).

---


### Sử dụng `enumerate()` để lấy đồng thời chỉ số và giá trị

Khi duyệt qua một chuỗi mẫu đo bằng vòng lặp `for`, nhiều bài toán kỹ thuật cần biết cả **thứ tự mẫu** (ví dụ mốc giờ `0..23`) lẫn **giá trị đo**. Hàm `enumerate(iterable, start=0)` trả về từng cặp `(chỉ_số, giá_trị)` với chỉ số mặc định bắt đầu từ `0` (có thể đặt `start=1` khi cần đánh số từ 1):

```python
moistures = [36.0, 29.4, 33.8]
for hour, value in enumerate(moistures):
    print(f"Giờ {hour:02d}: Độ ẩm đất = {value:.1f}%")
```

## 3.7. Vòng lặp `while`, giá trị kết thúc (*sentinel*), `break` và `continue`

### 3.7.1. So sánh `for` và `while`

Khi **chưa biết trước số lượng phép đo** (người dùng nhập liên tục cho đến khi gửi tín hiệu dừng), ta dùng vòng lặp `while`. Điều kiện tiếp tục được kiểm tra trước mỗi lượt; nếu điều kiện không bao giờ chuyển thành `False` (và không có `break`), chương trình sẽ rơi vào vòng lặp vô hạn.

### 3.7.2. Giá trị kết thúc (*sentinel*), `break` và `continue`

- **Giá trị kết thúc (*sentinel*):** là một giá trị quy ước nằm ngoài miền đo bình thường (ví dụ `-1` đối với ADC `0–4095` hoặc điện áp `0–3.3 V`) để báo hiệu dừng nhập. Giá trị sentinel **không phải mẫu đo**, không được cộng vào tổng và không được tăng biến đếm.
- **`break`:** thoát ngay khỏi vòng lặp hiện tại khi gặp điều kiện dừng (ví dụ `if adc_value == -1: break`).
- **`continue`:** bỏ qua phần lệnh còn lại của lượt hiện tại và quay ngay lên đầu vòng lặp để nhập mẫu tiếp theo (rất gọn khi loại bỏ mẫu lỗi hoặc mẫu ngoài miền).

#### Ví dụ 3.4: Nhập chuỗi giá trị ADC đến khi gặp `-1` và kiểm tra miền

```python
total = 0
count = 0

while True:
    adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
    if adc_value == -1:
        break
    if adc_value >= 0 and adc_value <= 4095:
        total = total + adc_value
        count = count + 1
    else:
        print("Giá trị ADC ngoài miền hợp lệ")

if count > 0:
    average = total / count
    print(f"Số mẫu hợp lệ: {count}")
    print(f"ADC trung bình: {average:.2f}")
else:
    print("Không có mẫu hợp lệ")
```

**Kết quả với chuỗi `1000, 2000, 5000, 3000, -1`:** `5000` bị loại do ngoài miền; còn `3` mẫu hợp lệ (`1000, 2000, 3000`), tổng `6000`, trung bình `2000.00`. Nếu người dùng nhập ngay `-1`, `count` bằng `0` và nhánh `else` ngăn chặn lỗi chia cho `0` (`ZeroDivisionError`).

---

## 3.8. Xử lý ngoại lệ cơ bản với `try-except ValueError`

Khi người dùng nhập chuỗi không chuyển được thành số nguyên (như `"abc"` hoặc `"2500.5"`), lệnh `int(...)` phát sinh ngoại lệ `ValueError` làm dừng đột ngột chương trình. Khối `try-except` cho phép bắt ngoại lệ đó, thông báo và tiếp tục vòng lặp:

```python
try:
    adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
except ValueError:
    print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")
```

**Phân biệt ba tình huống dữ liệu đầu vào:**

| Tình huống | Ví dụ | Bản chất | Cách xử lý chuẩn |
| :--- | :-: | :--- | :--- |
| **Lỗi kiểu dữ liệu** | `"abc"`, `"2500.5"` | Không chuyển được sang `int` | Bắt bằng `except ValueError`, gọi `continue` |
| **Tín hiệu kết thúc (Sentinel)** | `-1` | Quy ước dừng nhập, không phải mẫu đo | Kiểm tra **trước kiểm tra miền**, gọi `break` |
| **Lỗi miền giá trị** | `-10`, `5000` | Là số nguyên nhưng ngoài `0–4095` | Kiểm tra bằng `if`, thông báo và bỏ qua (`continue`) |

---

## 3.9. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 3.5: Thống kê chuỗi ADC hợp lệ kết hợp bắt lỗi nhập và kiểm tra miền

**Bài toán và ý tưởng xử lý:** Khi thu thập một chuỗi giá trị ADC 12 bit chưa biết trước số lượng mẫu, người dùng có thể nhập nhầm ký tự chữ (`ValueError`), nhập số ngoài dải `0–4095`, hoặc dừng ngay bằng giá trị canh `-1` khi chưa có mẫu hợp lệ nào. Chương trình vì thế phải tách thành bốn bước nối tiếp trong vòng lặp `while True`: bọc `int()` bằng `try-except` để không dừng đột ngột, kiểm tra điều kiện dừng `-1` trước khi lọc miền, chỉ tích lũy các mẫu hợp lệ, và kiểm tra `count > 0` trước khi chia tính trung bình (tổng quát hóa ở Hình 3.2).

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
| Chia cho `0` (`ZeroDivisionError`) | Người dùng nhập ngay `-1` hoặc mọi mẫu đều sai (`count == 0`) | Bọc phép tính trung bình trong `if count > 0:` |
| Nhầm `>` với `>=` tại điểm biên | Đếm cả mẫu bằng đúng ngưỡng (ví dụ `3000`) khi đề yêu cầu lớn hơn | Đối chiếu chặt từ ngữ đề bài và kiểm thử đúng tại giá trị biên |
| Không phân biệt lỗi kiểu và lỗi miền | Chỉ dùng `if` mà không có `try-except` khi đầu vào có thể là chữ | Bắt lỗi kiểu bằng `try-except ValueError`, sau đó mới kiểm tra miền bằng `if` |

---

## 3.11. Tổng kết kiến thức và Liên kết kế thừa

- Cấu trúc `if-elif-else` kiểm tra điều kiện tuần tự từ trên xuống và thực hiện nhánh đúng đầu tiên.
- Vòng lặp `for` + `range()` dùng cho số lần lặp xác định; vòng lặp `while` + `break`/`continue` dùng cho chuỗi lặp theo điều kiện dừng (*sentinel*).
- Quy trình kiểm tra dữ liệu bốn tầng chuẩn: **Ép kiểu (`try-except`) → Sentinel (`break`) → Miền kỹ thuật (`if`) → Thống kê & bảo vệ chia cho `0`**.
- **Bảng kế thừa sang Chương 3:**

| Năng lực đã đạt ở Chương 3 | Hạn chế khi mở rộng dữ liệu | Giải pháp ở Chương 3 |
| :--- | :--- | :--- |
| Kiểm tra và thống kê từng số đơn lẻ nhập từ bàn phím | Dữ liệu thực tế thường đến theo bản ghi nhiều trường như `"S01,25.6,2500"` và cần lưu lại toàn bộ mẫu để lọc/sắp xếp | Xử lý chuỗi (`strip`, `split`) và danh sách (`list`) |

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

## 3.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 3 gồm [**Buổi 02 – Cấu trúc điều kiện và xử lý logic**](../Thuc_Hanh/Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md) (`BT_TL_2.1` → `BT_TL_2.5`, `BT_VN_2.1` → `BT_VN_2.3`) và [**Buổi 03 – Cấu trúc lặp và xử lý chuỗi dữ liệu**](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md) (`BT_TL_3.1` → `BT_TL_3.5`, `BT_VN_3.1` → `BT_VN_3.3`).
---

## 3.14. Tài liệu tham khảo

1. Python Software Foundation, *More Control Flow Tools & Errors and Exceptions — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/controlflow.html.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
