# CHƯƠNG 7: NUMPY — MẢNG SỐ (`ndarray`), VECTƠ HÓA VÀ LỌC DỮ LIỆU ĐO

> **Thời lượng dự kiến:** 2 giờ lên lớp / 6 giờ tự học trước ở nhà (phục vụ liên kết cho **Buổi 08** và **Buổi 09**, Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 08 (`Thuc_Hanh/Buoi_08/`) và Buổi 09 (`Thuc_Hanh/Buoi_09/`)  
> **Ngữ cảnh xuyên suốt:** Chuyển đổi dãy giá trị ADC 12 bit sang điện áp bằng vectơ hóa, tính thống kê hàng loạt, kiểm chứng tương đương với Python thuần, lọc đa điều kiện bằng Boolean Mask và phát hiện giá trị bất thường theo ngưỡng kỹ thuật và tiêu chí thống kê.

---

## 7.1. Giới thiệu chương

Qua sáu chương đầu, sinh viên đã hoàn thiện toàn bộ nền tảng xử lý dữ liệu bằng Python thuần (`list`, vòng lặp `for`, tệp `TXT`/`CSV`, hàm `def` và `dict`). Tuy nhiên, khi một hệ thống đo lường thu thập hàng nghìn đến hàng triệu mẫu số liên tiếp từ cảm biến hoặc bộ ADC, việc tính toán từng phần tử bằng vòng lặp `for` trở nên dài dòng và chậm chạp.

Chương 7 giới thiệu thư viện **`NumPy`** với cấu trúc mảng số đồng nhất **`ndarray`**, cho phép thực hiện phép toán **vectơ hóa (*vectorization*)** trên toàn bộ mảng, tính nhanh các đại lượng thống kê và lọc dữ liệu theo nhiều điều kiện bằng **Boolean Mask**.

---

## 7.2. Mục tiêu học tập

Sau khi hoàn thành Chương 7, sinh viên có khả năng:

1. Phân biệt rõ bản chất của `list` Python với mảng số `numpy.ndarray` và giải thích bốn thuộc tính `ndim`, `shape`, `size`, `dtype`.
2. Khởi tạo mảng bằng `np.array()`, `np.arange()`, `np.linspace()`; truy cập phần tử và cắt mảng (*slicing*).
3. Thực hiện phép toán vectơ hóa trên toàn mảng để chuyển đổi dãy ADC 12 bit sang điện áp ($V = \text{ADC}/4095 \times 3.3$) mà không cần vòng lặp `for`.
4. Tính toán các đại lượng thống kê (`np.sum`, `np.mean`, `np.min`, `np.max`, `np.std`) và kiểm chứng tương đương giữa Python thuần và NumPy bằng `np.testing.assert_allclose()`.
5. Xây dựng và kết hợp **Boolean Mask** đơn điều kiện và đa điều kiện (`&`, `|`, `~`) để lọc dữ liệu hợp lệ, đếm mẫu vượt ngưỡng và nhận diện giá trị bất thường.

---

## 7.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** `list`, chỉ số/slicing, vòng lặp `for`, hàm (`def`), công thức chuyển đổi ADC 12 bit ($V_{ref} = 3.3\text{ V}$) và quy ước miền dữ liệu cảm biến (Chương 1–6).
- **Phạm vi và giới hạn kiến thức của Chương 7:**

| Nhóm kiến thức | Nội dung cụ thể | Phân bổ thực hành |
| :--- | :--- | :--- |
| **Buổi 08 (Nền tảng NumPy)** | `import numpy as np`, `np.array`, `np.arange`, `np.linspace`, `ndim/shape/size/dtype`, slicing, vectơ hóa, `sum/mean/min/max/std` (`ddof=0`), `np.testing.assert_allclose()`, làm quen Boolean Mask đơn | `Thuc_Hanh/Buoi_08/` |
| **Buổi 09 (Lọc & Bất thường)** | Boolean Mask đầy đủ, toán tử `&`, `|`, `~`, lọc miền hợp lệ, đếm `np.sum(mask)`, phát hiện bất thường theo ngưỡng và tiêu chí $\mu \pm k\sigma$, thống kê trước và sau lọc | `Thuc_Hanh/Buoi_09/` |
| **Chưa đưa vào bắt buộc** | Đại số tuyến tính nâng cao, broadcasting nhiều chiều phức tạp, `Pandas`, `Matplotlib`, xử lý ảnh/OpenCV, học máy | Chuyển sang Chương 8 (Buổi 10–12) |

---

## 7.4. So sánh `List` Python với `NumPy ndarray` và phép toán vectơ hóa

Hình 7.1 đối chiếu cách chuyển đổi dãy ADC sang điện áp giữa Python thuần và NumPy, đồng thời hệ thống hóa bốn thuộc tính cốt lõi của `ndarray`:
- **`ndim`**: số chiều của mảng (mảng 1 chiều có `ndim = 1`).
- **`shape`**: kích thước theo từng chiều dạng tuple; lưu ý `(5,)` biểu diễn mảng 1 chiều gồm 5 phần tử, không phải ma trận 5 hàng.
- **`size`**: tổng số phần tử trong toàn mảng; luôn kiểm tra `arr.size > 0` trước khi gọi `np.mean()` hoặc `np.min()` để tránh cảnh báo hoặc lỗi trên mảng rỗng.
- **`dtype`**: kiểu dữ liệu đồng nhất của các phần tử (ví dụ `int64` cho mảng ADC nguyên, `float64` cho mảng điện áp/nhiệt độ thực).

<p align="center"><img src="../assets/ch07/fig07_01_list_vs_ndarray_va_vecto_hoa.png" alt="So sánh List Python thuần với NumPy ndarray và 4 thuộc tính cốt lõi" width="780"/></p>
<p align="center"><em>Hình 7.1: Đối chiếu cách viết vòng lặp trên <code>list</code> với phép toán vectơ hóa trên <code>ndarray</code>, bốn thuộc tính cơ bản và nguyên tắc kiểm chứng số thực.</em></p>

### 7.4.1. Các hàm tạo mảng cơ bản

| Cú pháp | Chức năng | Ví dụ kỹ thuật | Kết quả |
| :--- | :--- | :--- | :--- |
| `np.array(lst)` | Tạo `ndarray` từ `list` | `np.array([10, 20, 30])` | `array([10, 20, 30])` |
| `np.arange(start, stop, step)` | Sinh dãy theo **bước nhảy** `step` (không gồm `stop`) | `np.arange(0, 6, 1)` | `array([0, 1, 2, 3, 4, 5])` |
| `np.linspace(start, stop, num)` | Sinh **đúng `num` điểm** cách đều gồm cả hai đầu mút | `np.linspace(0, 1, 6)` | `array([0., 0.2, 0.4, 0.6, 0.8, 1.])` |

---

## 7.5. Truy cập, cắt mảng (*slicing*) và thống kê trên mảng

Cú pháp chỉ số và cắt mảng trên `ndarray` 1 chiều tương đồng với `list`: `arr[0]` (mẫu đầu), `arr[-1]` (mẫu cuối), `arr[:3]` (3 mẫu đầu), `arr[3:7]` (chỉ số 3 đến 6), `arr[::2]` (các mẫu vị trí chẵn).

Các hàm thống kê cơ bản trên mảng số gồm: `np.sum()`, `np.mean()`, `np.min()`, `np.max()` và `np.std()` (mặc định `ddof=0` — độ lệch chuẩn tổng thể trên toàn tập mẫu đang xét).

#### Ví dụ 7.1: Chuyển đổi ADC và thống kê điện áp

```python
import numpy as np

adc_values = np.array([1250, 2100, 3050, 4095, 0, 2750, 3300, 1800])
voltages = adc_values / 4095 * 3.3

print("Điện áp (V):", np.round(voltages, 3))
print(f"Trung bình: {np.mean(voltages):.3f} V | Min: {np.min(voltages):.3f} V | Max: {np.max(voltages):.3f} V | Độ lệch chuẩn: {np.std(voltages):.3f} V")
```

**Kết quả:** Điện áp lần lượt là `[1.007, 1.692, 2.458, 3.300, 0.000, 2.216, 2.659, 1.451]` V; trung bình `1.848 V`, nhỏ nhất `0.000 V`, lớn nhất `3.300 V`, độ lệch chuẩn `0.973 V`.

---

## 7.6. Boolean Mask, lọc đa điều kiện và phát hiện giá trị bất thường

### 7.6.1. Bước chuyển từ lọc bằng vòng lặp `for + if` sang `NumPy Boolean Mask`

Ở các chương Python thuần, để tách các mẫu vượt ngưỡng, ta phải tạo danh sách rỗng, duyệt từng phần tử bằng `for`, kiểm tra `if` và gọi `append()`. Với `NumPy`, **Boolean Mask** giữ nguyên logic điều kiện đã học nhưng thực hiện song song trên toàn bộ mảng (Bảng 7.1).

| Tiêu chí so sánh | Lọc bằng `for + if` (Python thuần) | Lọc bằng `Boolean Mask` (`NumPy`) |
| :--- | :--- | :--- |
| **Cách thực hiện** | Duyệt từng phần tử, kiểm tra `if` rồi `append()` vào `list` mới | Tạo mảng mặt nạ `True/False` rồi trích xuất một lần bằng `arr[mask]` |
| **Kết hợp nhiều điều kiện** | Dùng từ khóa `and`, `or`, `not` | Bắt buộc dùng `&`, `|`, `~` và bọc từng điều kiện trong ngoặc đơn `()` |
| **Đếm & lấy vị trí mẫu** | Dùng biến đếm `count += 1` và chỉ số `i` | Dùng `np.count_nonzero(mask)` (hoặc `np.sum(mask)`) và `np.where(mask)[0]` |
| **Bảo toàn dữ liệu gốc** | Phải tự tạo `list` mới để không ghi đè `list` gốc | `arr[mask]` mặc định trả về mảng mới, giữ nguyên mảng gốc |

```python
# 1. Python thuần: duyệt for + if + append
high_py = []
for t in [25.1, 28.5, 31.2, 29.0, 35.0]:
    if t > 30:
        high_py.append(t)

# 2. NumPy Boolean Mask: biểu diễn đúng cùng điều kiện trên toàn bộ mảng
temps = np.array([25.1, 28.5, 31.2, 29.0, 35.0])
high_np = temps[temps > 30]   # array([31.2, 35.0])
```

Nhìn theo mạch này, Boolean Mask chính là dạng vectơ hóa của vòng lặp lọc `for + if` quen thuộc.

### 7.6.2. Cơ chế mặt nạ logic và quy tắc kết hợp đa điều kiện

Khi áp dụng phép so sánh lên một `ndarray`, NumPy trả về một **mảng Boolean (*Boolean Mask*)** có cùng kích thước, trong đó mỗi vị trí mang giá trị `True` nếu phần tử tương ứng thỏa điều kiện và `False` nếu không thỏa. Truyền mặt nạ này vào cặp ngoặc vuông `arr[mask]` sẽ trích xuất một mảng con mới mà **không làm thay đổi mảng gốc** (Hình 7.2).

<p align="center"><img src="../assets/ch07/fig07_02_boolean_mask_va_loc_du_lieu_numpy.png" alt="Cơ chế Boolean Mask, kết hợp đa điều kiện và ứng dụng lọc giá trị bất thường" width="780"/></p>
<p align="center"><em>Hình 7.2: Cơ chế tạo và áp dụng Boolean Mask, quy tắc toán tử logic mảng (<code>&amp;</code>, <code>|</code>, <code>~</code>) và lọc giá trị bất thường theo tiêu chí thống kê.</em></p>

### Quy tắc bắt buộc khi kết hợp nhiều điều kiện

Trên `ndarray`, không được dùng từ khóa `and`, `or`, `not` của Python thuần (sẽ phát sinh `ValueError: The truth value of an array with more than one element is ambiguous`). Bắt buộc sử dụng toán tử theo từng phần tử **`&`** (VÀ), **`|`** (HOẶC), **`~`** (PHỦ ĐỊNH) và **bọc từng điều kiện trong ngoặc đơn `()`**:

```python
valid_mask = (adc_values >= 0) & (adc_values <= 4095)
valid_adc = adc_values[valid_mask]
invalid_count = np.sum(~valid_mask)
```

---

## 7.7. Nguyên tắc kiểm chứng số học và toàn vẹn dữ liệu

- **Không so sánh bằng tuyệt đối số thực (`==`):** Do sai số biểu diễn dấu phẩy động IEEE 754, khi kiểm chứng kết quả giữa Python thuần và NumPy, ta dùng `np.testing.assert_allclose(py_vals, np_vals)`.
- **NumPy không tự kiểm tra tính hợp lệ vật lý:** Nếu mảng chứa `ADC = 5000` hoặc `ADC = -10`, lệnh `adc / 4095 * 3.3` vẫn chạy bình thường và tạo ra điện áp vô nghĩa. Do đó, bước lọc miền bằng Boolean Mask phải luôn thực hiện **trước** khi tính thống kê báo cáo.
- **Độ lệch chuẩn không tự kết luận mẫu lỗi:** Độ lệch chuẩn $\sigma$ chỉ đo mức độ phân tán quanh giá trị trung bình; việc phân loại bất thường luôn phải nêu rõ tiêu chí kỹ thuật hoặc ngưỡng thống kê ($\mu \pm k\sigma$).

---

## 7.8. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 7.2: Kiểm chứng tương đương giữa Python thuần và NumPy trên dãy 8 mẫu ADC

```python
import numpy as np

adc_list = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]

# Cách 1: Python thuần
total_py = 0
voltage_py = []
for adc in adc_list:
    total_py += adc
    voltage_py.append(adc / 4095 * 3.3)
avg_py = total_py / len(adc_list)

# Cách 2: NumPy vectơ hóa
adc_arr = np.array(adc_list)
total_np = np.sum(adc_arr)
avg_np = np.mean(adc_arr)
voltage_np = adc_arr / 4095 * 3.3

np.testing.assert_allclose(voltage_py, voltage_np)
print(f"Tổng ADC: Python={total_py} | NumPy={total_np}")
print(f"TB ADC:   Python={avg_py:.3f} | NumPy={avg_np:.3f}")
print(f"TB V:     {np.mean(voltage_np):.3f} V — Kiểm chứng assert_allclose đạt chuẩn!")
```

### Ví dụ 7.3 (Liên kết Buổi 09): Phân loại 3 nhóm trạng thái (hợp lệ, cảnh báo, ngoài giới hạn) và giữ nguyên dữ liệu gốc

```python
import numpy as np

temperature = np.array([24.8, 25.1, 26.0, 25.5, 39.8, 26.2, -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])
valid_mask = (temperature >= 0) & (temperature <= 50)
invalid_mask = ~valid_mask
warning_mask = valid_mask & (temperature > 35)

print("Ngoài giới hạn [0, 50]:", temperature[invalid_mask], "| Vị trí:", np.where(invalid_mask)[0])
print("Cảnh báo (> 35 °C trong miền hợp lệ):", temperature[warning_mask], "| Vị trí:", np.where(warning_mask)[0])
print(f"Trung bình nhóm hợp lệ (10 mẫu): {np.mean(temperature[valid_mask]):.2f} °C")
```

**Kết quả:** Có `2` mẫu ngoài giới hạn (`[-5.0, 52.0]` tại vị trí `[6, 8]`), `2` mẫu hợp lệ nhưng vượt ngưỡng cảnh báo (`[39.8, 40.5]` tại vị trí `[4, 11]`), và trung bình `10` mẫu hợp lệ là **`28.56 °C`**. Mảng gốc `temperature` được giữ nguyên hoàn toàn.

---

## 7.9. Phân tích kết quả và ý nghĩa kỹ thuật

- Cả hai phương pháp đều cho tổng ADC `18345`, trung bình ADC `2293.125`, điện áp trung bình `1.848 V`, và `np.testing.assert_allclose()` xác nhận từng phần tử điện áp tương đương trong giới hạn sai số dấu phẩy động.
- Giá trị lớn nhất của NumPy ở giai đoạn nhập môn không nằm ở việc chạy nhanh hơn vài micro-giây trên 8 mẫu, mà ở **cách biểu diễn dữ liệu đồng nhất**, cú pháp toán học gọn gàng (`adc / 4095 * 3.3`) và khả năng mở rộng mượt mà khi dữ liệu tăng lên hàng chục nghìn mẫu hoặc chuyển sang `Matplotlib`, `Pandas` và học máy.

---

## 7.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Lỗi `ValueError` khi kết hợp điều kiện mảng | Dùng `and`, `or`, `not` thay cho `&`, `|`, `~` | Dùng `&`, `|`, `~` và bọc mỗi điều kiện trong `()` |
| Lỗi `TypeError` khi thiếu ngoặc trong `&` | Độ ưu tiên của `&` cao hơn `>=`, `<=` | Viết `(adc >= 0) & (adc <= 4095)` |
| Tính thống kê trên mảng rỗng (`size == 0`) | Gọi `np.mean(np.array([]))` tạo ra `nan` hoặc lỗi với `np.min()` | Luôn kiểm tra `if arr.size > 0:` trước khi tính |
| Không kiểm tra miền ADC trước khi đổi điện áp | Giá trị âm hoặc `> 4095` làm sai lệch trung bình điện áp | Lọc bằng `valid_mask = (adc >= 0) & (adc <= 4095)` trước |
| Nhầm `shape = (8,)` là ma trận 8 hàng | Chưa hiểu cách biểu diễn tuple 1 phần tử của mảng 1 chiều | Kiểm tra đồng thời `ndim == 1` và `shape == (8,)` |

---

## 7.11. Tổng kết kiến thức và Liên kết kế thừa

- `ndarray` lưu dữ liệu số đồng nhất, hỗ trợ vectơ hóa và bộ hàm thống kê chuẩn (`sum`, `mean`, `min`, `max`, `std`).
- Boolean Mask kết hợp `&`, `|`, `~` là công cụ trọng tâm để lọc và phát hiện bất thường ở Buổi 09.
- **Bảng kế thừa sang Chương 8:** Mảng `NumPy` là nền tảng trực tiếp để vẽ biểu đồ với **`Matplotlib`** (Buổi 10), xử lý bảng dữ liệu với **`Pandas`** (Buổi 11) và chuẩn bị ma trận đặc trưng `X`, nhãn `y` cho nhập môn **Học máy / Học sâu** (Buổi 12).

---

## 7.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Nêu ba điểm khác biệt cốt lõi giữa `list` Python và `numpy.ndarray`.
2. Phân biệt `np.arange(0, 1, 0.2)` và `np.linspace(0, 1, 6)`.
3. Giải thích ý nghĩa của bốn thuộc tính `ndim`, `shape`, `size`, `dtype`.
4. Vì sao phép chia `adc_values / 4095 * 3.3` trên `ndarray` có kiểu `float64` dù `adc_values` là `int64`?
5. Tại sao khi kiểm chứng hai mảng điện áp tính bằng Python thuần và NumPy nên dùng `np.testing.assert_allclose()` thay vì so sánh `==`?
6. Viết biểu thức Boolean Mask để lọc các mẫu nhiệt độ nằm trong khoảng đóng `[20.0, 35.0] °C`.

---

## 7.13. Bài tập vận dụng và Thực hành tương ứng

- **Buổi 08 (`Thuc_Hanh/Buoi_08/`):** `BT8.1` (tạo mảng và 4 thuộc tính), `BT8.2` (truy cập và slicing 10 mẫu), `BT8.3` (vectơ hóa chuyển đổi ADC), `BT8.4` (thống kê 10 mẫu nhiệt độ), `BT8.5` (kiểm chứng Python thuần vs NumPy với `assert_allclose`), cùng `HW8.1`–`HW8.3` (cầu nối Boolean Mask).
- **Buổi 09 (`Thuc_Hanh/Buoi_09/`):** Chuyên sâu về Boolean Mask đa điều kiện, lọc miền hợp lệ, so sánh thống kê trước/sau lọc và phát hiện giá trị bất thường.

---

## 7.14. Tài liệu tham khảo

1. NumPy Developers, *NumPy: The Absolute Basics for Beginners — Official Documentation*, https://numpy.org/doc/stable/user/absolute_beginners.html.
2. Jake VanderPlas, *Python Data Science Handbook* (2nd Edition), Chapter 2: Introduction to NumPy, O'Reilly Media, 2023.
