# CHƯƠNG 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU KỸ THUẬT

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 10 ([`Buoi_10`](../Thuc_Hanh/Buoi_10_Matplotlib_Truc_Quan_Hoa_Du_Lieu_Do.md))  
> **Ngữ cảnh xuyên suốt:** Biểu diễn, hiệu chỉnh và diễn giải dữ liệu đo của hệ thống 12 trạm cảm biến (`S01`–`S12`, 24 thời điểm/trạm = 288 bản ghi), tín hiệu điện áp hình sin và xung số `3.3 V`, kết hợp trực tiếp mặt nạ lọc `NumPy` từ Chương 9.

---

## 10.1. Giới thiệu chương

Sau Chương 9, người lập trình đã có thể tính trung bình, độ lệch chuẩn và đếm số mẫu vượt ngưỡng bằng `NumPy`. Tuy nhiên, **các con số thống kê đơn lẻ dễ che giấu đặc điểm vật lý quan trọng của tín hiệu đo**: hai chuỗi nhiệt độ có thể cùng trung bình `27.5 °C`, nhưng một chuỗi ổn định suốt ngày còn chuỗi kia dao động mạnh từ `22 °C` ban đêm lên `36 °C` buổi trưa kèm một xung nhiễu `62 °C`.

**Matplotlib** (phát triển từ năm 2003, mô phỏng phong cách tập lệnh đồ họa khoa học của MATLAB trong Python; cài đặt bằng `pip install matplotlib`) là thư viện chuẩn để trực quan hóa dữ liệu đo lường. Chương 10 hướng dẫn đầy đủ từ **phân cấp đối tượng (`Figure` → `Axes` → `Artists` (`Line2D`, `Patch`, `Collection`, `Text`, `Annotation`))**, cú pháp chi tiết của `plot(x, y, format_string, **kwargs)`, bảng hiệu chỉnh màu/đường/điểm đánh dấu, tổ chức nhiều đồ thị (`figure()`, `subplot(m, n, p)` và `subplots(m, n)`), các hàm vẽ chuyên dụng (`bar`, `scatter`, `step`, `pie`, `hist`), chú thích mũi tên (`annotate`) cho đến đồ thị giám sát tách mẫu lỗi và xuất tệp ảnh `savefig()`.

---

## 10.2. Mục tiêu học tập

Sau khi hoàn thành Chương 10, sinh viên có khả năng:

1. Hiểu phân cấp đối tượng cốt lõi của `Matplotlib`: **`Figure`** (cửa sổ đồ thị), **`Axes`** (hệ trục tọa độ) và **`Plot`** (đường/điểm dữ liệu, chú thích, lưới).
2. Thành thạo cú pháp `plot(x, y, format_string, **kwargs)` cùng đầy đủ tham số hiệu chỉnh (`title`, `xlabel`, `ylabel`, `xlim`, `ylim`, `xticks`, `grid`, `legend`, `linewidth`, `markersize`, `markerfacecolor`).
3. Tổ chức được nhiều đồ thị độc lập (`plt.figure()`) hoặc nhiều đồ thị con trên cùng cửa sổ (`plt.subplot(m, n, p)` và `fig, axes = plt.subplots(m, n, sharex=True)`).
4. Lựa chọn đúng loại biểu đồ kỹ thuật: **`plot`** (đường theo thời gian / hàm số), **`bar`** (so sánh trạm), **`scatter`** (quan hệ hai đại lượng), **`step`** (xung vuông / tín hiệu số), **`pie`** (tỷ lệ trạng thái) và **`hist`** (phân bố tần suất trên dữ liệu đủ lớn).
5. Đánh dấu điểm đặc biệt bằng **`annotate()`**, kết hợp `Boolean Mask` (Chương 9) để tách mẫu ngoài giới hạn kỹ thuật khỏi đường hợp lệ, lưu ảnh bằng `savefig()` và diễn giải định lượng biểu đồ.

---

## 10.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Mảng `NumPy` 1D, `np.arange()`, `np.linspace()`, `np.sin()`, `Boolean Mask` (Chương 9) và ghi tệp `TXT` (Chương 6).
- **Phạm vi:** Tập trung hoàn toàn vào đồ họa 2D phục vụ đo lường và phân tích dữ liệu kỹ thuật; chưa yêu cầu đồ họa 3D, hoạt ảnh hay `Seaborn`/`Plotly`.

---

## 10.4. Phân cấp đối tượng (`Figure` – `Axes` – `Plot`) và cú pháp `plot()`

### 10.4.1. Phân cấp đối tượng trong `Matplotlib`

Mọi đồ thị trong `Matplotlib` đều tổ chức theo ba tầng phân cấp rõ ràng:
1. **`Figure` (Cửa sổ / tờ giấy vẽ):** Đối tượng ngoài cùng quản lý kích thước (`figsize=(w, h)`), độ phân giải (`dpi`) và lưu tệp ảnh (`fig.savefig()`). Một `Figure` có thể chứa một hoặc nhiều `Axes`.
2. **`Axes` (Hệ trục tọa độ):** Khung đồ thị thực sự chứa trục hoành `X`, trục tung `Y`, tiêu đề (`title`), lưới (`grid`), chú giải (`legend`) và các đối tượng vẽ bên trong.
3. **`Plot` (Các phần tử vẽ):** Đường dữ liệu (`line`), điểm đánh dấu (`marker`), cột (`bar`), điểm phân tán (`scatter`) và ghi chú mũi tên (`annotate`).

### 10.4.2. Cú pháp đầy đủ của `plot(x, y, format_string, **kwargs)`

```python
import matplotlib.pyplot as plt
plt.plot(x, y, format_string, **kwargs)
```

- **`x`:** Dữ liệu trục hoành (`list`, `tuple`, mảng `NumPy` hoặc cột `Pandas`). **Nếu bỏ qua `x`**, Python tự lấy chỉ số `0, 1, ..., len(y) - 1`.
- **`y`:** Dữ liệu trục tung (**tham số bắt buộc**).
- **`format_string`:** Chuỗi viết tắt kết hợp nhanh `[màu][kiểu đường][kiểu điểm]` (ví dụ `"r--o"` = đường nét đứt màu đỏ kèm chấm tròn).
- **`**kwargs` (*keyword arguments*):** Các tham số từ khóa tường minh giúp mã dễ đọc và tinh chỉnh chính xác hơn.

| Nhóm hiệu chỉnh | Mã viết tắt / Tham số `**kwargs` | Các giá trị thông dụng | Ý nghĩa kỹ thuật |
| :--- | :--- | :--- | :--- |
| **Kiểu đường (`linestyle` / `ls`)** | `"-"` · `"--"` · `"-."` · `":"` | Nét liền · nét đứt · gạch chấm · chấm chấm | Phân biệt tín hiệu đo (nét liền) với đường ngưỡng (nét đứt) |
| **Màu sắc (`color` / `c`)** | `"r"`, `"g"`, `"b"`, `"k"`, `"c"`, `"m"`, `"y"` hoặc mã hex `"#1D4ED8"` | Đỏ, lục, lam, đen, xanh lơ, tím, vàng | Tạo tương phản rõ giữa các kênh đo và cảnh báo |
| **Điểm đánh dấu (`marker`)** | `"o"`, `"s"`, `"^"`, `"d"`, `"+"`, `"x"`, `"*"` | Tròn, vuông, tam giác, thoi, cộng, chéo, sao | Làm rõ vị trí từng mẫu rời rạc trên đường đo |
| **Kích thước & độ trong suốt** | `linewidth` (`lw`), `markersize` (`ms`), `markerfacecolor` (`mfc`), `alpha` | `lw=2.0`, `ms=5.5`, `mfc="#93C5FD"`, `alpha=0.75` | Tăng độ sắc nét cho báo cáo và tránh che khuất điểm trùng |
| **Hiệu chỉnh hệ trục & chú giải** | `title()`, `xlabel()`, `ylabel()`, `xlim()`, `ylim()`, `xticks()`, `grid()`, `legend()` | `xlim(0, 2*np.pi)`, `ylim(0, 3.45)`, `grid(True)` | Khóa dải hiển thị chuẩn, bắt buộc kèm đơn vị đo |

### Ví dụ 10.1 (Khởi đầu đơn giản): Vẽ biểu đồ đường đầu tiên chỉ với 6 dòng lệnh

Trước khi hiệu chỉnh nhiều tham số, ta bắt đầu từ chương trình `Matplotlib` tối giản nhất: vẽ chuỗi 6 lần đo nhiệt độ theo giờ của một cảm biến với tiêu đề và nhãn trục kèm đơn vị:

```python
import matplotlib.pyplot as plt

hours = [0, 4, 8, 12, 16, 20]
temps = [24.0, 23.2, 26.5, 31.0, 31.8, 28.0]

plt.plot(hours, temps, "b-o")          # Đường liền màu lam kèm chấm tròn
plt.title("Nhiệt độ đo theo 6 mốc giờ")
plt.xlabel("Giờ trong ngày")
plt.ylabel("Nhiệt độ (°C)")
plt.grid(True)
plt.show()
```

**Giải thích từng bước:** Chuỗi định dạng `"b-o"` là cách viết rút gọn của `color="b"`, `linestyle="-"`, `marker="o"`. Từ khung 6 dòng cơ bản này, ta mở rộng dần sang các tham số tinh chỉnh chi tiết ở Ví dụ 10.2.

### Ví dụ 10.2 (Nâng cao): Vẽ tín hiệu điện áp hình sin, hiệu chỉnh đầy đủ trục và chú thích điểm đỉnh (`annotate`)

**Bài toán và ý tưởng xử lý:** Để biểu diễn một tín hiệu điện áp biến thiên theo thời gian đạt chuẩn báo cáo kỹ thuật, ngoài đường cong chính cần thiết lập đồng bộ lưới đọc số liệu, giới hạn trục (`xlim`/`ylim`), chú giải và mũi tên chỉ trực tiếp tọa độ điểm cực đại (`annotate`). Cấu trúc tổng thể của đồ thị thu được thể hiện tại Hình 10.1.

<p align="center"><img src="assets/ch10/fig10_01_cau_truc_va_hieu_chinh_do_thi.png" alt="Minh họa đầy đủ thành phần đồ thị kỹ thuật trong Matplotlib" width="780"/></p>
<p align="center"><em>Hình 10.1: Đồ thị tín hiệu điện áp <code>v(t) = 1.65 + 1.25 sin(t)</code> minh họa đầy đủ <code>Line</code>, <code>Marker</code>, <code>Grid</code>, <code>xlim/ylim</code>, <code>Legend</code> và mũi tên chú thích <code>annotate()</code>.</em></p>

```python
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2 * np.pi, 40)
v = 1.65 + 1.25 * np.sin(t)
v_th = np.full_like(t, 2.50)

fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=180)
ax.plot(t, v, color="#1D4ED8", linestyle="-", linewidth=2.2,
        marker="o", markersize=5.5, markerfacecolor="#93C5FD",
        label="Tín hiệu điện áp v(t) = 1.65 + 1.25 sin(t)")
ax.plot(t, v_th, color="#DC2626", linestyle="--", linewidth=1.8,
        label="Ngưỡng so sánh V_th = 2.50 V")

# Đánh dấu điểm cực đại bằng scatter() và ghi chú mũi tên bằng annotate()
idx_pk = int(np.argmax(v))
ax.scatter([t[idx_pk]], [v[idx_pk]], color="#DC2626", s=95, zorder=5)
ax.annotate(
    f"Đỉnh cực đại: ({t[idx_pk]:.2f} rad, {v[idx_pk]:.2f} V)",
    xy=(t[idx_pk], v[idx_pk]),
    xytext=(t[idx_pk] + 0.85, v[idx_pk] + 0.18),
    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.8),
)

ax.set_title("Minh họa đầy đủ thành phần đồ thị kỹ thuật trong Matplotlib")
ax.set_xlabel("Góc pha / Thời gian chuẩn hóa t (rad)")
ax.set_ylabel("Điện áp v(t) (V)")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(0.0, 3.45)
ax.grid(True, linestyle="--", alpha=0.55)
ax.legend(loc="lower left")
fig.tight_layout()
fig.savefig("output/fig10_01_demo.png")
plt.close(fig)
```

---

## 10.5. Tổ chức nhiều đồ thị: `plt.figure()`, `plt.subplot()` và `plt.subplots()`

Khi cần quan sát đồng thời nhiều chuỗi đo hoặc nhiều đại lượng, `Matplotlib` cung cấp ba cơ chế tổ chức:
1. **Tạo nhiều cửa sổ độc lập bằng `plt.figure()`:** Mỗi lần gọi `plt.figure()` mở một khung đồ thị mới hoàn toàn tách biệt (phù hợp khi muốn xuất thành nhiều tệp ảnh riêng).
2. **Chia lưới theo kiểu MATLAB bằng `plt.subplot(m, n, p)`:** Chia cửa sổ thành lưới $m$ hàng × $n$ cột và kích hoạt ô thứ $p$ (đếm từ `1`, trái sang phải, trên xuống dưới).
3. **Chia lưới hướng đối tượng bằng `fig, axes = plt.subplots(m, n, sharex=True)` (khuyên dùng):** Trả về ngay mảng `axes` để điều khiển từng ô rõ ràng, dễ chia sẻ chung trục hoành `sharex=True` và tránh nhầm lẫn ô đang hoạt động.

### Ví dụ 10.3: Biểu diễn đồng thời 3 đại lượng khác đơn vị bằng `plt.subplots(3, 1, sharex=True)`

Một trạm cảm biến đo đồng thời nhiệt độ (`°C`), độ ẩm (`%`) và dòng điện tiêu thụ máy bơm (`A`). Nếu vẽ cả ba lên cùng một trục tung (`0–800`), đường nhiệt độ (`23–32`) bị ép phẳng sát đáy làm mất hoàn toàn thông tin biến thiên. Hình 10.2 cho thấy cách trình bày chuẩn trên ba hệ trục con thẳng hàng theo trục giờ:

<p align="center"><img src="assets/ch10/fig10_02_ba_dai_luong_subplots.png" alt="Ba đồ thị con subplots(3,1) biểu diễn Nhiệt độ, Độ ẩm đất và Dòng điện máy bơm trạm S01" width="760"/></p>
<p align="center"><em>Hình 10.2: Biểu diễn ba đại lượng khác đơn vị của trạm <code>S01</code> trong 24 giờ bằng <code>plt.subplots(3, 1, sharex=True)</code>.</em></p>

```python
import pandas as pd

df = pd.read_csv("data/measurements.csv")
s01 = df[df["Station_ID"] == "S01"].sort_values("Timestamp").reset_index(drop=True)
hours = np.arange(24)

fig, axes = plt.subplots(3, 1, figsize=(9.2, 7.6), sharex=True, dpi=180)
axes[0].plot(hours, s01["Temperature_C"], color="#DC2626", marker="o", ms=4.5, lw=2.0)
axes[0].set_title("Trạm S01: Biến thiên Nhiệt độ, Độ ẩm đất và Dòng điện máy bơm (24 giờ)")
axes[0].set_ylabel("Nhiệt độ (°C)"); axes[0].grid(True, linestyle="--", alpha=0.5)

axes[1].plot(hours, s01["SoilMoisture_pct"], color="#0284C7", marker="s", ms=4.5, lw=2.0)
axes[1].set_ylabel("Độ ẩm đất (%)"); axes[1].grid(True, linestyle="--", alpha=0.5)

axes[2].plot(hours, s01["Pump_Current_A"], color="#D97706", marker="^", ms=5.0, lw=2.0)
axes[2].set_ylabel("Dòng điện bơm (A)"); axes[2].set_xlabel("Thời điểm đo trong ngày (giờ)")
axes[2].set_xticks(range(0, 24, 2)); axes[2].grid(True, linestyle="--", alpha=0.5)

fig.tight_layout()
fig.savefig("output/bt10_2_three_quantities_s01.png")
plt.close(fig)
```

**Phân tích kỹ thuật:** Khi nhiệt độ tăng cao vào khung giờ trưa, **độ ẩm đất** giảm xuống dưới ngưỡng tưới (`45%`), bộ điều khiển lập tức kích hoạt máy bơm (`Pump_Command = ON`) khiến **dòng điện tiêu thụ** nhảy từ mức chờ (`0.00 A (khi `OFF`)`) lên `0.8–1.1 A` — mối liên hệ trực tiếp giữa cảm biến môi trường và tải công suất hiện rõ nhờ dùng chung trục hoành `sharex=True`.

---

## 10.6. Các loại biểu đồ chuyên dụng trong kỹ thuật (`bar`, `scatter`, `step`, `pie`, `hist`)

Mỗi câu hỏi kỹ thuật đòi hỏi một loại biểu đồ phù hợp:

| Loại biểu đồ | Hàm `Matplotlib` | Câu hỏi kỹ thuật giải quyết | Ví dụ ứng dụng Điện tử |
| :--- | :--- | :--- | :--- |
| **Biểu đồ cột (Bar)** | `ax.bar(x, height)` | So sánh giá trị tổng hợp giữa các nhóm rời rạc | So sánh nhiệt độ trung bình 12 trạm `S01`–`S12` |
| **Biểu đồ phân tán (Scatter)** | `ax.scatter(x, y, s, color, marker)` | Khảo sát quan hệ giữa 2 đại lượng số | Quan hệ Dòng điện tải (`A`) ↔ Điện áp cấp DC (`V`) |
| **Biểu đồ bậc thang (Step)** | `ax.step(x, y, where="post")` | Biểu diễn tín hiệu chuyển mức tức thời | Xung vuông `PWM`, tín hiệu số `0/3.3 V`, bậc `ADC` |
| **Biểu đồ tròn (Pie)** | `ax.pie(sizes, labels, autopct)` | Thể hiện tỷ trọng phần trăm từng trạng thái | Tỷ lệ mẫu `Thấp` / `Bình thường` / `Cảnh báo` |
| **Biểu đồ tần suất (Histogram)** | `ax.hist(data, bins=k)` | Quan sát phân bố mật độ của biến số liên tục | Phân bố `288` mẫu nhiệt độ toàn mạng 12 trạm |

### Ví dụ 10.4: Lưới `2 × 2` tổng hợp bốn biểu đồ `bar`, `scatter + annotate`, `step` và `pie`

**Bài toán và ý tưởng xử lý:** Trong phân tích hệ thống đo lường, mỗi góc nhìn dữ liệu đòi hỏi một dạng biểu đồ riêng (so sánh trung bình 12 trạm dùng `bar`, khảo sát quan hệ hai đại lượng dùng `scatter`, biểu diễn mức logic dùng `step` và tỷ lệ trạng thái dùng `pie`). Thay vì xuất bốn hình rời rạc, ta tổ chức chung vào một lưới `plt.subplots(2, 2)` tách biệt trục đơn vị (Hình 10.3).

<p align="center"><img src="assets/ch10/fig10_03_bon_loai_bieu_do_ky_thuat.png" alt="Lưới 2x2 minh họa 4 biểu đồ kỹ thuật: Bar, Scatter có Annotate, Step xung số và Pie tỷ lệ trạng thái" width="780"/></p>
<p align="center"><em>Hình 10.3: Bốn dạng biểu đồ chuyên dụng trên dữ liệu hệ 12 trạm và tín hiệu xung số <code>3.3 V</code> (<code>bar</code>, <code>scatter + annotate</code>, <code>step</code> và <code>pie</code>).</em></p>

```python
fig, axes = plt.subplots(2, 2, figsize=(11.2, 8.2), dpi=180)

# 1. Bar Chart: so sánh 12 trạm + đường trung bình toàn mạng
st_means = df.groupby("Station_ID")["Temperature_C"].mean()
axes[0, 0].bar(st_means.index, st_means.values, color="#3B82F6", edgecolor="#1E3A8A")
axes[0, 0].axhline(df["Temperature_C"].mean(), color="#DC2626", ls="--", lw=1.6)
axes[0, 0].set_title("1. Bar: Nhiệt độ TB 12 trạm")

# 2. Scatter + Annotate: quan hệ Nhiệt độ - Điện áp (288 mẫu)
axes[0, 1].scatter(df["Pump_Current_A"], df["Pump_Voltage_V"], color="#0D9488", alpha=0.72)
idx_m = int(df["Pump_Current_A"].idxmax())
im, vm = df.loc[idx_m, "Pump_Current_A"], df.loc[idx_m, "Pump_Voltage_V"]
axes[0, 1].annotate(f"Tải cực đại ({im:.2f}A, {vm:.2f}V)", xy=(im, vm), xytext=(0.45, 1.158),
                    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.6))
axes[0, 1].set_title("2. Scatter: Dòng điện – Điện áp (Biểu đồ quan hệ điện áp – dòng điện tại đầu vào máy bơm)")

# 3. Step Plot: tín hiệu xung vuông số 0 / 3.3 V
t_clk = np.arange(0, 12)
pwm = np.array([0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0]) * 3.3
axes[1, 0].step(t_clk, pwm, where="post", color="#7C3AED", lw=2.4)
axes[1, 0].set_title("3. Step: Tín hiệu xung số 3.3 V")

# 4. Pie Chart: tỷ lệ 3 trạng thái trên 288 mẫu
n_low = int((df["Temperature_C"] < 25.0).sum())
n_norm = int(((df["Temperature_C"] >= 25.0) & (df["Temperature_C"] <= 30.0)).sum())
n_warn = int((df["Temperature_C"] > 30.0).sum())
axes[1, 1].pie([n_low, n_norm, n_warn], labels=["Thấp", "Bình thường", "Cảnh báo"], autopct="%1.1f%%")
axes[1, 1].set_title("4. Pie: Tỷ lệ trạng thái (288 mẫu)")

fig.tight_layout()
fig.savefig("output/fig10_03_gallery.png")
plt.close(fig)
```

### Ví dụ 10.5: Phân tích phân bố `288` mẫu bằng `Histogram` (so sánh `bins = 10` và `bins = 20`)

Cần phân biệt chặt: **`Bar Chart`** so sánh các **nhóm rời rạc** (`S01`–`S12`), còn **`Histogram`** chia miền giá trị của một **đại lượng liên tục** thành `bins` khoảng liền kề để đếm tần suất xuất hiện trong từng khoảng (Hình 10.4).

<p align="center"><img src="assets/ch10/fig10_04_histogram_288_mau.png" alt="So sánh Histogram trên 288 mẫu nhiệt độ với bins=10 và bins=20" width="780"/></p>
<p align="center"><em>Hình 10.4: Ảnh hưởng của tham số <code>bins</code> (<code>10</code> so với <code>20</code>) khi quan sát phân bố <code>288</code> mẫu nhiệt độ toàn mạng 12 trạm.</em></p>

```python
temps_288 = df["Temperature_C"].to_numpy()
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.4), dpi=180)
for ax_i, b_cnt, clr in [(axes[0], 10, "#0EA5E9"), (axes[1], 20, "#10B981")]:
    ax_i.hist(temps_288, bins=b_cnt, color=clr, edgecolor="#1E293B", alpha=0.88)
    ax_i.set_title(f"Phân bố 288 mẫu nhiệt độ (bins = {b_cnt})")
    ax_i.set_xlabel("Nhiệt độ (°C)"); ax_i.set_ylabel("Tần suất (số mẫu)")
    ax_i.grid(axis="y", linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig("output/bt10_4_histogram_288.png")
plt.close(fig)
```

**Phân tích kỹ thuật:** Nhiệt độ toàn mạng có **hai vùng tập trung (hai đỉnh cục bộ)** quanh `24–26 °C` (khung giờ ban đêm) và `31–33 °C` (khung giờ ban ngày) — đặc trưng tự nhiên của dữ liệu có chu kỳ ngày–đêm. Không được vội kết luận dữ liệu có phân bố chuẩn (*Gaussian*) chỉ qua một hình Histogram.

---

## 10.7. Đồ thị giám sát tích hợp ngưỡng cảnh báo, tách mẫu lỗi và lưu báo cáo `TXT`

Trong hệ thống giám sát cảm biến thực tế, một đồ thị đạt chuẩn vận hành phải phối hợp chặt bốn yếu tố:
1. **Tách riêng dữ liệu hợp lệ trước khi nối đường:** Dùng `Boolean Mask` (Chương 9) lọc các mẫu nằm trong giới hạn phần cứng để vẽ đường `ax.plot()`; các mẫu hỏng ngoài giới hạn tuyệt đối không được nối vào đường dữ liệu tin cậy.
2. **Hiển thị đường ngưỡng tham chiếu:** Dùng `ax.axhline(y_threshold, linestyle="--")` để kỹ sư nhận ra ngay ranh giới an toàn.
3. **Đánh dấu nổi bật sự kiện bất thường:** Dùng `ax.scatter()` với màu sắc, kích thước và hình dạng (`marker="X"`) riêng biệt kết hợp `ax.annotate()` để chỉ rõ vị trí cảnh báo và mẫu lỗi.
4. **Xuất song song ảnh đồ thị và báo cáo văn bản:** Lưu ảnh bằng `fig.savefig()` (trước khi đóng cửa sổ) và ghi tóm tắt thống kê ra tệp `TXT` để lưu hồ sơ vận hành.

### Ví dụ 10.6 (Tích hợp): Đồ thị giám sát 24 giờ tách riêng mẫu lỗi kỹ thuật (`62.0 °C`) và đánh dấu cảnh báo

Khi chuỗi đo có mẫu ngoài giới hạn kỹ thuật (`62.0 °C` vượt dải `0–50 °C`), tuyệt đối **không nối trực tiếp mẫu lỗi vào đường dữ liệu hợp lệ**. Hình 10.5 cho thấy cách kết hợp `Boolean Mask` (Chương 9) với `plot()`, `axhline()`, `scatter()` và `annotate()`:

<p align="center"><img src="assets/ch10/fig10_05_do_thi_giam_sat_nguong_va_loi.png" alt="Đồ thị giám sát 24 giờ tách riêng mẫu lỗi 62°C và đánh dấu điểm vượt ngưỡng cảnh báo 32°C" width="780"/></p>
<p align="center"><em>Hình 10.5: Đồ thị giám sát nhiệt độ 24 giờ: đường nối chỉ vẽ trên các mẫu hợp lệ (<code>0–50 °C</code>), tách riêng mẫu lỗi <code>62.0 °C</code> và tô nổi 2 mẫu cảnh báo <code>&gt; 32.0 °C</code>.</em></p>

```python
t_mon = np.array([
    24.0, 23.8, 23.5, 23.3, 23.2, 23.5, 24.0, 25.0,
    26.5, 62.0, 29.0, 30.0, 31.0, 31.5, 35.8, 36.4,
    31.8, 31.0, 30.0, 29.0, 28.0, 27.0, 26.0, 25.0
])
valid_m = (t_mon >= 0.0) & (t_mon <= 50.0)
warn_m = valid_m & (t_mon > 32.0)
inv_m = ~valid_m

fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=180)
ax.plot(hours[valid_m], t_mon[valid_m], color="#334155", lw=2.0, marker="o", ms=4.5, label="Dữ liệu hợp lệ (0–50 °C)")
ax.axhline(32.0, color="#D97706", ls="--", lw=1.8, label="Ngưỡng cảnh báo (32.0 °C)")
ax.scatter(hours[warn_m], t_mon[warn_m], color="#F59E0B", s=95, zorder=4, label=f"Vượt cảnh báo ({int(warn_m.sum())} mẫu)")
ax.scatter(hours[inv_m], t_mon[inv_m], color="#DC2626", marker="X", s=130, zorder=5, label=f"Ngoài giới hạn ({int(inv_m.sum())} mẫu)")
ax.annotate("Mẫu lỗi 62.0 °C (tách riêng,\nkhông nối vào đường hợp lệ)",
            xy=(9, 62.0), xytext=(0.4, 53.5),
            arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.8))
ax.set_title("Đồ thị giám sát 24 giờ: Tách riêng mẫu lỗi kỹ thuật và đánh dấu cảnh báo")
ax.set_xlabel("Thời điểm đo trong ngày (giờ)"); ax.set_ylabel("Nhiệt độ (°C)")
ax.set_ylim(20, 68); ax.grid(True, ls="--", alpha=0.5); ax.legend(loc="upper right")
fig.tight_layout()
fig.savefig("output/bt10_5_monitoring_alert.png")
plt.close(fig)

# Xuất kèm báo cáo phân tích TXT (kế thừa Chương 6)
with open("output/bt10_5_monitoring_report.txt", "w", encoding="utf-8") as f:
    f.write("BÁO CÁO GIÁM SÁT NHIỆT ĐỘ 24 GIỜ\n")
    f.write(f"Hợp lệ: {int(valid_m.sum())}/24 | Ngoài giới hạn: {int(inv_m.sum())} | Cảnh báo: {int(warn_m.sum())}\n")
    f.write(f"TB hợp lệ: {t_mon[valid_m].mean():.2f} °C | Max hợp lệ: {t_mon[valid_m].max():.2f} °C\n")
```

---

## 10.8. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Vẽ chung `Temperature_C`, `SoilMoisture_pct`, `Pump_Current_A` trên một trục tung | Chênh lệch thang đo quá lớn (`50 %` vs `1.0 A`) | Dùng `plt.subplots(3, 1, sharex=True)` tạo trục riêng cho từng đại lượng |
| Ảnh lưu bằng `savefig()` bị trắng tinh | Gọi `plt.show()` trước `plt.savefig()` làm xóa bộ đệm vẽ | Luôn gọi `fig.savefig(...)` **trước** `plt.show()` (hoặc `plt.close(fig)`) |
| Nhãn chú thích `annotate()` đè lên dữ liệu hoặc `legend()` | Không chọn vùng trống cho `xytext` | Đặt `xytext` vào khoảng trống trên đồ thị và kiểm tra lại ảnh xuất |
| Đường đồ thị nối thẳng qua điểm cảm biến hỏng (`62 °C`) | Vẽ trực tiếp mảng thô chưa tách mặt nạ hợp lệ | Vẽ `plot` trên `arr[valid_m]` và vẽ `scatter` riêng cho `arr[~valid_m]` |
| Dùng `plot()` để vẽ xung vuông tín hiệu số | `plot()` nối chéo giữa mức `0 V` và `3.3 V` | Dùng `ax.step(t, pwm, where="post")` cho tín hiệu rời rạc chuyển mức |

---


### Tô vùng trễ với `axhspan()`, tách điểm lỗi bằng `np.nan` và tạo thư mục xuất ảnh

1. **Tô vùng trễ `30% – 40%` trên biểu đồ độ ẩm đất:** Kết hợp `ax.axhline()` và `ax.axhspan()` giúp trực quan hóa ngay hai ngưỡng điều khiển:

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

Path("output").mkdir(exist_ok=True)
hours = np.arange(24)
soil = np.array([36.0, 34.5, 33.0, 31.2, 29.4, 33.8, 38.5, 41.2, 39.0, 36.8, 34.5, 32.0,
                 29.6, 34.0, 38.2, 41.5, 39.5, 37.0, 35.2, 33.6, 32.1, 30.8, 29.8, 34.2])

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(hours, soil, marker="o", label="SoilMoisture_pct (%)")
ax.axhline(30, color="red", linestyle="--", label="Ngưỡng bật (30%)")
ax.axhline(40, color="green", linestyle="--", label="Ngưỡng tắt (40%)")
ax.axhspan(30, 40, color="orange", alpha=0.15, label="Vùng trễ 30%–40%")
ax.set_xlabel("Thời gian (giờ)")
ax.set_ylabel("Độ ẩm đất (%)")
ax.legend()
fig.savefig("output/soil_hysteresis.png", dpi=150, bbox_inches="tight")
```

2. **Tách mẫu lỗi bằng `np.nan` để không nối đường qua điểm lỗi:** Nếu dùng mặt nạ xóa trực tiếp phần tử lỗi khỏi mảng trước khi vẽ `plot()`, Matplotlib sẽ tự nối thẳng hai điểm hợp lệ hai bên qua vị trí lỗi. Cách chuẩn là gán `np.nan` tại vị trí lỗi để ngắt đường, sau đó đánh dấu điểm lỗi bằng `scatter()`:

```python
y_plot = soil.copy()
y_plot[10] = np.nan  # Ngắt đường tại vị trí mẫu lỗi
ax.plot(hours, y_plot)
```

> **Lưu ý về Histogram và phạm vi biểu đồ:** `ax.hist()` mặc định biểu diễn **tần số (số mẫu)** trong từng khoảng chia (*bins*); chỉ khi truyền `density=True` trục tung mới là mật độ xác suất. Trong phạm vi Buổi 10, sinh viên cần nắm chắc `Line`, `Bar`, `Scatter`, `Histogram`, `Subplots`, `axhline`, `axhspan`, `annotate`, `savefig`; các biểu đồ `Pie` và `Step` thuộc phần đọc thêm.

## 10.9. Tổng kết kiến thức và Liên kết kế thừa

- **`Matplotlib`** tổ chức theo ba tầng `Figure` → `Axes` → `Artists` (`Line2D`, `Patch`, `Collection`, `Text`, `Annotation`), hỗ trợ đầy đủ 6 dạng biểu đồ kỹ thuật (`plot`, `bar`, `scatter`, `step`, `pie`, `hist`), `subplots`, `annotate`, `axhline` và `savefig`.
- **Cầu nối sang Chương 11 (`Pandas`):** Khi phải đồng thời lọc theo mã trạm, xử lý giá trị thiếu `NaN`, sắp xếp và tổng hợp bảng 7 cột trên 288 bản ghi trước khi vẽ, ta chuyển sang quản lý dữ liệu dạng bảng bằng **`Pandas`** ở Chương 11.

---

## 10.10. Câu hỏi ôn tập

1. Trình bày mối quan hệ giữa ba đối tượng `Figure`, `Axes` và `Plot` trong `Matplotlib`.
2. Giải thích các tham số trong `plot(x, y, format_string, **kwargs)`. Điều gì xảy ra khi bỏ qua tham số `x`?
3. Khi nào dùng `plt.step()` thay cho `plt.plot()`? Phân biệt `Bar Chart` với `Histogram`.
4. Vì sao không nên vẽ nhiệt độ (`°C`), độ ẩm đất (`%`) và dòng điện (`A`) trên cùng một trục tung?
5. Giải thích ý nghĩa các tham số `xy`, `xytext`, `arrowprops` trong `ax.annotate()` và vì sao không nối mẫu lỗi kỹ thuật (`62 °C`) vào đường đo hợp lệ.

---

## 10.11. Bài tập thực hành tương ứng

- **Thực hành tương ứng:** [**Buổi 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu đo lường**](../Thuc_Hanh/Buoi_10_Matplotlib_Truc_Quan_Hoa_Du_Lieu_Do.md) (`BT_TL_10.1` → `BT_TL_10.5` và `BT_VN_10.1` → `BT_VN_10.3`).

---

## 10.12. Tài liệu tham khảo

1. Matplotlib Development Team, *Pyplot & Object-Oriented API Tutorials*, https://matplotlib.org/stable/tutorials/index.html.
2. Jake VanderPlas, *Python Data Science Handbook* (2nd Edition), Chapter 4: Visualization with Matplotlib, O'Reilly Media, 2023.
