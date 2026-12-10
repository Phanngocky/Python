# BUỔI 09: NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Phân bổ thực hành:** Tiết 1 (`BT9.1`) · Tiết 2 (`BT9.2`, `BT9.3`) · Tiết 3 (`BT9.4` nâng cao, `BT9.5` tích hợp)
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và phát hiện bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT9.1 – Bắt buộc) – Lọc dữ liệu theo một điều kiện

Tạo mặt nạ logic `mask = temperature > 30`, trích xuất các mẫu vượt ngưỡng, đếm số lượng, tính tỷ lệ phần trăm, giá trị trung bình của nhóm chọn và báo cáo vị trí theo cả chỉ số mảng (`0-based`) lẫn thứ tự lần đo (`1-based`).

**Dữ liệu đầu vào:**
```python
temperature = np.array([24.5, 25.0, 31.2, 28.5, 35.0, 29.0,
                        32.5, 26.0, 38.0, 27.5, 30.5, 33.0])
```

**Nhật ký chạy mẫu:**
<pre>
Số mẫu vượt 30 °C      : 6 (50.0%)
Trung bình nhóm chọn   : 33.37 °C
Chỉ số mảng (0-based)  : [2, 4, 6, 8, 10, 11]
Thứ tự lần đo (1-based): [3, 5, 7, 9, 11, 12]
</pre>

> **Hàm / cú pháp hữu ích:** `mask = arr > 30`, `arr[mask]`, `np.count_nonzero()`, `np.where(mask)[0]`

---

### Bài 2 (BT9.2 – Bắt buộc) – Phân loại dữ liệu bằng nhiều điều kiện

Phân loại 14 mẫu nhiệt độ thành ba nhóm: **Thấp** ($T < 25	ext{ °C}$), **Bình thường** ($25 \le T \le 32	ext{ °C}$) và **Cảnh báo** ($T > 32	ext{ °C}$). Tính số lượng, trung bình từng nhóm và **kiểm tra tổng số mẫu của ba nhóm có bằng `14`** (đầy đủ và không chồng lấn).

**Dữ liệu đầu vào:**
```python
temperature = np.array([22.5, 24.8, 25.0, 26.5, 28.0, 30.5, 32.0,
                        32.5, 34.0, 35.5, 27.5, 23.8, 31.0, 33.2])
```

**Nhật ký chạy mẫu:**
<pre>
Thấp (< 25 °C)        : 3 mẫu | TB = 23.70 °C
Bình thường (25–32 °C): 7 mẫu | TB = 28.64 °C
Cảnh báo (> 32 °C)    : 4 mẫu | TB = 33.80 °C
Tổng kiểm tra         : 14 / 14 (Đầy đủ, không chồng lấn)
</pre>

> **Hàm / cú pháp hữu ích:** `&`, `|`, `~`, dấu ngoặc đơn `()`, `assert`

---

### Bài 3 (BT9.3 – Bắt buộc) – Kiểm tra giới hạn kỹ thuật của dữ liệu ADC

Tách các mẫu `ADC` hợp lệ ($0 \le 	ext{ADC} \le 4095$) khỏi mẫu không hợp lệ, in vị trí các mẫu ngoài miền và **chỉ chuyển đổi sang điện áp ($V_{	ext{ref}} = 3{,}3	ext{ V}$) trên các mẫu hợp lệ**.

**Dữ liệu đầu vào:**
```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 5000, -20, 2900, 3100])
```

**Nhật ký chạy mẫu:**
<pre>
Số mẫu hợp lệ     : 10 (83.3%)
Mẫu không hợp lệ  : [5000, -20] tại chỉ số [8, 9]
Điện áp TB hợp lệ : 2.028 V
</pre>

> **Hàm / cú pháp hữu ích:** `(adc >= 0) & (adc <= 4095)`, `~valid_mask`, `np.where()`

---

### Bài 4 (BT9.4 – Nâng cao) – Phát hiện mẫu có dấu hiệu bất thường thống kê

Tính trung bình $\mu$ và độ lệch chuẩn $\sigma$ (`ddof=0`) của chuỗi điện áp, đánh dấu các mẫu nằm ngoài khoảng $\mu \pm 2\sigma$, so sánh với $\mu \pm 1\sigma$ và nhận xét.

**Dữ liệu đầu vào:**
```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])
```

**Nhật ký chạy mẫu:**
<pre>
Tiêu chí ±2σ -> 1 mẫu có dấu hiệu bất thường: [2.95] (idx [6])
Tiêu chí ±1σ -> 2 mẫu có dấu hiệu bất thường: [2.95, 0.15] (idx [6, 10])
</pre>

> **Lưu ý học thuật:** Gọi là *mẫu có dấu hiệu bất thường theo tiêu chí thống kê*, không kết luận vội là "mẫu lỗi".

---

### Bài 5 (BT9.5 – Tích hợp) – Kiểm tra chất lượng chuỗi dữ liệu nhiệt độ

Với giới hạn kỹ thuật `0–50 °C` và ngưỡng cảnh báo `> 35 °C`, tách dữ liệu hợp lệ/không hợp lệ, xác định mẫu hợp lệ vượt ngưỡng cảnh báo, tính thống kê trên nhóm hợp lệ và **giữ nguyên mảng gốc**.

**Dữ liệu đầu vào:**
```python
temperature = np.array([24.8, 25.1, 26.0, 25.5, 39.8, 26.2,
                        -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])
```

**Nhật ký chạy mẫu:**
<pre>
Hợp lệ (0–50 °C)      : 10 mẫu (83.3%) | TB = 28.56 °C
Ngoài giới hạn        : [-5.0, 52.0]
Hợp lệ vượt cảnh báo  : [39.8, 40.5]
</pre>

---

## PHẦN B. BÀI TẬP VỀ NHÀ

### Bài 1 (HW9.1 – Củng cố) – Phân loại 24 mẫu điện áp cảm biến
Phân loại 24 mẫu điện áp thành 3 nhóm (thấp, bình thường, cao), tính số lượng, tỷ lệ và trung bình mỗi nhóm.

### Bài 2 (HW9.2 – Phân tích) – So sánh tiêu chí $\pm 1\sigma$ và $\pm 2\sigma$
Áp dụng hai ngưỡng lên dữ liệu điện áp có mẫu đột biến và giải thích vì sao không thể kết luận mọi mẫu bị đánh dấu đều là lỗi cảm biến.

### Bài 3 (HW9.3 – Cầu nối sang Buổi 11) – Lọc hai mảng song song nhiều trạm
Cho hai mảng song song `station_id` và `temperature` cùng kích thước; dùng chung một mặt nạ để xác định trạm vượt ngưỡng và đếm số lần cảnh báo theo từng trạm.
