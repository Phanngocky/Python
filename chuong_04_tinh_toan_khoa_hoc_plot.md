# CHƯƠNG 4: TÍNH TOÁN KHOA HỌC, XỬ LÝ TÍN HIỆU VÀ TRỰC QUAN HÓA DỮ LIỆU

**Thời lượng:** 8 giờ Lý thuyết + 9 giờ Thực hành (Tuần 9–12)  
**Mục tiêu chương:** Sau khi hoàn thành chương này, sinh viên có khả năng:
* Sử dụng mảng đa chiều `NumPy` (`ndarray`), phép toán vector hóa, ma trận và số phức để giải bài toán mạch điện xoay chiều và tính toán kỹ thuật tốc độ cao.
* Vẽ thành thạo biểu đồ kỹ thuật với `Matplotlib`: dạng sóng tín hiệu, đáp ứng quá độ theo thời gian, phổ tần số, đa biểu đồ (`subplots`) và xuất hình ảnh chất lượng báo cáo.
* Vận dụng `SciPy` để tính tích phân số, giải phương trình, thực hiện biến đổi Fourier nhanh (**FFT**) phân tích phổ tần và thiết kế bộ lọc số khử nhiễu tín hiệu đo.

---

## 4.1. Tính toán mảng, ma trận và số phức với NumPy *(LT: 3 | TH: 3)*

### 4.1.1. Mảng `ndarray` và các cách khởi tạo phổ biến
`NumPy` (Numerical Python) là nền tảng của toàn bộ hệ sinh thái tính toán khoa học và thị giác máy tính (ảnh trong OpenCV ở Chương 5 cũng chính là mảng `NumPy`). Mảng `ndarray` lưu dữ liệu đồng nhất kiểu trong vùng nhớ liên tục, cho tốc độ tính toán nhanh gấp nhiều lần vòng lặp `list` thuần Python.

```python
import numpy as np

# Tạo mảng từ list
a = np.array([10.0, 20.0, 30.0, 40.0])

# Tạo trục thời gian cho mô phỏng tín hiệu
t1 = np.arange(0.0, 0.04, 0.001)       # Từ 0 đến <0.04s, bước dt = 1ms
t2 = np.linspace(0.0, 0.04, 400)       # Đúng 400 điểm đều nhau trên [0, 0.04]

# Các mảng đặc biệt
z = np.zeros((3, 3))                   # Ma trận 3x3 toàn số 0
o = np.ones((2, 4))                    # Ma trận 2x4 toàn số 1
I = np.eye(3)                          # Ma trận đơn vị 3x3

print("shape:", z.shape, "| ndim:", z.ndim, "| dtype:", z.dtype)
```

### 4.1.2. Indexing, Slicing, Boolean Masking và Vector hóa
* **Vector hóa (Vectorization):** Thực hiện phép toán trực tiếp trên toàn bộ mảng mà **không cần viết vòng lặp `for`**:
  ```python
  t = np.linspace(0, 0.02, 1000)       # 1 chu kỳ lưới 50 Hz (T = 20 ms)
  u = 220 * np.sqrt(2) * np.sin(2 * np.pi * 50 * t)
  u_rms = np.sqrt(np.mean(u ** 2))     # Tính RMS chỉ trong 1 dòng!
  ```
* **Lọc bằng mặt nạ điều kiện (Boolean Masking):**
  ```python
  # Đếm số mẫu tín hiệu vượt quá 250 V
  vuot_nguong = u[u > 250.0]
  print("Số mẫu > 250V:", vuot_nguong.size)
  ```
* **Thống kê cơ bản:** `np.mean()`, `np.std()`, `np.min()`, `np.max()`, `np.argmax()` (vị trí cực đại).

### 4.1.3. Phép toán ma trận và số phức trong phân tích mạch xoay chiều
Trong NumPy:
* Toán tử `*` là nhân **từng phần tử** (*element-wise*); toán tử **`@`** (hoặc `np.dot`) là **nhân ma trận**.
* `np.linalg.solve(A, b)` giải trực tiếp hệ phương trình tuyến tính $A\mathbf{x} = \mathbf{b}$ — hỗ trợ hoàn hảo cho **ma trận số phức**!

**Ví dụ giải mạch xoay chiều 2 vòng (Phương pháp dòng điện vòng):**
Giả sử mạch 2 vòng ở tần số $f = 50\text{ Hz}$ có hệ phương trình tổng trở phức:
$$\begin{bmatrix} Z_{11} & -Z_{12} \\ -Z_{21} & Z_{22} \end{bmatrix} \begin{bmatrix} \dot{I}_1 \\ \dot{I}_2 \end{bmatrix} = \begin{bmatrix} \dot{E}_1 \\ 0 \end{bmatrix}$$

```python
import numpy as np

f = 50.0
w = 2 * np.pi * f
R1, R2, R3 = 10.0, 20.0, 15.0
L1, C2 = 0.05, 100e-6

Z1 = R1 + 1j * w * L1
Z2 = R2 + 1 / (1j * w * C2)
Z3 = complex(R3, 0)

Z_mat = np.array([
    [Z1 + Z3, -Z3],
    [-Z3,      Z2 + Z3]
], dtype=complex)

E_vec = np.array([220.0 + 0j, 0.0 + 0j], dtype=complex)
I_vong = np.linalg.solve(Z_mat, E_vec)

for idx, iv in enumerate(I_vong, start=1):
    print(f"I{idx} = {abs(iv):.3f} A ∠ {np.degrees(np.angle(iv)):.2f}°")
```

### 4.1.4. Đọc dữ liệu đo từ tệp CSV vào NumPy (và giới thiệu Pandas)
* Với dữ liệu thuần số (có dòng tiêu đề), có thể đọc trực tiếp bằng NumPy:
  ```python
  data = np.loadtxt("data/do_dien_ap.csv", delimiter=",", skiprows=1, usecols=(1, 2, 3))
  u_col, i_col, cos_col = data[:, 0], data[:, 1], data[:, 2]
  ```
* Nếu tệp CSV/Excel có nhiều cột văn bản lẫn số và cần làm sạch dữ liệu khuyết thiếu hoặc gom nhóm (`groupby`), có thể dùng thư viện `pandas`:
  ```python
  # (Tùy chọn nếu đã cài pandas)
  # import pandas as pd
  # df = pd.read_csv("data/do_dien_ap.csv")
  # print(df.describe())
  ```

---

## 4.2. Trực quan hóa dữ liệu kỹ thuật với Matplotlib *(LT: 3 | TH: 3)*

### 4.2.1. Kiến trúc `Figure` – `Axes`
`Matplotlib` có hai cách vẽ: kiểu nhanh `plt.plot(...)` và kiểu chuyên nghiệp **`fig, ax = plt.subplots(...)`** (khuyến nghị dùng vì dễ quản lý nhiều biểu đồ con và tùy biến chi tiết).
* **`Figure` (`fig`):** Khung ảnh tổng thể (toàn bộ tờ giấy vẽ).
* **`Axes` (`ax`):** Một hệ trục tọa độ bên trong `Figure` (có trục X, trục Y, tiêu đề, đường cong, chú thích).

### 4.2.2. Các loại biểu đồ phổ biến trong kỹ thuật

| Loại biểu đồ | Lệnh Matplotlib | Ứng dụng kỹ thuật |
| :--- | :--- | :--- |
| Biểu đồ đường | `ax.plot(t, y)` | Dạng sóng điện áp/dòng điện, đáp ứng quá độ hệ thống theo thời gian |
| Biểu đồ cột / thanh | `ax.bar(x, h)` | So sánh biên độ sóng hài, công suất từng tải/kênh |
| Biểu đồ phân tán | `ax.scatter(x, y)` | Đường đặc tuyến thực nghiệm $I$-$V$ của diode/pin mặt trời |
| Lược đồ tần suất | `ax.hist(x, bins=20)` | Phân bố sai số đo cảm biến, histogram mức xám của ảnh |
| Biểu đồ thân (rời rạc) | `ax.stem(f, amp)` | Phổ vạch rời rạc của tín hiệu số |
| Hiển thị ảnh | `ax.imshow(img)` | Hiển thị ảnh số / bản đồ nhiệt (dùng nhiều ở Chương 5) |

### 4.2.3. Chuẩn trình bày một biểu đồ báo cáo kỹ thuật
Một biểu đồ đạt chuẩn báo cáo khoa học/đồ án cần có đủ 5 yếu tố:
1. Tiêu đề rõ ràng (`ax.set_title(...)`).
2. Nhãn trục kèm **đơn vị đo** (`ax.set_xlabel("Thời gian t (ms)")`, `ax.set_ylabel("Điện áp u(t) (V)")`).
3. Chú thích đường cong (`label="..."` kết hợp `ax.legend()`).
4. Lưới hỗ trợ đọc giá trị (`ax.grid(True, linestyle="--", alpha=0.6)`).
5. Bố cục gọn (`fig.tight_layout()`) và xuất ảnh độ phân giải cao (`fig.savefig("hinh.png", dpi=200)`).

```python
import numpy as np
import matplotlib.pyplot as plt

t_ms = np.linspace(0, 40, 800)  # 0 đến 40 ms (2 chu kỳ 50 Hz)
t = t_ms * 1e-3
u_a = 311 * np.sin(2 * np.pi * 50 * t)
u_b = 311 * np.sin(2 * np.pi * 50 * t - 2 * np.pi / 3)
u_c = 311 * np.sin(2 * np.pi * 50 * t + 2 * np.pi / 3)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t_ms, u_a, label="Pha A", linewidth=1.8)
ax.plot(t_ms, u_b, label="Pha B", linewidth=1.8)
ax.plot(t_ms, u_c, label="Pha C", linewidth=1.8)
ax.set_title("Dạng sóng điện áp xoay chiều 3 pha (50 Hz)")
ax.set_xlabel("Thời gian t (ms)")
ax.set_ylabel("Điện áp tức thời u(t) (V)")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
# plt.show()
```

### 4.2.4. Đa biểu đồ (`subplots`)
Khi cần đặt song song hoặc xếp chồng nhiều tín hiệu (ví dụ: trên vẽ dạng sóng thời gian, dưới vẽ phổ tần số):

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))
ax1.plot(t_ms, u_a)
ax1.set_title("Miền thời gian")
ax2.hist(u_a, bins=25)
ax2.set_title("Phân bố biên độ")
fig.tight_layout()
```

---

## 4.3. SciPy cho bài toán kỹ thuật & xử lý tín hiệu cơ bản *(LT: 2 | TH: 3)*

`SciPy` xây dựng trên nền `NumPy`, cung cấp các thuật toán số chuyên sâu cho kỹ sư.

### 4.3.1. Tích phân số và giải phương trình phi tuyến
* **Tích phân số (`scipy.integrate.quad`):** Tính trực tiếp giá trị hiệu dụng RMS của dạng sóng bất kỳ theo định nghĩa $U_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T u^2(t)\,dt}$:
  ```python
  import numpy as np
  from scipy import integrate

  T = 0.02  # Chu kỳ 50 Hz
  u_func = lambda t: 311.127 * np.sin(2 * np.pi * 50 * t)
  tp, sai_so = integrate.quad(lambda t: u_func(t) ** 2, 0, T)
  u_rms = np.sqrt(tp / T)  # ≈ 220.0 V
  ```
* **Giải phương trình phi tuyến (`scipy.optimize.root`):** Ví dụ tìm điểm làm việc (điểm Q) của mạch diode nối tiếp điện trở thỏa phương trình $I_s(e^{V_D / V_T} - 1) - \frac{E - V_D}{R} = 0$.

### 4.3.2. Biến đổi Fourier nhanh (FFT) phân tích phổ tần
Tín hiệu thực tế thường là tổng của nhiều thành phần tần số (tần số cơ bản + sóng hài + nhiễu). `scipy.fft.rfft` (Real FFT cho tín hiệu thực) chuyển tín hiệu từ **miền thời gian** sang **miền tần số**:

```python
import numpy as np
from scipy.fft import rfft, rfftfreq

fs = 2000.0              # Tần số lấy mẫu 2000 Hz (thỏa định lý Nyquist fs > 2*f_max)
N = 2000                 # 1 giây dữ liệu -> độ phân giải tần số df = fs/N = 1 Hz
t = np.arange(N) / fs

# Tín hiệu gồm: 50 Hz (biên độ 10) + hài bậc 3 150 Hz (biên độ 3) + nhiễu 400 Hz (biên độ 2)
sig = 10 * np.sin(2 * np.pi * 50 * t) + 3 * np.sin(2 * np.pi * 150 * t) + 2 * np.sin(2 * np.pi * 400 * t)

freqs = rfftfreq(N, d=1.0 / fs)
amplitudes = (2.0 / N) * np.abs(rfft(sig))  # Chuẩn hóa về đúng biên độ đỉnh tín hiệu
```

### 4.3.3. Lọc tín hiệu số cơ bản với `scipy.signal`
Để giữ lại thành phần tín hiệu mong muốn (ví dụ 50 Hz) và loại bỏ nhiễu tần số cao (ví dụ 400 Hz và nhiễu trắng), ta thiết kế **bộ lọc thông thấp Butterworth** bằng `signal.butter` và áp dụng bằng `signal.filtfilt` (lọc xuôi-ngược nên **không gây trễ pha**):

```python
from scipy import signal

fc = 100.0                           # Tần số cắt 100 Hz
b, a = signal.butter(N=4, Wn=fc, btype="low", fs=fs)
sig_filtered = signal.filtfilt(b, a, sig)
```

---

## 4.4. Ví dụ tổng hợp Chương 4

Xem và chạy 3 tệp mã nguồn hoàn chỉnh (tự xuất biểu đồ PNG vào `data/output_c4/`):
* [`code/chuong_04/vd01_numpy_mach_xoay_chieu.py`](./code/chuong_04/vd01_numpy_mach_xoay_chieu.py): Giải mạch xoay chiều 2 vòng bằng ma trận số phức NumPy và kiểm tra định luật Kirchhoff.
* [`code/chuong_04/vd02_matplotlib_song_va_dap_ung.py`](./code/chuong_04/vd02_matplotlib_song_va_dap_ung.py): Vẽ đa biểu đồ (`subplots`) gồm dạng sóng 3 pha và đáp ứng quá độ bậc 2 của mạch RLC ở 3 chế độ tắt dần ($\zeta < 1$, $\zeta = 1$, $\zeta > 1$).
* [`code/chuong_04/vd03_scipy_fft_va_loc_tin_hieu.py`](./code/chuong_04/vd03_scipy_fft_va_loc_tin_hieu.py): Tạo tín hiệu 50 Hz bị lẫn hài bậc 3 + nhiễu cao tần, phân tích phổ FFT, lọc thông thấp Butterworth và vẽ biểu đồ so sánh 4 khung (trước/sau lọc ở cả miền thời gian và miền tần số).

---

## Tóm tắt Chương 4
* `NumPy` giúp vector hóa phép toán mảng, thao tác ma trận (`@`, `np.linalg.solve`) và số phức cực gọn cho mạch xoay chiều.
* `Matplotlib` (`fig, ax = plt.subplots()`) là công cụ chuẩn để vẽ dạng sóng, đáp ứng quá độ, phổ tần và lưu hình ảnh chất lượng cao.
* `SciPy` mở rộng khả năng tích phân số (`integrate`), giải phương trình (`optimize`), phân tích phổ (`fft.rfft`) và lọc tín hiệu không lệch pha (`signal.butter` + `filtfilt`).

---

## Câu hỏi ôn tập lý thuyết
1. Giải thích sự khác biệt giữa phép nhân `A * B` và `A @ B` đối với hai ma trận `NumPy` 2 chiều.
2. Tại sao khi phân tích phổ bằng FFT, tần số lấy mẫu $f_s$ phải thỏa mãn định lý Nyquist ($f_s > 2 f_{\max}$)? Nếu vi phạm sẽ xảy ra hiện tượng gì?
3. Trong `scipy.fft`, tại sao ta thường nhân kết quả `np.abs(rfft(x))` với hệ số `2 / N`?
4. Ưu điểm của `scipy.signal.filtfilt` so với `scipy.signal.lfilter` khi lọc dữ liệu đo đã lưu sẵn là gì?

---

## HƯỚNG DẪN THỰC HÀNH — LAB 6, LAB 7 & LAB 8 (9 giờ)

### LAB 6: NumPy và phân tích mạch điện xoay chiều (3 giờ)

**Bài 6.1: Vector hóa tính toán tín hiệu rời rạc (45 phút)**
Tạo trục thời gian $t$ dài 0.04 s với 1000 điểm. Tạo dạng sóng điện áp $u(t) = 220\sqrt{2}\sin(100\pi t)$ và dòng điện $i(t) = 10\sqrt{2}\sin(100\pi t - \pi/6)$. Dùng NumPy (không dùng vòng `for`) tính: công suất tức thời $p(t) = u(t)i(t)$, công suất trung bình $P$, giá trị $U_{\text{rms}}$, $I_{\text{rms}}$, và tỷ lệ phần trăm thời gian công suất $p(t) < 0$.

**Bài 6.2: Giải mạch cầu / mạch 3 vòng xoay chiều bằng ma trận số phức (75 phút)**
Thiết lập ma trận tổng trở phức $3 \times 3$ cho một mạch xoay chiều 3 vòng (gồm điện trở, cuộn cảm, tụ điện ở $f = 50\text{ Hz}$). Dùng `np.linalg.solve` tìm 3 dòng điện vòng phức $\dot{I}_1, \dot{I}_2, \dot{I}_3$, tính dòng trên từng nhánh chung, kiểm chứng lại tích `Z @ I` khớp với véc-tơ nguồn `E` bằng `np.allclose()`.

**Bài 6.3: Thống kê nhanh tệp CSV bằng NumPy (60 phút)**
Đọc tệp [`data/do_dien_ap.csv`](./data/do_dien_ap.csv) bằng `np.loadtxt`. Tính mảng công suất $P = U \cdot I \cdot \cos\varphi$, tìm thời điểm công suất đạt cực đại bằng `np.argmax()`, và lọc tất cả các mẫu có $U \notin [209, 231]$ bằng boolean masking.

---

### LAB 7: Trực quan hóa dữ liệu kỹ thuật với Matplotlib (3 giờ)

**Bài 7.1: Vẽ dạng sóng từ tệp dữ liệu đo CSV (60 phút)**
Đọc [`data/do_dien_ap.csv`](./data/do_dien_ap.csv), tạo hình gồm 2 biểu đồ xếp chồng (`subplots(2, 1, sharex=True)`):
* Khung trên: Biểu đồ điện áp theo thời gian kèm 2 đường nét đứt ngang màu đỏ đánh dấu ngưỡng an toàn 209 V và 231 V (`ax.axhline`).
* Khung dưới: Biểu đồ công suất tác dụng $P$ (W) theo thời gian (dạng biểu đồ cột hoặc đường có đánh dấu điểm `marker="o"`). Lưu ảnh `lab7_dien_ap.png`.

**Bài 7.2: Vẽ họ đường cong đáp ứng quá độ hệ thống bậc 2 (60 phút)**
Xét đáp ứng bước đơn vị của hệ bậc 2 với tần số tự nhiên $\omega_n = 10\text{ rad/s}$ ứng với 4 hệ số tắt dần $\zeta \in \{0.2, 0.5, 1.0, 1.5\}$ trên khoảng $t \in [0, 2]\text{ s}$. Vẽ cả 4 đường cong trên cùng một đồ thị, đánh dấu điểm vọt lố cực đại của đường $\zeta = 0.2$ bằng `ax.annotate(...)`.

**Bài 7.3: Vẽ đặc tuyến biên độ – pha (Bode cơ bản) của mạch lọc RC thông thấp (60 phút)**
Cho mạch lọc RC với $R = 1\text{ k}\Omega$, $C = 100\text{ nF}$, hàm truyền $H(j\omega) = \frac{1}{1 + j\omega RC}$. Dùng `np.logspace(1, 6, 500)` tạo trục tần số $f$ từ 10 Hz đến 1 MHz. Vẽ 2 khung `subplots`:
* Khung trên: Độ lợi biên độ theo dB ($20\log_{10}|H|$) với trục hoành logarit (`ax.semilogx`), đánh dấu tần số cắt $f_c = \frac{1}{2\pi RC}$ (tại $-3\text{ dB}$).
* Khung dưới: Góc pha (độ) theo tần số trên trục logarit.

---

### LAB 8: Phân tích phổ FFT và lọc tín hiệu số bằng SciPy (3 giờ)

**Bài 8.1: Tính giá trị RMS bằng tích phân số `scipy.integrate.quad` (45 phút)**
Cho dạng sóng có chứa sóng hài $u(t) = 220\sqrt{2}\sin(100\pi t) + 40\sqrt{2}\sin(300\pi t) + 20\sqrt{2}\sin(500\pi t)$. Tính $U_{\text{rms}}$ bằng `quad` trên 1 chu kỳ $T = 0.02\text{ s}$ và đối chiếu với công thức lý thuyết $\sqrt{U_1^2 + U_3^2 + U_5^2}$ và tính tổng độ méo hài (THD).

**Bài 8.2: Phân tích phổ FFT tín hiệu đa tần bị nhiễu (60 phút)**
Tạo tín hiệu với $f_s = 2000\text{ Hz}$, thời lượng $1\text{ s}$, gồm 3 thành phần hình sin (50 Hz, 150 Hz, 350 Hz) cộng nhiễu trắng Gaussian (`np.random.normal(0, 1.5, N)`).
1. Dùng `scipy.fft.rfft` và `rfftfreq` tính phổ biên độ.
2. Tự động tìm và in ra 3 tần số có đỉnh biên độ lớn nhất (gợi ý dùng `scipy.signal.find_peaks`).
3. Vẽ dạng sóng (zoom 0–0.06 s) và phổ tần (0–500 Hz).

**Bài 8.3: Thiết kế bộ lọc thông thấp và thông dải với `scipy.signal.butter` (75 phút)**
Từ tín hiệu nhiễu ở Bài 8.2:
1. Thiết kế bộ lọc thông thấp Butterworth bậc 4 với tần số cắt $f_c = 100\text{ Hz}$, áp dụng `filtfilt` để tách riêng thành phần 50 Hz.
2. Thiết kế thêm bộ lọc thông dải (`btype="bandpass"`, `Wn=[120, 180]`) để tách riêng hài bậc 3 (150 Hz).
3. Vẽ biểu đồ 3 khung so sánh tín hiệu gốc bị nhiễu, tín hiệu sau lọc thông thấp và tín hiệu sau lọc thông dải; lưu ảnh `lab8_loc_tin_hieu.png`.
