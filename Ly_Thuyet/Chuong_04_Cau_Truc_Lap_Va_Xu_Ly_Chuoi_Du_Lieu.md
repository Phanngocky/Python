# CHƯƠNG 4: CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 03 (`Thuc_Hanh/Buoi_03/`)  
> **Ngữ cảnh xuyên suốt:** Xử lý liên tiếp $N$ mẫu đo hoặc chuỗi đo có độ dài chưa biết trước (dùng giá trị kết thúc *sentinel*), tích lũy tổng – trung bình – cực trị, bắt lỗi nhập liệu `ValueError` và xử lý ca rỗng.

---

## 4.1. Giới thiệu chương

Trong thực tế đo lường, cảm biến không chỉ ghi nhận một giá trị đơn lẻ mà phát ra hàng chục đến hàng nghìn mẫu liên tiếp. Chương 4 trình bày vòng lặp `for` (số lần lặp xác định), vòng lặp `while` (lặp theo điều kiện kết thúc), lệnh điều khiển `break`/`continue`, biến đếm/tích lũy và bắt lỗi nhập liệu `try-except ValueError`, kèm góc nhìn trực quan về độ phức tạp thời gian theo số lượng mẫu $N$.

## 4.2. Mục tiêu học tập

Sau khi hoàn thành Chương 4, sinh viên có khả năng:
1. Chọn đúng giữa `for ... in range(...)` và `while` tùy theo số lượng mẫu đo đã biết hay chưa biết trước.
2. Sử dụng biến đếm, biến tích lũy để tính tổng, trung bình, cực trị (`min`/`max`) và vị trí xuất hiện.
3. Sử dụng an toàn `break`, `continue`, giá trị kết thúc (*sentinel*) và `try-except ValueError` khi nhập liệu.
4. Xử lý đúng trường hợp không có mẫu đo hợp lệ (tránh lỗi chia cho `0`) và ước lượng số bước lặp tỉ lệ tuyến tính với số mẫu $N$.

## 4.3. Kiến thức tiên quyết

- Biến, kiểu dữ liệu, biểu thức logic và cấu trúc rẽ nhánh `if-elif-else` (Chương 2–3).

---

## 4.4. Vòng lặp `for`, hàm `range()`, biến đếm và biến tích lũy

### 4.4.1. Vòng lặp `for` với `range()`

Vòng lặp `for` phù hợp khi **đã biết trước số lần lặp** (ví dụ đọc đúng $N$ mẫu đo). Hàm `range()` sinh dãy số nguyên cho biến chạy:
- `range(stop)`: sinh các số từ `0` đến `stop - 1` (ví dụ `range(5)` tạo `0, 1, 2, 3, 4`).
- `range(start, stop)`: sinh các số từ `start` đến `stop - 1` (ví dụ `range(1, 6)` tạo `1, 2, 3, 4, 5`).

### 4.4.2. Biến đếm và biến tích lũy

Để thống kê trực tiếp trong quá trình lặp mà chưa cần lưu mảng dữ liệu, ta sử dụng hai mẫu biến chuẩn:
- **Biến tích lũy** (*accumulator*, ví dụ `total = 0`): khởi tạo bằng `0` **trước vòng lặp**, cộng dồn từng giá trị mới trong vòng lặp (`total = total + value`).
- **Biến đếm** (*counter*, ví dụ `count_high = 0`): khởi tạo bằng `0` **trước vòng lặp**, chỉ tăng thêm `1` khi mẫu đo thỏa điều kiện (`count_high = count_high + 1`).

#### Ví dụ 4.3: Thống kê trung bình và đếm mẫu nhiệt độ vượt ngưỡng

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

## 4.5. Vòng lặp `while`, giá trị kết thúc (*sentinel*), `break` và `continue`

### 4.5.1. So sánh `for` và `while`

Khi **chưa biết trước số lượng phép đo** (người dùng nhập liên tục cho đến khi gửi tín hiệu dừng), ta dùng vòng lặp `while`. Điều kiện tiếp tục được kiểm tra trước mỗi lượt; nếu điều kiện không bao giờ chuyển thành `False` (và không có `break`), chương trình sẽ rơi vào vòng lặp vô hạn.

### 4.5.2. Giá trị kết thúc (*sentinel*), `break` và `continue`

- **Giá trị kết thúc (*sentinel*):** là một giá trị quy ước nằm ngoài miền đo bình thường (ví dụ `-1` đối với ADC `0–4095` hoặc điện áp `0–3.3 V`) để báo hiệu dừng nhập. Giá trị sentinel **không phải mẫu đo**, không được cộng vào tổng và không được tăng biến đếm.
- **`break`:** thoát ngay khỏi vòng lặp hiện tại khi gặp điều kiện dừng (ví dụ `if adc_value == -1: break`).
- **`continue`:** bỏ qua phần lệnh còn lại của lượt hiện tại và quay ngay lên đầu vòng lặp để nhập mẫu tiếp theo (rất gọn khi loại bỏ mẫu lỗi hoặc mẫu ngoài miền).

#### Ví dụ 4.4: Nhập chuỗi giá trị ADC đến khi gặp `-1` và kiểm tra miền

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

## 4.6. Xử lý ngoại lệ cơ bản với `try-except ValueError`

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

## 4.7. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 4.5: Thống kê chuỗi ADC hợp lệ kết hợp bắt lỗi nhập và kiểm tra miền

Hình 4.1 trình bày luồng xử lý chuẩn năm bước cho chương trình thu thập và thống kê ADC có kiểm tra toàn vẹn dữ liệu.

<p align="center"><img src="assets/ch02/fig02_02_luong_vong_lap_sentinel_va_try_except.png" alt="Luồng vòng lặp while kết hợp try-except, sentinel và kiểm tra miền ADC" width="780"/></p>
<p align="center"><em>Hình 4.1: Luồng xử lý năm bước kết hợp <code>try-except ValueError</code>, kiểm tra sentinel <code>-1</code>, lọc miền <code>0–4095</code> và bảo vệ chia cho <code>0</code>.</em></p>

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

## 4.8. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Dùng `=` thay cho `==` trong `if` | Nhầm ký hiệu gán với so sánh bằng | Luôn dùng `==` trong biểu thức điều kiện |
| Đặt `total = 0` bên trong vòng lặp | Mỗi lượt lặp lại xóa trắng tổng cũ | Khởi tạo biến tích lũy và biến đếm **trước** vòng lặp |
| Kiểm tra miền `0–4095` trước sentinel `-1` | `-1 < 0` bị báo ngoài miền và không dừng được vòng lặp | Luôn kiểm tra `if adc_value == -1: break` **trước** kiểm tra miền |
| Chia cho `0` (`ZeroDivisionError`) | Người dùng nhập ngay `-1` hoặc mọi mẫu đều sai (`count == 0`) | Bọc phép tính trung bình trong `if count > 0:` |
| Nhầm `>` với `>=` tại điểm biên | Đếm cả mẫu bằng đúng ngưỡng (ví dụ `3000`) khi đề yêu cầu lớn hơn | Đối chiếu chặt từ ngữ đề bài và kiểm thử đúng tại giá trị biên |
| Không phân biệt lỗi kiểu và lỗi miền | Chỉ dùng `if` mà không có `try-except` khi đầu vào có thể là chữ | Bắt lỗi kiểu bằng `try-except ValueError`, sau đó mới kiểm tra miền bằng `if` |

---

## 4.9. Tổng kết kiến thức và Liên kết kế thừa

- Cấu trúc `if-elif-else` kiểm tra điều kiện tuần tự từ trên xuống và thực hiện nhánh đúng đầu tiên.
- Vòng lặp `for` + `range()` dùng cho số lần lặp xác định; vòng lặp `while` + `break`/`continue` dùng cho chuỗi lặp theo điều kiện dừng (*sentinel*).
- Quy trình kiểm tra dữ liệu bốn tầng chuẩn: **Ép kiểu (`try-except`) → Sentinel (`break`) → Miền kỹ thuật (`if`) → Thống kê & bảo vệ chia cho `0`**.
- **Bảng kế thừa sang Chương 3:**

| Năng lực đã đạt ở Chương 2 | Hạn chế khi mở rộng dữ liệu | Giải pháp ở Chương 3 |
| :--- | :--- | :--- |
| Kiểm tra và thống kê từng số đơn lẻ nhập từ bàn phím | Dữ liệu thực tế thường đến theo bản ghi nhiều trường như `"ST01,25.6,2500"` và cần lưu lại toàn bộ mẫu để lọc/sắp xếp | Xử lý chuỗi (`strip`, `split`) và danh sách (`list`) |

---

## 4.10. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Trình bày sự khác nhau giữa `=` và `==` trong Python.
2. Khi nào nên dùng vòng lặp `for` và khi nào nên dùng vòng lặp `while`?
3. Giải thích điều gì xảy ra nếu đặt câu lệnh `total = 0` vào bên trong thân vòng lặp `for`.
4. Phân biệt tác dụng của lệnh `break` và lệnh `continue` trong vòng lặp.
5. Trong bài toán đọc ADC `0–4095` với sentinel `-1`, vì sao bắt buộc kiểm tra `adc_value == -1` trước khi kiểm tra `adc_value < 0 or adc_value > 4095`?
6. Hai giá trị đầu vào `"abc"` và `5000` thuộc hai loại lỗi nào? Cơ chế nào trong Python xử lý từng loại?
7. Vì sao phải kiểm tra `if count > 0:` trước khi tính `average = total / count`?

---

## 4.11. Bài tập vận dụng và Thực hành tương ứng

Toàn bộ bộ bài tập thực hành trên lớp (`BT2.1` → `BT2.5`) và bài tập về nhà (`HW2.1` → `HW2.3`) gắn với Chương 2 được đóng gói đầy đủ tại thư mục **`Thuc_Hanh/Buoi_02/`**:
- **Trên lớp (`03_Class_Exercises.docx`):** `BT2.1` (phân loại nhiệt độ 4 mức), `BT2.2` (kiểm tra miền ADC 12 bit), `BT2.3` (thống kê $N$ phép đo với `for`), `BT2.4` (nhập ADC với sentinel `-1`), `BT2.5` (tích hợp `while` + `try-except ValueError` + lọc miền + thống kê).
- **Về nhà (`04_Homework.docx`):** `HW2.1` (thống kê chuỗi điện áp `0–3.3 V` với sentinel `-1`), `HW2.2` (phân loại 3 mức và thống kê 10 phép đo nhiệt độ), `HW2.3` (cầu nối sang Chương 3: phân tích 6 bản ghi chuỗi dạng `ST01,25.6,2500` mà chưa cần dùng `split()`).

---

## 4.12. Tài liệu tham khảo

1. Python Software Foundation, *More Control Flow Tools & Errors and Exceptions — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/controlflow.html.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
