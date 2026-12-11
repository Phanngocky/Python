# CHƯƠNG 2: BIẾN, KIỂU DỮ LIỆU, BIỂU THỨC VÀ NHẬP/XUẤT DỮ LIỆU

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 01 ([`Buoi_01`](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md))  
> **Ngữ cảnh xuyên suốt:** Nhập dữ liệu đo từ bàn phím, tính toán điện áp – dòng điện – công suất theo định luật Ohm, quy đổi cảm biến `LM35` (`10 mV/°C`) và chuyển đổi `ADC` 12 bit ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$).

---

## 2.1. Giới thiệu chương

Mọi chương trình xử lý dữ liệu kỹ thuật đều vận hành theo chu trình cơ bản: **tiếp nhận dữ liệu đầu vào → lưu trữ trong biến theo đúng kiểu dữ liệu → thực hiện biểu thức tính toán → định dạng và hiển thị kết quả kèm đơn vị đo**. Chương 2 cung cấp đầy đủ nền tảng này để sinh viên tự viết các chương trình tính toán đại lượng điện tử chính xác ngay từ Buổi 01.

## 2.2. Mục tiêu học tập

Sau khi hoàn thành Chương 2, sinh viên có khả năng:
1. Khai báo và đặt tên biến đúng quy tắc; phân biệt bốn kiểu dữ liệu cơ bản `int`, `float`, `str`, `bool`.
2. Sử dụng đúng `input()` kết hợp chuyển đổi kiểu `int()`, `float()` và giải thích vì sao `input()` luôn trả về chuỗi.
3. Vận dụng đầy đủ 7 toán tử số học (`+`, `-`, `*`, `/`, `//`, `%`, `**`) và thứ tự ưu tiên dấu ngoặc trong công thức kỹ thuật.
4. Định dạng kết quả kèm đơn vị bằng `f-string` (`:.2f`, `:.3f`) mà không làm thay đổi giá trị gốc trong biến.
5. Áp dụng chính xác công thức quy đổi `ADC` $N$ bit ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$) và nêu rõ giả thiết cảm biến (ví dụ `LM35`: $10\text{ mV/°C}$).

## 2.3. Kiến thức tiên quyết và quy ước toán học

- **Kiến thức tiên quyết:** Cài đặt và chạy chương trình Python cơ bản (Chương 1).
- **Quy ước ADC thống nhất toàn giáo trình:** Với ADC $N$ bit (mặc định $N = 12$, mã nguyên `0` đến $2^N - 1 = 4095$) và $V_{\text{ref}} = 3{,}3\text{ V}$, công thức quy đổi toàn thang mã là $V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$. Với cảm biến nhiệt độ `LM35`, hệ số $10\text{ mV/°C}$ là **giả thiết riêng của dòng cảm biến LM35**, không áp dụng chung cho mọi cảm biến nhiệt độ.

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

Mỗi giá trị trong Python đều thuộc một kiểu dữ liệu xác định. Kiểu dữ liệu quyết định những phép toán nào có thể thực hiện trên giá trị đó. Bảng 2.2 tổng hợp bốn kiểu dữ liệu cơ bản dùng trong Chương 1.

| Kiểu dữ liệu | Tên đầy đủ | Bản chất lưu trữ | Ví dụ trong kỹ thuật Điện – Điện tử |
| :--- | :--- | :--- | :--- |
| `int` | Integer (Số nguyên) | Số nguyên không có phần thập phân | Giá trị đếm ADC (`0` đến `4095`), số lần lấy mẫu (`5`) |
| `float` | Floating-point (Số thực) | Số thực có dấu chấm thập phân | Điện áp (`3.3`), nhiệt độ (`25.6`), điện trở (`1000.0`) |
| `str` | String (Chuỗi ký tự) | Dãy ký tự đặt trong dấu nháy đơn `'...'` hoặc nháy kép `"..."` | Mã cảm biến (`"S01"`), tên đại lượng (`"Temperature"`) |
| `bool` | Boolean (Luận lý) | Chỉ nhận một trong hai giá trị `True` hoặc `False` | Cờ trạng thái cảm biến (`is_active = True`) |

Để kiểm tra kiểu dữ liệu hiện tại của một biến hoặc giá trị, ta dùng hàm dựng sẵn `type()`.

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

**Giới hạn tại Chương 2:** Nếu người dùng nhập một chuỗi không biểu diễn đúng định dạng số (ví dụ nhập `"abc"` cho `int()` hoặc nhập `"2500.5"` cho `int()`), trình thông dịch sẽ dừng chương trình và báo lỗi `ValueError`. Việc chủ động kiểm tra và xử lý lỗi nhập liệu sẽ được học chính thức ở Chương 2.

---

## 2.6. Phép toán số học và thứ tự ưu tiên

### 2.6.1. Hệ thống toán tử số học

Bảng 2.3 trình bày bảy toán tử số học cơ bản trong Python và ngữ cảnh ứng dụng kỹ thuật.

| Phép toán | Toán tử | Ví dụ biểu thức | Kết quả | Ứng dụng kỹ thuật |
| :--- | :-: | :--- | :-: | :--- |
| Cộng | `+` | `24.5 + 25.0` | `49.5` | Tính tổng nhiều lần đo |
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
<p align="center"><em>Hình 2.1: Ánh xạ mẫu chuẩn ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$) và sự khác biệt giữa giá trị lưu trong biến với kết quả định dạng hiển thị.</em></p>

### 2.7.3. So sánh các cách định dạng chuỗi trong `print()`

Bên cạnh `f-string`, trong mã nguồn Python thực tế còn xuất hiện hai cách định dạng chuỗi khác là phương thức `.format()` và toán tử `%` (gần với `printf()` trong ngôn ngữ C). Bảng dưới đây đối chiếu ba cách viết cho cùng một dòng xuất thông số cảm biến:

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

**Bối cảnh kỹ thuật:** Bộ chuyển đổi tương tự – số (**ADC** — *Analog-to-Digital Converter*) 12 bit trên vi điều khiển có giá trị đếm từ `0` đến $2^{12} - 1 = 4095$ với điện áp tham chiếu $V_{\text{ref}} = 3.3\text{ V}$. Mô hình quy đổi xấp xỉ tuyến tính theo quy ước hai điểm cuối (`0 → 0 V`, `4095 → 3.3 V`, chưa xét sai số lượng tử, sai số điện áp tham chiếu và phi tuyến của bộ ADC thực tế):

$$V = \frac{ADC}{4095} \times 3.3$$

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
- Công thức trên là mô hình lý tưởng, chưa xét đến sai số tuyến tính của bộ ADC, sai số nguồn tham chiếu $V_{\text{ref}}$ và suy hao trên mạch đầu vào.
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

**Phân tích:** Việc quy đổi sang mA (`current * 1000`) giúp kỹ sư đọc nhanh dòng tải nhỏ trong mạch điện tử. Trường hợp nhập `resistance = 0` sẽ gây lỗi chia cho không (`ZeroDivisionError`), sẽ được kiểm tra bằng cấu trúc điều kiện ở Chương 2.

### Ví dụ 2.4: Tính tổng và giá trị trung bình của năm phép đo nhiệt độ

**Yêu cầu:** Một cảm biến nhiệt độ ghi nhận năm mẫu liên tiếp: `24.5`, `25.0`, `25.5`, `26.0`, `24.0` (°C). Tính tổng và nhiệt độ trung bình.

```python
t1 = 24.5
t2 = 25.0
t3 = 25.5
t4 = 26.0
t5 = 24.0

total = t1 + t2 + t3 + t4 + t5
average = total / 5

print(f"Total: {total:.2f} C")
print(f"Average temperature: {average:.2f} C")
```

**Kết quả thực thi:**

```text
Total: 125.00 C
Average temperature: 25.00 C
```

**Phân tích:** Ở Chương 2, việc dùng năm biến rời `t1..t5` giúp ta nắm chắc cơ chế lưu trữ từng đại lượng. Khi số lượng mẫu tăng lên hàng trăm hoặc hàng nghìn lần đo, cách khai báo từng biến sẽ không còn phù hợp — đó là động lực trực tiếp dẫn sang cấu trúc danh sách (`list`) và vòng lặp ở các chương tiếp theo.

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
| `ValueError` khi chuyển kiểu | Nhập chữ (`"abc"`) hoặc số thập phân (`"2500.5"`) vào hàm `int()` | Phân biệt **lỗi kiểu dữ liệu** (không ép kiểu được) với **lỗi miền giá trị** (`-10`, `5000` vẫn là `int` nhưng ngoài dải `0–4095`) |
| Sai kết quả tính trung bình | Thiếu dấu ngoặc tròn quanh tổng tử số (`t1 + ... + t5 / 5`) | Luôn nhóm tử số bằng ngoặc `(t1 + t2 + t3 + t4 + t5) / 5` |
| `NameError` | Gõ sai chính tả hoặc sai chữ hoa/thường tên biến đã khai báo | Kiểm tra nhất quán tên biến theo quy ước *snake_case* |
| Thiếu đơn vị đo ở kết quả | Chỉ in con số trần (`2.015`) gây mơ hồ giữa V và mV, A và mA | Luôn gắn đơn vị rõ ràng trong `f-string` (`V`, `mV`, `A`, `mA`, `W`, `C`) |
| Nhầm lẫn giữa làm tròn hiển thị và sửa biến | Nghĩ rằng `f"{v:.2f}"` làm thay đổi giá trị biến `v` | Nhớ rằng `f-string` chỉ định dạng chuỗi xuất; muốn đổi giá trị số mới dùng `round()` |

---

## 2.10. Tổng kết kiến thức và Liên kết kế thừa

- Một chương trình Python cơ bản thực hiện tuần tự qua bốn bước: **Nhập (`input`) → Ép kiểu (`int`/`float`) → Tính toán biểu thức → Xuất định dạng (`print` + `f-string`)**.
- Bốn kiểu dữ liệu nền tảng gồm `int`, `float`, `str`, `bool`; kiểm tra bằng `type()`.
- Thông số chuẩn dùng xuyên suốt học phần: **ADC 12 bit (`0–4095`), $V_{\text{ref}} = 3.3\text{ V}$, công thức lý tưởng $V = (ADC / 4095) \times 3.3$**.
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

## 2.12. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 2 được biên soạn tại [**Buổi 01 – Python cơ bản và các đại lượng kỹ thuật**](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md):

- **Thực hành tại lớp:** `BT_TL_1.1` → `BT_TL_1.5` (khai báo trạm & máy bơm, quy đổi ADC 12 bit sang `Sensor_Output_V`, tính công suất tức thời `P = U × I` & tỷ số dòng `K_I`, trung bình 5 mẫu nhiệt độ và phiếu báo cáo đo).
- **Bài tập về nhà:** `BT_VN_1.1` (Củng cố – khoảng cách Euclide), `BT_VN_1.2` (Mở rộng – điện năng `Wh` khi biết thời gian chạy thực tế), `BT_VN_1.3` (Cầu nối – làm quen biểu thức so sánh ngưỡng `30% / 40%` cho Chương 3).

---

## 2.13. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
3. STMicroelectronics, *RM0090 Reference Manual: STM32F405/415, STM32F407/417, STM32F427/437 and STM32F429/439 advanced Arm®-based 32-bit MCUs* (Mục 13: Analog-to-digital converter — chuẩn tham chiếu ADC 12 bit).
