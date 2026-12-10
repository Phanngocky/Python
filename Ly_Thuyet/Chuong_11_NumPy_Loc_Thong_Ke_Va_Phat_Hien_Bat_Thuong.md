# CHƯƠNG 11: NUMPY – LỌC DỮ LIỆU, THỐNG KÊ VÀ PHÁT HIỆN DỮ LIỆU BẤT THƯỜNG

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 09 (`Thuc_Hanh/Buoi_09/`)  
> **Ngữ cảnh xuyên suốt:** Sử dụng mặt nạ logic (*Boolean Mask*) trên mảng dữ liệu cảm biến để lọc đa điều kiện, phân loại đầy đủ không chồng lấn, tách mẫu ngoài giới hạn kỹ thuật (`ADC` ngoài `0–4095`), đánh dấu dấu hiệu bất thường thống kê ($\mu \pm k\sigma$) và xử lý trường hợp rỗng.

---

## 11.1. Giới thiệu chương

Ở Chương 10, mọi phép tính đều áp dụng trên toàn bộ mảng. Trong thực tế vận hành trạm cảm biến, dữ liệu thu thập luôn có sự pha trộn giữa mẫu bình thường, mẫu vượt ngưỡng cảnh báo, mẫu hỏng ngoài dải đo thiết bị và các xung đột biến bất thường. Chương 11 trình bày cơ chế **`Boolean Mask`** giúp trích xuất, phân loại và đánh giá chất lượng dữ liệu có kiểm soát mà vẫn **giữ nguyên mảng dữ liệu gốc**.

---

## 11.2. Mục tiêu học tập

Sau khi hoàn thành Chương 11, sinh viên có khả năng:
1. Tạo và vận dụng mảng `bool` (*Boolean Mask*) để lọc phần tử thỏa một hoặc nhiều điều kiện.
2. Giải thích vì sao `NumPy` bắt buộc dùng **`&`**, **`|`**, **`~`** kèm **dấu ngoặc đơn `()`** thay vì `and`, `or`, `not`.
3. Xác định số lượng và vị trí mẫu bằng `np.count_nonzero()` và `np.where()` (quy đổi rõ `0-based` sang `1-based`).
4. Phân biệt chặt ba khái niệm: **cảnh báo vận hành**, **ngoài giới hạn kỹ thuật** và **dấu hiệu bất thường thống kê** ($\mu \pm k\sigma$).
5. Kiểm tra tính đầy đủ – không chồng lấn khi phân nhóm và xử lý an toàn trường hợp không có mẫu thỏa điều kiện.

---

## 11.3. Cơ chế Mặt nạ logic (*Boolean Mask*) và toán tử `&`, `|`, `~`

<p align="center"><img src="assets/ch07/fig07_02_boolean_mask_va_loc_du_lieu_numpy.png" alt="Cơ chế lọc dữ liệu bằng Boolean Mask, đa điều kiện và đánh dấu bất thường thống kê" width="780"/></p>
<p align="center"><em>Hình 11.1: Cơ chế lọc dữ liệu bằng <code>Boolean Mask</code>, quy tắc kết hợp đa điều kiện bằng <code>&amp;</code>, <code>|</code>, <code>~</code> có ngoặc đơn và gắn cờ bất thường <code>2σ</code>.</em></p>

**Vì sao `NumPy` không dùng `and`, `or`, `not` trên mảng?** Trong Python, `and`/`or`/`not` yêu cầu mỗi toán hạng quy về **một giá trị `True`/`False` duy nhất**; một mảng gồm nhiều phần tử `bool` không có một giá trị chân lý đơn lẻ nên Python báo lỗi `ValueError`. Các toán tử **`&`**, **`|`**, **`~`** so khớp **từng cặp phần tử tương ứng** cùng vị trí và trả về mặt nạ `bool` mới. Do độ ưu tiên của `&`, `|`, `~` cao hơn `<`, `>`, `<=`, `>=`, mỗi điều kiện con bắt buộc phải đặt trong ngoặc đơn `()`.

### Ví dụ 11.1: Lọc một điều kiện, tính tỷ lệ và báo cáo vị trí (`np.where`)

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

### Ví dụ 11.2: Phân loại 3 nhóm và kiểm chứng tính đầy đủ – không chồng lấn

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

## 11.4. Phân biệt ba khái niệm chất lượng dữ liệu và tiêu chí $\mu \pm k\sigma$

| Khái niệm | Tiêu chí | Xử lý chuẩn kỹ thuật |
| :--- | :--- | :--- |
| **1. Cảnh báo vận hành** | $T > 32\text{ °C}$ hoặc $T > 35\text{ °C}$ | Mẫu hợp lệ kỹ thuật nhưng cần cảnh báo; giữ nguyên dữ liệu gốc |
| **2. Ngoài giới hạn kỹ thuật** | $\text{ADC} \notin [0, 4095]$ hoặc $T \notin [0, 50]\text{ °C}$ | Mẫu không hợp lệ phần cứng; tách riêng trước khi chuyển đổi/thống kê |
| **3. Dấu hiệu bất thường thống kê** | $|x_i - \mu| > k\sigma$ ($k=1$ hoặc $2$) | **Chưa kết luận ngay là mẫu lỗi** (có thể là hiện tượng thực tế); gắn cờ kiểm tra |

### Ví dụ 11.3: Kiểm tra giới hạn ADC `[0, 4095]` trước khi chuyển sang điện áp

```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 5000, -20, 2900, 3100])
valid = (adc >= 0) & (adc <= 4095)
print(f"Hợp lệ: {int(valid.sum())} | Lỗi: {adc[~valid].tolist()} tại chỉ số {np.where(~valid)[0].tolist()}")
v_ok = adc[valid] / 4095 * 3.3
print(f"Điện áp TB (chỉ tính trên 10 mẫu hợp lệ): {v_ok.mean():.3f} V")
```

### Ví dụ 11.4: Phát hiện bất thường thống kê ($\pm 2\sigma$ vs $\pm 1\sigma$) và giới hạn của tiêu chí đơn giản

```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])
mu, sg = float(voltage.mean()), float(voltage.std(ddof=0))
for k in (2, 1):
    flag = np.abs(voltage - mu) > k * sg
    print(f"±{k}σ -> {int(flag.sum())} mẫu có dấu hiệu bất thường:", voltage[flag].tolist())
```

**Lưu ý giới hạn:** Tiêu chí $\mu \pm k\sigma$ nhạy cảm với chính các giá trị cực đoan (một xung lớn làm tăng mạnh $\sigma$, có thể che khuất xung nhỏ hơn) và giả định dữ liệu phân bố khá đối xứng quanh trung bình. Do đó luôn kết hợp thêm kiểm tra giới hạn kỹ thuật và quan sát biểu đồ (Chương 12).

### Ví dụ 11.5: Kiểm tra chất lượng chuỗi nhiệt độ (`0–50 °C`, cảnh báo `> 35 °C`)

```python
t95 = np.array([24.8, 25.1, 26.0, 25.5, 39.8, 26.2,
                -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])
ok = (t95 >= 0.0) & (t95 <= 50.0)
warn = ok & (t95 > 35.0)
print(f"Hợp lệ: {int(ok.sum())} (TB={t95[ok].mean():.2f} °C) | Ngoài miền: {t95[~ok].tolist()} | Cảnh báo: {t95[warn].tolist()}")
```

**Kết quả thực thi:** `10` mẫu hợp lệ (`TB = 28.56 °C`), `2` mẫu ngoài miền (`-5.0`, `52.0`), `2` mẫu cảnh báo (`39.8`, `40.5`).

---

## 11.5. Lỗi thường gặp, câu hỏi ôn tập và thực hành

- **Lỗi thường gặp:** (1) Dùng `and`/`or`/`not` trên mảng; (2) Quên ngoặc đơn quanh từng điều kiện con; (3) Gọi `mean()` khi `mask.sum() == 0`; (4) Tự động xóa mẫu bất thường thống kê khỏi mảng gốc.
- **Câu hỏi ôn tập:** (1) Vì sao `NumPy` dùng `&`, `|`, `~` thay cho `and`, `or`, `not`? (2) Phân biệt mẫu vượt cảnh báo, mẫu ngoài giới hạn kỹ thuật và mẫu bất thường thống kê? (3) Nêu hai giới hạn của tiêu chí phát hiện bất thường $\mu \pm 2\sigma$?
- **Thực hành tương ứng:** Buổi 09 (`Thuc_Hanh/Buoi_09/` – `BT9.1`–`BT9.5` & `HW9.1`–`HW9.3`).
