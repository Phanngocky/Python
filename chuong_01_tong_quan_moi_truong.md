# CHƯƠNG 1: TỔNG QUAN VÀ MÔI TRƯỜNG PHÁT TRIỂN

**Thời lượng:** 4 giờ Lý thuyết + 3 giờ Thực hành (Tuần 1–2)  
**Mục tiêu chương:** Sau khi hoàn thành chương này, sinh viên có khả năng:
* Hiểu vai trò của Python trong các bài toán kỹ thuật (tính toán mạch điện, xử lý tín hiệu, đo lường, thị giác máy tính).
* Cài đặt thành công Python, lựa chọn và sử dụng IDE phù hợp (VS Code, Jupyter Notebook, Thonny), tạo môi trường ảo (`venv`) và quản lý thư viện bằng `pip`.
* Sử dụng đúng biến, các kiểu dữ liệu chuẩn (`int`, `float`, `complex`, `bool`, `str`), toán tử và câu lệnh nhập/xuất dữ liệu có định dạng.
* Nhận biết và sửa được các nhóm lỗi cơ bản khi viết chương trình Python.

---

## 1.1. Tổng quan về Python và môi trường phát triển

### 1.1.1. Vì sao kỹ sư nên học Python?
Python là ngôn ngữ lập trình bậc cao, mã nguồn mở, thông dịch (interpreted) do Guido van Rossum phát triển từ năm 1991. Trong các ngành Kỹ thuật Điện – Điện tử, Tự động hóa và Cơ điện tử, Python ngày càng trở thành công cụ tiêu chuẩn nhờ các ưu điểm:

1. **Cú pháp ngắn gọn, dễ đọc:** Gần với ký hiệu toán học, giúp kỹ sư tập trung vào mô hình vật lý/thuật toán thay vì chi tiết quản lý bộ nhớ phức tạp.
2. **Hệ sinh thái thư viện khoa học cực mạnh:**
   * `NumPy`, `SciPy`: Tính toán ma trận, số phức, giải hệ phương trình, biến đổi Fourier (FFT), lọc tín hiệu (tương đương nhiều tính năng cốt lõi của MATLAB nhưng hoàn toàn miễn phí).
   * `Matplotlib`: Vẽ dạng sóng tín hiệu, phổ tần, đáp ứng quá độ chất lượng báo cáo khoa học.
   * `OpenCV`: Xử lý ảnh và thị giác máy tính công nghiệp (đếm linh kiện, đo kích thước, kiểm tra lỗi bề mặt).
   * `pyserial`: Giao tiếp trực tiếp với vi điều khiển (Arduino, STM32, ESP32) và thiết bị đo qua cổng COM/UART.
3. **Đa nền tảng:** Mã nguồn chạy thống nhất trên Windows, Linux (bao gồm Raspberry Pi/Jetson Nano) và macOS.

### 1.1.2. Cài đặt Python và lựa chọn công cụ (IDE)

**Bước 1: Cài đặt Python**
* Tải phiên bản Python 3.10 trở lên từ trang chính thức: https://www.python.org/downloads/
* **Lưu ý quan trọng trên Windows:** Bắt buộc đánh dấu chọn **`Add python.exe to PATH`** trước khi bấm *Install Now*.
* Kiểm tra cài đặt trong Terminal / PowerShell:
  ```powershell
  python --version
  pip --version
  ```

**Bước 2: So sánh một số công cụ lập trình (IDE) phổ biến**

| Công cụ | Đặc điểm nổi bật | Phù hợp khi nào? |
| :--- | :--- | :--- |
| **VS Code** | Nhẹ, mạnh, hỗ trợ tốt Python, Jupyter, Git và debug chuyên nghiệp. | Khuyến nghị dùng xuyên suốt học phần và dự án thực tế. |
| **Jupyter Notebook / Google Colab** | Chạy mã theo từng ô (cell), hiển thị ngay đồ thị, ảnh và công thức toán. | Rất tiện cho Chương 4 (vẽ sóng, FFT) và Chương 5 (hiển thị ảnh OpenCV). |
| **Thonny** | Cực nhẹ, có sẵn Python, hỗ trợ xem từng bước thực thi biến (Step-by-step). | Phù hợp cho người mới bắt đầu hoặc lập trình MicroPython cho vi điều khiển. |
| **PyCharm** | IDE chuyên biệt cho Python, hỗ trợ quản lý project và gợi ý mã sâu. | Phù hợp cho dự án phần mềm lớn nhiều module. |

### 1.1.3. Quản lý môi trường ảo (`venv`) và gói thư viện (`pip`)

Trong thực tế kỹ thuật, mỗi dự án có thể yêu cầu phiên bản thư viện khác nhau (ví dụ dự án A dùng `numpy 1.26`, dự án B dùng `numpy 2.x`). **Môi trường ảo (`venv`)** tạo ra một bản sao môi trường Python cô lập cho từng thư mục dự án để tránh xung đột phiên bản.

```powershell
# Tạo môi trường ảo tên .venv trong thư mục hiện tại
python -m venv .venv

# Kích hoạt môi trường ảo trên Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Cài đặt thư viện cần thiết bằng pip
pip install numpy matplotlib scipy opencv-python

# Xem danh sách thư viện đã cài đặt
pip list

# Xuất danh sách thư viện ra tệp requirements.txt để chia sẻ nhóm
pip freeze > requirements.txt

# Cài lại đúng môi trường từ tệp requirements.txt
pip install -r requirements.txt

# Thoát khỏi môi trường ảo
deactivate
```

> **Lưu ý trên Windows PowerShell:** Nếu gặp lỗi *running scripts is disabled on this system* khi kích hoạt `.venv`, chạy một lần lệnh sau với quyền người dùng hiện tại:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 1.2. Biến, ghi chú và các kiểu dữ liệu cơ bản

### 1.2.1. Ghi chú lệnh (Comments)
Ghi chú giúp giải thích ý nghĩa vật lý, đơn vị đo và công thức của đoạn mã. Trình thông dịch Python sẽ bỏ qua ghi chú khi chạy.

```python
# Ghi chú một dòng: tính dòng điện theo định luật Ohm
U = 220.0   # Điện áp hiệu dụng (V)
R = 44.0    # Điện trở thuần (Ohm)
I = U / R   # Dòng điện (A)

"""
Ghi chú nhiều dòng (hoặc docstring):
Dùng để mô tả tổng quan mục đích của chương trình,
tác giả, ngày cập nhật và đơn vị các đại lượng.
"""
```

### 1.2.2. Biến và quy tắc đặt tên biến
Trong Python, biến được tạo ra ngay khi gán giá trị bằng toán tử `=` mà **không cần khai báo kiểu dữ liệu trước** (kiểu động – *dynamic typing*).

**Quy tắc bắt buộc:**
* Chỉ chứa chữ cái (`a-z`, `A-Z`), chữ số (`0-9`) và dấu gạch dưới (`_`).
* Không được bắt đầu bằng chữ số (ví dụ `1_phase` là sai; `phase_1` là đúng).
* Không trùng với từ khóa của Python (`if`, `for`, `while`, `def`, `return`, `import`, `True`, `None`...).
* Phân biệt chữ hoa và chữ thường (`R_load` khác `r_load`).

**Quy ước đặt tên chuẩn kỹ thuật (PEP 8):**
* Biến thông thường dùng kiểu `snake_case`: `dien_ap_v`, `tan_so_hz`, `nhiet_do_c`.
* Hằng số vật lý dùng chữ IN HOA: `PI = 3.1415926535`, `G_ACCEL = 9.81`, `F_GRID = 50.0`.
* Nên gắn đơn vị vào tên biến (`r_ohm`, `c_farad`, `t_sec`) để tránh nhầm lẫn đơn vị (ví dụ `mV` với `V`, `µF` với `F`).

### 1.2.3. Các kiểu dữ liệu chuẩn trong Python

| Kiểu dữ liệu | Tên trong Python | Ví dụ | Ứng dụng kỹ thuật |
| :--- | :--- | :--- | :--- |
| Số nguyên | `int` | `50`, `-12`, `0`, `1024` | Số mẫu ADC, số chu kỳ, chỉ số phần tử, số lượng linh kiện |
| Số thực | `float` | `3.14`, `220.5`, `1e-6` ($10^{-6}$) | Điện áp, dòng điện, điện dung ($10\mu\text{F} = 10\text{e-6}$), nhiệt độ |
| **Số phức** | **`complex`** | `3 + 4j`, `complex(10, -5)` | **Trở kháng mạch xoay chiều** $Z = R + jX$, biên độ & pha tín hiệu |
| Luận lý | `bool` | `True`, `False` | Trạng thái rơ-le (đóng/ngắt), cờ cảnh báo quá dòng/quá nhiệt |
| Chuỗi ký tự | `str` | `"STM32"`, `'24.5 C'` | Tên thiết bị, bản tin cảm biến, đường dẫn tệp |

**Kiểm tra kiểu dữ liệu và ép kiểu:**
```python
x = 100
y = 12.5
z = 3 + 4j
flag = True
s = "220.5"

print(type(x))      # <class 'int'>
print(type(z))      # <class 'complex'>

# Ép kiểu (Type Casting)
u_float = float(s)  # "220.5" -> 220.5
n_int = int(y)      # 12.5 -> 12 (cắt phần thập phân, không làm tròn!)
s_text = str(x)     # 100 -> "100"
```

### 1.2.4. Kiểu số phức (`complex`) trong phân tích mạch xoay chiều
Python hỗ trợ sẵn kiểu số phức cực kỳ thuận tiện cho kỹ sư Điện – Điện tử. Lưu ý Python dùng ký hiệu **`j`** cho đơn vị ảo ($\sqrt{-1}$) — trùng khớp hoàn toàn với quy ước trong kỹ thuật điện!

```python
import cmath

# Mạch RLC nối tiếp ở tần số f = 50 Hz
f = 50.0
omega = 2 * 3.141592653589793 * f
R = 100.0        # Ohm
L = 0.2          # Henry (H)
C = 50e-6        # Farad (50 uF)

# Cảm kháng và dung kháng dưới dạng số phức
Z_R = complex(R, 0)
Z_L = 1j * omega * L
Z_C = 1 / (1j * omega * C)

# Tổng trở phức Z = R + j(X_L - X_C)
Z = Z_R + Z_L + Z_C

print("Tổng trở phức Z =", Z)
print("Phần thực R =", Z.real, "Ohm")
print("Phần ảo X =", Z.imag, "Ohm")
print("Mô-đun |Z| =", abs(Z), "Ohm")
print("Góc pha phi (độ) =", cmath.phase(Z) * 180 / 3.141592653589793)
```

---

## 1.3. Các toán tử thường dùng trong Python

### 1.3.1. Toán tử số học

| Toán tử | Ý nghĩa | Ví dụ | Kết quả |
| :---: | :--- | :--- | :--- |
| `+`, `-` | Cộng, trừ | `10 + 3`, `10 - 3` | `13`, `7` |
| `*` | Nhân | `2.5 * 4` | `10.0` |
| `/` | Chia thực (luôn trả về `float`) | `7 / 2`, `8 / 2` | `3.5`, `4.0` |
| `//` | Chia lấy phần nguyên | `7 // 2`, `-7 // 2` | `3`, `-4` |
| `%` | Chia lấy phần dư (modulo) | `7 % 2`, `10 % 3` | `1`, `1` |
| `**` | Lũy thừa | `2 ** 10`, `9 ** 0.5` | `1024`, `3.0` |

> **Lưu ý thứ tự ưu tiên:** Ngoặc `()` → Lũy thừa `**` → Nhân/Chia `*`, `/`, `//`, `%` → Cộng/Trừ `+`, `-`. Khi viết công thức kỹ thuật phức tạp, luôn dùng ngoặc đơn `()` cho rõ ràng, ví dụ `R_td = (R1 * R2) / (R1 + R2)`.

### 1.3.2. Toán tử gán kết hợp
`+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=` giúp viết ngắn gọn phép cập nhật biến:
```python
tong_nang_luong = 0.0
tong_nang_luong += 1.25   # Tương đương: tong_nang_luong = tong_nang_luong + 1.25
```

### 1.3.3. Toán tử so sánh và logic
* **So sánh:** `==` (bằng), `!=` (khác), `>`, `<`, `>=`, `<=` (trả về `True` hoặc `False`).
* **Logic:** `and` (và), `or` (hoặc), `not` (phủ định).
* Python cho phép viết so sánh liên tiếp như toán học: `200 <= u_luoi <= 240`.

---

## 1.4. Nhập/xuất chuẩn và các loại lỗi thường gặp

### 1.4.1. Nhập dữ liệu từ bàn phím với `input()`
Hàm `input(thong_bao)` tạm dừng chương trình, đợi người dùng gõ và nhấn Enter. **Quan trọng:** `input()` **luôn trả về chuỗi (`str`)**, nên cần ép kiểu sang `int` hoặc `float` trước khi tính toán.

```python
ten_mach = input("Nhập tên mạch đo: ")
u = float(input("Nhập điện áp U (V): "))
r = float(input("Nhập điện trở R (Ohm): "))
i = u / r
p = u * i
```

### 1.4.2. Xuất dữ liệu có định dạng với `print()` và `f-string`
Trong Python hiện đại (từ 3.6+), **`f-string`** là cách định dạng chuỗi gọn, nhanh và dễ đọc nhất:

```python
print(f"Mạch: {ten_mach}")
print(f"Dòng điện I = {i:.3f} A")          # Làm tròn 3 chữ số thập phân
print(f"Công suất P = {p:8.2f} W")         # Rộng 8 ký tự, 2 chữ số thập phân
print(f"Điện dung C = {47e-6:.2e} F")      # Ký hiệu khoa học: 4.70e-05 F
print(f"Hiệu suất  = {0.876:.1%}")         # Phần trăm: 87.6%
```

Tham số hữu ích của `print()`:
* `sep`: ký tự ngăn cách giữa các đối số (mặc định là dấu cách `" "`).
* `end`: ký tự kết thúc dòng (mặc định là xuống dòng `"\n"`).

### 1.4.3. Các loại lỗi thường gặp trong Python

| Loại lỗi | Thời điểm xảy ra | Ví dụ minh họa | Cách khắc phục |
| :--- | :--- | :--- | :--- |
| **SyntaxError** (Lỗi cú pháp) | Trước khi chạy | Thiếu dấu `:`, thiếu ngoặc `print("Hi"`, sai thụt lề (`IndentationError`) | Đọc số dòng báo lỗi, kiểm tra dấu ngoặc và khoảng trắng đầu dòng. |
| **RuntimeError / Exception** (Lỗi khi chạy) | Trong lúc thực thi | `ZeroDivisionError` (chia cho 0), `ValueError` (`float("abc")`), `NameError` (dùng biến chưa khai báo), `TypeError` (`"10" + 5`) | Kiểm tra kiểu dữ liệu, kiểm tra mẫu số khác 0, dùng `try/except` (Chương 2). |
| **Logic Error** (Lỗi thuật toán) | Chương trình chạy xong nhưng kết quả sai | Tính `R_td = R1 * R2 / R1 + R2` (thiếu ngoặc ở mẫu số), nhầm đơn vị `mA` với `A` | Kiểm tra lại công thức, in các biến trung gian, đối chiếu với tính tay. |

---

## 1.5. Ví dụ tổng hợp Chương 1

Xem và chạy trực tiếp hai tệp mã nguồn mẫu đi kèm:
* [`code/chuong_01/vd01_mach_dien_co_ban.py`](./code/chuong_01/vd01_mach_dien_co_ban.py): Tính điện trở tương đương nối tiếp/song song, dòng điện và công suất tiêu thụ.
* [`code/chuong_01/vd02_mach_rlc_so_phuc.py`](./code/chuong_01/vd02_mach_rlc_so_phuc.py): Dùng kiểu `complex` tính tổng trở, dòng điện phức, góc lệch pha và hệ số công suất $\cos\varphi$ của mạch RLC nối tiếp.

---

## Tóm tắt Chương 1
* Luôn quản lý thư viện dự án trong môi trường ảo `venv` bằng `pip`.
* Python hỗ trợ 5 kiểu dữ liệu cơ bản (`int`, `float`, `complex`, `bool`, `str`), trong đó `complex` (`a + bj`) cực kỳ hữu ích cho mạch điện xoay chiều.
* `input()` luôn trả về `str`; dùng `f-string` (`f"{x:.2f}"`) để xuất kết quả kỹ thuật rõ ràng kèm đơn vị.

---

## Câu hỏi ôn tập lý thuyết
1. Tại sao nên tạo môi trường ảo (`venv`) cho từng dự án thay vì cài tất cả thư viện vào Python toàn cục?
2. Cho `a = 7`, `b = 2`. Hãy cho biết giá trị và kiểu dữ liệu của các biểu thức: `a / b`, `a // b`, `a % b`, `a ** b`.
3. Tại sao đoạn mã `u = input("U = "); p = u ** 2 / 10` lại gây lỗi? Đó là loại lỗi gì và sửa như thế nào?
4. Cho số phức `Z = 30 - 40j` (Ohm). Viết biểu thức Python để lấy điện trở $R$, điện kháng $X$, tổng trở $|Z|$ và cho biết mạch đang có tính cảm hay tính dung.

---

## HƯỚNG DẪN THỰC HÀNH — LAB 1 (3 giờ)

**Mục tiêu:** Thành thạo thiết lập môi trường `venv`/`pip`, viết và chạy script Python tính toán các bài toán kỹ thuật điện cơ bản với số thực và số phức.

### Bài 1.1: Thiết lập môi trường làm việc (30 phút)
1. Mở VS Code tại thư mục thực hành cá nhân.
2. Tạo môi trường ảo `.venv`, kích hoạt và kiểm tra phiên bản Python.
3. Cài đặt thử gói `numpy` bằng `pip`, kiểm tra bằng `pip list` và xuất danh sách ra `requirements.txt`.

### Bài 1.2: Tính toán mạch cầu phân áp và công suất điện trở (45 phút)
Viết chương trình nhập từ bàn phím: điện áp nguồn $V_{\text{in}}$ (V), điện trở $R_1$ ($\Omega$) và điện trở $R_2$ ($\Omega$). Tính và in ra màn hình (định dạng 3 chữ số thập phân):
* Điện áp ngõ ra của cầu phân áp: $V_{\text{out}} = V_{\text{in}} \cdot \frac{R_2}{R_1 + R_2}$
* Dòng điện chạy qua mạch: $I = \frac{V_{\text{in}}}{R_1 + R_2}$ (in theo cả đơn vị A và mA)
* Công suất tỏa nhiệt trên từng điện trở $P_1 = I^2 R_1$, $P_2 = I^2 R_2$ (W) và tổng công suất $P$.

### Bài 1.3: Chuyển đổi giá trị đọc ADC sang điện áp và nhiệt độ cảm biến LM35 (45 phút)
Một vi điều khiển dùng bộ ADC 12-bit (giá trị số nguyên $D \in [0, 4095]$) với điện áp tham chiếu $V_{\text{ref}} = 3.3\text{ V}$ đọc tín hiệu từ cảm biến nhiệt độ LM35 (độ nhạy $10\text{ mV}/^\circ\text{C}$).
* Nhập giá trị số nguyên `adc_raw` từ bàn phím.
* Tính điện áp đo được: $V_{\text{meas}} = \frac{D}{4095} \cdot V_{\text{ref}}$ (V).
* Tính nhiệt độ đo được theo độ C ($T_C = \frac{V_{\text{meas}}}{0.01}$), độ K ($T_K = T_C + 273.15$) và độ F ($T_F = 1.8 T_C + 32$).
* In bảng kết quả căn lề thẳng hàng bằng `f-string`.

### Bài 1.4: Phân tích mạch RLC nối tiếp bằng kiểu số phức `complex` (60 phút)
Viết chương trình nhập: điện áp hiệu dụng nguồn $U$ (V), tần số $f$ (Hz), điện trở $R$ ($\Omega$), cuộn cảm $L$ (mH) và tụ điện $C$ ($\mu$F).
1. Đổi $L$ sang Henry và $C$ sang Farad (dùng ký hiệu khoa học `1e-3`, `1e-6`).
2. Tính tổng trở phức $\dot{Z} = R + j(\omega L - \frac{1}{\omega C})$ và dòng điện phức $\dot{I} = \frac{U}{\dot{Z}}$.
3. Tính điện áp rơi hiệu dụng trên từng phần tử $U_R = |\dot{I}| R$, $U_L = |\dot{I}| X_L$, $U_C = |\dot{I}| X_C$.
4. Tính công suất tác dụng $P = U I \cos\varphi$ (W), công suất phản kháng $Q = U I \sin\varphi$ (VAr), công suất biểu kiến $S = U I$ (VA) và tần số cộng hưởng $f_0 = \frac{1}{2\pi\sqrt{LC}}$ (Hz).
5. In báo cáo kết quả đầy đủ kèm đơn vị.
