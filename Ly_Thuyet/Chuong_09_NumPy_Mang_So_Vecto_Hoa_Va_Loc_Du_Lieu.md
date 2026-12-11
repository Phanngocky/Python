# CHƯƠNG 9: NUMPY – MẢNG SỐ, VECTƠ HÓA, LỌC VÀ PHÁT HIỆN DỮ LIỆU BẤT THƯỜNG

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 08 ([`Buoi_08`](../Thuc_Hanh/Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md)) và Buổi 09 ([`Buoi_09`](../Thuc_Hanh/Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md))  
> **Ngữ cảnh xuyên suốt:** Tổ chức dữ liệu đo 24 thời điểm/trạm thành mảng `ndarray`, tính toán vectơ hóa, chuyển đổi `ADC` 12 bit, phân biệt `ddof=0`/`ddof=1`, đo hiệu năng bằng `timeit`, lọc đa điều kiện bằng `Boolean Mask` (`&`, `|`, `~`) và phân biệt ba khái niệm chất lượng dữ liệu.

---

## 9.1. Giới thiệu chương

Sau Chương 8 (xử lý dữ liệu bằng Python thuần), ta đã thấy giới hạn về độ dài mã và tốc độ khi duyệt mảng lớn bằng vòng lặp `for`. **NumPy** (*Numerical Python*) cung cấp mảng đồng nhất **`ndarray`**, phép toán **vectơ hóa** (Buổi 08) và cơ chế lọc **mặt nạ logic (`Boolean Mask`)** (Buổi 09) — tạo nền tảng tính toán số trực tiếp cho `Matplotlib` (Chương 10) và `Pandas` (Chương 11).

## 9.2. Mục tiêu học tập

Sau khi hoàn thành Chương 9, sinh viên có khả năng:
1. Phân biệt rõ `list` Python và `ndarray`; khảo sát `dtype`, `ndim`, `size`, `shape` và quy đổi chỉ số `0-based` ↔ `1-based`.
2. Thực hiện phép toán vectơ hóa, hiệu chỉnh sai lệch cảm biến, chuyển đổi `ADC` 12 bit, phân biệt `ddof=0` vs `ddof=1`, kiểm chứng bằng `assert_allclose()` và đo tốc độ bằng `timeit`.
3. Tạo và kết hợp `Boolean Mask` bằng `&`, `|`, `~` có ngoặc đơn, lấy vị trí bằng `np.where()` và kiểm tra ca rỗng.
4. Phân biệt chặt ba khái niệm: **cảnh báo vận hành**, **ngoài giới hạn kỹ thuật** và **dấu hiệu bất thường thống kê** ($\mu \pm k\sigma$), đồng thời bảo toàn mảng dữ liệu gốc.

---

## 9.3. So sánh `List` Python và `ndarray` của `NumPy`

| Tiêu chí so sánh | Danh sách Python (`list`) | Mảng `NumPy` (`ndarray`) |
| :--- | :--- | :--- |
| **Kiểu phần tử** | Hỗn hợp (`[25.6, "S01", 2500]`) | **Đồng nhất một kiểu** (`int64`, `float64`, `bool`...) |
| **Phép nhân vô hướng (`* 2`)** | Lặp lại danh sách | Nhân từng phần tử với `2` |
| **Phép trừ hằng số (`- 0.02`)** | Báo lỗi `TypeError` | Trừ `0.02` cho toàn bộ mảng (*broadcasting*) |
| **Hiệu năng trên mảng lớn** | Vòng lặp thông dịch từng phần tử | Vectơ hóa trên lõi C, nhanh hơn nhiều lần |

<p align="center"><img src="assets/ch07/fig07_01_list_vs_ndarray_va_vecto_hoa.png" alt="So sánh List Python thuần với NumPy ndarray và 4 thuộc tính cốt lõi" width="780"/></p>
<p align="center"><em>Hình 9.1: Đối chiếu <code>List</code> Python thuần với phép toán vectơ hóa <code>NumPy</code> và bốn thuộc tính <code>ndim</code>, <code>shape</code>, <code>size</code>, <code>dtype</code>.</em></p>

---

## 9.4. Khởi tạo, truy cập (`Indexing`) và cắt lát (`Slicing`)

Để làm việc với `NumPy`, trước hết ta cần biết cách khởi tạo mảng `ndarray`, kiểm tra các thuộc tính mô tả cấu trúc mảng và trích xuất chính xác từng phần tử hoặc đoạn dữ liệu đo:

1. **Khởi tạo mảng 1 chiều (`1D`):**
   - `np.array(list_data)`: chuyển trực tiếp một danh sách Python thành mảng đồng nhất `ndarray`.
   - `np.arange(start, stop, step)`: tạo dãy số cách đều theo bước `step` (không gồm `stop`), thường dùng tạo trục thời gian 24 giờ `np.arange(0, 24)`.
   - `np.linspace(start, stop, num)`: tạo đúng `num` điểm chia đều từ `start` đến `stop` (bao gồm cả hai đầu mút), phù hợp khi vẽ đồ thị hàm số hoặc chia dải điện áp.
2. **Bốn thuộc tính cốt lõi của `ndarray`:** `dtype` (kiểu dữ liệu đồng nhất như `float64`, `int64`), `ndim` (số chiều mảng), `size` (tổng số phần tử) và `shape` (bộ kích thước từng chiều, ví dụ `(24,)`).
3. **Truy cập (`Indexing`) và cắt lát (`Slicing`):**
   - Trong Python, **chỉ số mảng bắt đầu từ `0`** (`0-based`), trong khi kỹ sư thường đếm **số thứ tự lần đo từ `1`** (`1-based`). Do đó luôn quy đổi: $\text{chỉ số mảng} = \text{thứ tự lần đo} - 1$ (ví dụ lần đo thứ 10 nằm ở `t[9]`, phần tử cuối ở `t[-1]`).
   - Cú pháp cắt lát `t[start:stop:step]` lấy từ chỉ số `start` đến **`stop - 1`** (nửa khoảng `[start, stop)`) theo bước nhảy `step` (ví dụ `t[4:12]` lấy 8 mẫu từ lần đo thứ 5 đến thứ 12; `t[::2]` lấy các mẫu tại chỉ số chẵn).

### Ví dụ 9.1: Khởi tạo mảng 24 mẫu nhiệt độ, khảo sát thuộc tính và trích xuất theo quy ước chỉ số

```python
import numpy as np

temp_list = [
    24.5, 24.8, 25.0, 25.2, 25.5, 26.0, 26.2, 26.5,
    27.0, 27.2, 27.5, 28.0, 28.2, 28.5, 29.0, 29.2,
    29.5, 30.0, 30.2, 30.5, 30.8, 31.0, 31.2, 31.5
]
t = np.array(temp_list)

print(f"dtype={t.dtype}, ndim={t.ndim}, size={t.size}, shape={t.shape}")
print(f"Lần đo 1 (idx 0): {t[0]} °C | Lần đo 10 (idx 9): {t[9]} °C | Cuối: {t[-1]} °C")
print("Lần đo 5 đến 12 (t[4:12]):", t[4:12])
print("Các thời điểm chẵn (t[::2]):", t[::2].size, "mẫu")
```

---

## 9.5. Phép toán vectơ hóa, chuyển đổi ADC và độ lệch chuẩn (`ddof=0` vs `ddof=1`)

Điểm mạnh nổi bật nhất của `NumPy` là cơ chế **tính toán vectơ hóa (*vectorization*)** kết hợp **lan truyền vô hướng (*broadcasting* cơ bản)**: khi thực hiện phép toán số học (`+`, `-`, `*`, `/`, `**`) giữa một mảng `ndarray` với một hằng số hoặc với một mảng khác cùng kích thước, `NumPy` tự động thực hiện phép tính đồng loạt trên từng phần tử tương ứng bằng mã C đã biên dịch.

- **Không cần viết vòng lặp `for`** và không cần tạo danh sách rỗng rồi gọi `append()`.
- **Bảo toàn mảng gốc:** biểu thức như `v_corr = voltage - 0.02` tạo ra một mảng kết quả mới, giữ nguyên giá trị trong mảng `voltage` ban đầu.
- **Các hàm thống kê nền tảng trên mảng:** `np.sum()` (tổng), `np.mean()` (trung bình cộng), `np.min()` / `np.max()` (cực trị) và `np.std()` (độ lệch chuẩn).

### Ví dụ 9.2: Hiệu chỉnh sai lệch điện áp `-0.02 V` và khuếch đại `× 2`

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    1.09, 1.06, 1.01, 1.05, 1.04, 1.08])
v_corr = voltage - 0.02
v_amp = v_corr * 2.0
print("TB trước hiệu chỉnh:", f"{voltage.mean():.3f} V | sau:", f"{v_corr.mean():.3f} V")
```

### Ví dụ 9.3: Chuyển đổi ADC 12 bit và phân biệt độ lệch chuẩn `ddof=0` vs `ddof=1`

Với quy ước toàn thang mã của ADC 12 bit ($0\text{–}4095$, $V_{\text{ref}} = 3{,}3\text{ V}$):
$$V = \frac{\text{ADC}}{4095} \times 3{,}3$$

Cần phân biệt rõ quy ước độ lệch chuẩn khi báo cáo số liệu:
- **`np.std(v, ddof=0)`** (mặc định của `NumPy`): độ lệch chuẩn **tổng thể** (chia cho $N$).
- **`np.std(v, ddof=1)`** (mặc định của `Pandas`): độ lệch chuẩn **mẫu** (chia cho $N - 1$, dùng ước lượng không chệch).

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 2900, 3100, 2500, 2200])
v = adc / 4095 * 3.3

print(f"TB: {np.mean(v):.3f} V | Min: {np.min(v):.3f} V | Max: {np.max(v):.3f} V")
print(f"Độ lệch chuẩn tổng thể (ddof=0): {np.std(v, ddof=0):.4f} V")
print(f"Độ lệch chuẩn mẫu      (ddof=1): {np.std(v, ddof=1):.4f} V")
```

---

## 9.6. Kiểm chứng tương đương số thực và đo hiệu năng bằng `timeit`

Khi so sánh tốc độ giữa Python thuần và `NumPy`, **không đo một lần trên mảng nhỏ 10 phần tử**; phải đo trên **dữ liệu đủ lớn** (ví dụ $100\,000$ mẫu), lặp nhiều lần bằng thư viện `timeit`, và kiểm chứng hai kết quả tương đương bằng `np.testing.assert_allclose()` (không dùng `==` tuyệt đối cho số thực).

### Ví dụ 9.4: Đối chiếu độ chính xác và tốc độ trên `100 000` mẫu ADC

```python
import timeit

n_samples = 100_000
adc_np = np.arange(n_samples) % 4096
adc_list = adc_np.tolist()

# 1. Kiểm chứng kết quả tương đương (sai số tương đối <= 1e-9)
v_np = adc_np / 4095 * 3.3
v_py = [a / 4095 * 3.3 for a in adc_list]
np.testing.assert_allclose(v_np, v_py, rtol=1e-9)

# 2. Đo thời gian trung bình qua 20 lần lặp bằng timeit
t_py = timeit.timeit(lambda: [a / 4095 * 3.3 for a in adc_list], number=20)
t_np = timeit.timeit(lambda: adc_np / 4095 * 3.3, number=20)
print(f"Python thuần (20 lần): {t_py:.4f} s | NumPy (20 lần): {t_np:.4f} s | Nhanh hơn ~{t_py/t_np:.1f}x")
```

---

---

## 9.7. Cơ chế Mặt nạ logic (*Boolean Mask*) và toán tử `&`, `|`, `~`

Khi cần trích xuất các mẫu đo thỏa một hay nhiều điều kiện kỹ thuật từ mảng hàng trăm phần tử, việc viết vòng lặp `for` vừa dài dòng vừa làm chậm tính toán. `NumPy` cho phép tạo trực tiếp một mảng kiểu `bool` cùng kích thước gọi là **mặt nạ logic (*Boolean Mask*)**, kết hợp bằng toán tử `&`, `|`, `~` có ngoặc đơn rồi truyền vào ngoặc vuông `arr[mask]` để lọc đồng loạt (tổng quát hóa ở Hình 9.2).

<p align="center"><img src="assets/ch07/fig07_02_boolean_mask_va_loc_du_lieu_numpy.png" alt="Cơ chế lọc dữ liệu bằng Boolean Mask, đa điều kiện và đánh dấu bất thường thống kê" width="780"/></p>
<p align="center"><em>Hình 9.2: Cơ chế lọc dữ liệu bằng <code>Boolean Mask</code>, quy tắc kết hợp đa điều kiện bằng <code>&amp;</code>, <code>|</code>, <code>~</code> có ngoặc đơn và gắn cờ bất thường <code>2σ</code>.</em></p>

**Vì sao `NumPy` không dùng `and`, `or`, `not` trên mảng?** Trong Python, `and`/`or`/`not` yêu cầu mỗi toán hạng quy về **một giá trị `True`/`False` duy nhất**; một mảng gồm nhiều phần tử `bool` không có một giá trị chân lý đơn lẻ nên Python báo lỗi `ValueError`. Các toán tử **`&`**, **`|`**, **`~`** so khớp **từng cặp phần tử tương ứng** cùng vị trí và trả về mặt nạ `bool` mới. Do độ ưu tiên của `&`, `|`, `~` cao hơn `<`, `>`, `<=`, `>=`, mỗi điều kiện con bắt buộc phải đặt trong ngoặc đơn `()`.

### Ví dụ 9.5: Lọc một điều kiện, tính tỷ lệ và báo cáo vị trí (`np.where`)

```python
import numpy as np

temperature = np.array([24.5, 25.0, 31.2, 28.5, 35.0, 29.0,
                        32.5, 26.0, 38.0, 27.5, 30.5, 33.0])

mask = temperature > 30.0
count = int(np.count_nonzero(mask))
idx0 = np.where(mask)[0]

print(f"Số mẫu > 30 °C: {count} ({count/temperature.size*100:.1f}%)")
if count > 0:
    print(f"Trung bình nhóm chọn: {temperature[mask].mean():.2f} °C")
print("Chỉ số mảng (0-based):", idx0.tolist(), "| Lần đo (1-based):", (idx0 + 1).tolist())
```

**Kết quả thực thi:** `6` mẫu (`50.0%`), trung bình `33.37 °C`, chỉ số `[2, 4, 6, 8, 10, 11]`.

### Ví dụ 9.6: Phân loại 3 nhóm và kiểm chứng tính đầy đủ – không chồng lấn

```python
t = np.array([22.5, 24.8, 25.0, 26.5, 28.0, 30.5, 32.0,
              32.5, 34.0, 35.5, 27.5, 23.8, 31.0, 33.2])

m_low = t < 25.0
m_norm = (t >= 25.0) & (t <= 32.0)
m_warn = t > 32.0

# Kiểm chứng đầy đủ và không chồng lấn
assert int(m_low.sum() + m_norm.sum() + m_warn.sum()) == t.size
for lbl, m in [("Thấp (<25)", m_low), ("Bình thường (25–32)", m_norm), ("Cảnh báo (>32)", m_warn)]:
    print(f"{lbl:<20}: {int(m.sum()):2d} mẫu | TB = {t[m].mean():.2f} °C")
```

**Kết quả thực thi:** Thấp: `3` mẫu (`23.70 °C`) | Bình thường: `7` mẫu (`28.64 °C`) | Cảnh báo: `4` mẫu (`33.80 °C`).

---

## 9.8. Phân biệt ba khái niệm chất lượng dữ liệu và tiêu chí $\mu \pm k\sigma$

| Khái niệm | Tiêu chí | Xử lý chuẩn kỹ thuật |
| :--- | :--- | :--- |
| **1. Cảnh báo vận hành** | $T > 32\text{ °C}$ hoặc $T > 35\text{ °C}$ | Mẫu hợp lệ kỹ thuật nhưng cần cảnh báo; giữ nguyên dữ liệu gốc |
| **2. Ngoài giới hạn kỹ thuật** | $\text{ADC} \notin [0, 4095]$ hoặc $T \notin [0, 50]\text{ °C}$ | Mẫu không hợp lệ phần cứng; tách riêng trước khi chuyển đổi/thống kê |
| **3. Dấu hiệu bất thường thống kê** | $|x_i - \mu| > k\sigma$ ($k=1$ hoặc $2$) | **Chưa kết luận ngay là mẫu lỗi** (có thể là hiện tượng thực tế); gắn cờ kiểm tra |

### Ví dụ 9.7: Kiểm tra giới hạn ADC `[0, 4095]` trước khi chuyển sang điện áp

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 5000, -20, 2900, 3100])
valid = (adc >= 0) & (adc <= 4095)
print(f"Hợp lệ: {int(valid.sum())} | Lỗi: {adc[~valid].tolist()} tại chỉ số {np.where(~valid)[0].tolist()}")
v_ok = adc[valid] / 4095 * 3.3
print(f"Điện áp TB (chỉ tính trên 10 mẫu hợp lệ): {v_ok.mean():.3f} V")
```

### Ví dụ 9.8: Phát hiện bất thường thống kê ($\pm 2\sigma$ vs $\pm 1\sigma$) và giới hạn của tiêu chí đơn giản

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])
mu, sg = float(voltage.mean()), float(voltage.std(ddof=0))
for k in (2, 1):
    flag = np.abs(voltage - mu) > k * sg
    print(f"±{k}σ -> {int(flag.sum())} mẫu có dấu hiệu bất thường:", voltage[flag].tolist())
```

**Lưu ý giới hạn:** Tiêu chí $\mu \pm k\sigma$ nhạy cảm với chính các giá trị cực đoan (một xung lớn làm tăng mạnh $\sigma$, có thể che khuất xung nhỏ hơn) và giả định dữ liệu phân bố khá đối xứng quanh trung bình. Do đó luôn kết hợp thêm kiểm tra giới hạn kỹ thuật và quan sát biểu đồ (Chương 10).

### Ví dụ 9.9: Kiểm tra chất lượng chuỗi nhiệt độ (`0–50 °C`, cảnh báo `> 35 °C`)

```python
t95 = np.array([24.8, 25.1, 26.0, 25.5, 39.8, 26.2,
                -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])
ok = (t95 >= 0.0) & (t95 <= 50.0)
warn = ok & (t95 > 35.0)
print(f"Hợp lệ: {int(ok.sum())} (TB={t95[ok].mean():.2f} °C) | Ngoài miền: {t95[~ok].tolist()} | Cảnh báo: {t95[warn].tolist()}")
```

**Kết quả thực thi:** `10` mẫu hợp lệ (`TB = 28.56 °C`), `2` mẫu ngoài miền (`-5.0`, `52.0`), `2` mẫu cảnh báo (`39.8`, `40.5`).

---


### Cấu trúc mảng 2 chiều, `reshape(24, 12)` và thống kê theo trục `axis=0` / `axis=1`

Khi tệp `measurements.csv` gồm **288 bản ghi** đã được kiểm chứng sắp xếp đúng theo `(Timestamp, Station_ID)` (mỗi thời điểm đủ 12 trạm `S01`–`S12` và thời gian tăng dần), ta có thể chuyển mảng 1 chiều thành ma trận 2 chiều `(24, 12)` (24 hàng = 24 mốc giờ, 12 cột = 12 trạm; điều kiện bắt buộc là tích số phần tử `24 × 12 == 288`):

```python
import numpy as np

# Giả sử temp là mảng 1D gồm 288 mẫu nhiệt độ đã kiểm chứng thứ tự (Timestamp, Station_ID)
temp_2d = temp.reshape(24, 12)
print("Bộ nhớ mảng (bytes):", temp.nbytes, "| Biên độ nhiệt độ:", np.ptp(temp))

station_mean = temp_2d.mean(axis=0)  # Gom dọc 24 hàng -> shape = (12,) theo từng trạm
hour_mean = temp_2d.mean(axis=1)     # Gom ngang 12 cột -> shape = (24,) theo từng mốc giờ
print("Trạm nóng nhất (chỉ số):", np.argmax(station_mean), "| Giờ nóng nhất:", np.argmax(hour_mean))
```

- `axis=0`: tính dọc theo các hàng, thu được mảng hình dạng `(12,)` ứng với 12 trạm.
- `axis=1`: tính ngang theo các cột, thu được mảng hình dạng `(24,)` ứng với 24 mốc thời gian.
- Các hàm tra cứu bổ trợ hay dùng: `.nbytes` (dung lượng bộ nhớ), `np.ptp()` (biên độ `max - min`), `np.argmin()` / `np.argmax()` (vị trí cực trị).

### Xử lý `NaN`, kiểm tra mặt nạ rỗng và các hàm lọc nâng cao

- **Bản chất `NaN`:** `np.nan` biểu thị dữ liệu thiếu hoặc lỗi chuyển kiểu, **khác hoàn toàn** số `0`. Mọi phép so sánh thông thường với `np.nan` (kể cả `x == np.nan`) đều trả về `False`; do đó bắt buộc dùng `np.isnan(arr)` hoặc `np.isfinite(arr)`.
- **Kiểm tra mặt nạ rỗng trước khi thống kê:** Luôn kiểm tra `if np.any(mask):` (hoặc `np.count_nonzero(mask) > 0`) trước khi gọi `arr[mask].mean()` để tránh cảnh báo `RuntimeWarning` và kết quả `nan`.
- **Phân loại và đếm nhãn:** Dùng `np.where(cond, val_true, val_false)` để gắn nhãn vectơ hóa và `np.unique(labels, return_counts=True)` để thống kê số lượng từng nhãn.

> **Lưu ý phạm vi:** Phần đo hiệu năng bằng `timeit` chỉ nhằm minh họa lợi thế tốc độ của `NumPy` (đọc thêm, không bắt buộc trong Buổi 08–09). Mọi ngưỡng nhiệt độ minh họa (như `> 32 °C`) là giả định bài tập, không phải giới hạn phổ quát của mọi cảm biến.

## 9.9. Lỗi thường gặp, câu hỏi ôn tập và thực hành

- **Lỗi thường gặp:** (1) Dùng `and`/`or`/`not` trên mảng; (2) Quên ngoặc đơn quanh từng điều kiện con; (3) Gọi `mean()` khi `mask.sum() == 0`; (4) Tự động xóa mẫu bất thường thống kê khỏi mảng gốc.
- **Câu hỏi ôn tập:** (1) Vì sao `NumPy` dùng `&`, `|`, `~` thay cho `and`, `or`, `not`? (2) Phân biệt mẫu vượt cảnh báo, mẫu ngoài giới hạn kỹ thuật và mẫu bất thường thống kê? (3) Nêu hai giới hạn của tiêu chí phát hiện bất thường $\mu \pm 2\sigma$?
- **Thực hành tương ứng:** [**Buổi 08 – NumPy cơ bản**](../Thuc_Hanh/Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md) (`BT_TL_8.1` → `BT_TL_8.5`, `BT_VN_8.1` → `BT_VN_8.3`) và [**Buổi 09 – NumPy: Lọc, phân loại và kiểm tra chất lượng dữ liệu**](../Thuc_Hanh/Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md) (`BT_TL_9.1` → `BT_TL_9.5`, `BT_VN_9.1` → `BT_VN_9.3`).
