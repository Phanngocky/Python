# CHƯƠNG 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU KỸ THUẬT

> **Phần III:** Xử lý dữ liệu số và trực quan hóa  
> **Liên kết thực hành:** Buổi 10 ([`Buoi_10`](../Thuc_Hanh/Buoi_10_Matplotlib_Truc_Quan_Hoa_Du_Lieu_Do.md))  
> **Ngữ cảnh xuyên suốt:** Biểu diễn, hiệu chỉnh và diễn giải dữ liệu đo của hệ thống 12 trạm cảm biến (`S01`–`S12`, 24 thời điểm/trạm = 288 bản ghi), tín hiệu điện áp hình sin và xung số `3.3 V`, kết hợp trực tiếp mặt nạ lọc `NumPy` từ Chương 9.

---

## 10.1. Giới thiệu chương

Sau Chương 9, người lập trình đã có thể tính trung bình, độ lệch chuẩn và đếm số mẫu vượt ngưỡng bằng `NumPy`. Tuy nhiên, **các con số thống kê đơn lẻ dễ che giấu đặc điểm vật lý quan trọng của tín hiệu đo**. Xét một tình huống giả định minh họa: hai chuỗi nhiệt độ có thể cùng trung bình `27.5 °C`, nhưng một chuỗi ổn định quanh giá trị trung bình, còn chuỗi kia dao động theo chu kỳ ngày–đêm từ `22 °C` lên `36 °C` và có một **mẫu đo đột biến** `62 °C` (mẫu nằm ngoài dải kỹ thuật giả định). Vì vậy, chỉ sử dụng các chỉ số thống kê tổng hợp là chưa đủ; cần kết hợp trực quan hóa để quan sát xu hướng và các điểm khác biệt.

**Matplotlib** là thư viện chuẩn để trực quan hóa dữ liệu đo lường trong Python. Chương 10 trình bày phân cấp đối tượng (`Figure` → `Axes` → `Artists`), cú pháp `plot()`, tổ chức nhiều đồ thị (`subplots`), các dạng biểu đồ cốt lõi (`bar`, `scatter`, `hist`), đường ngưỡng/chú thích (`axhline`, `axhspan`, `annotate`), tách mẫu lỗi bằng `np.nan` và lưu ảnh `savefig()`.

---

## 10.2. Mục tiêu học tập

Sau khi hoàn thành Chương 10, sinh viên có khả năng:

1. Giải thích được vai trò của `Figure`, `Axes` và các thành phần đồ họa trong một biểu đồ.
2. Vẽ và hiệu chỉnh biểu đồ đường để biểu diễn dữ liệu theo thời gian.
3. Lựa chọn được biểu đồ cột (`bar`), phân tán (`scatter`) và `histogram` (`hist`) theo mục đích phân tích.
4. Tổ chức nhiều biểu đồ con (`subplots`) để biểu diễn các đại lượng khác đơn vị.
5. Sử dụng đường ngưỡng (`axhline`/`axvline`), vùng tham chiếu (`axhspan`) và chú thích (`annotate`) để làm nổi bật các đặc điểm cần quan tâm.
6. Tách dữ liệu hợp lệ, dữ liệu cảnh báo và dữ liệu ngoài giới hạn (ngắt đường bằng `np.nan`) khi trực quan hóa.
7. Lưu biểu đồ (`savefig`) và viết nhận xét kỹ thuật có căn cứ dựa trên dữ liệu được biểu diễn.

*(Các biểu đồ `pie`, `step` và chi tiết lớp `Artists` được xếp vào phần kiến thức đọc thêm).*

---

## 10.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Mảng `NumPy` 1D/2D, `np.arange()`, `np.linspace()`, `np.sin()`, `Boolean Mask` (Chương 9) và đọc/ghi tệp `CSV`/`TXT` (Chương 6).
- **Phạm vi:** `Matplotlib` nhận trực tiếp danh sách Python hoặc mảng `NumPy` (không cần `Pandas` để vẽ biểu đồ; `Pandas` sẽ được học ở Chương 11). Tập trung vào đồ họa 2D kỹ thuật; chưa yêu cầu đồ họa 3D, hoạt ảnh hay `Seaborn`/`Plotly`.

---

## 10.4. Phân cấp đối tượng (`Figure` – `Axes` – `Artists`) và cú pháp `plot()`

### 10.4.1. Phân cấp đối tượng trong `Matplotlib`

Mọi đồ thị trong `Matplotlib` đều tổ chức theo ba tầng phân cấp rõ ràng:
1. **`Figure` (Đối tượng bao ngoài):** Quản lý toàn bộ hình vẽ, bao gồm kích thước (`figsize=(w, h)`), độ phân giải (`dpi`), bố cục và một hoặc nhiều hệ trục `Axes`. Trong môi trường tương tác, `Figure` có thể hiển thị trong cửa sổ đồ họa hoặc notebook; khi chạy không giao diện, có thể lưu trực tiếp thành tệp ảnh (`fig.savefig()`).
2. **`Axes` (Hệ trục tọa độ):** Khung đồ thị chứa trục hoành `X`, trục tung `Y`, tiêu đề, lưới, chú giải và các đối tượng vẽ bên trong.
3. **`Artists` (Các phần tử vẽ):** Toàn bộ các đối tượng hiển thị trên đồ thị (đường, điểm, cột, nhãn chữ, chú thích mũi tên).

### 10.4.2. Cú pháp đầy đủ của `plot(x, y, format_string, **kwargs)`

```python
import matplotlib.pyplot as plt
plt.plot(x, y, format_string, **kwargs)
```

- **`x`:** Dữ liệu trục hoành (`list`, `tuple`, mảng `NumPy` hoặc cột `Pandas`). **Nếu bỏ qua `x`**, Python tự lấy chỉ số `0, 1, ..., len(y) - 1`.
- **`y`:** Dữ liệu trục tung (**tham số bắt buộc**).
- **`format_string`:** Chuỗi viết tắt kết hợp nhanh `[màu][kiểu đường][kiểu điểm]` (ví dụ `"r--o"` = đường nét đứt màu đỏ kèm chấm tròn).
- **`**kwargs` (*keyword arguments*):** Các tham số từ khóa tường minh giúp mã dễ đọc và tinh chỉnh chính xác hơn.

**Bảng A – Tham số của `plot()`:**

| Tham số | Ý nghĩa | Ví dụ |
| :--- | :--- | :--- |
| `color` (`c`) | Màu đường | `"#1D4ED8"`, `"r"`, `"b"` |
| `linestyle` (`ls`) | Kiểu đường | `"-"`, `"--"`, `"-."`, `":"` |
| `linewidth` (`lw`) | Độ dày đường | `lw=2.0` |
| `marker` | Kiểu dấu đánh dấu | `"o"`, `"s"`, `"^"`, `"X"` |
| `markersize` (`ms`) | Kích thước dấu | `ms=5.5` |
| `markerfacecolor` (`mfc`) | Màu bên trong marker | `mfc="#93C5FD"` |
| `alpha` | Độ trong suốt | `alpha=0.75` |
| `label` | Nhãn dùng cho chú giải | `label="S01"` |

**Bảng B – Phương thức hiệu chỉnh hệ trục `Axes`:**

| Phương thức | Ý nghĩa |
| :--- | :--- |
| `ax.set_title()` | Đặt tiêu đề đồ thị |
| `ax.set_xlabel()`, `ax.set_ylabel()` | Đặt nhãn trục X, trục Y (bắt buộc kèm đơn vị) |
| `ax.set_xlim()`, `ax.set_ylim()` | Khóa dải hiển thị trục X, trục Y |
| `ax.set_xticks()` | Đặt vị trí vạch chia trên trục X |
| `ax.grid()` | Bật/tắt lưới tham chiếu |
| `ax.legend()` | Hiển thị chú giải |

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

Từ Hình 10.1, một đồ thị tín hiệu kỹ thuật hoàn chỉnh gồm ba thành phần chính:
1. **Đường tín hiệu và điểm mẫu:** `Line` và `Marker` biểu diễn dạng sóng liên tục theo thời gian.
2. **Khung đọc định lượng:** `Grid`, `xlim/ylim` và `Legend` giúp đọc nhanh biên độ, khoảng khảo sát và tên chuỗi.
3. **Chú thích điểm đặc biệt:** `annotate()` gắn mũi tên và nhãn trực tiếp vào cực trị hoặc thời điểm cần lưu ý.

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
from pathlib import Path
Path("output").mkdir(parents=True, exist_ok=True)
fig.savefig("output/fig10_01_demo.png", bbox_inches="tight")
plt.close(fig)
```

---

## 10.5. Tổ chức nhiều đồ thị: `plt.figure()`, `plt.subplot()` và `plt.subplots()`

Khi cần quan sát đồng thời nhiều chuỗi đo hoặc nhiều đại lượng, `Matplotlib` cung cấp ba cơ chế tổ chức:
1. **Tạo hoặc kích hoạt `Figure` bằng `plt.figure()`:** `plt.figure()` tạo hoặc kích hoạt một đối tượng `Figure` theo số hiệu/tên được cung cấp; khi không chỉ định số hiệu, `Matplotlib` tạo `Figure` mới. Mỗi `Figure` có thể chứa một hoặc nhiều hệ trục `Axes`.
2. **Chia lưới theo kiểu MATLAB bằng `plt.subplot(m, n, p)`:** Chia cửa sổ thành lưới $m$ hàng × $n$ cột và kích hoạt ô thứ $p$ (đếm từ `1`, trái sang phải, trên xuống dưới).
3. **Chia lưới hướng đối tượng bằng `fig, axes = plt.subplots(m, n, sharex=True)` (khuyên dùng):**
   - `plt.subplots(1, 1)` trả về **một** `Axes` (không phải mảng).
   - `plt.subplots(3, 1)` trả về **mảng 1D** gồm 3 `Axes` (`axes[0]`, `axes[1]`, `axes[2]`).
   - `plt.subplots(2, 2)` trả về **mảng 2D** gồm 4 `Axes` (`axes[0, 0]`, ...).

### Ví dụ 10.3: Biểu diễn đồng thời 3 đại lượng khác đơn vị bằng `plt.subplots(3, 1, sharex=True)`

Một trạm cảm biến đo đồng thời nhiệt độ (`°C`), độ ẩm (`%`) và dòng điện tiêu thụ máy bơm (`A`). Nếu vẽ cả ba lên cùng một trục tung (`0–800`), đường nhiệt độ (`23–32`) bị ép phẳng sát đáy làm mất hoàn toàn thông tin biến thiên. Hình 10.2 cho thấy cách trình bày chuẩn trên ba hệ trục con thẳng hàng theo trục giờ:

<p align="center"><img src="assets/ch10/fig10_02_ba_dai_luong_subplots.png" alt="Ba đồ thị con subplots(3,1) biểu diễn Nhiệt độ, Độ ẩm đất và Dòng điện máy bơm trạm S01" width="760"/></p>
<p align="center"><em>Hình 10.2: Biểu diễn ba đại lượng khác đơn vị của trạm <code>S01</code> trong 24 giờ bằng <code>plt.subplots(3, 1, sharex=True)</code>.</em></p>

Từ Hình 10.2, việc tách ba đại lượng khác đơn vị bằng `plt.subplots(3, 1, sharex=True)` đạt ba mục tiêu:
1. **Tách riêng thang đo:** Mỗi đồ thị con hiển thị đúng đơn vị của nhiệt độ (`°C`), độ ẩm (`%`) và dòng điện (`A`).
2. **Đồng bộ trục thời gian:** Tham số `sharex=True` căn thẳng hàng `24 giờ` giữa cả ba đồ thị.
3. **Đối chiếu tương quan:** Người đọc dễ quan sát mối liên hệ giữa biến thiên môi trường và thời điểm máy bơm hoạt động.

```python
import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Đọc dữ liệu trạm S01 bằng csv.DictReader + NumPy (chưa cần Pandas ở Chương 10)
with open("data/measurements.csv", "r", encoding="utf-8-sig", newline="") as f:
    s01_rows = [r for r in csv.DictReader(f) if r["Station_ID"].strip() == "S01"]

hours = np.arange(24)
temperature_s01 = np.array([float(r["Temperature_C"]) for r in s01_rows])
moisture_s01 = np.array([float(r["SoilMoisture_pct"]) for r in s01_rows])
current_s01 = np.array([float(r["Pump_Current_A"]) for r in s01_rows])

fig, axes = plt.subplots(3, 1, figsize=(9.2, 7.6), sharex=True, dpi=180)
axes[0].plot(hours, temperature_s01, color="#DC2626", marker="o", ms=4.5, lw=2.0)
axes[0].set_title("Trạm S01: Biến thiên Nhiệt độ, Độ ẩm đất và Dòng điện máy bơm (24 giờ)")
axes[0].set_ylabel("Nhiệt độ (°C)"); axes[0].grid(True, linestyle="--", alpha=0.5)

axes[1].plot(hours, moisture_s01, color="#0284C7", marker="s", ms=4.5, lw=2.0)
axes[1].set_ylabel("Độ ẩm đất (%)"); axes[1].grid(True, linestyle="--", alpha=0.5)

axes[2].plot(hours, current_s01, color="#D97706", marker="^", ms=5.0, lw=2.0)
axes[2].set_ylabel("Dòng điện bơm (A)"); axes[2].set_xlabel("Thời điểm đo trong ngày (giờ)")
axes[2].set_xticks(range(0, 24, 2)); axes[2].grid(True, linestyle="--", alpha=0.5)

Path("output").mkdir(parents=True, exist_ok=True)
fig.tight_layout()
fig.savefig("output/bt10_2_three_quantities_s01.png", bbox_inches="tight")
plt.close(fig)
```

**Phân tích kỹ thuật:** Đồ thị cho phép quan sát sự biến thiên đồng thời của nhiệt độ, độ ẩm và dòng điện. Các thời điểm dòng điện khác `0` tương ứng với các bản ghi có lệnh bơm `ON` trong bộ dữ liệu mô phỏng (theo quy tắc vùng trễ `30%–40%`). Đồ thị giúp nhận biết sự đồng thời giữa các đại lượng nhờ `sharex=True`, nhưng không tự nó chứng minh quan hệ nhân quả giữa nhiệt độ và hoạt động của bơm.

---

## 10.6. Các loại biểu đồ chuyên dụng trong kỹ thuật (`bar`, `scatter`, `step`, `pie`, `hist`)

Mỗi câu hỏi kỹ thuật đòi hỏi một loại biểu đồ phù hợp:

| Loại biểu đồ | Hàm `Matplotlib` | Câu hỏi kỹ thuật giải quyết | Ví dụ ứng dụng Điện tử |
| :--- | :--- | :--- | :--- |
| **Biểu đồ cột (Bar)** *(cốt lõi)* | `ax.bar(x, height)` | So sánh giá trị tổng hợp giữa các nhóm rời rạc | So sánh nhiệt độ trung bình 12 trạm `S01`–`S12` |
| **Biểu đồ phân tán (Scatter)** *(cốt lõi)* | `ax.scatter(x, y, s, color, marker)` | Khảo sát quan hệ giữa 2 đại lượng số (không tự chứng minh nhân quả) | Quan hệ Dòng điện tải (`A`) ↔ Điện áp cấp DC (`V`) |
| **Biểu đồ tần suất (Histogram)** *(cốt lõi)* | `ax.hist(data, bins=k)` | Quan sát tần số hoặc mật độ (`density=True`) của 1 biến số liên tục theo các khoảng (**không phải phổ tần số FFT**) | Phân bố `288` mẫu nhiệt độ toàn mạng 12 trạm |
| **Biểu đồ bậc thang (Step)** *(đọc thêm)* | `ax.step(x, y, where="post")` | Biểu diễn tín hiệu giữ mức giữa các thời điểm lấy mẫu / tín hiệu số | Xung vuông `PWM`, tín hiệu số `0/3.3 V` |
| **Biểu đồ tròn (Pie)** *(đọc thêm)* | `ax.pie(sizes, labels, autopct)` | Thể hiện tỷ trọng các nhóm (không phù hợp khi nhiều nhóm có giá trị gần nhau) | Tỷ lệ mẫu theo các mức minh họa |

### Ví dụ 10.4: Lưới `2 × 2` tổng hợp bốn biểu đồ `bar`, `scatter + annotate`, `step` và `pie`

**Bài toán và ý tưởng xử lý:** Trong phân tích hệ thống đo lường, mỗi góc nhìn dữ liệu đòi hỏi một dạng biểu đồ riêng (so sánh trung bình 12 trạm dùng `bar`, khảo sát quan hệ hai đại lượng dùng `scatter`, biểu diễn mức logic dùng `step` và tỷ lệ trạng thái dùng `pie`). Thay vì xuất bốn hình rời rạc, ta tổ chức chung vào một lưới `plt.subplots(2, 2)` tách biệt trục đơn vị (Hình 10.3).

<p align="center"><img src="assets/ch10/fig10_03_bon_loai_bieu_do_ky_thuat.png" alt="Lưới 2x2 minh họa 4 biểu đồ kỹ thuật: Bar, Scatter có Annotate, Step xung số và Pie tỷ lệ trạng thái" width="780"/></p>
<p align="center"><em>Hình 10.3: Bốn dạng biểu đồ chuyên dụng trên dữ liệu hệ 12 trạm và tín hiệu xung số <code>3.3 V</code> (<code>bar</code>, <code>scatter + annotate</code>, <code>step</code> và <code>pie</code>).</em></p>

Từ Hình 10.3, bốn dạng biểu đồ được lựa chọn theo đúng bản chất dữ liệu kỹ thuật:
1. **`bar`:** So sánh giá trị tổng hợp giữa các trạm rời rạc.
2. **`scatter + annotate`:** Khảo sát tương quan hai đại lượng và gắn nhãn nhận diện từng điểm trạm.
3. **`step` (đọc thêm):** Biểu diễn tín hiệu xung số `3.3 V` chuyển mức tức thời theo bậc vuông.
4. **`pie` (đọc thêm):** Thể hiện tỷ lệ phần trăm giữa các nhóm trạng thái trong toàn tập mẫu.

```python
with open("data/measurements.csv", "r", encoding="utf-8-sig", newline="") as f:
    all_rows = list(csv.DictReader(f))

temps_288 = np.array([float(r["Temperature_C"]) for r in all_rows])
curr_288 = np.array([float(r["Pump_Current_A"]) for r in all_rows])
volt_288 = np.array([float(r["Pump_Voltage_V"]) for r in all_rows])
st_ids = [f"S{i:02d}" for i in range(1, 13)]
st_means = temps_288.reshape(24, 12).mean(axis=0)

fig, axes = plt.subplots(2, 2, figsize=(11.2, 8.2), dpi=180)

# 1. Bar Chart: so sánh 12 trạm + đường trung bình toàn mạng
axes[0, 0].bar(st_ids, st_means, color="#3B82F6", edgecolor="#1E3A8A")
axes[0, 0].axhline(temps_288.mean(), color="#DC2626", ls="--", lw=1.6)
axes[0, 0].set_title("1. Bar: Nhiệt độ TB 12 trạm")

# 2. Scatter + Annotate: quan hệ Dòng điện – Điện áp (288 mẫu)
axes[0, 1].scatter(curr_288, volt_288, color="#0D9488", alpha=0.72)
idx_m = int(np.argmax(curr_288))
im, vm = float(curr_288[idx_m]), float(volt_288[idx_m])
axes[0, 1].annotate(f"Cực đại: ({im:.2f} A, {vm:.2f} V)", xy=(im, vm),
                    xytext=(-120, -25), textcoords="offset points",
                    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.6))
axes[0, 1].set_title("2. Scatter: Dòng điện – Điện áp đầu vào máy bơm")

# 3. Step Plot (đọc thêm): tín hiệu xung vuông số 0 / 3.3 V
t_clk = np.arange(0, 12)
pwm = np.array([0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0]) * 3.3
axes[1, 0].step(t_clk, pwm, where="post", color="#7C3AED", lw=2.4)
axes[1, 0].set_title("3. Step (đọc thêm): Tín hiệu xung số 3.3 V")

# 4. Pie Chart (đọc thêm): tỷ lệ 3 mức minh họa (<25, 25–30, >30 °C)
n_low = int((temps_288 < 25.0).sum())
n_norm = int(((temps_288 >= 25.0) & (temps_288 <= 30.0)).sum())
n_warn = int((temps_288 > 30.0).sum())
axes[1, 1].pie([n_low, n_norm, n_warn], labels=["< 25 °C", "25–30 °C", "> 30 °C"], autopct="%1.1f%%")
axes[1, 1].set_title("4. Pie (đọc thêm): Tỷ lệ 3 mức minh họa (288 mẫu)")

fig.tight_layout()
fig.savefig("output/fig10_03_gallery.png", bbox_inches="tight")
plt.close(fig)
```

### Ví dụ 10.5: Phân tích phân bố `288` mẫu bằng `Histogram` (so sánh `bins = 10` và `bins = 20`)

Cần phân biệt chặt: **`Bar Chart`** so sánh các **nhóm rời rạc** (`S01`–`S12`), còn **`Histogram`** chia miền giá trị của một **đại lượng liên tục** thành `bins` khoảng liền kề để đếm tần suất (`ax.hist(data, bins=15)`) hoặc mật độ xác suất (`density=True`) trong từng khoảng (Hình 10.4). Lưu ý: Histogram **không phải phổ tần số (FFT)** của tín hiệu.

<p align="center"><img src="assets/ch10/fig10_04_histogram_288_mau.png" alt="So sánh Histogram trên 288 mẫu nhiệt độ với bins=10 và bins=20" width="780"/></p>
<p align="center"><em>Hình 10.4: Ảnh hưởng của tham số <code>bins</code> (<code>10</code> so với <code>20</code>) khi quan sát phân bố <code>288</code> mẫu nhiệt độ toàn mạng 12 trạm.</em></p>

Từ Hình 10.4, việc chọn số lượng khoảng `bins` trên cùng `288` mẫu nhiệt độ cho thấy ba điểm lưu ý:
1. **`bins = 10`:** Gom nhóm rộng hơn, làm mượt hình dạng phân bố tổng quát.
2. **`bins = 20`:** Tăng độ phân giải trục hoành, giúp nhìn rõ hơn các đỉnh cục bộ và khoảng thưa mẫu.
3. **Tính nhất quán so sánh:** Khi đối chiếu hai `Histogram`, cần giữ nguyên tập dữ liệu và ghi rõ tần số hay mật độ trên trục tung.

```python
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.4), dpi=180)
for ax_i, b_cnt, clr in [(axes[0], 10, "#0EA5E9"), (axes[1], 20, "#10B981")]:
    ax_i.hist(temps_288, bins=b_cnt, color=clr, edgecolor="#1E293B", alpha=0.88)
    ax_i.set_title(f"Phân bố 288 mẫu nhiệt độ (bins = {b_cnt})")
    ax_i.set_xlabel("Nhiệt độ (°C)"); ax_i.set_ylabel("Tần số (số mẫu)")
    ax_i.grid(axis="y", linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig("output/bt10_4_histogram_288.png", bbox_inches="tight")
plt.close(fig)
```

**Phân tích kỹ thuật:** Số `bins` quá ít sẽ làm mất cấu trúc phân bố, còn quá nhiều sẽ gây nhiễu và khó nhận diện xu hướng. Trên bộ dữ liệu mô phỏng 288 mẫu với lựa chọn `bins` trên, biểu đồ cho thấy hai vùng tập trung quanh `24–26 °C` (ban đêm) và `31–33 °C` (ban ngày); cần đối chiếu thêm với chuỗi thời gian và không kết luận phân bố chuẩn (*Gaussian*) chỉ từ một hình Histogram.

---

## 10.7. Đồ thị giám sát tích hợp ngưỡng cảnh báo, tách mẫu lỗi và lưu báo cáo `TXT`

Trong hệ thống giám sát cảm biến thực tế, một đồ thị đạt chuẩn vận hành phải phân biệt rõ **ba lớp dữ liệu**:

| Nhóm dữ liệu | Định nghĩa (ví dụ miền `0–50 °C`, ngưỡng cảnh báo `32 °C`) | Cách biểu diễn |
| :--- | :--- | :--- |
| **Dữ liệu hợp lệ** | Nằm trong giới hạn kỹ thuật được quy định (`0–50 °C`) | Đường dữ liệu (`ax.plot()`), gán `np.nan` tại vị trí lỗi để ngắt đường |
| **Dữ liệu cảnh báo** | Hợp lệ (`35 °C` vẫn thuộc `0–50 °C`) nhưng vượt ngưỡng cảnh báo (`> 32 °C`) | Điểm hoặc vùng đánh dấu nổi bật (không gọi là "mẫu lỗi") |
| **Dữ liệu ngoài giới hạn** | Không đáp ứng điều kiện hợp lệ (ví dụ `62.0 °C` ngoài `0–50 °C`) | Tách khỏi đường bằng `np.nan`, đánh dấu riêng bằng `scatter(marker="X")` |

### Ví dụ 10.6 (Tích hợp): Đồ thị giám sát 24 giờ ngắt đường tại mẫu ngoài giới hạn (`62.0 °C`) bằng `np.nan`

Khi chuỗi đo có mẫu ngoài giới hạn kỹ thuật (`62.0 °C`), tuyệt đối **không nối trực tiếp qua vị trí lỗi** (nếu lọc bỏ phần tử lỗi khỏi mảng trước khi vẽ, Matplotlib vẫn nối thẳng hai điểm hợp lệ hai bên). Cách chuẩn là gán `np.nan` tại vị trí ngoài giới hạn để ngắt đường (Hình 10.5):

<p align="center"><img src="assets/ch10/fig10_05_do_thi_giam_sat_nguong_va_loi.png" alt="Đồ thị giám sát 24 giờ tách riêng mẫu lỗi 62°C và đánh dấu điểm vượt ngưỡng cảnh báo 32°C" width="780"/></p>
<p align="center"><em>Hình 10.5: Đồ thị giám sát nhiệt độ 24 giờ: đường nối ngắt tại vị trí <code>62.0 °C</code> bằng <code>np.nan</code>, đánh dấu riêng mẫu ngoài giới hạn và 2 mẫu cảnh báo <code>&gt; 32.0 °C</code>.</em></p>

Từ Hình 10.5, quy trình trực quan hóa chuỗi giám sát có lỗi đo gồm ba nguyên tắc:
1. **Ngắt đường nối tại mẫu lỗi:** Gán `np.nan` tại vị trí `62.0 °C` để đường đồ thị không vẽ nối giả qua khoảng dữ liệu hỏng.
2. **Đánh dấu riêng mẫu ngoài giới hạn:** Hiển thị vị trí mẫu lỗi bằng ký hiệu tách biệt để người vận hành nhận biết ngay thời điểm mất tín hiệu.
3. **Nhấn mạnh ngưỡng cảnh báo:** Vẽ đường ngưỡng tham chiếu và đánh dấu nổi bật `2` mẫu cảnh báo `> 32.0 °C`.

```python
t_mon = np.array([
    24.0, 23.8, 23.5, 23.3, 23.2, 23.5, 24.0, 25.0,
    26.5, 62.0, 29.0, 30.0, 31.0, 31.5, 35.8, 36.4,
    31.8, 31.0, 30.0, 29.0, 28.0, 27.0, 26.0, 25.0
])
valid_m = (t_mon >= 0.0) & (t_mon <= 50.0)
warn_m = valid_m & (t_mon > 32.0)
inv_m = ~valid_m

# Ngắt đường tại vị trí ngoài giới hạn bằng np.nan
y_plot = t_mon.astype(float).copy()
y_plot[~valid_m] = np.nan

fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=180)
ax.plot(hours, y_plot, color="#334155", lw=2.0, marker="o", ms=4.5, label="Dữ liệu hợp lệ (0–50 °C)")
ax.axhline(32.0, color="#D97706", ls="--", lw=1.8, label="Ngưỡng cảnh báo (32.0 °C)")
ax.scatter(hours[warn_m], t_mon[warn_m], color="#F59E0B", s=95, zorder=4, label=f"Vượt cảnh báo ({int(warn_m.sum())} mẫu)")
ax.scatter(hours[inv_m], t_mon[inv_m], color="#DC2626", marker="X", s=130, zorder=5, label=f"Ngoài giới hạn ({int(inv_m.sum())} mẫu)")
ax.annotate("Mẫu ngoài giới hạn 62.0 °C\n(ngắt đường bằng np.nan)",
            xy=(9, 62.0), xytext=(0.4, 53.5),
            arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.8))
ax.set_title("Đồ thị giám sát 24 giờ: Ngắt đường tại mẫu ngoài giới hạn và đánh dấu cảnh báo")
ax.set_xlabel("Thời điểm đo trong ngày (giờ)"); ax.set_ylabel("Nhiệt độ (°C)")
ax.set_ylim(20, 68); ax.grid(True, ls="--", alpha=0.5); ax.legend(loc="upper right")
Path("output").mkdir(parents=True, exist_ok=True)
fig.tight_layout()
fig.savefig("output/bt10_5_monitoring_alert.png", bbox_inches="tight")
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
| Đường đồ thị nối thẳng qua điểm ngoài giới hạn (`62 °C`) | Vẽ trực tiếp mảng thô hoặc xóa phần tử lỗi khỏi mảng trước khi vẽ | Gán `np.nan` tại vị trí ngoài giới hạn rồi vẽ `scatter` riêng |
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

3. **Minh họa lưới không gian 3 × 4 bằng `imshow()`, `scatter()` và `text()` (hướng dẫn ngắn phục vụ Project):** Khi cần biểu diễn trực quan độ ẩm đất trung bình của 12 trạm trên lưới không gian 3 hàng × 4 cột (`S01`–`S12`), ta có thể hiển thị ma trận nền bằng `ax.imshow()`, đánh dấu vị trí trạm bằng `ax.scatter()` và gắn nhãn mã trạm bằng `ax.text()` *(chỉ dùng để biểu diễn ma trận bảng số liệu, không liên quan xử lý ảnh hay OpenCV)*:

```python
grid_moist = st_means.reshape(3, 4)  # Ma trận 3 hàng x 4 cột (ví dụ giá trị TB 12 trạm)
fig, ax = plt.subplots(figsize=(6.4, 4.2))
im = ax.imshow(grid_moist, cmap="YlGnBu", origin="lower")
for row in range(3):
    for col in range(4):
        sid = f"S{row * 4 + col + 1:02d}"
        ax.scatter([col], [row], color="white", edgecolors="black", s=60)
        ax.text(col, row + 0.18, sid, ha="center", va="bottom", fontsize=9, fontweight="bold")
fig.colorbar(im, ax=ax, label="Độ ẩm đất TB (%)")
ax.set_title("Sơ đồ lưới 3×4 (imshow + scatter + text)")
plt.close(fig)
```

## 10.9. Tổng kết kiến thức và Liên kết kế thừa

- **`Matplotlib`** tổ chức theo ba tầng `Figure` → `Axes` → `Artists`; kiến thức cốt lõi gồm `plot`, `bar`, `scatter`, `hist`, `subplots`, `axhline`, `axhspan`, `annotate`, `savefig` (còn `step` và `pie` thuộc phần đọc thêm).
- **Cầu nối sang Chương 11 (`Pandas`):** Khi phải đồng thời lọc theo mã trạm, xử lý giá trị thiếu `NaN`, sắp xếp và tổng hợp bảng 7 cột trên 288 bản ghi trước khi vẽ, ta chuyển sang quản lý dữ liệu dạng bảng bằng **`Pandas`** ở Chương 11.

---

## 10.10. Câu hỏi ôn tập

1. Trình bày mối quan hệ giữa ba tầng đối tượng `Figure`, `Axes` và `Artists` trong `Matplotlib`.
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
