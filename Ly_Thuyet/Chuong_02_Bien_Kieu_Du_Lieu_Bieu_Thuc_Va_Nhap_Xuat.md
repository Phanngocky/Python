# CHƯƠNG 2: BIẾN, KIỂU DỮ LIỆU, BIỂU THỨC VÀ NHẬP/XUẤT DỮ LIỆU

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 01 ([`Buoi_01`](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md))  
> **Ngữ cảnh xuyên suốt:** Nhập dữ liệu đo từ bàn phím, chuyển đổi mã `ADC` 12 bit sang điện áp ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$), tính toán điện áp – dòng điện – công suất theo định luật Ohm và thống kê cơ bản một số phép đo nhiệt độ mô phỏng.  
> **Phạm vi chương:** Tập trung vào biến, 4 kiểu dữ liệu cơ bản, `input()`, chuyển đổi kiểu, toán tử số học và định dạng kết quả bằng `print()`/`f-string`. Các cấu trúc điều kiện (`if-elif-else`), vòng lặp (`for`, `while`, `break`, `continue`) và xử lý ngoại lệ (`try-except`) **không** thuộc phạm vi phải học ở chương này mà được trình bày chính thức tại **Chương 3**.

---

## 2.1. Giới thiệu chương

Mọi chương trình xử lý dữ liệu kỹ thuật tuần tự đều vận hành theo chu trình cơ bản bốn bước thể hiện ở Hình 2.1: **tiếp nhận dữ liệu đầu vào → chuyển đổi kiểu và lưu trữ trong biến → thực hiện biểu thức tính toán → định dạng và hiển thị kết quả kèm đơn vị đo**.

<p align="center"><img src="assets/ch02/fig02_01_luong_xu_ly_du_lieu_cam_bien.png" alt="Luồng xử lý dữ liệu đo lường cơ bản 4 bước trong Python" width="780"/></p>
<p align="center"><em>Hình 2.1: Luồng xử lý dữ liệu đo lường cơ bản bốn bước (Nhập dữ liệu → Chuyển đổi kiểu → Tính toán → Hiển thị kết quả kèm đơn vị) ở Chương 2.</em></p>

Từ Hình 2.1, luồng xử lý dữ liệu đo lường cơ bản ở Chương 2 gồm bốn bước tuần tự:
1. **Nhập dữ liệu:** Tiếp nhận giá trị đo từ bàn phím bằng `input()` dưới dạng chuỗi (`str`).
2. **Chuyển đổi kiểu:** Ép chuỗi sang `int` hoặc `float` để phục vụ tính toán số học.
3. **Tính toán:** Áp dụng công thức kỹ thuật và lưu kết quả trung gian đầy đủ trong biến.
4. **Hiển thị kết quả:** Định dạng đầu ra rõ ràng kèm đơn vị đo bằng `f-string`.

Chương 2 trang bị các kiến thức nền tảng để sinh viên xây dựng chương trình tính toán các đại lượng kỹ thuật: khai báo biến, lựa chọn kiểu dữ liệu, tiếp nhận dữ liệu từ bàn phím, thực hiện biểu thức và trình bày kết quả. Việc kiểm tra miền dữ liệu, xử lý các trường hợp đầu vào không hợp lệ và tổ chức xử lý nhiều phép đo sẽ được phát triển ở các chương tiếp theo.

---

## 2.2. Mục tiêu học tập

Sau khi hoàn thành Chương 2, sinh viên có khả năng:

1. Khai báo, gán và cập nhật giá trị biến; đặt tên biến theo quy ước kỹ thuật; lựa chọn đúng kiểu `int`, `float`, `str`, `bool` cho dữ liệu đo và thông tin cảm biến.
2. Sử dụng `input()` để tiếp nhận dữ liệu từ bàn phím; giải thích được kiểu dữ liệu trả về của `input()` và chuyển đổi dữ liệu bằng `int()`, `float()`, `str()` khi cần thiết.
3. Xây dựng biểu thức số học sử dụng các toán tử `+`, `-`, `*`, `/`, `//`, `%`, `**`; vận dụng đúng thứ tự ưu tiên và dấu ngoặc trong công thức kỹ thuật.
4. Sử dụng `print()` và `f-string` để trình bày kết quả tính toán có nhãn, chữ số thập phân và đơn vị đo phù hợp, phân biệt được giá trị lưu trong biến với giá trị hiển thị.
5. Viết chương trình tính toán tuần tự một số đại lượng cơ bản trong Điện – Điện tử, gồm điện áp từ mã ADC, dòng điện, công suất và giá trị trung bình của một số phép đo cho trước.

---

## 2.3. Kiến thức tiên quyết và quy ước kỹ thuật

- **Kiến thức tiên quyết:** Cài đặt và chạy chương trình Python `3.11+` cơ bản (Chương 1).
- **Quy ước ADC thống nhất toàn giáo trình:** Với ADC $N$ bit (mặc định $N = 12$, mã nguyên từ `0` đến $2^N - 1 = 4095$) và $V_{\text{ref}} = 3{,}3\text{ V}$:

$$V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$$

  Trong học phần này, công thức trên được sử dụng như **mô hình quy đổi lý tưởng theo hai điểm cuối của ADC**: mã `0` tương ứng `0 V` và mã cực đại $2^N - 1$ tương ứng $V_{\text{ref}}$. Khi làm việc với dữ liệu đo thực tế, cần căn cứ vào đặc tính truyền đạt, cách định nghĩa LSB, điện áp tham chiếu và thông số sai số trong tài liệu kỹ thuật của thiết bị.

- **Quy ước tên biến, ký hiệu vật lý và đơn vị đo:**
  - Tên biến Python trong mã ví dụ dùng kiểu **`snake_case`** (chữ thường nối bằng `_`, gắn hậu tố đơn vị khi cần).
  - Tên cột trong bộ dữ liệu CSV của hệ thống 12 trạm (`ADC_Value`, `Sensor_Output_V`, `Pump_Voltage_V`, `Pump_Current_A`...) giữ đúng theo *Từ điển dữ liệu chuẩn* (*Data Dictionary*).
  - Ký hiệu vật lý trong công thức giải thích dùng $U, I, P, R, V_{\text{ref}}$.

**Bảng 2.1: Quy ước đại lượng, đơn vị và tên biến gợi ý trong Chương 2**

| Đại lượng | Ký hiệu / Đơn vị | Tên biến gợi ý |
| :--- | :---: | :--- |
| Mã ADC 12 bit | Không có đơn vị (`0–4095`) | `adc_value` |
| Điện áp tham chiếu | `V` | `v_ref` |
| Điện áp | `V` (hoặc `mV`) | `voltage_v` |
| Dòng điện | `A` (hoặc `mA`) | `current_a` |
| Điện trở | `Ω` (hoặc `Ohm`) | `resistance_ohm` |
| Công suất tức thời | `W` | `power_w` |
| Nhiệt độ | `°C` | `temperature_c` |

---

## 2.4. Biến và các kiểu dữ liệu cơ bản

### 2.4.1. Biến, phép gán và quy tắc đặt tên

**Biến** (*variable*) là tên định danh dùng để tham chiếu đến một giá trị đang lưu trong bộ nhớ. Phép gán sử dụng dấu `=` theo cú pháp:

```python
ten_bien = gia_tri
```

Trong đó, dấu `=` mang nghĩa *gán giá trị bên phải cho tên biến bên trái*, không phải phép so sánh bằng trong toán học. Khi gán lại giá trị mới cho cùng tên biến, tên biến sẽ tham chiếu đến giá trị mới đó:

```python
voltage_v = 3.3   # Lệnh 1: gán giá trị 3.3 cho tên voltage_v
voltage_v = 2.5   # Lệnh 2: cập nhật tên voltage_v tham chiếu tới giá trị mới 2.5
print(voltage_v)  # Kết quả hiển thị: 2.5
```

**Quy tắc đặt tên biến hợp lệ trong Python:** chỉ chứa chữ cái (`a–z`, `A–Z`), chữ số (`0–9`) và dấu gạch dưới (`_`); không bắt đầu bằng chữ số; phân biệt chữ hoa với chữ thường; không trùng từ khóa của Python (`if`, `for`, `class`, `import`, `True`, `False`, `None`...).

**Bảng 2.2: Minh họa tên biến hợp lệ và không hợp lệ**

| Tên biến | Hợp lệ? | Giải thích |
| :--- | :---: | :--- |
| `adc_value` | Có | Đúng quy tắc và chuẩn *snake_case* |
| `sensor_1` | Có | Chữ số không đứng ở vị trí đầu |
| `1_sensor` | Không | Bắt đầu bằng chữ số |
| `sensor-id` | Không | Chứa dấu gạch ngang `-` (bị hiểu là phép trừ) |
| `Voltage` | Có | Hợp lệ; phân biệt chữ hoa/thường với `voltage` |
| `class` | Không | Trùng từ khóa dành riêng của Python |

### 2.4.2. Bốn kiểu dữ liệu cơ bản và hàm `type()`

Mỗi giá trị trong Python đều thuộc một kiểu dữ liệu xác định, quyết định các phép toán hợp lệ trên giá trị đó. Bảng 2.3 tổng hợp bốn kiểu dữ liệu cơ bản được sử dụng trong Chương 2 và xuyên suốt học phần.

| Kiểu dữ liệu | Tên đầy đủ | Bản chất lưu trữ | Ví dụ trong kỹ thuật Điện – Điện tử |
| :--- | :--- | :--- | :--- |
| `int` | Integer (Số nguyên) | Số nguyên không có phần thập phân | Giá trị đếm ADC (`0` đến `4095`), số lần lấy mẫu (`5`) |
| `float` | Floating-point (Số thực) | Số thực có dấu chấm thập phân | Điện áp (`3.3`), nhiệt độ (`25.6`), điện trở (`1000.0`) |
| `str` | String (Chuỗi ký tự) | Dãy ký tự đặt trong `'...'` hoặc `"..."` | Mã cảm biến (`"S01"`, `"01"`), tên đại lượng (`"Temperature"`) |
| `bool` | Boolean (Luận lý) | Chỉ nhận một trong hai giá trị `True` hoặc `False` | Trạng thái hoạt động (`sensor_active = True`, `pump_command = False`) |

Để kiểm tra kiểu dữ liệu của một biến hoặc giá trị, ta dùng hàm dựng sẵn `type()`. Ví dụ nhận biết kiểu `bool` biểu diễn trạng thái đúng/sai (các toán tử logic `and`, `or`, `not` sẽ học sâu ở Chương 3):

```python
sensor_active = True
pump_command = False
print(type(sensor_active))
print(type(pump_command))
```

```text
<class 'bool'>
<class 'bool'>
```

#### Ví dụ 2.1: Khai báo biến đủ bốn kiểu dữ liệu và kiểm tra bằng `type()`

**Yêu cầu:** Lưu thông tin một trạm cảm biến gồm mã trạm `"S01"`, giá trị đếm ADC `2500`, nhiệt độ `25.6 °C`, trạng thái hoạt động `True` và in giá trị kèm kiểu dữ liệu.

```python
sensor_id = "S01"
adc_value = 2500
temperature_c = 25.6
sensor_active = True

print("Sensor ID:", sensor_id, "|", type(sensor_id))
print("ADC Value:", adc_value, "|", type(adc_value))
print("Temperature:", temperature_c, "°C |", type(temperature_c))
print("Active:", sensor_active, "|", type(sensor_active))
```

**Kết quả thực thi:**

```text
Sensor ID: S01 | <class 'str'>
ADC Value: 2500 | <class 'int'>
Temperature: 25.6 °C | <class 'float'>
Active: True | <class 'bool'>
```

**Phân tích:** Mã định danh như `"S01"` hay `"01"` phải lưu ở kiểu `str` chứ không lưu bằng `int`, vì đây là nhãn nhận diện chứ không phải đại lượng để cộng/trừ, đồng thời kiểu `str` bảo toàn được chữ số `0` đứng đầu.

---

## 2.5. Nhập dữ liệu từ bàn phím và chuyển đổi kiểu

### 2.5.1. Đặc tính của hàm `input()`

Hàm `input(chuoi_nhac)` tạm dừng chương trình, hiển thị chuỗi nhắc ra màn hình và chờ người dùng nhập dữ liệu rồi nhấn `Enter`.

Điểm cốt lõi cần nắm chắc: **giá trị trả về của `input()` luôn có kiểu chuỗi (`str`)**, ngay cả khi người dùng gõ `2500` hay `25.6`. Nếu dùng trực tiếp chuỗi `"2500"` để thực hiện phép chia `/ 4095`, Python sẽ phát sinh lỗi `TypeError`.

### 2.5.2. Chuyển đổi kiểu dữ liệu (`int()`, `float()`, `str()`)

Để thực hiện tính toán trên dữ liệu nhập từ bàn phím, ta chuyển chuỗi sang số bằng `int()` hoặc `float()`, và dùng `str()` khi cần chuyển số sang chuỗi:

```python
raw_adc = input("Nhập giá trị ADC: ")
print(type(raw_adc))        # Bước 1: luôn là <class 'str'>

adc_value = int(raw_adc)
print(type(adc_value))      # Bước 2: đã chuyển sang <class 'int'>
```

**Bảng 2.4: Phân biệt kết quả chuyển đổi kiểu giữa `int()` và `float()`**

| Dữ liệu nhập | Lệnh chuyển kiểu | Kết quả | Giải thích |
| :--- | :--- | :---: | :--- |
| `"2500"` | `int("2500")` | `2500` | Chuỗi biểu diễn số nguyên hợp lệ |
| `"25.6"` | `float("25.6")` | `25.6` | Chuỗi biểu diễn số thực hợp lệ |
| `"abc"` | `int("abc")` | `ValueError` | Chuỗi không biểu diễn giá trị số |
| `"2500.5"` | `int("2500.5")` | `ValueError` | Là số thập phân hợp lệ nhưng **không** phải biểu diễn số nguyên cho `int()` |
| `"2500.5"` | `float("2500.5")` | `2500.5` | Chuyển đổi sang số thực thành công |

*(Ghi chú ngắn: hàm `int()` khi áp dụng trên số thực dương như `int(25.9)` sẽ cắt bỏ phần thập phân cho kết quả `25`, **không** làm tròn thành `26`).*

**Giới hạn tại Chương 2:** Khi chuyển kiểu thất bại, chương trình dừng và báo lỗi `ValueError`. Việc chủ động kiểm tra và xử lý lỗi nhập liệu bằng cấu trúc `try-except` sẽ được học chính thức ở **Chương 3**.

---

## 2.6. Phép toán số học và thứ tự ưu tiên

### 2.6.1. Hệ thống 7 toán tử số học

**Bảng 2.5: Bảy toán tử số học cơ bản trong Python**

| Phép toán | Toán tử | Ví dụ biểu thức | Kết quả | Ứng dụng kỹ thuật |
| :--- | :-: | :--- | :-: | :--- |
| Cộng | `+` | `24.5 + 25.0` | `49.5` | Tính tổng nhiều lần đo |
| Trừ | `-` | `24.9 - 23.8` | `1.1` | Tính độ biến thiên giữa hai lần đo |
| Nhân | `*` | `5.0 * 0.005` | `0.025` | Tính công suất điện $P = U \times I$ |
| Chia thực | `/` | `5 / 1000` | `0.005` | Tính dòng điện $I = U / R$ (luôn trả về `float`) |
| Chia lấy phần nguyên | `//` | `125 // 60` | `2` | Tách số phút nguyên từ tổng số giây (làm tròn xuống *floor*) |
| Chia lấy phần dư | `%` | `125 % 60` | `5` | Tính số giây dư còn lại |
| Lũy thừa | `**` | `2 ** 12 - 1` | `4095` | Tính giá trị đếm cực đại của ADC 12 bit |

**Phân biệt trực tiếp ba phép chia `/`, `//`, `%`:**

```python
total_seconds = 125
minutes = total_seconds // 60
seconds = total_seconds % 60
exact_result = total_seconds / 60

print(minutes)       # 2
print(seconds)       # 5
print(exact_result)  # 2.0833333333333335
```

- `/`: phép chia thực thông thường, luôn trả về `float`.
- `//`: phép chia lấy phần nguyên theo quy tắc làm tròn xuống (*floor*).
- `%`: phép chia lấy phần dư.

**Bảng 2.6: Chuyển đổi một số công thức kỹ thuật sang biểu thức Python**

| Công thức kỹ thuật | Biểu thức Python |
| :--- | :--- |
| $I = U / R$ | `current_a = voltage_v / resistance_ohm` |
| $P = U \times I$ | `power_w = voltage_v * current_a` |
| $V = \text{ADC} / 4095 \times 3{,}3$ | `voltage_v = adc_value / 4095 * 3.3` |
| $\text{ADC}_{\max} = 2^{12} - 1$ | `adc_max = 2 ** 12 - 1` |
| $\Delta T = T_2 - T_1$ | `delta_t = t2 - t1` |

### 2.6.2. Thứ tự ưu tiên phép toán và vai trò của dấu ngoặc

Python tính toán các biểu thức theo thứ tự ưu tiên từ cao xuống thấp:
1. Biểu thức trong ngoặc tròn `()`
2. Lũy thừa `**`
3. Nhân, chia, chia nguyên, chia dư (`*`, `/`, `//`, `%`) — từ trái sang phải
4. Cộng, trừ (`+`, `-`) — từ trái sang phải

Thiếu dấu ngoặc có thể khiến chương trình vẫn chạy không báo lỗi cú pháp nhưng cho kết quả sai hoàn toàn về toán học:
- Viết đúng: `(t1 + t2 + t3 + t4 + t5) / 5`
- Viết sai: `t1 + t2 + t3 + t4 + t5 / 5` (chỉ chia riêng `t5` cho `5`).

> **Câu hỏi tự kiểm tra:** Với `t1 = 20`, `t2 = 30`, `t3 = 40`, biểu thức `t1 + t2 + t3 / 3` cho kết quả bằng bao nhiêu (`63.33...`)? Hãy so sánh với `(t1 + t2 + t3) / 3` (`30.0`) và giải thích nguyên nhân sai lệch.

---

## 2.7. Hiển thị kết quả và định dạng bằng `f-string`

### 2.7.1. Hàm `print()` và chuỗi định dạng `f-string`

Để kết hợp nhãn mô tả, giá trị biến và đơn vị đo trên cùng một dòng, đặt chữ `f` trước dấu nháy và đặt biểu thức trong `{...}`:

```python
temperature_c = 25.678
voltage_v = 2.014652

print(f"Temperature: {temperature_c:.2f} °C")  # Temperature: 25.68 °C
print(f"Voltage: {voltage_v:.3f} V")           # Voltage: 2.015 V
```

### 2.7.2. Định dạng chữ số thập phân và căn chỉnh cột

Trong `f-string`, đặc tả sau dấu `:` chia thành hai mức độ học tập:
- **Mức bắt buộc:** định dạng chữ số thập phân (`:.2f`, `:.3f`, `:.4f`) và gắn đầy đủ đơn vị đo (`°C`, `V`, `A`, `W`).
- **Mức mở rộng:** căn chỉnh độ rộng cột (`:<w`, `:>w`, `:^w`) khi cần trình bày bảng nhiều cảm biến.

**Nguyên tắc cốt lõi:** Định dạng `:.2f` chỉ thay đổi chuỗi hiển thị ra màn hình, **không làm thay đổi giá trị số đang lưu trong biến**.

<p align="center"><img src="assets/ch02/fig02_02_chuyen_doi_adc_12bit_va_dinh_dang.png" alt="Chuyển đổi ADC 12-bit sang điện áp và phân biệt giá trị gốc với định dạng hiển thị" width="780"/></p>
<p align="center"><em>Hình 2.2: Ánh xạ mẫu chuẩn ADC 12 bit (V<sub>ref</sub> = 3.3 V) và sự khác biệt giữa giá trị lưu trong biến với kết quả định dạng hiển thị.</em></p>

Từ Hình 2.2, ta thấy quy trình quy đổi mẫu ADC 12 bit và sự khác biệt giữa giá trị lưu trong biến với chuỗi hiển thị gồm các điểm chính sau:
1. *Các thành phần chính:* Hình gồm hai phần — bảng ánh xạ mã ADC sang điện áp ở phía trên và đối chiếu giá trị lưu trong biến với chuỗi xuất bằng `f-string` ở phía dưới.
2. *Quy đổi mã ADC:* Các mã chuẩn `0`, `2048`, `2500`, `4095` được chuyển tuyến tính qua $V = \frac{\text{ADC}}{4095} \times 3{,}3$ sang điện áp trong đoạn `0.000 V` – `3.300 V`.
3. *Giá trị gốc trong biến:* Biến `voltage_v` lưu số thực dấu phẩy động đầy đủ (ví dụ `2.0146520146520146`), dùng cho các phép tính kế tiếp để tránh tích lũy sai số làm tròn.
4. *Tác dụng của `f-string`:* Biểu thức `f"{voltage_v:.3f} V"` chỉ định dạng bản sao dạng chuỗi `2.015 V` để in ra màn hình, giữ nguyên giá trị gốc trong biến.

| Nhóm giá trị | Ví dụ | Vai trò |
| :--- | :--- | :--- |
| **Giá trị đo gốc** | `adc_value = 2500` | Dữ liệu đầu vào ban đầu, giữ nguyên để truy vết |
| **Giá trị tính toán dẫn xuất** | `voltage_v = 2.0146520146520146` | Kết quả lưu trong biến `float`, dùng cho các phép tính tiếp theo |
| **Giá trị chỉ dùng để hiển thị** | `f"{voltage_v:.3f} V"` → `"2.015 V"` | Chuỗi định dạng đẹp để in báo cáo, không thay thế biến gốc |

### 2.7.3. Nhận biết `.format()` và toán tử `%`

Trong thực tế còn hai cú pháp định dạng cũ là `.format()` và toán tử `%` (tương tự `printf()` trong ngôn ngữ C). Bảng 2.7 giúp sinh viên nhận biết khi đọc mã nguồn khác; trong toàn bộ bài tập học phần, chỉ bắt buộc sử dụng **`f-string`**:

| Tiêu chí | `f-string` (Bắt buộc) | `.format()` (Nhận biết) | Toán tử `%` (Nhận biết) |
| :--- | :--- | :--- | :--- |
| **Cú pháp minh họa** | `print(f"S01 {adc1:<8} {voltage1:.3f} V")` | `print("S01 {:<8} {:.3f} V".format(adc1, voltage1))` | `print("S01 %-8d %.3f V" % (adc1, voltage1))` |
| **Tính dễ đọc & nhúng biểu thức** | Cao; viết trực tiếp biến và biểu thức trong `{}` | Trung bình; đối chiếu thứ tự đối số ở cuối | Thấp; dễ nhầm mã kiểu `%d`, `%f` |
| **Phạm vi yêu cầu** | **Bắt buộc** sử dụng trong học phần | Chỉ nhận biết | Chỉ nhận biết (tương đồng `printf` của C) |

---

## 2.8. Các ví dụ ứng dụng

### Ví dụ 2.2: Chuyển đổi giá trị ADC 12 bit sang điện áp

**Bối cảnh kỹ thuật:** Xét mô hình chuyển đổi tương tự – số (**ADC** 12 bit, mã `0–4095`, $V_{\text{ref}} = 3{,}3\text{ V}$) theo quy ước lý tưởng hai điểm cuối của học phần: $V = \frac{\text{ADC}}{4095} \times 3{,}3$.

```python
adc_value = 3200
v_ref = 3.3
adc_max = 4095

voltage_v = adc_value / adc_max * v_ref
print(f"ADC value: {adc_value}")
print(f"Voltage: {voltage_v:.3f} V")
```

**Kết quả thực thi:**

```text
ADC value: 3200
Voltage: 2.579 V
```

**Phân tích kỹ thuật:**
- `adc_value` là dữ liệu đầu vào dạng số nguyên; `voltage_v` là **đại lượng dẫn xuất** tính ra từ `adc_value`.
- Công thức là mô hình lý tưởng theo quy ước học phần, chưa xét sai số ADC, sai số nguồn tham chiếu và mạch điều hòa tín hiệu.
- Tại hai biên: `adc_value = 0` → `0.000 V`; `adc_value = 4095` → `3.300 V`.

### Ví dụ 2.3: Tính dòng điện và công suất trên điện trở theo định luật Ohm

**Yêu cầu:** Nhập điện áp $U$ (`V`) và điện trở $R$ (`Ω`, giả thiết đầu vào $R > 0$), tính dòng điện $I = U / R$ (theo `A` và `mA`) và công suất $P = U \times I$ (`W`).

```python
voltage_v = float(input("Nhập điện áp (V): "))
resistance_ohm = float(input("Nhập điện trở (Ohm): "))

current_a = voltage_v / resistance_ohm
power_w = voltage_v * current_a

print(f"Dòng điện: {current_a:.4f} A")
print(f"Dòng điện: {current_a * 1000:.2f} mA")
print(f"Công suất: {power_w:.3f} W")
```

**Kết quả thử với `voltage_v = 5`, `resistance_ohm = 1000`:**

```text
Nhập điện áp (V): 5
Nhập điện trở (Ohm): 1000
Dòng điện: 0.0050 A
Dòng điện: 5.00 mA
Công suất: 0.025 W
```

**Phân tích:** Trường hợp điện trở bằng `0`, phép chia sẽ phát sinh `ZeroDivisionError`. Việc kiểm tra điều kiện đầu vào trước khi thực hiện phép chia sẽ được học ở **Chương 3**; ở Chương 2 ta giả thiết $R > 0$ và chưa yêu cầu dùng `if`.

### Ví dụ 2.4: Tính tổng và giá trị trung bình của năm phép đo nhiệt độ

**Yêu cầu:** Cho 5 mẫu nhiệt độ liên tiếp: `24.5`, `25.0`, `25.5`, `26.0`, `24.0` (`°C`). Tính tổng và nhiệt độ trung bình.

```python
t1 = 24.5
t2 = 25.0
t3 = 25.5
t4 = 26.0
t5 = 24.0

total_c = t1 + t2 + t3 + t4 + t5
average_c = total_c / 5

print(f"Tổng 5 mẫu: {total_c:.2f} °C")
print(f"Nhiệt độ trung bình: {average_c:.2f} °C")
```

**Kết quả thực thi:**

```text
Tổng 5 mẫu: 125.00 °C
Nhiệt độ trung bình: 25.00 °C
```

> **Câu hỏi định hướng:** Nếu có `100` hoặc `1.000` mẫu đo, cách khai báo từng biến `t1`, `t2`, … có còn phù hợp không? Cần một cấu trúc dữ liệu hoặc cơ chế xử lý nào để quản lý số lượng mẫu lớn? *(Câu hỏi dẫn sang vòng lặp ở Chương 3 và danh sách `list` ở Chương 4).*

### Ví dụ 2.5 (Mở rộng): Trình bày bảng kết quả đo căn thẳng cột của ba cảm biến

**Yêu cầu:** Quy đổi ADC 12 bit ($V_{\text{ref}} = 3{,}3\text{ V}$) cho 3 trạm `S01` (`1000`), `S02` (`2000`), `S03` (`3000`) và in thành bảng thẳng cột.

```python
adc1, adc2, adc3 = 1000, 2000, 3000
v_ref = 3.3
adc_max = 4095

voltage1 = adc1 / adc_max * v_ref
voltage2 = adc2 / adc_max * v_ref
voltage3 = adc3 / adc_max * v_ref

print(f"{'Sensor':<10}{'ADC':>8}{'Voltage':>14}")
print(f"{'S01':<10}{adc1:>8}{voltage1:>12.3f} V")
print(f"{'S02':<10}{adc2:>8}{voltage2:>12.3f} V")
print(f"{'S03':<10}{adc3:>8}{voltage3:>12.3f} V")
```

**Kết quả thực thi:**

```text
Sensor         ADC       Voltage
S01           1000       0.806 V
S02           2000       1.612 V
S03           3000       2.418 V
```

---

## 2.9. Lỗi thường gặp và cách khắc phục

**Bảng 2.8: Các lỗi thường gặp ở Chương 2**

| Lỗi thường gặp | Nguyên nhân | Cách nhận diện và xử lý ở Chương 2 |
| :--- | :--- | :--- |
| `TypeError` | Dùng trực tiếp chuỗi từ `input()` trong phép toán số học | Chuyển kiểu bằng `int()` hoặc `float()` trước khi tính toán |
| `ValueError` | Chuyển chuỗi không phải số nguyên hợp lệ bằng `int()` (như `"abc"`, `"2500.5"`) hoặc không phải số thực bằng `float()` | Kiểm tra dữ liệu nhập đúng định dạng kiểu số yêu cầu |
| `ZeroDivisionError` | Mẫu số bằng `0` trong phép chia (ví dụ `resistance_ohm = 0`) | Nhận biết nguyên nhân chia cho 0; kiểm tra điều kiện đầu vào học ở Chương 3 |
| `NameError` | Gõ sai tên biến, sai chữ hoa/thường hoặc dùng biến chưa khai báo | Kiểm tra chính tả và thứ tự khai báo biến theo *snake_case* |
| Sai kết quả do biểu thức | Thiếu dấu ngoặc hoặc nhầm thứ tự ưu tiên phép toán (`t1 + ... + t5 / 5`) | Dùng ngoặc tròn `(...)` tường minh theo công thức toán học |
| Sai đơn vị | Nhầm `V` với `mV`, `A` với `mA`, `W` với `Wh` hoặc quên in đơn vị | Luôn kiểm tra hệ số đổi đơn vị và ghi rõ đơn vị trong `f-string` |
| Sai hiểu biết về định dạng | Nhầm số chữ số hiển thị (`:.2f`) là độ chính xác thực tế hoặc nghĩ biến gốc đã bị làm tròn | Phân biệt chuỗi hiển thị của `f-string` với giá trị số gốc lưu trong biến |

**Hai lưu ý quan trọng:**
1. **`ValueError` và dữ liệu ngoài miền hợp lệ là hai vấn đề khác nhau:** Ví dụ `"5000"` là chuỗi biểu diễn số nguyên hợp lệ nên `int("5000")` không gây `ValueError`, nhưng giá trị `5000` lại nằm ngoài miền ADC 12 bit (`0–4095`) đang quy ước.
2. **Phạm vi xử lý lỗi tại Chương 2:** Sinh viên chỉ cần nhận biết các lỗi trên và nguyên nhân cơ bản; việc xây dựng chương trình kiểm tra dữ liệu, bắt ngoại lệ (`try-except`) và tiếp tục chạy khi gặp dữ liệu sai thuộc nội dung **Chương 3**.

---

## 2.10. Tổng kết kiến thức và Liên kết kế thừa

**Bảng 2.9: Tóm tắt kiến thức Chương 2, giới hạn hiện tại và liên kết kế thừa**

| Kiến thức ở Chương 2 | Giới hạn khi giải quyết bài toán | Kiến thức kế thừa |
| :--- | :--- | :--- |
| Nhập dữ liệu bằng `input()` và chuyển kiểu | Chưa kiểm soát được dữ liệu nhập sai kiểu hoặc sai miền | `try-except` và kiểm tra miền ở **Chương 3** |
| Tính toán từng đại lượng bằng biến | Chưa xử lý thuận tiện khi số lượng mẫu đo lớn | Vòng lặp `for`, `while` ở **Chương 3** |
| Lưu nhiều mẫu bằng các biến rời | Khó quản lý, truy xuất và mở rộng danh sách trạm | Chuỗi và `list` ở **Chương 4** |
| In kết quả bằng `print()` và `f-string` | Chưa đọc/xuất được báo cáo từ tệp dữ liệu lưu trữ | Đọc/ghi `TXT`, `CSV` ở **Chương 6** |
| Biểu diễn trạng thái bằng `bool` | Chưa xây dựng được logic rẽ nhánh và vùng trễ | Toán tử logic và `if-elif-else` ở **Chương 3** |

---

## 2.11. Câu hỏi ôn tập

**Nhóm 1 – Nhận biết & Giải thích:**
1. Phân biệt phép gán `=` với phép so sánh bằng trong Python. Trong Chương 2, dấu `=` được sử dụng như thế nào?
2. Vì sao mã cảm biến `"0012"` nên lưu dưới dạng `str` thay vì `int`?
3. Khi sử dụng `input()`, dữ liệu nhận được có kiểu gì? Cần làm gì trước khi dùng dữ liệu đó trong phép tính số học?
4. Phân biệt kết quả của `int("25")`, `float("25.5")` và `int("25.5")`.
5. Phân biệt phép chia `/`, `//` và `%`. Cho một ví dụ minh họa trên số dương.

**Nhóm 2 – Vận dụng & Phân tích:**
6. Với năm mẫu nhiệt độ, vì sao biểu thức `(t1 + t2 + t3 + t4 + t5) / 5` đúng, trong khi `t1 + t2 + t3 + t4 + t5 / 5` cho kết quả sai?
7. Với ADC 12 bit và $V_{\text{ref}} = 3{,}3\text{ V}$, tính điện áp tương ứng với `ADC = 2500` theo mô hình lý tưởng của học phần.
8. Khi xuất `voltage_v = 2.014652` bằng `f"{voltage_v:.2f}"`, giá trị lưu trong biến `voltage_v` có thay đổi không? Giải thích.
9. Phân biệt lỗi chuyển kiểu dữ liệu (`ValueError`) với lỗi miền giá trị ADC. Vì sao `5000` không phải lỗi chuyển kiểu nhưng vẫn không hợp lệ đối với ADC 12 bit?

**Nhóm 3 – Câu hỏi định hướng chương sau:**
10. Nếu phải xử lý `1.000` mẫu đo, cách khai báo `1.000` biến riêng có phù hợp không? Vì sao? *(Chưa yêu cầu viết vòng lặp hay `list` tại Chương 2).*

---

## 2.12. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành chuẩn gắn trực tiếp với Chương 2 là [**Buổi 01 – Python cơ bản và các đại lượng kỹ thuật**](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md) (kết hợp nền tảng môi trường từ Chương 1):

| Kiến thức Chương 2 | Bài tập Buổi 01 tương ứng | Mức độ yêu cầu & Nội dung kiểm tra |
| :--- | :--- | :--- |
| Biến, kiểu dữ liệu, gán giá trị | `BT_TL_1.1` | **Bắt buộc:** Lưu mã trạm, tọa độ, thông số máy bơm, tính công suất định mức |
| Nhập dữ liệu, chuyển kiểu & phép toán số học | `BT_TL_1.2`, `BT_TL_1.3` | **Bắt buộc:** Nhập ADC, điện áp, dòng điện; tính `Sensor_Output_V`, `P`, `K_I` |
| Biểu thức có dấu ngoặc & thứ tự ưu tiên | `BT_TL_1.4` | **Bắt buộc:** Tính tổng và trung bình 5 mẫu nhiệt độ |
| `f-string`, đơn vị & căn cột | `BT_TL_1.5` | **Bắt buộc:** Trình bày phiếu báo cáo đo phân 3 nhóm |
| Biểu thức hình học & công thức điện năng | `BT_VN_1.1` (Bắt buộc), `BT_VN_1.2` (Khuyến khích) | Củng cố `** 0.5` và phân biệt công suất `W` với điện năng `Wh` |
| Biểu thức so sánh (`bool`) – cầu nối | `BT_VN_1.3` (Bắt buộc – làm quen có hướng dẫn) | **Chuẩn bị Chương 3:** Nhận biết `True/False` với ngưỡng `30%/40%`, **chưa** yêu cầu viết `if-elif-else` |

---

## 2.13. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — An Informal Introduction to Python*, https://docs.python.org/3/tutorial/introduction.html.
2. Python Software Foundation, *Built-in Types (`int`, `float`, `str`, `bool`)*, https://docs.python.org/3/library/stdtypes.html.
3. Python Software Foundation, *Built-in Functions (`input`, `int`, `float`, `print`, `type`)*, https://docs.python.org/3/library/functions.html.
4. Python Software Foundation, *Input and Output — Formatted String Literals (`f-string`)*, https://docs.python.org/3/tutorial/inputoutput.html.
5. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), Chapter 1–2 (Variables, Expressions and Statements), O'Reilly Media, 2024.
