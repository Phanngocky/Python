# CHƯƠNG 3: CẤU TRÚC ĐIỀU KHIỂN – ĐIỀU KIỆN, VÒNG LẶP VÀ XỬ LÝ NGOẠI LỆ

> **Thời lượng triển khai:** 1 tiết lý thuyết định hướng (50 phút) + 3 tiết thực hành (150 phút) mỗi buổi, phân bổ trên **Buổi 02** (trọng tâm cấu trúc điều kiện & logic) và **Buổi 03** (trọng tâm vòng lặp & xử lý nhiều mẫu); sinh viên tự đọc trước chương lý thuyết theo mô hình lớp học đảo ngược.  
> **Liên kết thực hành:** Buổi 02 ([`Buoi_02`](../Thuc_Hanh/Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md)) và Buổi 03 ([`Buoi_03`](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md))  
> **Ngữ cảnh xuyên suốt:** Phân loại ngưỡng nhiệt độ cảm biến, kiểm tra miền giá trị ADC 12 bit (`0–4095`), thống kê chuỗi phép đo với giá trị kết thúc (*sentinel* `-1`) và bắt lỗi chuyển kiểu `ValueError`.

---

## 3.1. Giới thiệu chương

Ở Chương 2, chương trình chủ yếu thực hiện các câu lệnh tuần tự: tiếp nhận dữ liệu, thực hiện phép tính và hiển thị kết quả. Khi xử lý dữ liệu đo lường thực tế, chương trình cần có khả năng lựa chọn cách xử lý tùy theo giá trị đầu vào, thực hiện lặp lại thao tác trên nhiều phép đo và kiểm soát những tình huống dữ liệu không hợp lệ.

Chương 3 giới thiệu ba nhóm cấu trúc điều khiển cơ bản trong Python: cấu trúc rẽ nhánh (`if`, `elif`, `else`) để đưa ra quyết định; cấu trúc lặp (`for`, `while`) để xử lý nhiều lần; và xử lý ngoại lệ (`try-except`) để kiểm soát một số lỗi phát sinh khi thực thi chương trình. Các kiến thức này được vận dụng trong bài toán kiểm tra dữ liệu cảm biến, phân loại trạng thái và thống kê chuỗi phép đo.

---

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:

1. Giải thích được vai trò của cấu trúc điều kiện và cấu trúc lặp trong xử lý dữ liệu đo lường.
2. Sử dụng được sáu toán tử so sánh (`==`, `!=`, `>`, `<`, `>=`, `<=`) và ba toán tử logic (`and`, `or`, `not`) để xây dựng biểu thức điều kiện kiểm tra miền dữ liệu và phân loại trạng thái cảm biến.
3. Sử dụng `if`, `if-else`, `if-elif-else` để giải quyết bài toán phân loại nhiều mức, xử lý đúng các điểm biên.
4. Sử dụng `for` kết hợp `range()` để thực hiện một số lần xử lý xác định, đồng thời vận dụng biến đếm và biến tích lũy để thống kê dữ liệu.
5. Sử dụng `while` để xử lý chuỗi dữ liệu chưa biết trước số lượng; vận dụng *sentinel*, `break` và `continue` để kiểm soát quá trình lặp.
6. Sử dụng `try-except ValueError` ở mức cơ bản để kiểm soát lỗi chuyển kiểu khi nhập dữ liệu; kiểm tra số lượng mẫu hợp lệ trước khi tính giá trị trung bình.

---

## 3.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `input()`, `print()`, chuyển kiểu `int()`/`float()`, toán tử số học và `f-string` (Chương 2).
- **Phạm vi và giới hạn kiến thức của Chương 3:**

| Nhóm kiến thức | Nội dung | Mức độ yêu cầu |
| :--- | :--- | :--- |
| **Ôn tập Chương 2** | Biến, kiểu dữ liệu, `input()`, `print()`, chuyển kiểu, biểu thức số học, `f-string` | Vận dụng |
| **Cấu trúc điều kiện** | Toán tử so sánh, toán tử logic, `if`, `if-else`, `if-elif-else` | Học và thực hành chính thức (trọng tâm Buổi 02) |
| **Vòng lặp xác định** | `for`, `range()`, biến đếm, biến tích lũy | Học và thực hành chính thức (trọng tâm Buổi 03) |
| **Vòng lặp theo điều kiện** | `while`, *sentinel*, `break`, `continue` | Học và thực hành chính thức (trọng tâm Buổi 03) |
| **Xử lý ngoại lệ** | `try-except ValueError` | Học ở mức cơ bản (bắt lỗi chuyển kiểu) |
| **Kiến thức chưa học** | `list`, `dict`, `.split()`, hàm `def`, đọc/ghi tệp | Không sử dụng trong phần bắt buộc của Chương 3; chỉ nhận diện cấu trúc bản ghi nhiều trường để chuẩn bị cho **Chương 4** (chuỗi, danh sách và thao tác tổ chức dữ liệu) |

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

**Lưu ý phân biệt `=` và `==`:** Dấu `=` là phép gán giá trị vào biến (`adc = 2500`), còn `==` là phép so sánh hai vế (`adc == 2500`). Kết quả của mọi biểu thức so sánh là một giá trị kiểu `bool` có thể dùng trực tiếp trong `if`:

```python
adc_value = 2500
result = adc_value <= 4095
print(result)        # True
print(type(result))  # <class 'bool'>
```

### 3.4.2. Ba toán tử logic (`and`, `or`, `not`)

Toán tử logic dùng để ghép nhiều điều kiện so sánh thành một biểu thức điều kiện duy nhất:
- `and`: chỉ trả về `True` khi **tất cả** điều kiện cùng đúng.
- `or`: trả về `True` khi **ít nhất một** điều kiện đúng.
- `not`: đảo ngược giá trị luận lý (`not False` cho `True`, `not True` cho `False`).

| `A` | `B` | `A and B` | `A or B` | `not A` |
| :-: | :-: | :-: | :-: | :-: |
| `False` | `False` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` | `True` |
| `True` | `False` | `False` | `True` | `False` |
| `True` | `True` | `True` | `True` | `False` |

```python
adc_value = 2500
is_valid = adc_value >= 0 and adc_value <= 4095
is_invalid = adc_value < 0 or adc_value > 4095
print(is_valid)    # True
print(is_invalid)  # False
```

*(Lưu ý: Python hỗ trợ biểu thức so sánh kép `0 <= adc_value <= 4095` như cách viết gọn tương đương về ý nghĩa với `adc_value >= 0 and adc_value <= 4095`.)*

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

Khi thực thi chuỗi `if-elif-else`, trình thông dịch kiểm tra các điều kiện **tuần tự từ trên xuống dưới**, thực hiện đúng **nhánh đầu tiên thỏa mãn** rồi bỏ qua tất cả các nhánh còn lại. Ba lỗi thường gặp là: (1) thiếu dấu hai chấm `:`, (2) thụt lề không nhất quán, và (3) sắp xếp điều kiện sai thứ tự. Ví dụ với `temperature = 35`, nếu viết `if temperature > 20: status = "NORMAL"` trước `elif temperature > 30: status = "WARNING"`, nhánh đầu đã đúng nên nhánh `elif` bị bỏ qua và trả về sai trạng thái `NORMAL`.

### 3.5.2. Phân loại ngưỡng nhiệt độ và kiểm tra miền ADC

Trong bài toán giám sát nhiệt độ cảm biến, ta áp dụng quy ước bốn mức **mô phỏng phục vụ học tập** (không phải ngưỡng cảnh báo phổ quát cho mọi cảm biến):
- $T < 20.0\text{ }^\circ\text{C}$ → `LOW`
- $20.0 \le T \le 30.0\text{ }^\circ\text{C}$ → `NORMAL`
- $30.0 < T \le 40.0\text{ }^\circ\text{C}$ → `WARNING`
- $T > 40.0\text{ }^\circ\text{C}$ → `HIGH`

<p align="center"><img src="assets/ch03/fig03_01_phan_loai_nguong_nhiet_do_va_adc.png" alt="Phân loại ngưỡng nhiệt độ 4 mức và kiểm tra miền ADC 12 bit" width="780"/></p>
<p align="center"><em>Hình 3.1: Phân loại ngưỡng nhiệt độ bốn mức bằng <code>if-elif-else</code>, kiểm tra miền ADC 12 bit và phân biệt <code>=</code> với <code>==</code>.</em></p>

Từ Hình 3.1, sơ đồ xử lý rẽ nhánh gồm ba khối chức năng chính:
1. **Chuỗi nhánh `if-elif-else`:** Đối chiếu nhiệt độ từ thấp lên cao để phân thành 4 mức không chồng lấn và dừng ngay ở nhánh đúng đầu tiên.
2. **Kiểm tra miền ADC 12 bit:** Dùng điều kiện `0 <= adc_value <= 4095` để chặn giá trị ngoài dải trước khi tính điện áp.
3. **Phân biệt `=` và `==`:** Tách bạch phép gán giá trị (`=`) với phép so sánh bằng (`==`) trong biểu thức điều kiện.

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

**Phân tích đầy đủ các điểm biên:**

| Nhiệt độ đầu vào | `19.9 °C` | `20.0 °C` | `30.0 °C` | `30.1 °C` | `40.0 °C` | `40.1 °C` |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Trạng thái** | `LOW` | `NORMAL` | `NORMAL` | `WARNING` | `WARNING` | `HIGH` |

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

**Phân tích:** Chương trình chỉ kiểm tra miền giá trị **sau khi** dữ liệu đã được chuyển sang số nguyên `int`. Với đầu vào `4200`, điều kiện `adc_value <= 4095` sai nên đi vào nhánh `else` và không tính điện áp. Nếu người dùng nhập chữ (`"abc"`), chương trình vẫn phát sinh `ValueError` — việc xử lý lỗi chuyển kiểu sẽ được học ở **Mục 3.8**.

---

## 3.6. Vòng lặp `for`, hàm `range()`, biến đếm và biến tích lũy

### 3.6.1. Vòng lặp `for` với `range()`

Trong phạm vi Chương 3, vòng lặp `for` kết hợp hàm `range()` được dùng để lặp qua một dãy số nguyên xác định (giá trị kết thúc `stop` **không** được đưa vào dãy):
- `range(stop)`: sinh các số từ `0` đến `stop - 1` (ví dụ `range(5)` → `0, 1, 2, 3, 4`).
- `range(start, stop)`: sinh các số từ `start` đến `stop - 1` (ví dụ `range(1, 6)` → `1, 2, 3, 4, 5`).
- `range(start, stop, step)`: sinh dãy với bước nhảy `step` (ví dụ `range(0, 10, 2)` → `0, 2, 4, 6, 8`).

### 3.6.2. Biến đếm và biến tích lũy

Quy trình thống kê $N$ mẫu đo bằng vòng lặp `for` gồm năm bước: (1) khởi tạo `total = 0` và `count_high = 0` **trước vòng lặp**; (2) lặp `i` từ `0` đến `n - 1`; (3) nhập từng mẫu và cộng dồn vào biến tích lũy `total`; (4) chỉ tăng biến đếm `count_high` khi mẫu thỏa điều kiện; (5) sau khi kết thúc vòng lặp mới tính giá trị trung bình và hiển thị kết quả.

#### Ví dụ 3.3: Thống kê trung bình và đếm mẫu nhiệt độ vượt ngưỡng (có kiểm tra `n > 0`)

**Yêu cầu:** Nhập số lượng mẫu $N > 0$ và nhập $N$ giá trị nhiệt độ (`24.5, 25.0, 31.2, 28.5, 35.0`). Kiểm tra `n > 0` trước khi lặp để tránh `ZeroDivisionError`, sau đó tính nhiệt độ trung bình và đếm số mẫu lớn hơn `30 °C`.

```python
n = int(input("Nhập số lượng phép đo: "))

if n <= 0:
    print("Số lượng phép đo phải lớn hơn 0")
else:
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

**Kết quả với 5 mẫu trên:** Tổng = `144.20 °C`, trung bình = `28.84 °C`, số mẫu lớn hơn `30 °C` là `2` (`31.2` và `35.0`). Khi nhập `n = 0` hoặc `n = -3`, chương trình báo lỗi và không thực hiện phép chia. *(Lưu ý: hàm `enumerate()` khi duyệt đồng thời chỉ số và phần tử trên danh sách `list` sẽ được giới thiệu ở Chương 4 / Buổi 03 sau khi sinh viên học `list`.)*

---

## 3.7. Vòng lặp `while`, giá trị kết thúc (*sentinel*), `break` và `continue`

### 3.7.1. So sánh `for` và `while`

| Tiêu chí | `for` | `while` |
| :--- | :--- | :--- |
| **Điều kiện sử dụng** | Biết trước số lần lặp hoặc có dãy phần tử để duyệt (Chương 3 giới hạn ở `range()`) | Lặp chừng nào điều kiện còn đúng |
| **Ví dụ** | Nhập đúng `24` mẫu đo | Nhập liên tục đến khi gặp *sentinel* `-1` |
| **Kiểm soát kết thúc** | Dãy lặp kết thúc | Điều kiện thành `False` hoặc gặp `break` |
| **Rủi ro thường gặp** | Sai số lần lặp (nhầm `stop`) | Vòng lặp vô hạn nếu điều kiện dừng không đạt được |

### 3.7.2. Giá trị kết thúc (*sentinel*), `break` và `continue`

- **Giá trị kết thúc (*sentinel*):** giá trị đặc biệt do bài toán quy định nằm ngoài miền đo (ví dụ `-1` cho ADC `0–4095`). Sentinel **không phải mẫu đo**, không được cộng vào tổng và không tăng biến đếm.
- **`break`:** lệnh điều khiển thoát ngay khỏi vòng lặp hiện tại.
- **`continue`:** lệnh điều khiển bỏ qua phần còn lại của lượt lặp hiện tại và quay lên đầu vòng lặp để nhập mẫu kế tiếp.

**Luồng xử lý một mẫu ADC trong `while`:** (1) Mỗi lượt lặp đọc một giá trị ADC; (2) **kiểm tra sentinel `-1` trước khi kiểm tra miền `0–4095`** (vì `-1` nằm ngoài `0–4095`, nếu kiểm tra miền trước thì `-1` bị báo lỗi ngoài miền thay vì dừng vòng lặp); (3) nếu ngoài miền thì thông báo và bỏ qua; (4) chỉ mẫu hợp lệ mới cập nhật `total` và `count`.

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

**Kiểm thử ba tình huống cho Ví dụ 3.4:** (1) `1000, 2000, 5000, 3000, -1` → loại `5000`, còn `3` mẫu hợp lệ, TB `2000.00`; (2) nhập ngay `-1` → `count == 0`, in `Không có mẫu hợp lệ` (tránh `ZeroDivisionError`); (3) nhập `5000` liên tục rồi `-1` → mọi mẫu đều ngoài miền, `count == 0`, in `Không có mẫu hợp lệ`.

---

## 3.8. Xử lý ngoại lệ cơ bản với `try-except ValueError`

Khi người dùng nhập chuỗi không chuyển được thành số nguyên (như `"abc"` hoặc `"2500.5"`), lệnh `int(...)` phát sinh ngoại lệ `ValueError` làm dừng đột ngột chương trình. Khối `try-except ValueError` đặt trong vòng lặp kết hợp `continue` cho phép bắt đúng lỗi chuyển kiểu, thông báo và quay lại yêu cầu nhập tiếp:

```python
while True:
    try:
        adc_value = int(input("Nhập giá trị ADC (-1 để dừng): "))
    except ValueError:
        print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")
        continue
    # ... các bước kiểm tra sentinel và miền giá trị tiếp theo
```

- `try`: chứa câu lệnh có khả năng phát sinh ngoại lệ khi chuyển kiểu.
- `except ValueError`: chỉ bắt đúng lỗi chuyển kiểu (không dùng `except:` trống vì sẽ che khuất các lỗi khác ngoài dự kiến).
- `continue`: bỏ qua phần còn lại của lượt lặp để yêu cầu nhập lại.
- `ValueError` **không** xử lý trường hợp số nguyên nằm ngoài miền ADC (`-10`, `5000`); việc kiểm tra miền vẫn thực hiện bằng `if`.

**Phân biệt ba tình huống dữ liệu đầu vào:**

| Tình huống | Ví dụ | Bản chất | Cách xử lý chuẩn |
| :--- | :-: | :--- | :--- |
| **Lỗi kiểu dữ liệu** | `"abc"`, `"2500.5"` | Không chuyển được sang `int` | Bắt bằng `except ValueError`, gọi `continue` |
| **Tín hiệu kết thúc (Sentinel)** | `-1` | Quy ước dừng nhập, không phải mẫu đo | Kiểm tra **trước kiểm tra miền**, gọi `break` |
| **Lỗi miền giá trị** | `-10`, `5000` | Là số nguyên nhưng ngoài `0–4095` | Kiểm tra bằng `if`, thông báo và bỏ qua (`continue`) |

---

## 3.9. Ví dụ tổng hợp

### Ví dụ 3.5: Thống kê chuỗi ADC hợp lệ kết hợp bắt lỗi nhập và kiểm tra miền

**Bài toán và ý tưởng xử lý:** Khi thu thập một chuỗi giá trị ADC 12 bit chưa biết trước số lượng mẫu, người dùng có thể nhập nhầm ký tự chữ (`ValueError`), nhập số ngoài dải `0–4095`, hoặc dừng ngay bằng giá trị canh `-1` khi chưa có mẫu hợp lệ nào. Quy trình kiểm tra và thống kê chuỗi ADC gồm **năm công đoạn** nối tiếp (minh họa ở Hình 3.2): (1) chuyển kiểu có kiểm soát bằng `try-except ValueError` (nhánh `continue` thứ nhất); (2) kiểm tra tín hiệu kết thúc `-1` (`break`); (3) kiểm tra miền hợp lệ `0–4095` (nhánh `continue` thứ hai); (4) cập nhật thống kê (`total`, `count`, `count_high`); (5) kiểm tra `count > 0` trước khi tính trung bình.

<p align="center"><img src="assets/ch03/fig03_02_luong_vong_lap_sentinel_va_try_except.png" alt="Luồng vòng lặp while kết hợp try-except, sentinel và kiểm tra miền ADC" width="780"/></p>
<p align="center"><em>Hình 3.2: Quy trình năm công đoạn kết hợp <code>try-except ValueError</code>, kiểm tra sentinel <code>-1</code>, lọc miền <code>0–4095</code>, cập nhật thống kê và bảo vệ chia cho <code>0</code>.</em></p>

Từ Hình 3.2, luồng điều khiển vòng lặp `while True` vận hành qua ba điểm kiểm soát chính:
1. **Bắt lỗi nhập và dừng vòng lặp:** `try-except ValueError` kết hợp `continue` để bỏ qua chuỗi không phải số nguyên; kiểm tra `adc_value == -1` để thoát bằng `break`.
2. **Lọc miền và cập nhật thống kê:** Chỉ các mẫu thỏa `0 <= adc_value <= 4095` mới được cộng dồn vào `total`, `count` và `count_high`.
3. **Bảo vệ đầu ra:** Kiểm tra `count > 0` sau vòng lặp trước khi tính trung bình để tránh lỗi `ZeroDivisionError`.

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
| Vòng lặp không kết thúc | Điều kiện `while` không thay đổi hoặc *sentinel* không được kiểm tra đúng | Xác định điều kiện dừng rõ ràng và kiểm tra *sentinel* trong mỗi lượt |
| Đếm sai số mẫu vượt ngưỡng hoặc đặt `continue` sai vị trí | Dùng `>=` thay cho `>`, hoặc cập nhật `total`/`count` trước khi kiểm tra hợp lệ | Kiểm thử đúng tại giá trị ngưỡng và chỉ cập nhật thống kê sau các nhánh `continue` |

---

## 3.11. Tổng kết kiến thức và Liên kết kế thừa

- Cấu trúc `if-elif-else` kiểm tra điều kiện tuần tự từ trên xuống và thực hiện nhánh đúng đầu tiên.
- Vòng lặp `for` + `range()` dùng cho số lần lặp xác định; vòng lặp `while` + `break`/`continue` dùng cho chuỗi lặp theo điều kiện dừng (*sentinel*).
- Quy trình kiểm tra và thống kê chuỗi dữ liệu **năm công đoạn**: **Chuyển kiểu có kiểm soát (`try-except`) → Kiểm tra sentinel (`break`) → Kiểm tra miền (`if`) → Cập nhật thống kê → Kiểm tra `count > 0` trước khi chia**.
- **Bảng kế thừa sang Chương 4, Chương 5 và Chương 6:**

| Năng lực đạt được ở Chương 3 | Giới hạn khi mở rộng | Kiến thức kế thừa |
| :--- | :--- | :--- |
| Phân loại từng mẫu bằng điều kiện | Chưa xử lý thuận tiện chuỗi dữ liệu nhiều trường | Chuỗi và phương thức xử lý chuỗi ở **Chương 4** |
| Duyệt số lượng mẫu xác định bằng `for` | Chưa tổ chức và lưu trữ nhiều mẫu theo cấu trúc dữ liệu | `list` ở **Chương 4** |
| Nhập chuỗi dữ liệu đến *sentinel* bằng `while` | Chưa tách được bản ghi thành các trường | `.split()` và `list` ở **Chương 4** |
| Kiểm tra kiểu và miền dữ liệu | Chưa xây dựng được quy trình làm sạch dữ liệu từ tệp | Đọc/ghi `TXT`, `CSV` ở **Chương 6** |
| Dùng biến đếm và biến tích lũy | Mã lệnh dễ bị lặp lại khi xử lý nhiều nhóm dữ liệu | Hàm và mô-đun hóa ở **Chương 5** |

---

## 3.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

**Nhóm A – Điều kiện:**
1. Phân biệt dấu gán `=` và phép so sánh bằng `==` trong Python.
2. Phân biệt tác dụng của ba toán tử logic `and`, `or`, `not`.
3. Vì sao phải sắp xếp thứ tự các ngưỡng hợp lý trong chuỗi `if-elif-else`?
4. Khi phân loại nhiệt độ bốn mức, tại sao cần kiểm thử đúng các giá trị biên `20`, `30` và `40 °C`?

**Nhóm B – Vòng lặp:**
5. Phân biệt `for` và `while`; nêu một ví dụ ứng dụng phù hợp cho từng loại trong bài toán đo lường.
6. Vì sao biến tích lũy (`total`) và biến đếm (`count`) phải được khởi tạo trước vòng lặp?
7. Phân biệt tác dụng của lệnh `break` và lệnh `continue` trong vòng lặp.

**Nhóm C – Xử lý dữ liệu:**
8. Vì sao *sentinel* `-1` bắt buộc phải được kiểm tra trước khi kiểm tra miền ADC `0–4095`?
9. Phân biệt lỗi chuyển kiểu (`"abc"`) với lỗi miền giá trị (`5000`); cơ chế nào xử lý từng loại?
10. Vì sao phải kiểm tra `if count > 0:` trước khi tính `average = total / count`?

---

## 3.13. Bài tập vận dụng và Thực hành tương ứng

Nội dung Chương 3 được phân bổ thực hành có chủ đích qua hai buổi để tránh quá tải:
- [**Buổi 02 – Cấu trúc điều kiện và xử lý logic**](../Thuc_Hanh/Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md) (`BT_TL_2.1` → `BT_TL_2.5`, `BT_VN_2.1` → `BT_VN_2.3`): **trọng tâm thực hành** toán tử so sánh, toán tử logic, `if-elif-else`, kiểm tra miền, điều khiển vùng trễ `30% / 40%` và kiểm tra đồng bộ 3 lớp thông tin.
- [**Buổi 03 – Cấu trúc lặp và xử lý chuỗi dữ liệu**](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md) (`BT_TL_3.1` → `BT_TL_3.5`, `BT_VN_3.1` → `BT_VN_3.3`): **trọng tâm thực hành** vòng lặp `for/while`, biến đếm/tích lũy, *sentinel* kết hợp kiến thức mới về chuỗi và `list` (Chương 4).

---

## 3.14. Tài liệu tham khảo

1. Python Software Foundation, *More Control Flow Tools (`if`, `for`, `range`, `break`, `continue`)*, https://docs.python.org/3/tutorial/controlflow.html.
2. Python Software Foundation, *Errors and Exceptions (`try`, `except ValueError`)*, https://docs.python.org/3/tutorial/errors.html.
3. Python Software Foundation, *Built-in Functions (`range`)*, https://docs.python.org/3/library/functions.html#func-range.
4. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), Chapter 5 & 7 (Conditionals and Iteration), O'Reilly Media, 2024.
