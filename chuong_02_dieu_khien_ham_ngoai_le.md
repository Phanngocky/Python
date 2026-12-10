# CHƯƠNG 2: CẤU TRÚC ĐIỀU KHIỂN, HÀM VÀ XỬ LÝ NGOẠI LỆ

**Thời lượng:** 6 giờ Lý thuyết + 6 giờ Thực hành (Tuần 3–5)  
**Mục tiêu chương:** Sau khi hoàn thành chương này, sinh viên có khả năng:
* Viết biểu thức luận lý chính xác (bao gồm xử lý sai số khi so sánh số thực `float`) và vận dụng cấu trúc `if / elif / else`.
* Vận dụng thành thạo vòng lặp `for`, `while`, `break`, `continue` và vòng lặp lồng nhau cho bài toán mô phỏng rời rạc và quét tham số kỹ thuật.
* Thiết kế chương trình theo mô-đun bằng hàm (`def`), tham số mặc định, phạm vi biến, `lambda` và thư viện chuẩn (`math`, `cmath`, `time`, `random`).
* Kiểm soát lỗi lúc chạy bằng `try / except / else / finally` để chương trình không bị dừng đột ngột khi dữ liệu đo bị lỗi.

---

## 2.1. Các cấu trúc rẽ nhánh (Điều kiện)

### 2.1.1. Biểu thức Boolean và quy tắc thụt lề
Biểu thức Boolean trả về một trong hai giá trị `True` hoặc `False`. Python dùng **thụt lề 4 dấu cách (indentation)** sau dấu hai chấm `:` để xác định khối lệnh (thay vì cặp ngoặc `{}` như C/C++).

```python
u_luoi = 228.5
qua_ap = u_luoi > 242.0
thap_ap = u_luoi < 198.0
binh_thuong = (not qua_ap) and (not thap_ap)
```

### 2.1.2. Cấu trúc `if`, `if ... else`, `if ... elif ... else`

```python
nhiet_do = 78.5  # Độ C của cuộn dây động cơ

if nhiet_do >= 90.0:
    print("NGUY HIỂM: Ngắt nguồn động cơ khẩn cấp!")
elif nhiet_do >= 75.0:
    print("CẢNH BÁO: Nhiệt độ cao, bật quạt làm mát mức tối đa.")
elif nhiet_do >= 55.0:
    print("THÔNG BÁO: Bật quạt làm mát mức trung bình.")
else:
    print("BÌNH THƯỜNG: Động cơ vận hành ổn định.")
```

* Câu lệnh `pass` dùng làm lệnh giữ chỗ khi chưa viết thân khối điều kiện/hàm:
  ```python
  if trang_thai == "IDLE":
      pass  # Sẽ bổ sung logic chế độ tiết kiệm điện sau
  ```
* **Toán tử 3 ngôi (`if / else` trong phép gán):**
  ```python
  trang_thai_quat = "ON" if nhiet_do >= 60.0 else "OFF"
  ```

### 2.1.3. Lưu ý quan trọng khi so sánh số thực (`float`)
Do máy tính biểu diễn số thực theo chuẩn nhị phân IEEE 754, phép tính thập phân có thể sinh sai số cực nhỏ:

```python
print(0.1 + 0.2 == 0.3)          # False! Vì 0.1 + 0.2 = 0.30000000000000004
```

**Cách so sánh đúng trong tính toán kỹ thuật:** Sử dụng hàm `math.isclose()` hoặc kiểm tra trị tuyệt đối hiệu nhỏ hơn một ngưỡng dung sai $\varepsilon$:

```python
import math

a = 0.1 + 0.2
b = 0.3
print(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12))  # True
print(abs(a - b) < 1e-9)                                # True
```

---

## 2.2. Các cấu trúc lặp

### 2.2.1. Vòng lặp `for` và hàm `range()`
Dùng khi biết trước số lần lặp hoặc duyệt qua một tập giá trị.

* `range(n)`: tạo dãy $0, 1, \dots, n-1$.
* `range(start, stop, step)`: tạo dãy từ `start` đến nhỏ hơn `stop`, bước nhảy `step`.

```python
# Mô phỏng điện áp nạp tụ điện mạch RC: u_c(t) = E * (1 - exp(-t / tau))
import math

E = 12.0       # Điện áp nguồn (V)
tau = 0.5      # Hằng số thời gian tau = R * C (s)

for k in range(0, 11):
    t = k * 0.2  # Bước thời gian 0.2 s
    u_c = E * (1.0 - math.exp(-t / tau))
    print(f"t = {t:4.1f} s -> Uc = {u_c:6.3f} V")
```

### 2.2.2. Vòng lặp `while`
Dùng khi lặp theo điều kiện (ví dụ: lặp đến khi điện áp đạt 99% giá trị xác lập, hoặc lặp đến khi người dùng nhập giá trị hợp lệ).

```python
# Tìm thời điểm tụ nạp đạt 99% điện áp nguồn E
t = 0.0
dt = 0.01
u_c = 0.0
while u_c < 0.99 * E:
    t += dt
    u_c = E * (1.0 - math.exp(-t / tau))

print(f"Đạt 99% điện áp nguồn sau t = {t:.2f} s (lý thuyết ≈ 4.61*tau = {4.605*tau:.2f} s)")
```

### 2.2.3. Điều khiển vòng lặp: `break`, `continue` và vòng lặp lồng nhau
* `break`: Thoát ngay lập tức khỏi vòng lặp gần nhất (ví dụ: phát hiện quá dòng thì dừng phép đo).
* `continue`: Bỏ qua phần còn lại của lần lặp hiện tại, chuyển sang lần lặp kế tiếp (ví dụ: bỏ qua mẫu cảm biến bị nhiễu âm).
* `for / else` (hoặc `while / else`): Khối `else` chỉ chạy khi vòng lặp kết thúc tự nhiên mà **không gặp `break`**.
* **Vòng lặp lồng nhau:** Thường dùng để quét tổ hợp hai tham số (ví dụ quét cặp điện trở $R_1, R_2$ hoặc ma trận điểm ảnh ở Chương 5).

```python
# Quét tổ hợp điện trở chuẩn tìm cầu phân áp gần tỷ lệ mục tiêu 0.333 nhất
e6_values = [100, 150, 220, 330, 470, 680]
muc_tieu = 1 / 3
sai_so_min = float("inf")
cap_tot_nhat = (0, 0)

for r1 in e6_values:
    for r2 in e6_values:
        ty_le = r2 / (r1 + r2)
        sai_so = abs(ty_le - muc_tieu)
        if sai_so < sai_so_min:
            sai_so_min = sai_so
            cap_tot_nhat = (r1, r2)

print(f"Cặp tối ưu: R1={cap_tot_nhat[0]} Ω, R2={cap_tot_nhat[1]} Ω (sai số {sai_so_min:.4f})")
```

---

## 2.3. Hàm và Module trong Python

### 2.3.1. Khái niệm và cấu trúc tổng quát của hàm
Hàm (`function`) đóng gói một khối lệnh thực hiện một nhiệm vụ cụ thể để tái sử dụng, giúp mã nguồn gọn, dễ kiểm thử và dễ bảo trì.

```python
def tinh_tong_tro_rlc(r_ohm, l_henry, c_farad, f_hz=50.0):
    """
    Tính tổng trở phức Z của mạch RLC nối tiếp.

    Tham số:
        r_ohm (float): Điện trở (Ohm)
        l_henry (float): Độ tự cảm (H)
        c_farad (float): Điện dung (F)
        f_hz (float): Tần số nguồn (Hz), mặc định 50.0 Hz

    Trả về:
        complex: Tổng trở phức Z (Ohm)
    """
    import math
    omega = 2.0 * math.pi * f_hz
    z_l = 1j * omega * l_henry
    z_c = 1.0 / (1j * omega * c_farad)
    return complex(r_ohm, 0.0) + z_l + z_c
```

**Cách gọi hàm:**
* Gọi theo vị trí: `z1 = tinh_tong_tro_rlc(50, 0.1, 100e-6)` *(dùng mặc định `f_hz=50.0`)*.
* Gọi theo tên tham số (keyword arguments): `z2 = tinh_tong_tro_rlc(r_ohm=50, l_henry=0.1, c_farad=100e-6, f_hz=60.0)`.
* Một hàm Python có thể trả về **nhiều giá trị** cùng lúc dưới dạng tuple:
  ```python
  def tinh_cong_suat(u_v, i_a, cos_phi=1.0):
      s_va = u_v * i_a
      p_w = s_va * cos_phi
      return p_w, s_va

  p, s = tinh_cong_suat(220.0, 5.0, cos_phi=0.85)
  ```

### 2.3.2. Phạm vi biến (Local vs Global)
* **Biến cục bộ (Local variable):** Khai báo bên trong hàm, chỉ tồn tại trong thời gian hàm thực thi.
* **Biến toàn cục (Global variable):** Khai báo ngoài mọi hàm. Trong hàm có thể **đọc** biến toàn cục, nhưng muốn **sửa** biến toàn cục phải khai báo từ khóa `global`.
* **Khuyến nghị kỹ thuật:** Hạn chế dùng `global` để sửa trạng thái; hãy truyền dữ liệu qua tham số và nhận kết quả qua `return` để tránh lỗi ẩn khó tìm.

### 2.3.3. Biểu thức `lambda` và giới thiệu hàm đệ quy
* **`lambda`** là hàm ẩn danh viết gọn trên một dòng, thường dùng làm hàm chuyển đổi nhanh hoặc tiêu chí sắp xếp:
  ```python
  c_to_k = lambda tc: tc + 273.15
  print(c_to_k(25.0))  # 298.15
  ```
* **Hàm đệ quy** là hàm gọi lại chính nó với bài toán nhỏ hơn và phải có **điều kiện dừng** (base case):
  ```python
  def giai_thua(n):
      if n <= 1:
          return 1
      return n * giai_thua(n - 1)
  ```

### 2.3.4. Một số module chuẩn thường dùng trong kỹ thuật
* `math`: `sin`, `cos`, `tan`, `sqrt`, `exp`, `log10`, `radians`, `degrees`, `pi`, `isclose`.
* `cmath`: các hàm toán học cho số phức (`phase`, `polar`, `rect`).
* `time`: đo thời gian thực thi (`time.perf_counter()`), tạo độ trễ (`time.sleep(0.5)`).
* `random`: sinh số ngẫu nhiên hoặc mô phỏng nhiễu đo lường (`random.uniform(-0.5, 0.5)`, `random.gauss(0, 0.2)`).

---

## 2.4. Xử lý ngoại lệ (`try / except / else / finally`)

Trong hệ thống đo lường và tự động hóa, dữ liệu đầu vào có thể bị thiếu, sai định dạng (chuỗi rác từ cổng COM) hoặc gây chia cho 0. Nếu không xử lý ngoại lệ, chương trình sẽ bị sập (*crash*).

### Cú pháp đầy đủ
```python
try:
    # Khối mã có nguy cơ phát sinh lỗi
    u = float(input("Nhập điện áp U (V): "))
    r = float(input("Nhập điện trở R (Ohm): "))
    if r <= 0:
        raise ValueError("Điện trở phải lớn hơn 0!")
    i = u / r
except ValueError as err:
    print(f"Lỗi giá trị đầu vào: {err}")
except ZeroDivisionError:
    print("Lỗi: Điện trở không được bằng 0!")
else:
    # Chỉ chạy khi khối try KHÔNG xảy ra lỗi
    print(f"Dòng điện đo được: I = {i:.3f} A")
finally:
    # Luôn luôn chạy dù có lỗi hay không (dùng để đóng tệp, ngắt kết nối cổng COM)
    print("Kết thúc chu kỳ đo.")
```

**Một số ngoại lệ phổ biến cần nắm:**
* `ValueError`: Giá trị không hợp lệ khi chuyển đổi (ví dụ `float("24.5V")`).
* `ZeroDivisionError`: Chia cho số 0.
* `TypeError`: Thực hiện phép toán giữa hai kiểu không tương thích.
* `FileNotFoundError`: Không tìm thấy tệp khi đọc (dùng nhiều ở Chương 3).

---

## 2.5. Ví dụ tổng hợp Chương 2

Xem và chạy hai tệp mã nguồn mẫu đi kèm:
* [`code/chuong_02/vd01_dieu_khien_canh_bao.py`](./code/chuong_02/vd01_dieu_khien_canh_bao.py): Quét chuỗi giá trị dòng điện/nhiệt độ, áp dụng rẽ nhánh bảo vệ, `continue` bỏ qua mẫu lỗi và `break` ngắt khẩn cấp.
* [`code/chuong_02/vd02_ham_mo_phong_rc_va_ngoai_le.py`](./code/chuong_02/vd02_ham_mo_phong_rc_va_ngoai_le.py): Xây dựng bộ hàm mô phỏng nạp tụ mạch RC có nhiễu ngẫu nhiên (`random.gauss`) và xử lý ngoại lệ đầu vào.

---

## Tóm tắt Chương 2
* Luôn dùng `math.isclose()` hoặc ngưỡng sai số khi so sánh `float`.
* Chọn `for` khi biết số bước lặp và `while` khi lặp theo điều kiện hội tụ/kiểm tra hợp lệ.
* Tổ chức chương trình bằng hàm (`def`) kèm Docstring, tham số mặc định và tránh lạm dụng `global`.
* Luôn bọc thao tác nhập liệu và phép chia bằng `try / except` để chương trình bền vững trước dữ liệu lỗi.

---

## Câu hỏi ôn tập lý thuyết
1. Giải thích vì sao biểu thức `0.1 + 0.1 + 0.1 == 0.3` cho kết quả `False` trong Python và viết cách kiểm tra chính xác.
2. Phân biệt tác dụng của `break` và `continue` trong vòng lặp. Nêu một tình huống thực tế trong đo lường cảm biến dùng `continue` và một tình huống dùng `break`.
3. Sự khác nhau giữa việc dùng `print()` bên trong hàm và dùng `return` trả về giá trị từ hàm là gì?
4. Trong cấu trúc `try / except / else / finally`, khối `else` và khối `finally` khác nhau ở điểm nào?

---

## HƯỚNG DẪN THỰC HÀNH — LAB 2 & LAB 3 (6 giờ)

### LAB 2: Cấu trúc điều khiển và vòng lặp trong bài toán kỹ thuật (3 giờ)

**Bài 2.1: Hệ thống giám sát và phân loại chất lượng điện áp lưới (45 phút)**
Viết chương trình nhập điện áp lưới $U$ (V) và tần số $f$ (Hz), phân loại trạng thái theo quy chuẩn:
* Bình thường: $209 \le U \le 231$ V và $49.5 \le f \le 50.5$ Hz.
* Cảnh báo nhẹ: $198 \le U < 209$ V hoặc $231 < U \le 242$ V (nhưng tần số vẫn trong $[49.0, 51.0]$ Hz).
* Ngắt bảo vệ rơ-le: Các trường hợp còn lại (ghi rõ lý do: quá áp, thấp áp hay lệch tần số).

**Bài 2.2: Mô phỏng quá trình nạp và xả tụ điện mạch RC (60 phút)**
Cho nguồn $E = 5\text{ V}$, $R = 10\text{ k}\Omega$, $C = 100\,\mu\text{F}$ ($\tau = RC = 1\text{ s}$).
1. Dùng vòng lặp `for` in bảng giá trị $(t, u_C(t), i(t))$ với $t$ từ $0$ đến $5\text{ s}$, bước nhảy $\Delta t = 0.25\text{ s}$, biết $u_C(t) = E(1 - e^{-t/\tau})$ và $i(t) = \frac{E}{R} e^{-t/\tau}$.
2. Dùng vòng lặp `while` tìm thời điểm đầu tiên $t_1$ để $u_C$ đạt $95\% E$ (với bước $\Delta t = 0.001\text{ s}$).

**Bài 2.3: Quét dãy điện trở chuẩn E12 tìm cặp ghép song song tối ưu (75 phút)**
Cho dãy 12 giá trị điện trở chuẩn (đơn vị $\Omega$): `[100, 120, 150, 180, 220, 270, 330, 390, 470, 560, 680, 820]`.
* Nhập một giá trị điện trở mong muốn $R_{\text{target}}$ (ví dụ `135.0` $\Omega$).
* Dùng vòng lặp lồng nhau duyệt mọi cặp $(R_1, R_2)$ mắc song song ($R_{td} = \frac{R_1 R_2}{R_1 + R_2}$) để tìm cặp cho sai số tuyệt đối $|R_{td} - R_{\text{target}}|$ nhỏ nhất.
* In ra $R_1$, $R_2$, $R_{td}$ và sai số phần trăm (%).

---

### LAB 3: Xây dựng Hàm, Module và Xử lý ngoại lệ (3 giờ)

**Bài 3.1: Bộ hàm nhập liệu an toàn với `try / except` (45 phút)**
Viết hàm `nhap_so_thuc_duong(thong_bao)` lặp bằng `while True` kết hợp `try / except ValueError` để yêu cầu người dùng nhập lại liên tục cho đến khi nhận được một số thực lớn hơn 0. Kiểm thử hàm khi người dùng nhập chữ, chuỗi rỗng, số 0 và số âm.

**Bài 3.2: Thư viện hàm phân tích mạch điện (60 phút)**
Tạo một tệp module riêng tên `mach_dien.py` chứa tối thiểu 4 hàm (có Docstring đầy đủ):
* `tro_khang_rlc(r, l, c, f=50.0)` → trả về tổng trở phức `Z`.
* `tan_so_cong_huong(l, c)` → trả về $f_0$ (Hz); dùng `raise ValueError` nếu $L \le 0$ hoặc $C \le 0$.
* `he_so_cong_suat(z_phuc)` → trả về $\cos\varphi$ và chuỗi `"Cảm kháng"` / `"Dung kháng"` / `"Cộng hưởng"`.
* `cong_suat_xoay_chieu(u_rms, z_phuc)` → trả về bộ 3 giá trị `(P, Q, S)`.
Tạo tệp `main_lab3.py` thực hiện `import mach_dien`, sử dụng hàm ở Bài 3.1 để nhập dữ liệu an toàn và in báo cáo phân tích mạch.

**Bài 3.3: Mô phỏng bộ điều khiển PID rời rạc đơn giản bằng hàm (75 phút)**
Viết hàm `buoc_pid(setpoint, measured, prev_error, integral, kp, ki, kd, dt)` tính tín hiệu điều khiển:
$$u(k) = K_p e(k) + K_i \sum e \cdot \Delta t + K_d \frac{e(k) - e(k-1)}{\Delta t}$$
Áp dụng hàm trong vòng lặp 50 bước ($\Delta t = 0.1\text{ s}$) điều khiển nhiệt độ lò từ $25^\circ\text{C}$ lên $100^\circ\text{C}$ với mô hình đối tượng đơn giản `temp = temp + (0.05 * u - 0.02 * (temp - 25.0)) * dt`. In giá trị nhiệt độ và sai số theo từng bước và đo thời gian chạy mô phỏng bằng `time.perf_counter()`.
