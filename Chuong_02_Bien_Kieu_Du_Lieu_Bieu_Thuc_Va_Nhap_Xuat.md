# CHƯƠNG 2: BIẾN, KIỂU DỮ LIỆU, BIỂU THỨC VÀ NHẬP/XUẤT DỮ LIỆU

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 01 – Python cơ bản và các đại lượng kỹ thuật (tích hợp đầy đủ tại **Mục 2.12**)  
> **Ngữ cảnh xuyên suốt:** Nhập dữ liệu đo từ bàn phím, tính toán điện áp – dòng điện – công suất theo định luật Ohm và chuyển đổi `ADC` 12 bit ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$).

---

## 2.1. Giới thiệu chương

Mọi chương trình xử lý dữ liệu kỹ thuật đều vận hành theo chu trình cơ bản: **tiếp nhận dữ liệu đầu vào → lưu trữ trong biến theo đúng kiểu dữ liệu → thực hiện biểu thức tính toán → định dạng và hiển thị kết quả kèm đơn vị đo**. Chương 2 cung cấp đầy đủ nền tảng này để sinh viên tự viết các chương trình tính toán đại lượng điện tử chính xác ngay từ Buổi 01.

## 2.2. Mục tiêu học tập

Sau khi hoàn thành Chương 2, sinh viên có khả năng:
1. Khai báo và đặt tên biến đúng quy tắc; phân biệt bốn kiểu dữ liệu cơ bản `int`, `float`, `str`, `bool`.
2. Sử dụng đúng `input()` kết hợp chuyển đổi kiểu `int()`, `float()` và giải thích vì sao `input()` luôn trả về chuỗi.
3. Vận dụng đầy đủ 7 toán tử số học (`+`, `-`, `*`, `/`, `//`, `%`, `**`) và thứ tự ưu tiên dấu ngoặc trong công thức kỹ thuật.
4. Định dạng kết quả kèm đơn vị bằng `f-string` (`:.2f`, `:.3f`) mà không làm thay đổi giá trị gốc trong biến.
5. Áp dụng chính xác công thức quy đổi `ADC` $N$ bit ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$) theo mô hình quy ước hai điểm cuối và diễn giải đúng ý nghĩa vật lý của kết quả.

## 2.3. Kiến thức tiên quyết và quy ước toán học

- **Kiến thức tiên quyết:** Cài đặt và chạy chương trình Python cơ bản (Chương 1).
- **Quy ước ADC thống nhất toàn giáo trình:** Với ADC $N$ bit (mặc định $N = 12$, mã nguyên `0` đến $2^N - 1 = 4095$) và $V_{\text{ref}} = 3{,}3\text{ V}$, công thức quy đổi toàn thang mã là:

$$V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$$

Trong chương này, ta sử dụng mô hình quy đổi tuyến tính theo hai điểm cuối để phục vụ tính toán và thực hành: mã ADC nhỏ nhất bằng `0` tương ứng `0 V`, mã ADC lớn nhất bằng $2^N - 1$ tương ứng $V_{\text{ref}}$. Đây là mô hình lý tưởng phục vụ học tập; khi phân tích ADC thực tế cần xét thêm đặc tính lượng tử hóa, sai số và cấu hình của bộ chuyển đổi.

---

## 2.4. Biến và các kiểu dữ liệu cơ bản

### 2.4.1. Biến và quy tắc đặt tên trong kỹ thuật

**Biến** (*variable*) là tên định danh dùng để tham chiếu đến một giá trị đang lưu trong bộ nhớ. Phép gán sử dụng dấu `=` theo cú pháp:

```python
ten_bien = gia_tri
```

Trong đó, dấu `=` mang nghĩa *gán giá trị bên phải cho tên biến bên trái*, không phải phép so sánh bằng trong toán học. Nếu gán lại một giá trị mới cho cùng tên biến, biến sẽ tham chiếu đến giá trị mới đó.

Quy tắc đặt tên biến hợp lệ trong Python:
- Chỉ chứa chữ cái (`a–z`, `A–Z`), chữ số (`0–9`) và dấu gạch dưới (`_`).
- Không được bắt đầu bằng chữ số (ví dụ `1_sensor` là sai, `sensor_1` là đúng).
- Phân biệt chữ hoa và chữ thường (`voltage` và `Voltage` là hai biến khác nhau).
- Không trùng với các từ khóa dành riêng của Python (`if`, `for`, `class`, `import`, `True`, `False`, `None`...).

**Quy ước đặt tên kỹ thuật áp dụng thống nhất trong toàn học phần:** sử dụng tiếng Anh dạng chữ thường nối bằng dấu gạch dưới (*snake_case*) và gắn hậu tố đơn vị khi cần thiết, chẳng hạn `adc_value`, `v_ref`, `voltage_v`, `temperature_c`, `resistance_ohm`, `sensor_id`.

### 2.4.2. Bốn kiểu dữ liệu cơ bản và hàm `type()`

Mỗi giá trị trong Python đều thuộc một kiểu dữ liệu xác định. Kiểu dữ liệu quyết định những phép toán nào có thể thực hiện trên giá trị đó. Bảng 2.1 tổng hợp bốn kiểu dữ liệu cơ bản được sử dụng trong Chương 2 và xuyên suốt học phần.

| Kiểu dữ liệu | Tên đầy đủ | Bản chất lưu trữ | Ví dụ trong kỹ thuật Điện – Điện tử |
| :--- | :--- | :--- | :--- |
| `int` | Integer (Số nguyên) | Số nguyên không có phần thập phân | Giá trị đếm ADC (`0` đến `4095`), số lần lấy mẫu (`5`) |
| `float` | Floating-point (Số thực) | Số thực có dấu chấm thập phân | Điện áp (`3.3`), nhiệt độ (`25.6`), điện trở (`1000.0`) |
| `str` | String (Chuỗi ký tự) | Dãy ký tự đặt trong dấu nháy đơn `'...'` hoặc nháy kép `"..."` | Mã cảm biến (`"S01"`), tên đại lượng (`"Temperature"`) |
| `bool` | Boolean (Luận lý) | Chỉ nhận một trong hai giá trị `True` hoặc `False` | Cờ trạng thái cảm biến (`is_active = True`) |

Để kiểm tra kiểu dữ liệu hiện tại của một biến hoặc giá trị, ta dùng hàm dựng sẵn `type()`.

> **Lưu ý về kiểu `bool`:** Kiểu `bool` biểu diễn hai giá trị logic `True` và `False`. Việc tạo ra giá trị logic thông qua các phép so sánh và kết hợp điều kiện sẽ được trình bày chi tiết ở Chương 3.

#### Ví dụ 2.1: Khai báo biến lưu thông tin cảm biến và kiểm tra kiểu dữ liệu

**Yêu cầu:** Lưu mã cảm biến `"S01"`, tên đại lượng `"Temperature"`, giá trị nhiệt độ `25.6 °C` và hiển thị thông tin cùng kiểu dữ liệu của từng biến.

```python
sensor_id = "S01"
measurement_name = "Temperature"
temperature_c = 25.6

print("Sensor ID:", sensor_id)
print("Measurement:", measurement_name)
print("Temperature:", temperature_c, "C")
print(type(sensor_id), type(temperature_c))
```

**Kết quả thực thi:**

```text
Sensor ID: S01
Measurement: Temperature
Temperature: 25.6 C
<class 'str'> <class 'float'>
```

**Phân tích:** Mã cảm biến `"S01"` chứa chữ cái nên phải lưu bằng kiểu `str`; kể cả khi mã chỉ gồm chữ số có số `0` đứng đầu (như `"01"`), ta vẫn dùng `str` để bảo toàn ký tự định danh thay vì lưu bằng số nguyên.

---

## 2.5. Nhập dữ liệu từ bàn phím và chuyển đổi kiểu

### 2.5.1. Đặc tính của hàm `input()`

Hàm `input(chuoi_nhac)` tạm dừng chương trình, hiển thị chuỗi nhắc ra màn hình và chờ người dùng nhập dữ liệu rồi nhấn phím `Enter`.

Điểm quan trọng về bản chất: **giá trị trả về của `input()` luôn có kiểu chuỗi (`str`)**, ngay cả khi người dùng gõ chữ số `2500` hay `25.6`. Nếu ta đem trực tiếp chuỗi `"2500"` thực hiện phép chia `"/ 4095"`, Python sẽ báo lỗi `TypeError` vì không thể chia một chuỗi ký tự cho một số.

```python
adc_text = input("Enter ADC value: ")
print(type(adc_text))  # Luôn in ra <class 'str'>
```

### 2.5.2. Chuyển đổi kiểu dữ liệu (Type Casting)

Để tính toán trên dữ liệu nhập từ bàn phím, ta chuyển chuỗi sang kiểu số tương ứng bằng hai hàm `int()` và `float()`:

```python
adc_value = int(input("Enter ADC value: "))
temperature_c = float(input("Enter temperature (C): "))
```

Ngược lại, hàm `str()` chuyển một giá trị số thành chuỗi khi cần ghép nối văn bản.

**Giới hạn tại Chương 2:** Nếu người dùng nhập một chuỗi không biểu diễn đúng định dạng số (ví dụ nhập `"abc"` cho `int()` hoặc nhập `"2500.5"` cho `int()`), trình thông dịch sẽ dừng chương trình và báo lỗi `ValueError`. Việc chủ động kiểm tra và xử lý lỗi nhập liệu sẽ được học ở Chương 3 thông qua cấu trúc điều khiển và xử lý ngoại lệ `try-except`. Trong phạm vi Chương 2, sinh viên cần nhận biết rằng nhập dữ liệu không đúng định dạng có thể gây ra lỗi `ValueError`.

---

## 2.6. Phép toán số học và thứ tự ưu tiên

### 2.6.1. Hệ thống toán tử số học

Bảng 2.2 trình bày bảy toán tử số học cơ bản trong Python và ngữ cảnh ứng dụng kỹ thuật.

| Phép toán | Toán tử | Ví dụ biểu thức | Kết quả | Ứng dụng kỹ thuật |
| :--- | :-: | :--- | :-: | :--- |
| Cộng | `+` | `24.5 + 25.0` | `49.5` | Tính tổng các giá trị mẫu |
| Trừ | `-` | `24.9 - 23.8` | `1.1` | Tính độ biến thiên giữa hai lần đo |
| Nhân | `*` | `5.0 * 0.005` | `0.025` | Tính công suất điện $P = U \cdot I$ |
| Chia thực | `/` | `5 / 1000` | `0.005` | Tính dòng điện $I = U / R$ (luôn trả về `float`) |
| Chia lấy phần nguyên | `//` | `125 // 60` | `2` | Tách số phút nguyên từ tổng số giây |
| Chia lấy phần dư | `%` | `125 % 60` | `5` | Tính số giây dư còn lại |
| Lũy thừa | `**` | `2 ** 12 - 1` | `4095` | Tính giá trị đếm cực đại của ADC 12 bit |

### 2.6.2. Thứ tự ưu tiên phép toán và vai trò của dấu ngoặc

Khi một biểu thức chứa nhiều toán tử, Python tính theo thứ tự ưu tiên từ cao xuống thấp:

1. Biểu thức trong ngoặc tròn `()`
2. Lũy thừa `**`
3. Nhân, chia, chia nguyên, chia dư (`*`, `/`, `//`, `%`) — tính từ trái sang phải
4. Cộng, trừ (`+`, `-`) — tính từ trái sang phải

Việc thiếu dấu ngoặc là nguyên nhân phổ biến gây sai kết quả kỹ thuật mà chương trình không hề báo lỗi cú pháp. Xét phép tính trung bình năm mẫu nhiệt độ:
- Viết đúng: `(t1 + t2 + t3 + t4 + t5) / 5` → cộng đủ 5 mẫu rồi mới chia 5.
- Viết sai: `t1 + t2 + t3 + t4 + t5 / 5` → chỉ chia riêng `t5` cho 5 rồi cộng bốn mẫu còn lại.

---

## 2.7. Hiển thị kết quả và định dạng bằng `f-string`

### 2.7.1. Hàm `print()` và chuỗi định dạng `f-string`

Hàm `print()` xuất giá trị ra màn hình chuẩn. Khi cần kết hợp nhãn mô tả, giá trị biến và đơn vị đo trên cùng một dòng, ta sử dụng chuỗi định dạng **`f-string`** (*formatted string literal*) bằng cách đặt chữ `f` ngay trước dấu mở nháy và đặt biểu thức trong cặp ngoặc nhọn `{...}`:

```python
voltage = 2.014652
print(f"Voltage: {voltage:.3f} V")
```

### 2.7.2. Định dạng chữ số thập phân và căn chỉnh cột

Trong `f-string`, đặc tả định dạng đặt sau dấu hai chấm `:` trong cặp ngoặc nhọn `{biểu_thức:đặc_tả}` gồm hai nhóm tổng quát thường dùng trong báo cáo kỹ thuật:
- **Định dạng số thực (`:.nf`):** hiển thị số thực với đúng `n` chữ số sau dấu chấm thập phân (ví dụ `:.2f` cho nhiệt độ `°C`, `:.3f` cho điện áp `V`, `:.4f` cho dòng điện nhỏ `A`).
- **Căn chỉnh độ rộng cột (`:<w`, `:>w`, `:^w`):** căn lề trái (`<`), phải (`>`) hoặc giữa (`^`) trong khung rộng `w` ký tự để căn thẳng hàng khi in bảng nhiều cảm biến (ví dụ `:<8` căn lề trái trong khung 8 ký tự; có thể kết hợp như `{voltage:>8.3f}`).

**Phân biệt giá trị gốc và giá trị hiển thị:** Định dạng `:.2f` hay `:.3f` chỉ làm tròn chuỗi ký tự xuất ra màn hình, **không làm thay đổi giá trị dấu phẩy động gốc đang lưu trong biến**.

<p align="center"><img src="assets/ch01/fig01_02_chuyen_doi_adc_12bit_va_dinh_dang.png" alt="Chuyển đổi ADC 12-bit sang điện áp và phân biệt giá trị gốc với định dạng hiển thị" width="780"/></p>
<p align="center"><em>Hình 2.1: Ánh xạ mẫu chuẩn ADC 12 bit (V<sub>ref</sub> = 3.3 V) và sự khác biệt giữa giá trị lưu trong biến với kết quả định dạng hiển thị (tệp ảnh: <code>fig01_02_chuyen_doi_adc_12bit_va_dinh_dang.png</code>).</em></p>

### 2.7.3. So sánh các cách định dạng chuỗi trong `print()`

Bên cạnh `f-string`, trong mã nguồn Python thực tế còn xuất hiện hai cách định dạng chuỗi khác là phương thức `.format()` và toán tử `%` (gần với `printf()` trong ngôn ngữ C). Bảng 2.3 đối chiếu ba cách viết cho cùng một dòng xuất thông số cảm biến:

| Tiêu chí | `f-string` (Python 3.6+) | `.format()` (Python 3) | Toán tử `%` (kiểu C cũ) |
| :--- | :--- | :--- | :--- |
| **Cú pháp minh họa** | `print(f"S01 {adc1:<8} {voltage1:.3f} V")` | `print("S01 {:<8} {:.3f} V".format(adc1, voltage1))` | `print("S01 %-8d %.3f V" % (adc1, voltage1))` |
| **Tính dễ đọc** | Cao, tên biến nằm trực tiếp tại vị trí hiển thị. | Trung bình, phải đối chiếu thứ tự biến ở cuối lệnh. | Thấp, dễ nhầm kiểu (`%d`, `%f`) khi có nhiều biến. |
| **Nhúng biểu thức** | Cho phép tính trực tiếp trong `{}` (ví dụ `{voltage1 * 1000:.1f}`). | Không tính trực tiếp trong `{}`, phải tính ở đối số truyền vào. | Không tính trực tiếp trong chuỗi định dạng. |
| **Khuyến nghị sử dụng** | **Chuẩn ưu tiên** cho mọi chương trình Python hiện đại. | Dùng khi cần tái sử dụng một mẫu chuỗi (*template*) nhiều lần. | Không dùng cho mã mới; chỉ nhận biết để đọc mã cũ. |

> **Quy ước học phần:** Trong toàn bộ giáo trình và các bài thực hành, ta thống nhất sử dụng **`f-string`**. Hai cách `.format()` và `%` chỉ dừng ở mức **nhận biết** giúp người lập trình đọc hiểu mã nguồn kế thừa (đặc biệt với sinh viên đã quen `printf()` của ngôn ngữ C).

---

## 2.8. Các ví dụ ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 2.2: Chuyển đổi giá trị ADC 12 bit sang điện áp

**Bối cảnh kỹ thuật:** Bộ chuyển đổi tương tự – số (**ADC** — *Analog-to-Digital Converter*) 12 bit trên vi điều khiển có giá trị đếm từ `0` đến $2^{12} - 1 = 4095$ với điện áp tham chiếu $V_{\text{ref}} = 3.3\text{ V}$. Mô hình quy đổi xấp xỉ tuyến tính theo quy ước hai điểm cuối (`0 → 0 V`, `4095 → 3.3 V`):

$$V = \frac{\text{ADC}}{4095} \times 3.3$$

Đây là mô hình lý tưởng phục vụ học tập; khi phân tích ADC thực tế cần xét thêm đặc tính lượng tử hóa, sai số nguồn tham chiếu $V_{\text{ref}}$ và phi tuyến trên mạch đầu vào.

```python
adc_value = 3200
v_ref = 3.3
adc_max = 4095

voltage = adc_value / adc_max * v_ref
print(f"ADC value: {adc_value}")
print(f"Voltage: {voltage:.3f} V")
```

**Kết quả thực thi:**

```text
ADC value: 3200
Voltage: 2.579 V
```

**Phân tích kết quả và ý nghĩa kỹ thuật:**
- `adc_value` là dữ liệu đếm nguyên đầu vào; `voltage` là **dữ liệu dẫn xuất** tính ra từ `adc_value`, không phải một phép đo độc lập bằng đồng hồ đo điện áp.
- Khi `adc_value = 0`, điện áp tính ra là `0.000 V`; khi `adc_value = 4095`, điện áp đạt giá trị tham chiếu `3.300 V`.

### Ví dụ 2.3: Tính dòng điện và công suất trên điện trở theo định luật Ohm

**Yêu cầu:** Nhập điện áp $U$ (V) và điện trở $R$ ($\Omega$), tính dòng điện $I = U / R$ (hiển thị theo A và mA) và công suất tiêu tán $P = U \cdot I$ (W).

```python
voltage = float(input("Enter voltage (V): "))
resistance = float(input("Enter resistance (Ohm): "))

current = voltage / resistance
power = voltage * current

print(f"Current: {current:.4f} A")
print(f"Current: {current * 1000:.2f} mA")
print(f"Power: {power:.3f} W")
```

**Kết quả thử với `voltage = 5`, `resistance = 1000`:**

```text
Enter voltage (V): 5
Enter resistance (Ohm): 1000
Current: 0.0050 A
Current: 5.00 mA
Power: 0.025 W
```

**Phân tích:** Việc quy đổi sang mA (`current * 1000`) giúp kỹ sư đọc nhanh dòng tải nhỏ trong mạch điện tử. Trường hợp nhập `resistance = 0` sẽ gây lỗi chia cho không (`ZeroDivisionError`), sẽ được kiểm tra bằng cấu trúc điều kiện ở Chương 3 (Chương 3 sẽ giới thiệu điều kiện để kiểm tra miền giá trị và xử lý ngoại lệ để kiểm soát lỗi phát sinh khi chuyển kiểu hoặc tính toán).

### Ví dụ 2.4: Tính tổng và giá trị trung bình của năm phép đo nhiệt độ

**Yêu cầu:** Một cảm biến nhiệt độ ghi nhận năm mẫu liên tiếp: `24.5`, `25.0`, `25.5`, `26.0`, `24.0` (°C). Tính tổng các giá trị mẫu và nhiệt độ trung bình.

```python
t1 = 24.5
t2 = 25.0
t3 = 25.5
t4 = 26.0
t5 = 24.0

total = t1 + t2 + t3 + t4 + t5
average = total / 5

print(f"Sum of temperature readings: {total:.2f}")
print(f"Average temperature: {average:.2f} °C")
```

**Kết quả thực thi:**

```text
Sum of temperature readings: 125.00
Average temperature: 25.00 °C
```

**Phân tích:** Ở Chương 2, việc dùng năm biến rời `t1..t5` giúp ta nắm chắc cơ chế lưu trữ từng đại lượng (giá trị tổng `125.00` là tổng các giá trị mẫu để tính trung bình, không phải một đại lượng nhiệt độ vật lý độc lập). Khi số lượng mẫu tăng lên hàng trăm hoặc hàng nghìn lần đo, cách khai báo từng biến sẽ không còn phù hợp — đó là động lực trực tiếp dẫn sang cấu trúc danh sách (`list`) và vòng lặp ở các chương tiếp theo.

### Ví dụ 2.5: Trình bày bảng kết quả đo của ba cảm biến

**Yêu cầu:** Tính điện áp cho ba cảm biến `S01` (`ADC = 1000`), `S02` (`ADC = 2000`), `S03` (`ADC = 3000`) dùng ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$) và in thành bảng căn thẳng cột.

```python
adc1 = 1000
adc2 = 2000
adc3 = 3000
v_ref = 3.3
adc_max = 4095

voltage1 = adc1 / adc_max * v_ref
voltage2 = adc2 / adc_max * v_ref
voltage3 = adc3 / adc_max * v_ref

print("Sensor   ADC      Voltage")
print(f"S01     {adc1:<8} {voltage1:.3f} V")
print(f"S02     {adc2:<8} {voltage2:.3f} V")
print(f"S03     {adc3:<8} {voltage3:.3f} V")
```

**Kết quả thực thi:**

```text
Sensor   ADC      Voltage
S01     1000     0.806 V
S02     2000     1.612 V
S03     3000     2.418 V
```

---

## 2.9. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách nhận diện và khắc phục |
| :--- | :--- | :--- |
| `TypeError` khi cộng hoặc chia dữ liệu nhập | Quên chuyển kiểu chuỗi trả về từ `input()` sang `int` hoặc `float` | Bọc `int(input(...))` hoặc `float(input(...))` trước khi tính toán |
| `ValueError` khi chuyển kiểu | Nhập chữ (`"abc"`) hoặc số thập phân (`"2500.5"`) vào hàm `int()` | Phân biệt **lỗi kiểu dữ liệu** (không ép kiểu được) với **lỗi miền giá trị** (`-10`, `5000` vẫn là `int` nhưng ngoài dải `0–4095`). **Chuyển đổi được kiểu dữ liệu không đồng nghĩa với dữ liệu hợp lệ về mặt kỹ thuật** |
| Sai kết quả tính trung bình | Thiếu dấu ngoặc tròn quanh tổng tử số (`t1 + ... + t5 / 5`) | Luôn nhóm tử số bằng ngoặc `(t1 + t2 + t3 + t4 + t5) / 5` |
| `NameError` | Gõ sai chính tả hoặc sai chữ hoa/thường tên biến đã khai báo | Kiểm tra nhất quán tên biến theo quy ước *snake_case* |
| Thiếu đơn vị đo ở kết quả | Chỉ in con số trần (`2.015`) gây mơ hồ giữa V và mV, A và mA | Luôn gắn đơn vị rõ ràng trong `f-string` (`V`, `mV`, `A`, `mA`, `W`, `°C`) |
| Nhầm lẫn giữa làm tròn hiển thị và sửa biến | Nghĩ rằng `f"{v:.2f}"` làm thay đổi giá trị biến `v` | Nhớ rằng `f-string` chỉ định dạng chuỗi xuất; muốn đổi giá trị số mới dùng `round()` |

---

## 2.10. Tổng kết kiến thức và Liên kết kế thừa

- Một chương trình Python cơ bản thực hiện tuần tự qua bốn bước: **Nhập (`input`) → Ép kiểu (`int`/`float`) → Tính toán biểu thức → Xuất định dạng (`print` + `f-string`)**.
- Bốn kiểu dữ liệu nền tảng gồm `int`, `float`, `str`, `bool`; kiểm tra bằng `type()`.
- Thông số chuẩn dùng xuyên suốt học phần: **ADC 12 bit (`0–4095`), $V_{\text{ref}} = 3.3\text{ V}$, công thức lý tưởng $V = (\text{ADC} / 4095) \times 3.3$**.
- **Bảng kế thừa sang Chương 3 – Chương 4 và các buổi thực hành tiếp theo:**

| Nội dung đã hình thành ở Chương 2 | Hạn chế hiện tại | Giải pháp ở Chương 3 – Chương 4 |
| :--- | :--- | :--- |
| Chuyển đổi ADC 12 bit và tính công suất | Chưa chặn được `ADC < 0`, `ADC > 4095`, `R = 0` hay nhập chữ `"abc"` | Câu lệnh `if/elif/else` và xử lý ngoại lệ `try/except` (Chương 3) |
| Tính trung bình 5 mẫu và bảng 3 cảm biến bằng biến rời | Không mở rộng được khi có 100 hoặc 1.000 mẫu đo | Vòng lặp `for/while` (Chương 3) và danh sách `list` (Chương 4) |

---

## 2.11. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Trình bày sự khác nhau giữa dấu `=` trong toán học và dấu `=` trong câu lệnh gán của Python.
2. Giải thích vì sao câu lệnh `adc = input("ADC: ")` sau đó tính `adc / 4095` sẽ phát sinh lỗi.
3. Trong bốn kiểu `int`, `float`, `str`, `bool`, ta nên chọn kiểu nào để lưu: (a) mã cảm biến `"S04"`, (b) giá trị đếm ADC `2500`, (c) nhiệt độ `24.8 °C`, (d) trạng thái kích hoạt cảm biến?
4. Cho biến `voltage = 2.014652`. Sau khi chạy `print(f"{voltage:.2f} V")`, giá trị lưu trong biến `voltage` là `2.01` hay vẫn là `2.014652`? Giải thích.
5. Xét năm giá trị người dùng nhập cho đầu vào ADC 12 bit: `2500`, `abc`, `-10`, `5000`, `2500.5`. Phân loại từng trường hợp vào ba nhóm: *hợp lệ*, *lỗi kiểu dữ liệu*, *lỗi miền giá trị*.

---

## 2.12. Thực hành tương ứng – Buổi 01: Python cơ bản và các đại lượng kỹ thuật

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật, Phụ lục kiểm soát chất lượng và hồ sơ rà soát `c2 b1`.

### 2.12.1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (145 phút bài tập + 5 phút kiểm tra và nộp bài)
- **Liên kết lý thuyết:**
  - **Chương 1:** Kiến thức nền về môi trường lập trình (`VS Code`, `Google Colab`) và cơ chế thực thi tuần tự trong Python.
  - **Chương 2:** Kiến thức trực tiếp được vận dụng trong các bài tập (biến, kiểu dữ liệu, biểu thức số học, `input()`, `print()`, `f-string`).
- **Vị trí trong tiến trình 12 buổi:** Buổi mở đầu – hình thành năng lực biểu diễn, chuyển đổi và tính toán các đại lượng kỹ thuật cơ bản bằng chương trình Python tuần tự.
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

### 2.12.2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Khai báo biến, phân biệt kiểu dữ liệu (`int`, `float`, `str`, `bool`) và đặt tên biến rõ nghĩa cho các đại lượng đo lường.
2. Nhập dữ liệu từ bàn phím bằng `input()`, chuyển đổi kiểu dữ liệu bằng `int()`, `float()` và xuất kết quả định dạng chuẩn đơn vị bằng `f-string`.
3. Chuyển đổi giá trị `ADC` 12 bit sang điện áp ngõ ra cảm biến (`0 – 3.3 V`) và phân biệt rõ với điện áp nguồn cấp máy bơm (`12 V`).
4. Tính công suất điện tức thời `P = U × I` (`W`) và tỷ số dòng điện `K_I = I / I_rated` với dòng định mức giả định mô phỏng `1.5 A`.

### 2.12.3. Kiến thức cần chuẩn bị & Giới hạn buổi học
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| Biến, kiểu dữ liệu, biểu thức số học, nhập/xuất cơ bản (Chương 1–2) | Kiến thức nền lập trình C đã học trước đó (khái niệm biến, biểu thức tuần tự) | Cú pháp Python: `input()`, `int()`, `float()`, `print()`, `f-string`, phép toán `/`, `//`, `%`, `**` |

> **Giới hạn bắt buộc của Buổi 01:** Toàn bộ 5 bài tại lớp viết theo cấu trúc **tuần tự**; **không** yêu cầu dùng `if`, vòng lặp `for/while`, `list`, `dict`, `def` hay `try-except`.

### 2.12.4. Công cụ và dữ liệu sử dụng
- **Công cụ:** Python 3.x (`VS Code` hoặc `Google Colab`).
- **Dữ liệu:** Nhập trực tiếp từ bàn phím theo mô hình hệ thống 12 trạm giám sát độ ẩm đất và 12 máy bơm DC 12 V riêng.
- **Lưu ý kỹ thuật khóa chặt:**
  - Giá trị dòng định mức `1.5 A` chỉ là **thông số cấu hình giả định mô phỏng** phục vụ học tập, không phải thông số của một mẫu máy bơm thực tế cụ thể.
  - Không tính điện năng tiêu thụ (`Wh`) từ một mẫu đo tức thời nếu không biết thời gian máy bơm chạy thực tế.

### 2.12.5. Nội dung bài tập thực hành tại lớp (5 bài – 145 phút)

#### BT_TL_1.1 – Khai báo và hiển thị thông tin một trạm và máy bơm `[M1 – Nhận biết | 20 phút]`
- **Bối cảnh kỹ thuật:** Mỗi trạm trong mạng lưới gồm mã trạm, tọa độ đặt trạm và 1 máy bơm DC 12 V riêng có thông số cấu hình cố định.
- **Mục tiêu:** Nhập, lưu trữ đúng kiểu dữ liệu và xuất bảng thông tin cấu hình của 1 trạm kèm công suất định mức lý thuyết.
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, `print()`, `f-string (:.2f)`, phép nhân `*`.
- **Dữ liệu đầu vào:** Nhập từ bàn phím gồm `Station_ID` (`str`), `X_m` (`float`, `m`), `Y_m` (`float`, `m`), `Pump_ID` (`str`), `Pump_RatedVoltage_V` (`float`, `V`), `Pump_RatedCurrent_A` (`float`, `A`). Lưu ý `Station_ID` và `Pump_ID` là **dữ liệu định danh**, không phải dữ liệu dùng để tính toán.
- **Yêu cầu thực hiện:**
  1. Đọc 6 thông số đầu vào và chuyển đổi đúng kiểu dữ liệu.
  2. Tính công suất định mức lý thuyết `P_rated = Pump_RatedVoltage_V * Pump_RatedCurrent_A` (`W`).
  3. Hiển thị phiếu thông tin trạm đầy đủ đơn vị, làm tròn 2 chữ số thập phân.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `S01`, `(10, 10)`, `P01`, `12.0 V`, `1.5 A` → `18.00 W`.
  - *Trường hợp biên:* tọa độ biên `(40, 30)` (`S12`) hoặc dòng `0.0 A` → `0.00 W`.

<pre>
Nhập mã trạm: <b>S01</b>
Nhập tọa độ X (m): <b>10</b>
Nhập tọa độ Y (m): <b>10</b>
Nhập mã máy bơm: <b>P01</b>
Nhập điện áp định mức (V): <b>12.0</b>
Nhập dòng điện định mức (A): <b>1.5</b>
--- THÔNG TIN TRẠM S01 ---
Vị trí: (10.00 m, 10.00 m)
Máy bơm: P01 | Định mức: 12.00 V - 1.50 A
Công suất định mức lý thuyết: 18.00 W
</pre>

- **Câu hỏi nhận xét:** Vì sao `Station_ID` và `Pump_ID` phải lưu ở kiểu `str` thay vì `int`, còn `Pump_RatedCurrent_A` phải chuyển sang `float`?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 6 biến (2đ), chuyển kiểu chính xác (2đ), tính đúng `P_rated` (3đ), trình bày đúng đơn vị và định dạng `:.2f` (2đ), trả lời câu hỏi nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, `print()`, `f-string (:.2f)`, toán tử `*`

#### BT_TL_1.2 – Chuyển đổi giá trị ADC 12 bit sang điện áp ngõ ra cảm biến `[M2 – Thực hiện | 25 phút]`
- **Bối cảnh kỹ thuật:** Khối cảm biến độ ẩm đất xuất tín hiệu tương tự vào bộ ADC 12 bit (`0–4095`, `V_ref = 3.3 V`). Cần phân biệt rõ ba đại lượng khác bản chất, không dùng thay thế nhau: mã số `ADC_Value` (`0–4095`), điện áp tín hiệu cảm biến `Sensor_Output_V` (`0–3.3 V`) và điện áp nguồn cấp máy bơm `Pump_Voltage_V` (`0 V` hoặc xấp xỉ `12 V`).
- **Mục tiêu:** Áp dụng công thức quy đổi ADC 12 bit sang điện áp ngõ ra cảm biến bằng biểu thức số học Python.
- **Kiến thức và cú pháp sử dụng:** `input()`, `int()`, phép toán `/`, `*`, `f-string (:.4f)`.
- **Dữ liệu đầu vào:** `ADC_Value` (`int`, không đơn vị, khoảng hợp lệ `0 – 4095`).
- **Lưu ý về phạm vi kiến thức:** Trong bài tập này, giả sử giá trị ADC nhập vào đã nằm trong khoảng hợp lệ từ `0` đến `4095`. Sinh viên chưa cần viết chương trình kiểm tra miền giá trị vì cấu trúc điều kiện sẽ được học ở Buổi 02. Hãy tập trung vào chuyển đổi kiểu dữ liệu, áp dụng công thức và kiểm tra kết quả tính toán.
- **Yêu cầu thực hiện:**
  1. Khai báo hằng số `V_REF = 3.3` và `ADC_MAX = 4095`.
  2. Đọc `ADC_Value` từ bàn phím bằng `int(input(...))`.
  3. Tính `Sensor_Output_V = ADC_Value / ADC_MAX * V_REF` (đơn vị `V`) và in kết quả với 4 chữ số thập phân.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp biên dưới:* `ADC_Value = 0` → `0.0000 V`.
  - *Trường hợp bình thường:* `ADC_Value = 2048` → `1.6504 V`.
  - *Trường hợp biên trên:* `ADC_Value = 4095` → `3.3000 V`.

<pre>
Nhập giá trị ADC (0-4095): <b>2048</b>
ADC_Value = 2048 -> Sensor_Output_V = 1.6504 V
</pre>

- **Câu hỏi nhận xét:** Nếu dùng phép chia nguyên `//` thay cho phép chia thực `/` trong công thức `ADC_Value / 4095 * 3.3`, kết quả với `ADC_Value = 2048` sẽ sai như thế nào?
- **Bảng kiểm chất lượng thực hiện:** Khai báo hằng số rõ ràng (2đ), công thức đúng thứ tự ưu tiên (3đ), kiểm thử đủ 3 giá trị `0 / 2048 / 4095` (3đ), định dạng `:.4f` và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `int()`, hằng số `V_REF = 3.3`, `ADC_MAX = 4095`, toán tử `/`, `*`, `f-string (:.4f)`

#### BT_TL_1.3 – Tính công suất tức thời và tỷ số dòng điện của máy bơm DC `[M2 – Thực hiện | 30 phút]`
- **Bối cảnh kỹ thuật:** Khối giám sát điện đo điện áp `Pump_Voltage_V` (`V`) và dòng điện `Pump_Current_A` (`A`) ngay tại đầu vào máy bơm DC 12 V (sau khối đóng/ngắt công suất).
- **Mục tiêu:** Tính hai đại lượng dẫn xuất `P = U × I` (`W`) và `K_I = I / I_RATED_A` (với `I_RATED_A = 1.5 A` giả định mô phỏng).
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, phép nhân `*`, chia `/`, định dạng phần trăm `:.1%`.
- **Dữ liệu đầu vào:** `Pump_Voltage_V` (`float`, `V`, `>= 0`) và `Pump_Current_A` (`float`, `A`, `>= 0`). Giả sử điện áp và dòng điện đầu vào không âm, chưa yêu cầu kiểm tra điều kiện âm ở buổi này.
- **Yêu cầu thực hiện:**
  1. Gán hằng số `I_RATED_A = 1.5` (dòng định mức giả định trong mô hình, không phải thông số của một máy bơm thương mại cụ thể).
  2. Đọc `Pump_Voltage_V` và `Pump_Current_A` từ bàn phím.
  3. Tính `power_w = u * i` và `k_i = i / I_RATED_A`.
  4. In công suất (`W`, 2 chữ số thập phân) và tỷ số dòng điện (`K_I` và `%` định mức).

```python
I_RATED_A = 1.5
u = float(input("Enter pump voltage (V): "))
i = float(input("Enter pump current (A): "))
power_w = u * i
k_i = i / I_RATED_A
print(f"Power: {power_w:.2f} W")
print(f"Current ratio: {k_i:.2f} ({k_i:.1%})")
```

- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `U = 12.0 V`, `I = 1.50 A` → `P = 18.00 W`, `K_I = 1.00 (100.0%)`.
  - *Trường hợp biên (máy bơm tắt `OFF`):* `U = 0.0 V`, `I = 0.00 A` → `P = 0.00 W`, `K_I = 0.00 (0.0%)`.
  - *Trường hợp dòng cao:* `U = 11.8 V`, `I = 1.65 A` → `P = 19.47 W`, `K_I = 1.10 (110.0%)`.

<pre>
Nhập điện áp máy bơm (V): <b>11.8</b>
Nhập dòng điện máy bơm (A): <b>1.65</b>
Công suất tức thời P = 19.47 W
Tỷ số dòng điện K_I = 1.10 (110.0% định mức giả định 1.5 A)
</pre>

- **Câu hỏi nhận xét:** Vì sao giá trị `P = 19.47 W` chỉ là công suất tức thời tại thời điểm đo chứ không thể trực tiếp nhân với 1 giờ để kết luận điện năng tiêu thụ trong 1 giờ là `19.47 Wh`?
- **Bảng kiểm chất lượng thực hiện:** Đúng công thức `P` và `K_I` (4đ), kiểm thử đủ 3 trường hợp kể cả biên `0 V / 0 A` (3đ), định dạng đẹp đủ đơn vị (2đ), trả lời đúng câu hỏi nhận xét (1đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, hằng số `I_RATED_A = 1.5`, `f-string (:.2f, :.1%)`

#### BT_TL_1.4 – Tính nhiệt độ trung bình từ 5 mẫu đo liên tiếp `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Tại một trạm cảm biến, hệ thống ghi nhận 5 mẫu nhiệt độ môi trường liên tiếp (chu kỳ lấy mẫu 1 giờ/mẫu) để theo dõi mức nền nhiệt độ trong buổi sáng.
- **Mục tiêu:** Thực hành quản lý nhiều biến số đo cùng loại, tính tổng các giá trị mẫu và trung bình cộng bằng biểu thức có dấu ngoặc đúng thứ tự ưu tiên (không dùng vòng lặp hay `list`).
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, dấu ngoặc `(...)`, phép cộng `+`, chia `/`, `f-string (:.2f)`.
- **Dữ liệu đầu vào:** 5 giá trị `t1..t5` (`float`, đơn vị `°C`).
- **Yêu cầu thực hiện:**
  1. Đọc 5 giá trị nhiệt độ bằng 5 lệnh `input()` riêng biệt.
  2. Tính `tong = t1 + t2 + t3 + t4 + t5` và `trung_binh = tong / 5`.
  3. In tổng các giá trị mẫu (không gắn đơn vị `°C` như một đại lượng nhiệt độ độc lập) và nhiệt độ trung bình (2 chữ số thập phân, kèm đơn vị `°C`).
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường:* `26.2, 27.0, 28.4, 29.1, 28.8` → Tổng các giá trị mẫu: `139.50`, Nhiệt độ trung bình: `27.90 °C`.
  - *Trường hợp biên (5 mẫu giống nhau):* `25.0` × 5 → Tổng các giá trị mẫu: `125.00`, Nhiệt độ trung bình: `25.00 °C`.

<pre>
Mẫu 1 (°C): <b>26.2</b>
Mẫu 2 (°C): <b>27.0</b>
Mẫu 3 (°C): <b>28.4</b>
Mẫu 4 (°C): <b>29.1</b>
Mẫu 5 (°C): <b>28.8</b>
Tổng các giá trị mẫu: 139.50
Nhiệt độ trung bình: 27.90 °C
</pre>

- **Câu hỏi nhận xét:** Nếu viết `t1 + t2 + t3 + t4 + t5 / 5` (quên dấu ngoặc đơn) thì chương trình tính ra giá trị gì và vì sao sai?
- **Bảng kiểm chất lượng thực hiện:** Nhập đủ 5 biến (2đ), tính tổng và trung bình đúng thứ tự phép toán (4đ), kiểm thử 2 trường hợp (2đ), trình bày và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, dấu ngoặc `(...)`, toán tử `+`, `/`, `f-string (:.2f)`

#### BT_TL_1.5 – Xuất báo cáo tóm tắt một bản ghi đo hoàn chỉnh tại trạm `[M4 – Phân tích | 40 phút]`
- **Bối cảnh kỹ thuật:** Một bản ghi giám sát đầy đủ của trạm gồm 3 lớp thông tin: điều kiện môi trường (`Temperature_C`, `SoilMoisture_pct`), lệnh điều khiển (`Pump_Command`) và số đo điện (`Pump_Voltage_V`, `Pump_Current_A`).
- **Mục tiêu:** Kết hợp nhập nhiều kiểu dữ liệu, tính các đại lượng dẫn xuất và trình bày báo cáo kỹ thuật rõ ràng, chuẩn đơn vị.
- **Kiến thức và cú pháp sử dụng:** `input()`, `float()`, `print()`, `f-string` căn lề cột.
- **Dữ liệu đầu vào:** `Station_ID` (`str`), `Timestamp` (`str`), `Temperature_C` (`float`, `°C`), `SoilMoisture_pct` (`float`, `%`), `Pump_Command` (`str`, `ON/OFF`), `Pump_Voltage_V` (`float`, `V`), `Pump_Current_A` (`float`, `A`).
- **Giới hạn bài tập:** Sinh viên nhập các trường dữ liệu theo đúng định dạng đề bài cung cấp. Chương trình chỉ thực hiện lưu trữ, tính toán và trình bày thông tin; chưa yêu cầu kiểm tra tính nhất quán giữa `Pump_Command`, `Pump_Voltage_V` và `Pump_Current_A`. Nội dung kiểm tra điều kiện và phát hiện dữ liệu không nhất quán sẽ được thực hiện ở các buổi học sau.
- **Yêu cầu thực hiện:**
  1. Đọc 7 trường dữ liệu của một bản ghi đo.
  2. Tính `Power_W = Pump_Voltage_V * Pump_Current_A` và `K_I = Pump_Current_A / I_RATED_A` (hằng số giả định `I_RATED_A = 1.5 A`). Lưu ý đây là phiếu đo giản lược dùng cho thực hành nhập xuất; trường `Sample_ID` sẽ do hệ thống ghi dữ liệu tự tạo trong tệp CSV ở các buổi sau.
  3. Xuất báo cáo dạng phiếu đo căn thẳng cột, tách rõ 3 nhóm thông tin: Môi trường, Điều khiển và Giám sát điện.
- **Kết quả đầu ra & Kiểm thử:**
  - *Trường hợp bình thường (`ON`):* `S04`, `2026-01-01 12:00:00`, `31.8 °C`, `28.5%`, `ON`, `12.1 V`, `1.52 A` → `P = 18.39 W`, `K_I = 1.01`.
  - *Trường hợp biên (`OFF`):* `S01`, `2026-01-01 00:00:00`, `22.9 °C`, `36.0%`, `OFF`, `0.0 V`, `0.0 A` → `P = 0.00 W`, `K_I = 0.00`.

<pre>
========================================
BÁO CÁO GIÁM SÁT TRẠM S04
Thời điểm        : 2026-01-01 12:00:00
[Môi trường]     Nhiệt độ: 31.80 °C | Độ ẩm đất: 28.50 %
[Điều khiển]     Lệnh máy bơm: ON
[Giám sát điện]  U = 12.10 V | I = 1.52 A | P = 18.39 W | K_I = 1.01
========================================
</pre>

- **Câu hỏi nhận xét:** Nếu nhập `Pump_Command = ON` nhưng `Pump_Voltage_V = 0.0` và `Pump_Current_A = 0.0`, chương trình ở Buổi 01 có tự phát hiện được dấu hiệu bất thường không? Cần cấu trúc lệnh gì ở Buổi 02 để xử lý?
- **Bảng kiểm chất lượng thực hiện:** Đọc đúng 7 trường (2đ), tính đúng `P` và `K_I` (3đ), bố cục phiếu báo cáo tách rõ 3 lớp thông tin và đơn vị (3đ), kiểm thử `ON/OFF` và nhận xét (2đ).

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, `print()`, `f-string` căn lề cột

---

### 2.12.6. Bài tập về nhà (Tự nghiên cứu)

#### BT_VN_1.1 (Bài A – Củng cố (bắt buộc)) – Tính khoảng cách thẳng giữa hai trạm cảm biến
- **Mục tiêu:** Củng cố nhập số thực và tính toán công thức hình học Euclide trên lưới tọa độ 4 × 3.
- **Dữ liệu đầu vào:** Tọa độ `(x1, y1)` và `(x2, y2)` (`float`, `m`).
- **Yêu cầu & Kiểm thử:** Tính `d = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5` làm tròn 2 chữ số thập phân. Kiểm thử với `S01 (10, 10)` và `S06 (20, 20)` → `14.14 m`; trường hợp biên hai trạm trùng nhau `(10, 10)` và `(10, 10)` → `0.00 m`.
- **Câu hỏi nhận xét:** Khoảng cách tính được đại diện cho khoảng cách đường thẳng; trong thực tế đi dây cáp dọc theo luống cây thì chiều dài dây có nhỏ hơn giá trị này được không?

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, toán tử `** 0.5` hoặc `math.sqrt()`, `f-string (:.2f)`

#### BT_VN_1.2 (Bài B – Mở rộng (khuyến khích)) – Tính điện năng tiêu thụ khi biết rõ thời gian máy bơm chạy
- **Mục tiêu:** Phân biệt chính xác giữa công suất tức thời (`W`) và điện năng tiêu thụ (`Wh`).
- **Dữ liệu đầu vào:** `U` (`V`), `I` (`A`), và **thời gian máy bơm thực sự chạy** `t_phut` (`phút`).
- **Yêu cầu & Kiểm thử:** Tính `P = U * I` (`W`), đổi `t_gio = t_phut / 60`, tính `E = P * t_gio` (`Wh`). Kiểm thử với `12.0 V, 1.5 A, 20 phút` → `P = 18.00 W, E = 6.00 Wh`; biên `t_phut = 0` → `E = 0.00 Wh`.
- **Câu hỏi nhận xét:** Vì sao đề bài phải cung cấp thêm `t_phut` thay vì mặc định máy bơm chạy đủ 60 phút mỗi khi bản ghi theo giờ báo `ON`?

> **Hàm / cú pháp gợi ý:** `input()`, `float()`, toán tử `*`, `/`, `f-string (:.2f)`

#### BT_VN_1.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 02) – Làm quen biểu thức logic so sánh ngưỡng độ ẩm đất
- **Mục tiêu:** Nhận diện kiểu `bool` và hai ngưỡng `30% / 40%` trước khi học chính thức `if – elif – else` ở Buổi 02.
- **Yêu cầu & Kiểm thử:** Chạy **mã có sẵn** dưới đây với 3 giá trị `28.0`, `35.0`, `42.0` và giải thích ý nghĩa kết quả `True / False` (chưa yêu cầu tự xây dựng cấu trúc `if`):

```python
soil_moisture = float(input("Nhập độ ẩm đất (%): "))
need_pump_on = soil_moisture <= 30.0
need_pump_off = soil_moisture >= 40.0
print("Đạt ngưỡng bật (<= 30%):", need_pump_on)
print("Đạt ngưỡng tắt (>= 40%):", need_pump_off)
```

- **Câu hỏi nhận xét:** Khi nhập `35.0`, cả hai biểu thức đều trả về `False` — khi đó chỉ nhìn giá trị `35.0` mà không biết trạng thái trước đó thì có quyết định được lệnh `ON` hay `OFF` không?

> **Hàm / cú pháp gợi ý:** `float()`, `bool`, toán tử so sánh `<=`, `>=`

---

### 2.12.7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá Buổi 01
- **Năng lực kỹ thuật đạt được (SK01, SK03):** Phân biệt được dữ liệu cấu hình và dữ liệu đo; chuyển đổi đúng ADC 12 bit sang `Sensor_Output_V`; tính đúng `P` và `K_I` có đơn vị chuẩn.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 01 (thang 10 điểm):**
  - Hiểu đúng yêu cầu và xác định đúng kiểu dữ liệu, đơn vị: `1.5 đ`
  - Sử dụng đúng cú pháp Python tuần tự (`input`, ép kiểu, `f-string`): `2.5 đ`
  - Công thức và thứ tự ưu tiên phép toán chính xác: `3.0 đ`
  - Kiểm thử đủ trường hợp bình thường và trường hợp biên: `1.5 đ`
  - Trình bày mã rõ ràng và trả lời câu hỏi nhận xét: `1.5 đ`
- **Phân hóa mức độ:** *Cơ bản* (đúng BT_TL_1.1–BT_TL_1.4) | *Khá* (hoàn thành đủ BT_TL_1.5 và kiểm thử biên) | *Tốt* (trả lời chặt chẽ các câu hỏi nhận xét kỹ thuật) | *Mở rộng* (hoàn thành đầy đủ BT_VN_1.1–BT_VN_1.3).
- **Định hướng Project cuối kỳ:** Xem trước Rubric đánh giá Project cuối kỳ (công bố từ đầu học phần trong `README.md`) để chủ động lập kế hoạch học tập xuyên suốt 12 buổi.

---

## 2.13. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
3. STMicroelectronics, *RM0090 Reference Manual: STM32F405/415, STM32F407/417, STM32F427/437 and STM32F429/439 advanced Arm®-based 32-bit MCUs* (Mục 13: Analog-to-digital converter — chuẩn tham chiếu ADC 12 bit).
