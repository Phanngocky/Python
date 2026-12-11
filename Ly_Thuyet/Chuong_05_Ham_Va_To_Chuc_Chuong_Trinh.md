# CHƯƠNG 5: HÀM VÀ TỔ CHỨC CHƯƠNG TRÌNH THÀNH CÁC MÔ-ĐUN

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 04 ([`Buoi_04`](../Thuc_Hanh/Buoi_04_Chuoi_List_Va_Ham_Trong_Python.md)) và tổ chức dữ liệu nhiều trạm tại Buổi 06 (`Thuc_Hanh/Buoi_06/`)  
> **Ngữ cảnh xuyên suốt:** Đóng gói các tác vụ kỹ thuật (chuyển đổi ADC 12 bit sang điện áp, phân loại trạng thái điện áp, đếm cảnh báo vượt ngưỡng, tính thống kê và kiểm định bản ghi cảm biến) thành các hàm độc lập có thể kiểm thử và tái sử dụng.

---

## 5.1. Giới thiệu chương

Qua ba chương đầu, chương trình đã có thể kiểm tra miền giá trị, tách bản ghi chuỗi và duyệt danh sách để thống kê nhiều mẫu đo. Tuy nhiên, khi bài toán mở rộng sang nhiều cảm biến và nhiều bước xử lý liên tiếp, việc viết toàn bộ câu lệnh trong một khối tuần tự dài sẽ làm phát sinh ba hạn chế lớn: mã lệnh bị lặp lại ở nhiều nơi, khó sửa đổi khi ngưỡng kỹ thuật thay đổi và không thể kiểm thử riêng từng phần chức năng.

Chương 5 giới thiệu **hàm (`def`)** như công cụ tổ chức chương trình theo hướng mô-đun hóa. Thay vì viết một chuỗi lệnh nối dài, bài toán xử lý dữ liệu đo được phân rã thành các hàm nhỏ có tên rõ ràng, tham số đầu vào xác định và kết quả trả về tường minh.

---

## 5.2. Mục tiêu học tập

Sau khi hoàn thành Chương 5, sinh viên có khả năng:

1. Giải thích vai trò của hàm trong việc giảm lặp mã, tăng khả năng bảo trì và kiểm thử độc lập.
2. Khai báo hàm bằng từ khóa `def`, phân biệt chính xác định nghĩa hàm với lời gọi hàm.
3. Phân biệt **tham số (*parameter*)** và **đối số (*argument*)**, truyền dữ liệu đơn và danh sách (`list`) vào hàm.
4. Phân biệt bản chất của **`return`** với **`print()`**, xử lý đúng giá trị `None` khi danh sách đầu vào rỗng.
5. Hiểu phạm vi biến cục bộ (*local*) và biến toàn cục (*global*) ở mức cơ bản, ưu tiên truyền dữ liệu qua tham số.
6. Phân rã một chương trình phân tích dữ liệu cảm biến thành nhiều hàm nhỏ phối hợp qua hàm điều phối `main()`.

---

## 5.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu, toán tử số học, `if/elif/else`, `for/while`, `try-except ValueError`, chuỗi (`str`) và danh sách (`list`) (Chương 1, Chương 2 và Chương 3).
- **Phạm vi và giới hạn kiến thức của Chương 5:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 5 |
| :--- | :--- | :--- |
| **Ôn tập** | `if/elif/else`, `for`, `str.strip/split`, `list`, công thức ADC 12 bit | Đóng gói các khối lệnh đã học vào trong hàm |
| **Kiến thức chính thức** | `def`, lời gọi hàm, tham số/đối số, `return` vs `print()`, kết thúc sớm với `return`, xử lý `None`, phạm vi biến cục bộ/toàn cục, tổ chức hàm `main()` | Tự thiết kế, viết, kiểm thử độc lập từng hàm và tích hợp chương trình |
| **Kiến thức chưa học** | Đệ quy, `lambda`, decorator, lập trình hướng đối tượng (`class`), đóng gói `module`/`package`, đọc/ghi tệp `open()` (học ở Chương 4 / Buổi 05) | Không đưa vào phần bắt buộc; bài cầu nối cuối buổi chỉ xác định hàm nào sẽ tái sử dụng khi đọc TXT/CSV |

---

## 5.4. Vì sao cần xây dựng hàm?

Xét bài toán phân loại điện áp cho nhiều lần đo:

```python
voltages = [3.1, 3.2, 3.4, 2.9, 3.3]
for voltage in voltages:
    if voltage < 3.0:
        print("LOW")
    elif voltage <= 3.3:
        print("NORMAL")
    else:
        print("HIGH")
```

Nếu một phần khác của chương trình cũng cần phân loại điện áp theo cùng quy tắc, ta buộc phải sao chép lại khối `if-elif-else`. Khi ngưỡng `3.0 V` hoặc `3.3 V` thay đổi, người lập trình phải tìm và sửa ở mọi vị trí, rất dễ bỏ sót.

Khi đóng gói quy tắc phân loại thành hàm `classify_voltage(voltage)`:

```python
def classify_voltage(voltage):
    if voltage < 3.0:
        return "LOW"
    elif voltage <= 3.3:
        return "NORMAL"
    else:
        return "HIGH"
```

Hàm không thay thế cấu trúc điều kiện hay vòng lặp; hàm giúp **tổ chức** chúng thành một đơn vị xử lý có tên gọi, sửa một lần là có hiệu lực ở mọi nơi gọi hàm.

---

## 5.5. Khai báo hàm, lời gọi hàm, tham số và đối số

### 5.5.1. Cú pháp khai báo và lời gọi hàm

```python
def ten_ham(tham_so_1, tham_so_2):
    # Thân hàm (thụt lề 4 khoảng trắng)
    return ket_qua
```

Cần phân biệt rõ hai thời điểm:
- **Khai báo hàm (`def`):** Định nghĩa hàm sẽ làm gì; tại thời điểm khai báo, các câu lệnh trong thân hàm **chưa được thực thi**.
- **Gọi hàm (`ten_ham(...)`):** Yêu cầu trình thông dịch thực thi thân hàm với các giá trị truyền vào cụ thể.

#### Ví dụ 5.1: Hàm không có tham số

```python
def show_system_info():
    print("Hệ thống giám sát cảm biến môi trường")
    print("Độ phân giải ADC: 12 bit (0 - 4095)")
    print("Điện áp tham chiếu: 3.3 V")

show_system_info()
```

### 5.5.2. Tham số (*parameter*) và đối số (*argument*)

- **Tham số** là tên biến nằm trong ngoặc đơn của dòng `def`, đóng vai trò tiếp nhận dữ liệu đầu vào.
- **Đối số** là giá trị thực tế được truyền vào tại vị trí gọi hàm. Khi truyền theo vị trí, số lượng và thứ tự đối số phải khớp với tham số.

#### Ví dụ 5.2: Hàm tính điện áp từ ADC có tham số

```python
def adc_to_voltage(adc_value, vref):
    return adc_value / 4095 * vref

v = adc_to_voltage(2500, 3.3)
print(f"ADC = 2500 -> Điện áp = {v:.3f} V")
```

**Kết quả:** `ADC = 2500 -> Điện áp = 2.015 V`.

---

## 5.6. Giá trị trả về `return`, phân biệt với `print()` và phạm vi biến

### 5.6.1. So sánh bản chất `return` và `print()`

Đây là nội dung trọng tâm của Chương 5, được minh họa trực quan trên Hình 5.1:
- **`print()`** chỉ đẩy chuỗi ký tự ra màn hình hiển thị; hàm không có câu lệnh `return` sẽ mặc định trả về giá trị đặc biệt **`None`**.
- **`return`** gửi giá trị tính toán trở lại cho nơi gọi hàm và **kết thúc ngay lập tức** việc thực thi hàm tại vị trí đó. Nhờ có `return`, kết quả có thể được lưu vào biến, đưa vào danh sách hoặc truyền tiếp làm đầu vào cho hàm khác.

<p align="center"><img src="assets/ch05/fig05_01_co_che_goi_ham_va_return_vs_print.png" alt="Cơ chế truyền đối số, biến cục bộ và so sánh hàm dùng return với hàm chỉ dùng print()" width="780"/></p>
<p align="center"><em>Hình 5.1: Luồng truyền đối số vào tham số, vòng đời biến cục bộ và sự khác biệt bản chất giữa <code>return</code> với <code>print()</code>.</em></p>

### 5.6.2. Xử lý danh sách rỗng bằng `return None`

Khi hàm nhận một danh sách (`list`) để tính trung bình, ta phải kiểm tra điều kiện rỗng trước khi chia cho `len(values)` để tránh lỗi `ZeroDivisionError`. Trong trường hợp không có dữ liệu, hàm trả về `None` để chương trình gọi chủ động kiểm tra bằng `if average is not None:`.

#### Ví dụ 5.3: Hàm tính trung bình có kiểm tra danh sách rỗng

```python
def calculate_average(values):
    if len(values) == 0:
        return None
    total = 0
    for value in values:
        total += value
    return total / len(values)

temperatures = [25.6, 27.4, 29.1, 24.8]
avg = calculate_average(temperatures)
if avg is not None:
    print(f"Nhiệt độ trung bình: {avg:.2f} °C")
else:
    print("Không có dữ liệu để tính trung bình")
```

**Kết quả:** `total = 106.9`, `106.9 / 4 = 26.735`; theo quy tắc làm tròn chẵn IEEE 754 của định dạng `:.2f` trong Python, chương trình hiển thị `Nhiệt độ trung bình: 26.73 °C`. Khi gọi `calculate_average([])`, hàm trả về `None` và hiển thị thông báo không có dữ liệu.

### 5.6.3. Phạm vi biến cục bộ và biến toàn cục

- **Biến cục bộ (*local variable*):** Khai báo bên trong hàm (như `total`, `value` trong `calculate_average`). Biến cục bộ chỉ tồn tại trong thời gian hàm thực thi; truy cập từ bên ngoài hàm sẽ gây `NameError`.
- **Biến toàn cục (*global variable*):** Khai báo bên ngoài mọi hàm. Dù hàm có thể đọc biến toàn cục, trong thiết kế kỹ thuật ta **ưu tiên truyền dữ liệu qua tham số** để hàm độc lập, rõ ràng và kiểm thử được với nhiều bộ dữ liệu khác nhau mà không phụ thuộc trạng thái bên ngoài.

---

## 5.7. Tổ chức chương trình bằng nhiều hàm phối hợp

Một chương trình phân tích dữ liệu cảm biến tiêu chuẩn được phân rã theo kiến trúc trên Hình 5.2: mỗi hàm phụ trách **đúng một nhiệm vụ đơn lẻ**, còn hàm `main()` chịu trách nhiệm điều phối luồng dữ liệu giữa các hàm và in báo cáo.

<p align="center"><img src="assets/ch05/fig05_02_phan_ra_chuong_trinh_theo_ham.png" alt="Sơ đồ phân rã chương trình xử lý dữ liệu cảm biến thành 4 hàm chuyên biệt từ main()" width="780"/></p>
<p align="center"><em>Hình 5.2: Phân rã chương trình xử lý dữ liệu đo thành hàm điều phối <code>main()</code> và bốn hàm chuyên biệt có thể kiểm thử độc lập và tái sử dụng ở Buổi 05.</em></p>

---


### Tham số mặc định, trả về nhiều giá trị (`tuple` / *unpacking*) và `zip()`

Để hàm kỹ thuật linh hoạt và gọn gàng hơn khi gọi lại nhiều lần, Python hỗ trợ ba cơ chế quan trọng:

1. **Tham số mặc định:** Gán giá trị mặc định ngay trong định nghĩa hàm (các tham số có giá trị mặc định luôn đặt sau tham số bắt buộc). Khi gọi hàm có thể bỏ qua nếu dùng giá trị mặc định:

```python
def calculate_power(voltage_v, current_a, digits=2):
    return round(voltage_v * current_a, digits)

print(calculate_power(12.0, 1.52))     # 18.24 (dùng digits=2)
print(calculate_power(12.0, 1.52, 3))  # 18.240
```

2. **Trả về nhiều giá trị (`tuple`) và giải nén (*unpacking*):** Khi viết `return a, b, c`, Python đóng gói kết quả thành một bộ cố định (`tuple`), và nơi gọi có thể giải nén trực tiếp ra nhiều biến độc lập:

```python
def calculate_stats(values):
    return min(values), max(values), sum(values) / len(values)

v_min, v_max, v_avg = calculate_stats([24.5, 25.0, 26.0])
```

3. **Ghép duyệt song song hai danh sách bằng `zip()`:** Khi cần tính công suất `P = U × I` từ hai danh sách `voltages` và `currents` cùng độ dài, `zip()` ghép từng cặp phần tử tương ứng gọn hơn dùng chỉ số `range(len(...))`:

```python
voltages = [12.0, 11.9, 12.1]
currents = [1.50, 1.54, 1.48]
for u, i in zip(voltages, currents):
    print(f"P = {u * i:.2f} W")
```

> **Lưu ý làm tròn số thực nhị phân:** Trong Python, `106.9 / 4` biểu diễn nhị phân IEEE-754 hơi lớn hơn `26.725` một lượng rất nhỏ nên `f"{106.9 / 4:.2f}"` cho kết quả **`26.73`** (không phải `26.72`). Không dựa vào giá trị thập phân trên giấy để suy đoán kết quả làm tròn mà chưa kiểm chứng thực thi.

## 5.8. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 5.4: Chương trình phân tích chuỗi mẫu ADC bằng bốn hàm phối hợp

```python
def adc_to_voltage(adc_value):
    return adc_value / 4095 * 3.3


def classify_voltage(voltage):
    if voltage < 3.0:
        return "LOW"
    elif voltage <= 3.3:
        return "NORMAL"
    else:
        return "HIGH"


def calculate_average(values):
    if len(values) == 0:
        return None
    total = 0
    for value in values:
        total += value
    return total / len(values)


def count_alerts(values, threshold):
    count = 0
    for value in values:
        if value > threshold:
            count += 1
    return count


def main():
    adc_values = [2500, 3120, 1800, 3000, 0, 4095]
    voltages = []
    for adc in adc_values:
        v = adc_to_voltage(adc)
        voltages.append(v)
        print(f"ADC = {adc:4d} -> {v:.3f} V | Trạng thái: {classify_voltage(v)}")

    avg_v = calculate_average(voltages)
    alerts = count_alerts(voltages, 2.5)
    if avg_v is not None:
        print(f"Điện áp trung bình: {avg_v:.3f} V")
    print(f"Số mẫu vượt ngưỡng 2.5 V: {alerts}")


main()
```

**Kết quả thực thi:**
- Sáu giá trị điện áp tương ứng: `2.015 V (LOW)`, `2.514 V (LOW)`, `1.451 V (LOW)`, `2.418 V (LOW)`, `0.000 V (LOW)`, `3.300 V (NORMAL)`.
- Điện áp trung bình: `1.950 V`; số mẫu lớn hơn `2.5 V`: `2` mẫu (`3120` và `4095`).

---

## 5.9. Phân tích kết quả và ý nghĩa kỹ thuật

- **Kiểm thử độc lập từng hàm (*unit testing*):** Trước khi tích hợp vào `main()`, ta có thể kiểm tra riêng từng hàm tại các giá trị biên: `adc_to_voltage(0) == 0.0`, `adc_to_voltage(4095) == 3.3`, `classify_voltage(3.0) == "NORMAL"`, `classify_voltage(3.3) == "NORMAL"`, `count_alerts([2.0, 2.5, 3.0], 2.5) == 1` (lưu ý phép so sánh chặt `>`, giá trị bằng đúng ngưỡng không tính là vượt ngưỡng) và `calculate_average([]) is None`.
- **Tính kế thừa sang xử lý tệp:** Khi chuyển sang đọc dữ liệu từ tệp TXT/CSV ở Buổi 05, toàn bộ bốn hàm xử lý (`adc_to_voltage`, `classify_voltage`, `calculate_average`, `count_alerts`) được giữ nguyên mà không cần viết lại; ta chỉ bổ sung phần đọc nguồn dữ liệu và ghi tệp báo cáo.

---

## 5.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Chương trình không in gì sau khi viết `def` | Chỉ khai báo hàm mà quên gọi hàm | Gọi hàm (ví dụ `main()`) ở cuối chương trình |
| Biến nhận kết quả mang giá trị `None` | Dùng `print()` thay vì `return` hoặc quên `return` | Dùng `return ket_qua` để trả dữ liệu cho nơi gọi |
| Vòng lặp trong hàm chỉ kiểm tra phần tử đầu tiên | Đặt câu lệnh `return` ngay bên trong thân vòng lặp `for` | Chỉ đặt `return` sau khi vòng lặp kết thúc (trừ trường hợp chủ ý dừng sớm khi tìm thấy lỗi) |
| Lỗi `TypeError` khi gọi hàm | Truyền sai số lượng đối số hoặc truyền nhầm thứ tự | Đối chiếu danh sách tham số trong dòng `def` trước khi gọi |
| Lỗi `ZeroDivisionError` trong hàm trung bình | Truyền danh sách rỗng `[]` nhưng không kiểm tra `len(values) == 0` | Luôn đặt nhánh `if len(values) == 0: return None` ở đầu hàm |
| Phụ thuộc biến toàn cục không rõ ràng | Dùng trực tiếp biến khai báo ngoài hàm để tính toán | Truyền giá trị (như `vref`, `threshold`) qua tham số của hàm |

---

## 5.11. Tổng kết kiến thức và Liên kết kế thừa

- **Hàm (`def`)** đóng gói một nhiệm vụ xác định gồm đầu vào (tham số), khối xử lý và đầu ra (`return`).
- **`return`** trả giá trị để tái sử dụng và kết thúc hàm ngay lập tức; **`print()`** chỉ hiển thị ra màn hình.
- **Bảng kế thừa sang các buổi tiếp theo:**

| Năng lực đã đạt ở Chương 5 | Hạn chế hiện tại | Giải pháp ở Chương/Buổi sau |
| :--- | :--- | :--- |
| Tổ chức chương trình thành các hàm nhỏ độc lập, dễ kiểm thử trên `list` khai báo sẵn | Dữ liệu vẫn viết cứng trong mã nguồn, chưa đọc được từ tệp lưu trữ ngoài | Học đọc/ghi tệp TXT–CSV ở **Chương 4 / Buổi 05**, sau đó tái cấu trúc toàn bộ luồng đọc tệp – xử lý – xuất báo cáo thành mô-đun hàm ở **Buổi 06** |

---

## 5.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Từ khóa nào dùng để khai báo hàm trong Python? Khi nào phần thân hàm mới thực sự được thực thi?
2. Phân biệt **tham số** và **đối số** qua ví dụ `adc_to_voltage(2500, 3.3)`.
3. Giải thích sự khác nhau giữa `print()` và `return`. Điều gì xảy ra nếu gán `x = f()` với một hàm `f()` không có `return`?
4. Vì sao trong hàm `count_alerts(values, threshold)` không được đặt `return count` bên trong vòng lặp `for`?
5. Tại sao hàm `calculate_average(values)` nên trả về `None` khi `values` rỗng thay vì trả về `0`?
6. Vì sao không nên gộp toàn bộ chức năng đọc dữ liệu, kiểm tra, tính toán và in báo cáo vào một hàm duy nhất?

---

## 5.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 5 được biên soạn tại [**Buổi 04 – Chuỗi, List và Hàm trong Python**](../Thuc_Hanh/Buoi_04_Chuoi_List_Va_Ham_Trong_Python.md) (`BT_TL_4.1` → `BT_TL_4.5` và `BT_VN_4.1` → `BT_VN_4.3`).
---

## 5.14. Tài liệu tham khảo

1. Python Software Foundation, *Defining Functions — Official Python 3 Tutorial*, https://docs.python.org/3/tutorial/controlflow.html#defining-functions.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
