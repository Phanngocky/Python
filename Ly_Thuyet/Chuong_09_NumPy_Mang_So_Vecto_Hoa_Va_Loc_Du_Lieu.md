# CHƯƠNG 9: NUMPY – MẢNG SỐ, VECTƠ HÓA, LỌC VÀ PHÁT HIỆN DỮ LIỆU BẤT THƯỜNG

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 08 ([`Buoi_08`](../Thuc_Hanh/Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md)) và Buổi 09 ([`Buoi_09`](../Thuc_Hanh/Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md))  
> **Ngữ cảnh xuyên suốt:** Tổ chức dữ liệu đo 24 thời điểm/trạm thành mảng `ndarray`, tính toán vectơ hóa, chuyển đổi `ADC` 12 bit, phân biệt `ddof=0`/`ddof=1`, đo hiệu năng bằng `timeit`, lọc đa điều kiện bằng `Boolean Mask` (`&`, `|`, `~`) và phân biệt ba khái niệm chất lượng dữ liệu.

---

## 9.1. Giới thiệu chương

Sau Chương 8 (xử lý dữ liệu bằng Python thuần), ta đã thấy giới hạn về độ dài mã và tốc độ khi duyệt mảng lớn bằng vòng lặp `for`. **NumPy** (*Numerical Python*) giúp sinh viên chuyển từ cách xử lý từng bản ghi rời rạc sang tư duy xử lý một tập dữ liệu số có cấu trúc thông qua ba năng lực chính:
1. **Biểu diễn dữ liệu:** chuyển các trường số từ CSV thành mảng `1D` hoặc ma trận `2D`.
2. **Tính toán số:** thực hiện phép toán vectơ hóa trên toàn bộ mảng và thống kê theo chiều (`axis`).
3. **Khai thác dữ liệu:** sử dụng mặt nạ logic (`Boolean Mask`) để chọn, phân loại và gắn cờ các mẫu cần kiểm tra (nền tảng trực tiếp cho `Matplotlib` ở Chương 10 và `Pandas` ở Chương 11).

**Tình huống xuyên suốt:** Hệ thống có 12 trạm, mỗi trạm ghi nhận 24 mẫu đo trong ngày (`288` bản ghi). Làm thế nào để chuyển `288` bản ghi thành các mảng số, tính toán đồng loạt các đại lượng kỹ thuật, tìm các thời điểm cần kiểm tra và giữ nguyên liên hệ giữa kết quả xử lý với từng bản ghi ban đầu?

## 9.2. Mục tiêu học tập

**Sau Buổi 08 (NumPy cơ bản và vectơ hóa), sinh viên có khả năng:**
1. Chuyển dữ liệu số từ CSV thành mảng `ndarray`, phân biệt `List` và mảng `NumPy`.
2. Kiểm tra `dtype`, `ndim`, `shape`, `size`, `nbytes` và quy đổi chỉ số `0-based` ↔ `1-based`.
3. Thực hiện indexing, slicing (hiểu `view` vs `copy`) và `reshape()` trên mảng `1D`/`2D`.
4. Thực hiện phép toán vectơ hóa, chuyển đổi `ADC` và tính các đại lượng dẫn xuất.
5. Sử dụng `mean()`, `std()`, `min()`, `max()`, `ptp()` và thống kê theo `axis`.

**Sau Buổi 09 (Boolean Mask và chất lượng dữ liệu), sinh viên có khả năng:**
1. Tạo và kết hợp `Boolean Mask` bằng `&`, `|`, `~` có ngoặc đơn.
2. Sử dụng `np.where()`, `np.isin()`, `np.isnan()` để lọc và phân loại.
3. Xử lý an toàn mảng rỗng và dữ liệu thiếu (`NaN`).
4. Phân biệt cảnh báo vận hành, dữ liệu ngoài miền và dấu hiệu bất thường thống kê ($\mu \pm k\sigma$).
5. Tổng hợp các mặt nạ thành mảng cờ mà không xóa dữ liệu gốc.

*(Phần đo hiệu năng bằng `timeit` được xếp ở mức đọc thêm mở rộng).*

---

## 9.3. So sánh `List` Python và `ndarray` của `NumPy`

`List` Python có thể chứa các phần tử thuộc nhiều kiểu dữ liệu khác nhau và lưu các tham chiếu đến đối tượng; các đối tượng được tham chiếu không nhất thiết nằm liên tục trong bộ nhớ. Trong khi đó, `ndarray` được thiết kế cho dữ liệu đồng nhất, với kiểu dữ liệu phần tử được xác định bởi `dtype`. Cách tổ chức này giúp `NumPy` thực hiện các phép toán số học trên mảng hiệu quả hơn. Một mảng `NumPy` thông thường có thể lưu các phần tử liên tục trong bộ nhớ, nhưng một số mảng tạo từ slicing (`view`) có thể không liên tục.

- `ndarray` không chỉ chứa kiểu số; nó cũng có thể chứa kiểu `bool`, chuỗi hoặc kiểu đối tượng. Trọng tâm của chương là mảng số và mặt nạ logic.
- `nbytes` chỉ thể hiện dung lượng vùng dữ liệu phần tử của mảng, không phải toàn bộ chi phí bộ nhớ của đối tượng Python.

| Tiêu chí so sánh | Danh sách Python (`list`) | Mảng `NumPy` (`ndarray`) |
| :--- | :--- | :--- |
| **Kiểu phần tử** | Hỗn hợp (`[25.6, "S01", 2500]`) | **Đồng nhất một kiểu** (`int64`, `float64`, `bool`...) |
| **Phép nhân vô hướng (`* 2`)** | Lặp lại danh sách | Nhân từng phần tử với `2` |
| **Phép trừ hằng số (`- 0.02`)** | Báo lỗi `TypeError` | Trừ `0.02` cho toàn bộ mảng (*broadcasting*) |
| **Hiệu năng trên mảng lớn** | Vòng lặp thông dịch từng phần tử | Vectơ hóa trên lõi C, nhanh hơn nhiều lần |

<p align="center"><img src="assets/ch07/fig07_01_list_vs_ndarray_va_vecto_hoa.png" alt="So sánh List Python thuần với NumPy ndarray và 4 thuộc tính cốt lõi" width="780"/></p>
<p align="center"><em>Hình 9.1: Đối chiếu <code>List</code> Python thuần với phép toán vectơ hóa <code>NumPy</code> và bốn thuộc tính <code>ndim</code>, <code>shape</code>, <code>size</code>, <code>dtype</code>.</em></p>

Từ Hình 9.1, sự khác biệt cốt lõi giữa `list` Python thuần và mảng `ndarray` thể hiện qua ba điểm:
1. **Tính đồng nhất kiểu dữ liệu:** Mảng `ndarray` lưu toàn bộ phần tử cùng một kiểu (`float64`, `int64`, `bool`) liên tiếp trong bộ nhớ thay vì hỗn hợp như `list`.
2. **Phép toán vectơ hóa và *broadcasting*:** Các phép tính như `* 2` hay `- 0.02` tác động đồng loạt lên từng phần tử mà không cần viết vòng lặp `for`.
3. **Bốn thuộc tính mô tả mảng:** Luôn kiểm tra `ndim` (số chiều), `shape` (kích thước từng trục), `size` (tổng phần tử) và `dtype` (kiểu phần tử) trước khi tính toán.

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

### View và Copy trong `NumPy`

Slicing cơ bản trong `NumPy` thường trả về một **view** chia sẻ chung vùng dữ liệu với mảng gốc (sửa trên view sẽ làm thay đổi mảng gốc). Khi cần hiệu chỉnh dữ liệu độc lập mà không ảnh hưởng mảng gốc, phải tạo bản sao bằng `.copy()`:

```python
temp = np.array([20, 21, 22, 23, 24])
part = temp[1:3]         # view: dùng chung bộ nhớ với temp
part[0] = 99             # temp trở thành [20, 99, 22, 23, 24]
safe_part = temp[1:3].copy()  # copy: bản sao độc lập
```

---

## 9.5. Phép toán vectơ hóa, Broadcasting, chuyển đổi ADC và độ lệch chuẩn (`ddof=0` vs `ddof=1`)

Cần phân biệt hai cơ chế cốt lõi của `NumPy`:
- **Vectơ hóa (*vectorization*):** thực hiện phép toán trên toàn bộ phần tử của mảng mà không cần viết vòng lặp Python tường minh.
- **Broadcasting:** quy tắc cho phép `NumPy` thực hiện phép toán giữa các mảng có hình dạng tương thích, kể cả khi kích thước khác nhau. Quy tắc cơ bản (so sánh các chiều từ phải sang trái): hai chiều tương thích khi chúng **bằng nhau** hoặc **một trong hai bằng 1**.

```python
# Broadcasting mở rộng: (3, 1) + (3,) -> (3, 3)
a = np.array([[1], [2], [3]])   # shape (3, 1)
b = np.array([10, 20, 30])      # shape (3,)
c = a + b                       # shape (3, 3)
```

- **Tạo mảng mới vs phép toán tại chỗ:** biểu thức `v_corr = voltage - 0.02` tạo ra mảng kết quả mới (bảo toàn `voltage` gốc), trong khi `voltage -= 0.02` thay đổi trực tiếp mảng `voltage` tại chỗ.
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

Với quy ước ánh xạ toàn thang của bộ dữ liệu mô phỏng `adc_measurements.csv` ($0\text{–}4095$ ánh xạ về $0\text{–}V_{\text{ref}}$, với $V_{\text{ref}} = 3{,}3\text{ V}$; lưu ý bước lượng tử lý tưởng của ADC 12 bit là $\text{LSB} = V_{\text{ref}}/2^{12} = V_{\text{ref}}/4096$, không suy rộng `/4095` thành công thức hiệu chuẩn phổ quát cho mọi ADC):
$$V = \frac{\text{ADC}}{4095} \times 3{,}3$$

Cần phân biệt rõ `Sensor_Output_V` (điện áp đầu ra cảm biến) với `Pump_Voltage_V` (điện áp cấp máy bơm), không dùng thay thế cho nhau.

Cần phân biệt rõ quy ước độ lệch chuẩn khi báo cáo số liệu:
- **`np.std(v, ddof=0)`** (mặc định của `NumPy`): độ lệch chuẩn **tổng thể** (chia cho $N$).
- **`np.std(v, ddof=1)`** (mặc định của `Pandas`): độ lệch chuẩn **mẫu** (chia cho $N - 1$, dùng ước lượng không chệch).

Việc chọn `ddof` phụ thuộc mục tiêu thống kê: mô tả toàn bộ tập dữ liệu đang có hay ước lượng độ lệch chuẩn của tổng thể từ một mẫu. Không có một lựa chọn đúng cho mọi bài toán; khi đối chiếu kết quả `Pandas` với `NumPy`, cần truyền tường minh `ddof=0` nếu muốn so sánh cùng một công thức.

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 2900, 3100, 2500, 2200])
v = adc / 4095 * 3.3

print(f"TB: {np.mean(v):.3f} V | Min: {np.min(v):.3f} V | Max: {np.max(v):.3f} V")
print(f"Độ lệch chuẩn tổng thể (ddof=0): {np.std(v, ddof=0):.4f} V")
print(f"Độ lệch chuẩn mẫu      (ddof=1): {np.std(v, ddof=1):.4f} V")
```

---

## 9.6. Kiểm chứng tương đương số thực và đo hiệu năng bằng `timeit` *(Đọc thêm mở rộng)*

Khi so sánh tốc độ giữa Python thuần và `NumPy`, **không đo một lần trên mảng nhỏ 10 phần tử**; phải đo trên **dữ liệu đủ lớn** (ví dụ $100\,000$ mẫu), lặp nhiều đợt bằng `timeit.repeat()` rồi lấy **trung vị** để ổn định kết quả, và kiểm chứng hai kết quả tương đương bằng `np.testing.assert_allclose()` (không dùng `==` tuyệt đối cho số thực).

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

# 2. Đo thời gian lặp nhiều đợt và lấy trung vị
times_py = timeit.repeat(lambda: [a / 4095 * 3.3 for a in adc_list], number=20, repeat=5)
times_np = timeit.repeat(lambda: adc_np / 4095 * 3.3, number=20, repeat=5)
t_py, t_np = float(np.median(times_py)), float(np.median(times_np))
print(f"Python thuần: {t_py:.4f} s | NumPy: {t_np:.4f} s | Tỷ lệ: {t_py / t_np:.2f} lần")
```

*(Lưu ý: phép đo trên không tính thời gian chuyển `list` thành `ndarray`, đã bao gồm thời gian tạo mảng kết quả trong mỗi phép tính, và chỉ có giá trị tham khảo trong môi trường chạy cụ thể).*

---

---

## 9.7. Cơ chế Mặt nạ logic (*Boolean Mask*) và toán tử `&`, `|`, `~`

Khi cần trích xuất các mẫu đo thỏa một hay nhiều điều kiện kỹ thuật từ mảng hàng trăm phần tử, việc viết vòng lặp `for` vừa dài dòng vừa làm chậm tính toán. `NumPy` cho phép tạo trực tiếp một mảng kiểu `bool` cùng kích thước gọi là **mặt nạ logic (*Boolean Mask*)**, kết hợp bằng toán tử `&`, `|`, `~` có ngoặc đơn rồi truyền vào ngoặc vuông `arr[mask]` để lọc đồng loạt (tổng quát hóa ở Hình 9.2).

<p align="center"><img src="assets/ch07/fig07_02_boolean_mask_va_loc_du_lieu_numpy.png" alt="Cơ chế lọc dữ liệu bằng Boolean Mask, đa điều kiện và đánh dấu bất thường thống kê" width="780"/></p>
<p align="center"><em>Hình 9.2: Cơ chế lọc dữ liệu bằng <code>Boolean Mask</code>, quy tắc kết hợp đa điều kiện bằng <code>&amp;</code>, <code>|</code>, <code>~</code> có ngoặc đơn và gắn cờ bất thường <code>2σ</code>.</em></p>

Từ Hình 9.2, quy trình lọc và đánh dấu bất thường bằng `Boolean Mask` gồm ba bước chính:
1. **Tạo mặt nạ điều kiện:** Biểu thức so sánh trên mảng sinh ra mảng `bool` cùng kích thước đánh dấu vị trí thỏa điều kiện.
2. **Kết hợp đa điều kiện:** Dùng `&`, `|`, `~` và bắt buộc bọc ngoặc đơn `()` quanh mỗi điều kiện con để đúng thứ tự ưu tiên toán tử.
3. **Trích xuất và gắn cờ thống kê:** Truyền mặt nạ vào `arr[mask]` hoặc `sample_id[mask]` để trích xuất mẫu, kết hợp ngưỡng `mean ± 2*std` để gắn cờ bất thường `2σ`.

**Vì sao `NumPy` không dùng `and`, `or`, `not` trên mảng?** Trong Python, `and`/`or`/`not` yêu cầu mỗi toán hạng quy về **một giá trị `True`/`False` duy nhất**; một mảng gồm nhiều phần tử `bool` không có một giá trị chân lý đơn lẻ nên Python báo lỗi `ValueError`. Các toán tử **`&`**, **`|`**, **`~`** so khớp **từng cặp phần tử tương ứng** cùng vị trí và trả về mặt nạ `bool` mới. Do độ ưu tiên của `&`, `|`, `~` cao hơn `<`, `>`, `<=`, `>=`, mỗi điều kiện con bắt buộc phải đặt trong ngoặc đơn `()`.

**Phân biệt hai cách dùng `np.where()` và truy xuất mã bản ghi:**
- **Lấy vị trí thỏa điều kiện:** `idx = np.where(temp > 30)[0]` trả về **chỉ số vị trí** trong mảng (`0-based`). Khi cần lấy mã bản ghi `Sample_ID`, ưu tiên viết trực tiếp `sample_id[mask]` (gọn hơn `sample_id[np.where(mask)[0]]`).
- **Chọn giá trị theo điều kiện:** `labels = np.where(temp > 30, "HIGH", "NORMAL")` tạo mảng nhãn mới cùng kích thước.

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

| Khái niệm | Tiêu chí | Ý nghĩa & xử lý chuẩn kỹ thuật |
| :--- | :--- | :--- |
| **1. Cảnh báo vận hành** | $T > 35\text{ °C}$ (vẫn trong miền hợp lệ $[0, 50]\text{ °C}$) | Cần theo dõi, chưa kết luận dữ liệu sai; giữ nguyên dữ liệu gốc |
| **2. Ngoài giới hạn kỹ thuật/mô hình** | $\text{ADC} \notin [0, 4095]$ hoặc $T < 0$ hoặc $T > 50\text{ °C}$ | Không thuộc miền hợp lệ đã quy định cho bộ dữ liệu mô phỏng; tách riêng trước khi thống kê |
| **3. Dấu hiệu bất thường thống kê** | $|x_i - \mu| > 2\sigma$ | Điểm dữ liệu lệch khỏi phân bố chung, cần kiểm tra thêm (không tự kết luận lỗi hay xóa ngay) |

> **Lưu ý:** Một điểm đo có thể **đồng thời** vượt ngưỡng cảnh báo vận hành và bị gắn cờ dấu hiệu bất thường thống kê; ba khái niệm trên không phải lúc nào cũng loại trừ nhau. Bộ ngưỡng $[0, 50]\text{ °C}$ và $> 35\text{ °C}$ là quy ước nhất quán cho bài tập Chương 9 / Buổi 09.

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

**Lưu ý giới hạn của quy tắc $\pm 2\sigma$:**
- Quy tắc $\pm 2\sigma$ phù hợp hơn khi phân bố dữ liệu không quá lệch và không có quá nhiều ngoại lai; một xung lớn làm tăng mạnh $\sigma$, có thể che khuất xung nhỏ hơn.
- Với dữ liệu phân bố lệch hoặc có nhiều điểm bất thường, ngưỡng $\pm 2\sigma$ có thể không đáng tin cậy.
- Một mẫu vượt $\pm 2\sigma$ là **dấu hiệu bất thường thống kê**, **không đồng nghĩa** mẫu sai hay thiết bị hỏng.
- Không được xóa mẫu trước khi lưu lại thông tin và lý do gắn cờ; luôn kết hợp kiểm tra giới hạn kỹ thuật và quan sát biểu đồ (Chương 10).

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

Khi tệp `measurements.csv` gồm **288 bản ghi** đã được kiểm chứng 4 điều kiện cấu trúc (đủ 288 dòng, mỗi thời điểm đủ 12 trạm, thứ tự `(Timestamp, Station_ID)` tăng dần `S01`–`S12`, không trùng khóa), ta mới chuyển mảng `1D` thành ma trận `2D` kích thước `(24, 12)` (`reshape()` chỉ thay đổi hình dạng mảng theo thứ tự bộ nhớ, **không tự hiểu** dữ liệu nào thuộc trạm nào):

| Hàng (`axis=1`) \ Cột (`axis=0`) | Cột `0` (`S01`) | Cột `1` (`S02`) | ... | Cột `11` (`S12`) |
| :--- | :-: | :-: | :-: | :-: |
| **Hàng `0` (`00:00`)** | `(0, 0)` | `(0, 1)` | ... | `(0, 11)` |
| **...** | ... | ... | ... | ... |
| **Hàng `23` (`23:00`)** | `(23, 0)` | `(23, 1)` | ... | `(23, 11)` |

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

- **Bản chất `NaN` và `np.mean()` vs `np.nanmean()`:** `np.nan` biểu thị dữ liệu thiếu hoặc lỗi chuyển kiểu, **khác hoàn toàn** số `0`. Mọi phép so sánh thông thường với `np.nan` (kể cả `x == np.nan`) đều trả về `False`; do đó bắt buộc dùng `np.isnan(arr)` hoặc `np.isfinite(arr)`. Lưu ý `np.mean(arr)` **không tự động bỏ qua `NaN`** (nếu có dù chỉ 1 `NaN`, kết quả trả về `nan`); muốn bỏ qua `NaN` khi tính trung bình phải dùng `np.nanmean(arr)` hoặc lọc bằng `arr[~np.isnan(arr)].mean()`.
- **Kiểm tra mặt nạ rỗng trước khi thống kê:** Luôn kiểm tra `if np.any(mask):` (hoặc `np.count_nonzero(mask) > 0`) trước khi gọi `arr[mask].mean()` để tránh cảnh báo `RuntimeWarning` và kết quả `nan`.
- **Phân loại và đếm nhãn:** Dùng `np.where(cond, val_true, val_false)` để gắn nhãn vectơ hóa và `np.unique(labels, return_counts=True)` để thống kê số lượng từng nhãn.

> **Lưu ý phạm vi:** Phần đo hiệu năng bằng `timeit` chỉ nhằm minh họa lợi thế tốc độ của `NumPy` (đọc thêm, không bắt buộc trong Buổi 08–09). Mọi ngưỡng nhiệt độ minh họa (như `> 32 °C`) là giả định bài tập, không phải giới hạn phổ quát của mọi cảm biến.

## 9.9. Lỗi thường gặp, câu hỏi ôn tập và thực hành

- **Lỗi thường gặp:** (1) Dùng `and`/`or`/`not` trên mảng; (2) Quên ngoặc đơn quanh từng điều kiện con; (3) Gọi `mean()` khi `mask.sum() == 0`; (4) Tự động xóa mẫu bất thường thống kê khỏi mảng gốc; (5) Dùng `np.isnan()` trực tiếp trên mảng chuỗi chưa chuyển kiểu; (6) Dùng `arr == np.nan` để kiểm tra dữ liệu thiếu; (7) Dùng `np.where()` nhưng nhầm chỉ số mảng với `Sample_ID`; (8) Kết hợp các mảng khác kích thước mà không hiểu Broadcasting; (9) Dùng `curr > 0` để thay thế trạng thái lệnh `Pump_Command == "ON"`; (10) Dùng `reshape()` khi chưa kiểm tra cấu trúc và thứ tự dữ liệu.
- **Câu hỏi ôn tập:** (1) Vì sao `NumPy` dùng `&`, `|`, `~` thay cho `and`, `or`, `not`? (2) Phân biệt mẫu vượt cảnh báo, mẫu ngoài giới hạn kỹ thuật và mẫu bất thường thống kê? (3) Nêu hai giới hạn của tiêu chí phát hiện bất thường $\mu \pm 2\sigma$ và vì sao không được dùng kết quả $\pm 2\sigma$ để tự động kết luận thiết bị hỏng? (4) Vì sao phải kiểm tra cấu trúc và thứ tự dữ liệu trước `reshape()`? (5) Phân biệt `np.where(mask)[0]` và `sample_id[mask]`. (6) Tại sao `np.isnan()` không thể áp dụng trực tiếp cho mảng chuỗi? (7) Khi nào cần dùng `.copy()` thay vì slicing?
- **Thực hành tương ứng:** [**Buổi 08 – NumPy cơ bản**](../Thuc_Hanh/Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md) (`BT_TL_8.1` → `BT_TL_8.5`, `BT_VN_8.1` → `BT_VN_8.3`) và [**Buổi 09 – NumPy: Lọc, phân loại và kiểm tra chất lượng dữ liệu**](../Thuc_Hanh/Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md) (`BT_TL_9.1` → `BT_TL_9.5`, `BT_VN_9.1` → `BT_VN_9.3`).
