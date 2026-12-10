# CHƯƠNG 10: NUMPY – MẢNG SỐ (`ndarray`) VÀ TÍNH TOÁN VECTOR HÓA

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 08 (`Thuc_Hanh/Buoi_08/`)  
> **Ngữ cảnh xuyên suốt:** Tổ chức dữ liệu đo 24 thời điểm/trạm thành mảng một chiều `ndarray`, hiệu chỉnh sai lệch hệ thống, chuyển đổi `ADC` 12 bit sang điện áp, phân biệt độ lệch chuẩn tổng thể (`ddof=0`) với mẫu (`ddof=1`) và so sánh hiệu năng với Python thuần bằng `timeit`.

---

## 10.1. Giới thiệu chương

Ở Chương 9, ta đã thấy xử lý chuỗi đo bằng vòng lặp Python thuần đòi hỏi nhiều mã lệnh và chạy chậm khi số lượng mẫu tăng lên hàng trăm nghìn. **NumPy** (*Numerical Python*) cung cấp kiểu mảng đồng nhất **`ndarray`** lưu trữ liên tục trong bộ nhớ và thực thi phép toán vectơ hóa bằng mã C, trở thành nền tảng tính toán số cho toàn bộ Phần III và Phần IV của giáo trình.

---

## 10.2. Mục tiêu học tập

Sau khi hoàn thành Chương 10, sinh viên có khả năng:
1. Giải thích bản chất tổ chức bộ nhớ đồng nhất của `ndarray` và sự khác biệt với `list` Python.
2. Khởi tạo `ndarray` (`np.array`, `np.arange`, `np.linspace`) và kiểm tra bốn thuộc tính `dtype`, `ndim`, `size`, `shape`.
3. Thực hiện chính xác *indexing*, *slicing* và quy đổi giữa **thứ tự lần đo (1-based)** với **chỉ số mảng (0-based)**.
4. Vận dụng phép toán vectơ hóa và *broadcasting* cơ bản để hiệu chỉnh sai lệch cảm biến và chuyển đổi `ADC` $N$ bit ($V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$).
5. Tính các đại lượng thống kê (`sum`, `mean`, `min`, `max`, `std`), phân biệt rõ **`ddof=0`** (tổng thể) với **`ddof=1`** (mẫu), kiểm chứng số thực bằng `np.testing.assert_allclose()` và đo hiệu năng lặp bằng `timeit`.

---

## 10.3. So sánh `List` Python và `ndarray` của `NumPy`

| Tiêu chí so sánh | Danh sách Python (`list`) | Mảng `NumPy` (`ndarray`) |
| :--- | :--- | :--- |
| **Kiểu phần tử** | Hỗn hợp (`[25.6, "S01", 2500]`) | **Đồng nhất một kiểu** (`int64`, `float64`, `bool`...) |
| **Phép nhân vô hướng (`* 2`)** | Lặp lại danh sách | Nhân từng phần tử với `2` |
| **Phép trừ hằng số (`- 0.02`)** | Báo lỗi `TypeError` | Trừ `0.02` cho toàn bộ mảng (*broadcasting*) |
| **Hiệu năng trên mảng lớn** | Vòng lặp thông dịch từng phần tử | Vectơ hóa trên lõi C, nhanh hơn nhiều lần |

<p align="center"><img src="assets/ch07/fig07_01_list_vs_ndarray_va_vecto_hoa.png" alt="So sánh List Python thuần với NumPy ndarray và 4 thuộc tính cốt lõi" width="780"/></p>
<p align="center"><em>Hình 10.1: Đối chiếu <code>List</code> Python thuần với phép toán vectơ hóa <code>NumPy</code> và bốn thuộc tính <code>ndim</code>, <code>shape</code>, <code>size</code>, <code>dtype</code>.</em></p>

---

## 10.4. Khởi tạo, truy cập (`Indexing`) và cắt lát (`Slicing`)

### Ví dụ 10.1: Khởi tạo mảng 24 mẫu nhiệt độ, khảo sát thuộc tính và trích xuất theo quy ước chỉ số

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

## 10.5. Phép toán vectơ hóa, chuyển đổi ADC và độ lệch chuẩn (`ddof=0` vs `ddof=1`)

### Ví dụ 10.2: Hiệu chỉnh sai lệch điện áp `-0.02 V` và khuếch đại `× 2`

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    1.09, 1.06, 1.01, 1.05, 1.04, 1.08])
v_corr = voltage - 0.02
v_amp = v_corr * 2.0
print("TB trước hiệu chỉnh:", f"{voltage.mean():.3f} V | sau:", f"{v_corr.mean():.3f} V")
```

### Ví dụ 10.3: Chuyển đổi ADC 12 bit và phân biệt độ lệch chuẩn `ddof=0` vs `ddof=1`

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

## 10.6. Kiểm chứng tương đương số thực và đo hiệu năng bằng `timeit`

Khi so sánh tốc độ giữa Python thuần và `NumPy`, **không đo một lần trên mảng nhỏ 10 phần tử**; phải đo trên **dữ liệu đủ lớn** (ví dụ $100\,000$ mẫu), lặp nhiều lần bằng thư viện `timeit`, và kiểm chứng hai kết quả tương đương bằng `np.testing.assert_allclose()` (không dùng `==` tuyệt đối cho số thực).

### Ví dụ 10.4: Đối chiếu độ chính xác và tốc độ trên `100 000` mẫu ADC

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

## 10.7. Lỗi thường gặp, câu hỏi ôn tập và thực hành

- **Lỗi thường gặp:** (1) Nhầm thứ tự lần đo `1-based` với chỉ số mảng `0-based`; (2) So sánh hai mảng số thực bằng `==` thay vì `np.testing.assert_allclose()`; (3) Quên kiểm tra mảng rỗng (`arr.size > 0`) trước khi gọi `np.mean()`; (4) Không ghi rõ `ddof=0` hay `ddof=1` khi so sánh độ lệch chuẩn giữa `NumPy` và `Pandas`.
- **Câu hỏi ôn tập:** (1) Nêu ba điểm khác biệt cốt lõi giữa `list` và `ndarray`? (2) Phân biệt `np.std(x, ddof=0)` và `np.std(x, ddof=1)`? (3) Vì sao khi đo hiệu năng cần dùng `timeit` lặp nhiều lần trên dữ liệu đủ lớn?
- **Thực hành tương ứng:** Buổi 08 (`Thuc_Hanh/Buoi_08/` – `BT8.1`–`BT8.5` & `HW8.1`–`HW8.3`).
