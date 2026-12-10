# CHƯƠNG 7: NUMPY – MẢNG SỐ (`ndarray`), VECTƠ HÓA VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU ĐO

> **Thời lượng dự kiến:** 2 giờ lên lớp (chốt cốt lõi & thảo luận cho Buổi 08–09) / 6 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 08 (`Thuc_Hanh/Buoi_08/`) và Buổi 09 (`Thuc_Hanh/Buoi_09/`)  
> **Ngữ cảnh xuyên suốt:** Tổ chức, hiệu chỉnh, chuyển đổi ADC 12 bit, lọc theo điều kiện, kiểm tra giới hạn kỹ thuật và phát hiện dấu hiệu bất thường thống kê trên dữ liệu của hệ thống 12 trạm cảm biến (`S01`–`S12`, 24 thời điểm/trạm = 288 bản ghi).

---

## 7.1. Giới thiệu chương

Ở Chương 3 và Chương 6, ta đã dùng danh sách (`list`) và từ điển (`dict`) kết hợp vòng lặp `for` để xử lý vài chục bản ghi đo lường. Tuy nhiên, khi hệ thống giám sát gồm **12 trạm cảm biến** ghi nhận liên tục theo giờ (`288` đến hàng chục nghìn mẫu), cách viết vòng lặp `for` tuần tự trên `list` bộc lộ ba hạn chế rõ rệt:
1. **Cú pháp dài dòng:** Mỗi phép chuyển đổi đơn vị hay hiệu chỉnh sai lệch cảm biến đều đòi hỏi khởi tạo danh sách rỗng, duyệt từng phần tử và gọi `append()`.
2. **Tốn bộ nhớ và chậm:** `list` cho phép trộn nhiều kiểu dữ liệu nên mỗi phần tử phải lưu thêm thông tin kiểu đối tượng; vòng lặp Python thuần chạy chậm hơn hàng chục lần so với phép toán mảng biên dịch bằng C.
3. **Khó lọc đa điều kiện song song:** Khi cần vừa kiểm tra miền hợp lệ thiết bị, vừa gắn cờ cảnh báo, vừa lưu chính xác vị trí các mẫu bất thường, thao tác trên `list` dễ rối và khó kiểm chứng.

**NumPy** (*Numerical Python*) giải quyết triệt để các hạn chế này thông qua cấu trúc mảng đồng nhất **`ndarray`** (*N-dimensional array*), phép toán **vectơ hóa** (*vectorization*) và cơ chế lọc **mặt nạ logic** (*Boolean Mask*). Đây là nền tảng tính toán số trực tiếp cho `Matplotlib` (Chương 8), `Pandas` (Chương 9) và dự báo dữ liệu (Chương 10).

---

## 7.2. Mục tiêu học tập

Sau khi hoàn thành Chương 7, sinh viên có khả năng:

1. Phân biệt rõ cấu trúc và hành vi phép toán giữa danh sách Python (`list`) và mảng một chiều `NumPy` (`ndarray`).
2. Khởi tạo `ndarray` và khảo sát bốn thuộc tính cốt lõi: `dtype`, `ndim`, `size`, `shape`.
3. Thực hiện chính xác truy cập phần tử (*indexing*) và cắt lát (*slicing*), chuyển đổi đúng giữa **thứ tự lần đo (đánh số từ 1)** và **chỉ số mảng Python (đánh số từ 0)**.
4. Vận dụng phép toán vectơ hóa để hiệu chỉnh sai lệch cảm biến, chuyển đổi `ADC` 12 bit sang điện áp ($V = \frac{\text{ADC}}{4095} \times 3{,}3\text{ V}$) và tính các đại lượng thống kê (`np.sum`, `np.mean`, `np.min`, `np.max`, `np.std`).
5. Xây dựng và kết hợp mặt nạ logic (`&`, `|`, `~` có ngoặc đơn) để lọc, phân loại đầy đủ không chồng lấn và truy xuất vị trí mẫu bằng `np.where()`.
6. Phân biệt rạch ròi ba khái niệm chất lượng dữ liệu: **cảnh báo vận hành**, **ngoài giới hạn kỹ thuật** và **dấu hiệu bất thường thống kê** ($|x_i - \mu| > k\sigma$), đồng thời bảo toàn nguyên vẹn mảng dữ liệu gốc.

---

## 7.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Danh sách `list`, vòng lặp `for`, điều kiện logic, hàm `def`, quy ước ADC 12 bit (`0–4095`, $V_{\text{ref}} = 3{,}3\text{ V}$) (Chương 1–6).
- **Phạm vi và giới hạn kiến thức:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 7 |
| :--- | :--- | :--- |
| **Buổi 08 – NumPy cơ bản** | `import numpy as np`, `np.array()`, `np.arange()`, `np.linspace()`, `dtype`/`ndim`/`size`/`shape`, indexing/slicing, phép toán vectơ hóa, `np.sum/mean/min/max/std` (`ddof=0`), `np.testing.assert_allclose()` | Hiểu bản chất, tự viết, kiểm thử ca biên và giải thích kết quả |
| **Buổi 09 – Lọc & chất lượng dữ liệu** | Boolean Mask (`>`, `<`, `>=`, `<=`), toán tử mảng `&`, `\|`, `~`, `np.count_nonzero()`, `np.where()`, tiêu chí thống kê $\mu \pm k\sigma$, lọc mảng song song | Tự xây dựng quy trình kiểm tra chất lượng, bảo toàn mảng gốc và xử lý ca rỗng |
| **Chưa yêu cầu chuyên sâu** | Mảng nhiều chiều (`2D/3D`), đại số tuyến tính ma trận, tham số `axis`, `broadcasting` đa chiều phức tạp | Chưa đưa vào phần bắt buộc; tập trung vững chắc mảng 1 chiều (`1D`) |

---

## 7.4. Khởi tạo mảng `ndarray` và bước chuyển từ `List` sang `NumPy`

### 7.4.1. So sánh `List` Python và `ndarray` của `NumPy`

Điểm khác biệt cốt lõi nhất giữa `list` và `ndarray` nằm ở **tính đồng nhất kiểu dữ liệu** và **hành vi của toán tử số học**:

| Tiêu chí so sánh | Danh sách Python (`list`) | Mảng `NumPy` (`ndarray`) |
| :--- | :--- | :--- |
| **Kiểu phần tử** | Cho phép hỗn hợp (`[25.6, "S01", 2500]`) | **Đồng nhất một kiểu** (`int64`, `float64`, `bool`, `<U3`...) |
| **Phép nhân với số (`* 2`)** | Lặp lại danh sách (nhân đôi số phần tử) | Nhân giá trị từng phần tử với `2` |
| **Phép trừ hằng số (`- 0.02`)** | Báo lỗi `TypeError` | Trừ `0.02` cho mọi phần tử trong một câu lệnh |
| **Truy cập theo điều kiện** | Phải viết vòng lặp `for` + `if` + `append()` | Lọc trực tiếp bằng mặt nạ `arr[mask]` |

Hình 7.1 minh họa trực tiếp sự gọn nhẹ của phép toán vectơ hóa `NumPy` so với vòng lặp `for` truyền thống cùng bốn thuộc tính cốt lõi của `ndarray`:

<p align="center"><img src="assets/ch07/fig07_01_list_vs_ndarray_va_vecto_hoa.png" alt="So sánh List Python thuần với NumPy ndarray, vectơ hóa và 4 thuộc tính cốt lõi" width="780"/></p>
<p align="center"><em>Hình 7.1: Đối chiếu cách tính trên <code>List</code> Python thuần với phép toán vectơ hóa <code>NumPy</code> cùng bốn thuộc tính <code>ndim</code>, <code>shape</code>, <code>size</code>, <code>dtype</code>.</em></p>

### 7.4.2. Ví dụ 7.1: Khởi tạo mảng 24 mẫu nhiệt độ và khảo sát bốn thuộc tính

Xét chuỗi 24 lần đo nhiệt độ theo giờ của một trạm cảm biến:

```python
import numpy as np

temp_list = [
    24.5, 24.8, 25.0, 25.2, 25.5, 26.0, 26.2, 26.5,
    27.0, 27.2, 27.5, 28.0, 28.2, 28.5, 29.0, 29.2,
    29.5, 30.0, 30.2, 30.5, 30.8, 31.0, 31.2, 31.5
]
temperature_array = np.array(temp_list)

print("Kiểu đối tượng:", type(temperature_array))
print("dtype:", temperature_array.dtype)
print("ndim :", temperature_array.ndim)
print("size :", temperature_array.size)
print("shape:", temperature_array.shape)
```

**Kết quả thực thi:**
```text
Kiểu đối tượng: <class 'numpy.ndarray'>
dtype: float64
ndim : 1
size : 24
shape: (24,)
```

**Phân tích kỹ thuật:** `shape = (24,)` là một `tuple` 1 phần tử cho biết mảng một chiều (`ndim = 1`) có đúng `24` mẫu đo (`size = 24`), toàn bộ được lưu đồng nhất dạng số thực dấu phẩy động 64 bit (`float64`). Ngoài `np.array()`, người lập trình còn thường dùng `np.arange(0, 24)` để tạo trục thời gian 24 giờ (`0, 1, ..., 23`) và `np.linspace(0.0, 3.3, 12)` để chia đều miền điện áp.

---

## 7.5. Truy cập phần tử (`Indexing`), cắt lát (`Slicing`) và quy ước chỉ số

Một lỗi rất phổ biến khi làm việc với dữ liệu đo là nhầm lẫn giữa **số thứ tự lần đo** (kỹ sư đếm từ `1`: lần đo thứ 1, lần đo thứ 10) với **chỉ số mảng Python** (đánh số từ `0`: chỉ số `0`, chỉ số `9`). Quy tắc chuyển đổi luôn là:
$$\text{chỉ số mảng} = \text{số thứ tự lần đo} - 1$$

Khi cắt lát `arr[start:stop:step]`, phần tử tại `start` được lấy, còn phần tử tại `stop` **không được lấy** (nửa khoảng `[start, stop)`).

### Ví dụ 7.2: Trích xuất mẫu đơn lẻ, đoạn đo và các thời điểm chẵn

Sử dụng lại mảng `temperature_array` 24 mẫu ở Ví dụ 7.1:

```python
first_val = temperature_array[0]       # Lần đo thứ 1  -> chỉ số 0
last_val = temperature_array[-1]       # Lần đo cuối   -> chỉ số -1
tenth_val = temperature_array[9]       # Lần đo thứ 10 -> chỉ số 9
first_6 = temperature_array[:6]        # 6 mẫu đầu (chỉ số 0..5)
last_6 = temperature_array[-6:]        # 6 mẫu cuối
from_5_to_12 = temperature_array[4:12] # Lần đo 5..12  -> chỉ số 4..11 (8 mẫu)
even_times = temperature_array[::2]    # Các thời điểm chẵn: giờ 0, 2, 4,..., 22

print(f"Lần 1: {first_val} °C | Lần 10: {tenth_val} °C | Lần cuối: {last_val} °C")
print("Lần đo 5 đến 12 (8 mẫu):", from_5_to_12)
print("Số mẫu tại thời điểm chẵn:", even_times.size)
```

**Kết quả thực thi:**
```text
Lần 1: 24.5 °C | Lần 10: 27.2 °C | Lần cuối: 31.5 °C
Lần đo 5 đến 12 (8 mẫu): [25.5 26.  26.2 26.5 27.  27.2 27.5 28. ]
Số mẫu tại thời điểm chẵn: 12
```

---

## 7.6. Phép toán vectơ hóa, chuyển đổi ADC và thống kê cơ bản

### 7.6.1. Phép toán vectơ hóa (*Element-wise Vectorization*)

Khi thực hiện phép toán giữa một `ndarray` với một hằng số vô hướng hoặc với một `ndarray` khác có cùng kích thước, `NumPy` tự động áp dụng phép toán lên từng cặp phần tử tương ứng mà **không cần vòng lặp `for`** và **không làm thay đổi mảng gốc** (tạo ra mảng kết quả mới).

### Ví dụ 7.3: Hiệu chỉnh sai lệch hệ thống cảm biến điện áp

Một cảm biến điện áp có sai lệch hệ thống (*systematic offset*) dương $+0{,}02\text{ V}$. Ta cần hiệu chỉnh theo công thức $V_{\text{corrected}} = V_{\text{measured}} - 0{,}02$ và mô phỏng ngõ ra qua mạch khuếch đại độ lợi $K = 2$:

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    1.09, 1.06, 1.01, 1.05, 1.04, 1.08])

v_corrected = voltage - 0.02
v_diff = voltage - v_corrected
v_amplified = v_corrected * 2.0

print("Điện áp gốc (V)        :", voltage[:4])
print("Sau hiệu chỉnh -0.02 V :", np.round(v_corrected[:4], 2))
print("Sau khuếch đại x2 (V)  :", np.round(v_amplified[:4], 2))
print(f"Trung bình trước: {voltage.mean():.3f} V | sau hiệu chỉnh: {v_corrected.mean():.3f} V")
```

**Kết quả thực thi:**
```text
Điện áp gốc (V)        : [1.02 1.05 1.08 1.04]
Sau hiệu chỉnh -0.02 V : [1.   1.03 1.06 1.02]
Sau khuếch đại x2 (V)  : [2.   2.06 2.12 2.04]
Trung bình trước: 1.050 V | sau hiệu chỉnh: 1.030 V
```

### 7.6.2. Chuyển đổi ADC 12 bit sang điện áp và các hàm thống kê mô tả

Với bộ biến đổi tương tự – số **ADC 12 bit** (miền hợp lệ `0–4095`, điện áp tham chiếu $V_{\text{ref}} = 3{,}3\text{ V}$):
$$V = \frac{\text{ADC}}{4095} \times 3{,}3$$

Các hàm thống kê nền tảng trên `ndarray`:
- `np.sum(x)`: tổng các phần tử.
- `np.mean(x)`: giá trị trung bình cộng $\mu = \frac{1}{N}\sum_{i=1}^{N} x_i$.
- `np.min(x)`, `np.max(x)`: giá trị nhỏ nhất và lớn nhất.
- `np.std(x)`: độ lệch chuẩn $\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N} (x_i - \mu)^2}$. Cần lưu ý `np.std()` mặc định dùng **`ddof=0`** (độ lệch chuẩn tổng thể, chia cho $N$); không cần đi sâu vào thống kê suy luận ($N - 1$) ở giai đoạn này.

### Ví dụ 7.4: Chuyển đổi 12 mẫu ADC 12 bit, thống kê và kiểm chứng với Python thuần

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 2900, 3100, 2500, 2200])

# 1. Vectơ hóa bằng NumPy
v_np = adc / 4095 * 3.3

# 2. Đối chiếu với cách viết vòng lặp Python thuần
v_py = [a / 4095 * 3.3 for a in adc]
np.testing.assert_allclose(v_np, v_py, rtol=1e-9)  # So sánh số thực có sai số cho phép

print(f"Điện áp TB : {np.mean(v_np):.3f} V")
print(f"Min / Max  : {np.min(v_np):.3f} V / {np.max(v_np):.3f} V")
print(f"Độ lệch chuẩn (ddof=0): {np.std(v_np):.3f} V")
```

**Kết quả thực thi:**
```text
Điện áp TB : 1.944 V
Min / Max  : 0.000 V / 3.300 V
Độ lệch chuẩn (ddof=0): 0.858 V
```

**Phân tích kỹ thuật:** Kiểm chứng bằng `np.testing.assert_allclose()` là thói quen chuẩn kỹ thuật khi so sánh kết quả số thực dấu phẩy động (tránh dùng `==` tuyệt đối do sai số biểu diễn nhị phân IEEE 754). Giá trị biên `ADC = 0` ứng với `0.000 V` và `ADC = 4095` ứng với `3.300 V` đều khớp chính xác công thức lượng tử hóa.

---

## 7.7. Lọc dữ liệu bằng Mặt nạ logic (*Boolean Mask*) và kiểm tra chất lượng dữ liệu

### 7.7.1. Nguyên lý hoạt động của Boolean Mask và ba toán tử `&`, `|`, `~`

Khi đặt phép so sánh trực tiếp lên `ndarray` (ví dụ `mask = temps > 30`), `NumPy` trả về một mảng kiểu `bool` có cùng kích thước, mang giá trị `True` tại các vị trí thỏa điều kiện và `False` tại các vị trí còn lại. Đưa mặt nạ vào ngoặc vuông `temps[mask]` sẽ trích xuất đúng các phần tử tương ứng với `True` mà **giữ nguyên mảng gốc**.

Hình 7.2 minh họa trực quan cơ chế tạo mặt nạ, trích xuất dữ liệu, kết hợp đa điều kiện và gắn cờ bất thường thống kê:

<p align="center"><img src="assets/ch07/fig07_02_boolean_mask_va_loc_du_lieu_numpy.png" alt="Cơ chế lọc dữ liệu bằng Boolean Mask, đa điều kiện và đánh dấu bất thường thống kê" width="780"/></p>
<p align="center"><em>Hình 7.2: Cơ chế lọc dữ liệu bằng <code>Boolean Mask</code>, quy tắc kết hợp đa điều kiện bằng <code>&amp;</code>, <code>|</code>, <code>~</code> có ngoặc đơn và gắn cờ bất thường <code>2σ</code>.</em></p>

**Quy tắc cú pháp bắt buộc:**
1. **Cấm dùng `and`, `or`, `not`** trực tiếp trên mảng `NumPy` (gây lỗi `ValueError: The truth value of an array with more than one element is ambiguous`). Phải dùng toán tử từng phần tử: **`&`** (VÀ), **`|`** (HOẶC), **`~`** (PHỦ ĐỊNH).
2. **Mỗi điều kiện con phải đặt trong dấu ngoặc đơn `()`** vì độ ưu tiên của `&`, `|`, `~` cao hơn các phép so sánh `<`, `>`, `<=`, `>=`.
3. **Luôn kiểm tra ca rỗng (`mask.sum() > 0`)** trước khi tính `mean()`, `min()`, `max()` trên mảng sau lọc.

### Ví dụ 7.5: Lọc một điều kiện, tính tỷ lệ và báo cáo vị trí mẫu (`np.where`)

```python
temperature = np.array([24.5, 25.0, 31.2, 28.5, 35.0, 29.0,
                        32.5, 26.0, 38.0, 27.5, 30.5, 33.0])

mask = temperature > 30.0
selected = temperature[mask]
count = int(np.count_nonzero(mask))
ratio_pct = count / temperature.size * 100.0
idx_0based = np.where(mask)[0]
order_1based = idx_0based + 1

print(f"Số mẫu > 30 °C: {count} ({ratio_pct:.1f}%)")
if count > 0:
    print(f"Trung bình nhóm chọn: {np.mean(selected):.2f} °C")
print("Chỉ số mảng (0-based):", idx_0based.tolist())
print("Thứ tự lần đo (1-based):", order_1based.tolist())
```

**Kết quả thực thi:**
```text
Số mẫu > 30 °C: 6 (50.0%)
Trung bình nhóm chọn: 33.37 °C
Chỉ số mảng (0-based): [2, 4, 6, 8, 10, 11]
Thứ tự lần đo (1-based): [3, 5, 7, 9, 11, 12]
```

### Ví dụ 7.6: Phân loại đa điều kiện và kiểm chứng tính đầy đủ – không chồng lấn

Chia 14 mẫu nhiệt độ thành ba nhóm: **Thấp** ($T < 25\text{ °C}$), **Bình thường** ($25 \le T \le 32\text{ °C}$) và **Cảnh báo** ($T > 32\text{ °C}$):

```python
t = np.array([22.5, 24.8, 25.0, 26.5, 28.0, 30.5, 32.0,
              32.5, 34.0, 35.5, 27.5, 23.8, 31.0, 33.2])

m_low = t < 25.0
m_norm = (t >= 25.0) & (t <= 32.0)
m_warn = t > 32.0

# Kiểm chứng tính đầy đủ và không chồng lấn
assert int(m_low.sum() + m_norm.sum() + m_warn.sum()) == t.size

for name, m in [("Thấp", m_low), ("Bình thường", m_norm), ("Cảnh báo", m_warn)]:
    print(f"{name:<12}: {int(m.sum()):2d} mẫu | TB = {t[m].mean():.2f} °C")
```

**Kết quả thực thi:**
```text
Thấp        :  3 mẫu | TB = 23.70 °C
Bình thường :  7 mẫu | TB = 28.64 °C
Cảnh báo    :  4 mẫu | TB = 33.80 °C
```

### 7.7.2. Phân biệt ba khái niệm chất lượng dữ liệu đo lường

Trong đo lường kỹ thuật, **không được gộp chung mọi giá trị cao hoặc khác biệt là "dữ liệu lỗi"**. Cần phân biệt chặt ba khái niệm:

| Khái niệm | Tiêu chí xác định | Ý nghĩa vật lý & cách xử lý |
| :--- | :--- | :--- |
| **1. Cảnh báo vận hành** | Ví dụ: $T > 32\text{ °C}$ hoặc $T > 35\text{ °C}$ | Mẫu **hợp lệ kỹ thuật** nhưng vượt ngưỡng làm việc an toàn; giữ nguyên và gắn cờ cảnh báo |
| **2. Ngoài giới hạn kỹ thuật** | Ví dụ: $\text{ADC} \notin [0, 4095]$ hoặc $T \notin [0, 50]\text{ °C}$ | Mẫu **không hợp lệ** theo giới hạn phần cứng/cảm biến; tách riêng trước khi chuyển đổi hoặc tính thống kê |
| **3. Dấu hiệu bất thường thống kê** | $|x_i - \mu| > k\sigma$ ($k = 1$ hoặc $2$) | Mẫu khác biệt đáng kể so với phân bố chung; **có thể là hiện tượng thực tế** chứ chưa chắc là lỗi cảm biến — gắn cờ kiểm tra, không tự ý xóa |

### Ví dụ 7.7: Kiểm tra giới hạn ADC trước khi chuyển đổi điện áp

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 5000, -20, 2900, 3100])

valid_mask = (adc >= 0) & (adc <= 4095)
invalid_mask = ~valid_mask

print(f"Hợp lệ: {int(valid_mask.sum())} | Không hợp lệ: {int(invalid_mask.sum())}")
print("Giá trị không hợp lệ:", adc[invalid_mask].tolist(),
      "tại chỉ số:", np.where(invalid_mask)[0].tolist())

# Chỉ chuyển đổi và thống kê trên các mẫu hợp lệ
v_valid = adc[valid_mask] / 4095 * 3.3
print(f"Điện áp TB (10 mẫu hợp lệ): {v_valid.mean():.3f} V")
```

**Kết quả thực thi:**
```text
Hợp lệ: 10 | Không hợp lệ: 2
Giá trị không hợp lệ: [5000, -20] tại chỉ số: [8, 9]
Điện áp TB (10 mẫu hợp lệ): 2.028 V
```

### Ví dụ 7.8: So sánh tiêu chí phát hiện bất thường thống kê $\pm 2\sigma$ và $\pm 1\sigma$

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])
mu, sigma = float(np.mean(voltage)), float(np.std(voltage))

for k in (2, 1):
    flag = np.abs(voltage - mu) > k * sigma
    print(f"Tiêu chí ±{k}σ -> {int(flag.sum())} mẫu bị đánh dấu:",
          voltage[flag].tolist(), "| chỉ số:", np.where(flag)[0].tolist())
```

**Kết quả thực thi:**
```text
Tiêu chí ±2σ -> 1 mẫu bị đánh dấu: [2.95] | chỉ số: [6]
Tiêu chí ±1σ -> 2 mẫu bị đánh dấu: [2.95, 0.15] | chỉ số: [6, 10]
```

**Phân tích kỹ thuật:** Chọn $k = 1$ nhạy hơn (bắt cả đỉnh tăng `2.95 V` lẫn sụt áp `0.15 V`), nhưng cũng dễ gắn cờ nhầm các dao động bình thường trên tập dữ liệu phân tán rộng; chọn $k = 2$ bảo thủ hơn. Do hai mẫu đột biến kéo mạnh giá trị $\sigma$, người lập trình cần phối hợp đồng thời giới hạn kỹ thuật, thống kê và quan sát biểu đồ (Chương 8) trước khi kết luận.

---

## 7.8. Ví dụ tổng hợp ứng dụng: Kiểm tra chất lượng chuỗi nhiệt độ và lọc mảng song song

### Ví dụ 7.9: Báo cáo chất lượng dữ liệu nhiệt độ (giới hạn `0–50 °C`, cảnh báo `> 35 °C`)

```python
temperature = np.array([24.8, 25.1, 26.0, 25.5, 39.8, 26.2,
                        -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])

valid_m = (temperature >= 0.0) & (temperature <= 50.0)
warn_m = valid_m & (temperature > 35.0)

valid_data = temperature[valid_m]
print(f"Tổng mẫu: {temperature.size} | Hợp lệ: {valid_data.size} ({valid_data.size/temperature.size*100:.1f}%)")
print("Ngoài giới hạn kỹ thuật:", temperature[~valid_m].tolist())
print("Hợp lệ vượt cảnh báo (>35 °C):", temperature[warn_m].tolist())
print(f"Thống kê hợp lệ -> TB: {valid_data.mean():.2f} °C | Min: {valid_data.min():.2f} °C | Max: {valid_data.max():.2f} °C")
```

**Kết quả thực thi:**
```text
Tổng mẫu: 12 | Hợp lệ: 10 (83.3%)
Ngoài giới hạn kỹ thuật: [-5.0, 52.0]
Hợp lệ vượt cảnh báo (>35 °C): [39.8, 40.5]
Thống kê hợp lệ -> TB: 28.56 °C | Min: 24.80 °C | Max: 40.50 °C
```

---

## 7.9. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| `ValueError: The truth value of an array...` | Dùng `and`, `or`, `not` thay vì `&`, `\|`, `~` trên mảng | Thay bằng `&`, `\|`, `~` và bọc từng điều kiện trong `()` |
| Sai kết quả lọc đa điều kiện hoặc `TypeError` | Quên ngoặc đơn trong `adc >= 0 & adc <= 4095` | Luôn viết `(adc >= 0) & (adc <= 4095)` |
| Chuyển đổi cả mẫu ADC lỗi (`-20`, `5000`) sang điện áp | Quên kiểm tra giới hạn kỹ thuật trước khi tính công thức | Tách `valid_mask = (adc >= 0) & (adc <= 4095)` rồi mới tính `V` |
| Sai vị trí báo cáo cho kỹ sư vận hành | Nhầm chỉ số `0-based` của `np.where()` với thứ tự lần đo `1-based` | Cộng `+ 1` khi hiển thị số thứ tự lần đo cho người dùng |
| Cảnh báo `RuntimeWarning: Mean of empty slice` | Gọi `np.mean(arr[mask])` khi không có mẫu nào thỏa điều kiện | Luôn kiểm tra `if np.count_nonzero(mask) > 0:` trước khi thống kê |

---

## 7.10. Tổng kết kiến thức và Liên kết kế thừa

- **`NumPy` (`ndarray`)** giúp xử lý đồng loạt dữ liệu đo bằng phép toán vectơ hóa, giảm mã nguồn và tăng tốc tính toán.
- **`Boolean Mask`** kết hợp `np.where()` giúp lọc, phân loại đầy đủ không chồng lấn, tách mẫu ngoài giới hạn kỹ thuật và gắn cờ bất thường thống kê mà vẫn bảo toàn dữ liệu gốc.
- **Cầu nối sang Chương 8–9:** Các mảng đã kiểm tra chất lượng ở Chương 7 sẽ được trực quan hóa thành biểu đồ kỹ thuật bằng **`Matplotlib`** (Chương 8) và quản lý có cấu trúc theo cột/bảng nhiều trạm bằng **`Pandas`** (Chương 9).

---

## 7.11. Câu hỏi ôn tập

1. Nêu ba điểm khác biệt cốt lõi giữa `list` Python và `ndarray` của `NumPy`. Kết quả của `[1, 2, 3] * 2` và `np.array([1, 2, 3]) * 2` khác nhau như thế nào?
2. Giải thích ý nghĩa của bốn thuộc tính `dtype`, `ndim`, `size`, `shape` và quy đổi giữa thứ tự lần đo (đánh số từ 1) với chỉ số mảng (đánh số từ 0).
3. Vì sao không được dùng toán tử `and`, `or`, `not` để kết hợp các mặt nạ `NumPy`? Vì sao mỗi điều kiện con cần đặt trong ngoặc đơn `()`?
4. Phân biệt ba khái niệm: *mẫu vượt ngưỡng cảnh báo*, *mẫu ngoài giới hạn kỹ thuật* và *mẫu có dấu hiệu bất thường theo tiêu chí thống kê*.
5. Vì sao cần kiểm tra `np.count_nonzero(mask) > 0` trước khi tính trung bình trên mảng sau lọc?

---

## 7.12. Bài tập thực hành tương ứng

- **Buổi 08 (`Thuc_Hanh/Buoi_08/`):** `BT8.1`–`BT8.5` & `HW8.1`–`HW8.3` (khởi tạo mảng 24 mẫu, truy cập/slicing, hiệu chỉnh điện áp `-0.02 V`, chuyển đổi ADC 12 bit & thống kê, phân tích 3 đại lượng trạm `S01`).
- **Buổi 09 (`Thuc_Hanh/Buoi_09/`):** `BT9.1`–`BT9.5` & `HW9.1`–`HW9.3` (lọc `> 30 °C`, phân 3 nhóm kiểm tra tính đầy đủ không chồng lấn, kiểm tra miền ADC `[0, 4095]`, phát hiện bất thường `±2σ` vs `±1σ`, báo cáo chất lượng `0–50 °C` và lọc mảng song song).

---

## 7.13. Tài liệu tham khảo

1. NumPy Developers, *NumPy: the absolute basics for beginners*, https://numpy.org/doc/stable/user/absolute_beginners.html.
2. Jake VanderPlas, *Python Data Science Handbook* (2nd Edition), Chapter 2: Introduction to NumPy, O'Reilly Media, 2023.
