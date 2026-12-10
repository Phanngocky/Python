# CHƯƠNG 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU KỸ THUẬT

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 10 (`Thuc_Hanh/Buoi_10/`)  
> **Ngữ cảnh xuyên suốt:** Biểu diễn và diễn giải dữ liệu đo của hệ thống 12 trạm cảm biến (`S01`–`S12`, 24 thời điểm/trạm = 288 bản ghi) gồm nhiệt độ (`°C`), độ ẩm (`%`), cường độ ánh sáng (`lux`) và điện áp (`V`), kết hợp trực tiếp mặt nạ lọc từ Chương 9.

---

## 10.1. Giới thiệu chương

Sau Chương 9, người lập trình đã có thể tính trung bình, độ lệch chuẩn và đếm số mẫu vượt ngưỡng bằng `NumPy`. Tuy nhiên, **các con số thống kê đơn lẻ dễ che giấu đặc điểm vật lý quan trọng của tín hiệu đo**: hai chuỗi nhiệt độ có thể cùng trung bình `27.5 °C`, nhưng một chuỗi ổn định quanh `27.5 °C` suốt ngày còn chuỗi kia dao động mạnh từ `22 °C` ban đêm lên `36 °C` buổi trưa kèm một xung nhiễu `62 °C`.

**Trực quan hóa dữ liệu** bằng thư viện **`Matplotlib`** không chỉ nhằm "vẽ ra một hình cho đẹp", mà là công cụ giúp kỹ sư trả lời nhanh các câu hỏi kỹ thuật: đại lượng thay đổi thế nào theo thời gian, ba đại lượng đo có liên hệ xu hướng ra sao, trạm nào nóng hơn mặt bằng chung, phân bố toàn mạng tập trung ở vùng nào và điểm nào vượt ngưỡng cảnh báo hay lỗi phần cứng.

---

## 10.2. Mục tiêu học tập

Sau khi hoàn thành Chương 10, sinh viên có khả năng:

1. Hiểu kiến trúc cơ bản của `Matplotlib` (`Figure`, `Axes`, `plt.subplots()`) và tiêu chuẩn bắt buộc của một biểu đồ kỹ thuật.
2. Lựa chọn đúng loại biểu đồ theo mục đích phân tích: **Line** (biến thiên theo thời gian), **Scatter** (quan hệ hai đại lượng hoặc đánh dấu điểm), **Bar** (so sánh giữa các trạm/nhóm) và **Histogram** (phân bố tần suất trên dữ liệu số đủ lớn).
3. Biểu diễn nhiều đại lượng khác đơn vị (nhiệt độ `°C`, độ ẩm `%`, ánh sáng `lux`) bằng nhiều hệ trục con (`plt.subplots(3, 1)`), tránh sai lầm gộp chung một trục tung.
4. Kết hợp `Boolean Mask` (Chương 9) để vẽ đồ thị giám sát có đường ngưỡng (`plt.axhline()`), tô nổi điểm cảnh báo và **tách riêng điểm ngoài giới hạn kỹ thuật** (không nối liền vào đường đo hợp lệ).
5. Lưu biểu đồ ra tệp ảnh (`plt.savefig()`), xuất báo cáo phân tích `TXT` và viết nhận xét kỹ thuật định lượng dựa trên biểu đồ.

---

## 10.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Mảng `NumPy` 1D, `np.arange()`, `Boolean Mask`, thống kê mô tả (Chương 9) và ghi tệp `TXT` (Chương 6).
- **Phạm vi và giới hạn kiến thức:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 10 |
| :--- | :--- | :--- |
| **Kiến thức chính thức** | `import matplotlib.pyplot as plt`, `plt.plot()`, `plt.scatter()`, `plt.bar()`, `plt.hist()`, `plt.axhline()`, `plt.subplots()`, `title`, `xlabel/ylabel`, `legend`, `grid`, `savefig()` | Chọn đúng loại biểu đồ, đủ thành phần chuẩn kỹ thuật và diễn giải được ý nghĩa |
| **Tích hợp kế thừa** | Kết hợp `Boolean Mask` (Buổi 09) và xuất báo cáo `TXT` (Lab 8 gốc / Buổi 05) | Tách riêng dữ liệu hợp lệ, cảnh báo và ngoài giới hạn kỹ thuật trước khi vẽ |
| **Chưa yêu cầu** | Biểu đồ 3D, hoạt ảnh (*animation*), `Seaborn`, `Plotly`, thiết kế *dashboard* web tương tác | Không đưa vào phạm vi bắt buộc |

---

## 10.4. Kiến trúc `Figure` – `Axes` và nguyên tắc chọn loại biểu đồ

Trong `Matplotlib`, mỗi khung ảnh xuất ra là một đối tượng **`Figure`** (tờ giấy vẽ), bên trong chứa một hoặc nhiều hệ trục tọa độ **`Axes`** (khung đồ thị có trục hoành $X$, trục tung $Y$, tiêu đề, lưới và chú giải).

Cách viết chuẩn mực và dễ mở rộng nhất là dùng **`fig, ax = plt.subplots(...)`**:
- Khi vẽ 1 đồ thị đơn: `fig, ax = plt.subplots(figsize=(8, 4.5))`.
- Khi vẽ $m$ hàng × $n$ cột đồ thị con (ví dụ 3 đại lượng xếp dọc hoặc 2 Histogram cạnh nhau): `fig, axes = plt.subplots(m, n, figsize=(...))`.

| Câu hỏi kỹ thuật cần trả lời | Loại biểu đồ phù hợp | Hàm `Matplotlib` | Lưu ý kỹ thuật bắt buộc |
| :--- | :--- | :--- | :--- |
| Đại lượng thay đổi thế nào theo giờ trong ngày? | **Biểu đồ đường (Line)** | `ax.plot(x, y, marker="o")` | Trục hoành phải ghi rõ là *giờ đo* hay *thứ tự mẫu* |
| Ba đại lượng khác đơn vị (`°C`, `%`, `lux`) biến thiên ra sao? | **Nhiều đồ thị con (Subplots)** | `plt.subplots(3, 1, sharex=True)` | **Tuyệt đối không** gộp chung một trục tung khác đơn vị |
| Trạm nào có nhiệt độ trung bình cao nhất? | **Biểu đồ cột (Bar)** | `ax.bar(stations, means)` | Có thể kèm đường trung bình toàn mạng bằng `axhline()` |
| Phân bố của 288 mẫu nhiệt độ tập trung ở khoảng nào? | **Biểu đồ tần suất (Histogram)** | `ax.hist(data, bins=k)` | Chỉ dùng khi đủ nhiều mẫu; phân biệt rõ với Bar Chart |
| Điểm nào vượt ngưỡng cảnh báo hoặc lỗi cảm biến? | **Đồ thị giám sát tích hợp** | `plot` + `axhline` + `scatter` | Dùng mặt nạ tách mẫu lỗi, **không nối** vào đường hợp lệ |

Hình 10.1 (phần trên) tổng hợp ba biểu đồ nền tảng của `Matplotlib` cùng quy trình bảng `Pandas` sẽ học nối tiếp ở Chương 11:

<p align="center"><img src="assets/ch08/fig08_01_truc_quan_hoa_matplotlib_va_bang_pandas.png" alt="Tổng hợp các biểu đồ chuẩn Matplotlib và quy trình xử lý bảng Pandas" width="780"/></p>
<p align="center"><em>Hình 10.1: Các dạng biểu đồ chuẩn kỹ thuật trong <code>Matplotlib</code> (Buổi 10) và quy trình xử lý bảng <code>Pandas</code> (Buổi 11).</em></p>

**Tiêu chuẩn chất lượng bắt buộc cho MỌI biểu đồ kỹ thuật:**
1. Có **tiêu đề** (`set_title`) nêu rõ nội dung đo và đối tượng.
2. Có **nhãn trục kèm đơn vị** (`set_xlabel`, `set_ylabel` với `°C`, `%`, `lux`, `V`, `giờ`).
3. Có **chú giải** (`legend()`) khi biểu diễn từ hai chuỗi dữ liệu trở lên.
4. Có **lưới tham chiếu** (`grid(True, linestyle="--", alpha=0.5)`) và thang đo hợp lý.
5. Kèm **nhận xét kỹ thuật định lượng** (chỉ rõ thời điểm cực đại/cực tiểu, xu hướng hoặc trạm bất thường).

---

## 10.5. Biểu đồ đường (`Line`) và biểu diễn nhiều đại lượng đo (`Subplots`)

### Ví dụ 10.1: Biểu diễn sự biến thiên nhiệt độ trong 24 giờ (`Line Chart`)

Xét dữ liệu nhiệt độ đo mỗi giờ từ `00:00` đến `23:00` của một trạm cảm biến:

```python
import numpy as np
import matplotlib.pyplot as plt

time_h = np.arange(0, 24)
temp = np.array([
    24.0, 23.8, 23.5, 23.3, 23.2, 23.5, 24.0, 25.0,
    26.5, 28.0, 29.0, 30.0, 31.0, 31.5, 32.0, 32.2,
    31.8, 31.0, 30.0, 29.0, 28.0, 27.0, 26.0, 25.0
])

fig, ax = plt.subplots(figsize=(8.2, 4.4), dpi=150)
ax.plot(time_h, temp, marker="o", linewidth=1.8, color="#1D4ED8", label="Nhiệt độ đo")
ax.set_title("Biến thiên nhiệt độ môi trường trong 24 giờ (00:00 – 23:00)")
ax.set_xlabel("Thời điểm đo trong ngày (giờ)")
ax.set_ylabel("Nhiệt độ (°C)")
ax.set_xticks(range(0, 24, 2))
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("output/bt10_1_line_24h.png")
plt.close(fig)

print(f"Thấp nhất: {temp.min():.1f} °C lúc {int(np.argmin(temp)):02d}:00")
print(f"Cao nhất : {temp.max():.1f} °C lúc {int(np.argmax(temp)):02d}:00")
```

**Kết quả thực thi & nhận xét kỹ thuật:**
```text
Thấp nhất: 23.2 °C lúc 04:00
Cao nhất : 32.2 °C lúc 15:00
```
Nhiệt độ giảm nhẹ về gần sáng (đạt cực tiểu `23.2 °C` lúc `04:00`), tăng đều từ `06:00` đến giữa chiều (đạt đỉnh `32.2 °C` lúc `15:00`, biên độ ngày–đêm $9{,}0\text{ °C}$) rồi hạ dần về đêm.

### Ví dụ 10.2: Biểu diễn đồng thời ba đại lượng khác đơn vị bằng `plt.subplots(3, 1)`

Một trạm đo đồng thời nhiệt độ (`°C`), độ ẩm (`%`) và cường độ ánh sáng (`lux`). Nếu vẽ cả ba trên cùng một trục tung (`0–800`), đường nhiệt độ (`23–32`) sẽ bị ép phẳng sát đáy trục hoành, làm mất toàn bộ thông tin biến thiên. Giải pháp chuẩn là dùng `plt.subplots(3, 1, sharex=True)`:

```python
import pandas as pd

df = pd.read_csv("data/measurements.csv")
s01 = df[df["Station_ID"] == "S01"].reset_index(drop=True)
hours = np.arange(24)

fig, axes = plt.subplots(3, 1, figsize=(8.5, 7.2), sharex=True, dpi=150)

axes[0].plot(hours, s01["Temperature_C"], marker="o", markersize=3.5, color="#DC2626")
axes[0].set_ylabel("Nhiệt độ (°C)")
axes[0].set_title("Trạm S01: Biến thiên Nhiệt độ, Độ ẩm và Ánh sáng trong 24 giờ")
axes[0].grid(True, linestyle="--", alpha=0.5)

axes[1].plot(hours, s01["Humidity_pct"], marker="s", markersize=3.5, color="#0284C7")
axes[1].set_ylabel("Độ ẩm (%)")
axes[1].grid(True, linestyle="--", alpha=0.5)

axes[2].plot(hours, s01["Light_lux"], marker="^", markersize=3.5, color="#D97706")
axes[2].set_ylabel("Ánh sáng (lux)")
axes[2].set_xlabel("Thời điểm đo trong ngày (giờ)")
axes[2].set_xticks(range(0, 24, 2))
axes[2].grid(True, linestyle="--", alpha=0.5)

fig.tight_layout()
fig.savefig("output/bt10_2_three_quantities_s01.png")
plt.close(fig)
```

**Phân tích kỹ thuật:** Tham số `sharex=True` giúp ba đồ thị thẳng hàng tuyệt đối theo trục giờ: khi cường độ ánh sáng tăng mạnh vào khung `07:00–13:00`, nhiệt độ tăng theo pha trễ khoảng 1–2 giờ còn độ ẩm tương đối biến thiên nghịch chiều (giảm xuống mức thấp nhất vào buổi trưa).

---

## 10.6. So sánh nhiều trạm (`Line` + `Bar`) và phân tích phân bố (`Histogram`)

### Ví dụ 10.3: So sánh diễn biến (`Line`) và giá trị trung bình (`Bar`) giữa ba trạm `S01`, `S02`, `S03`

```python
fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), dpi=150)
means = []
for sid, clr in [("S01", "#1D4ED8"), ("S02", "#0D9488"), ("S03", "#DC2626")]:
    sub = df[df["Station_ID"] == sid].reset_index(drop=True)
    axes[0].plot(hours, sub["Temperature_C"], linewidth=1.8, label=sid, color=clr)
    means.append(float(sub["Temperature_C"].mean()))

axes[0].set_title("Diễn biến 24 giờ: S01, S02, S03")
axes[0].set_xlabel("Giờ"); axes[0].set_ylabel("Nhiệt độ (°C)")
axes[0].grid(True, linestyle="--", alpha=0.5); axes[0].legend()

axes[1].bar(["S01", "S02", "S03"], means, color=["#1D4ED8", "#0D9488", "#DC2626"], width=0.5)
axes[1].set_title("Nhiệt độ trung bình 3 trạm")
axes[1].set_xlabel("Mã trạm"); axes[1].set_ylabel("Nhiệt độ TB (°C)")
axes[1].grid(axis="y", linestyle="--", alpha=0.5)

fig.tight_layout()
fig.savefig("output/bt10_3_compare_s01_s02_s03.png")
plt.close(fig)
```

**Phân tích kỹ thuật:** `Line Chart` (trái) cho biết cả ba trạm cùng chung nhịp chu kỳ ngày–đêm nhưng `S03` luôn dịch cao hơn `S01`; `Bar Chart` (phải) lượng hóa trực tiếp chênh lệch trung bình giữa các trạm.

### Ví dụ 10.4: Phân tích phân bố 288 mẫu nhiệt độ bằng `Histogram` (so sánh `bins = 10` và `bins = 20`)

Cần phân biệt rõ: **`Bar Chart`** so sánh các **nhóm rời rạc** (`S01`, `S02`, `S03`), còn **`Histogram`** chia một **biến số liên tục** (nhiệt độ của `288` bản ghi) thành `bins` khoảng liền kề nhau để đếm tần suất xuất hiện trong từng khoảng.

```python
temps_288 = df["Temperature_C"].to_numpy()

fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), dpi=150)
for ax_i, b_cnt, clr in [(axes[0], 10, "#0EA5E9"), (axes[1], 20, "#10B981")]:
    ax_i.hist(temps_288, bins=b_cnt, color=clr, edgecolor="#1E293B", alpha=0.85)
    ax_i.set_title(f"Phân bố 288 mẫu nhiệt độ (bins = {b_cnt})")
    ax_i.set_xlabel("Nhiệt độ (°C)")
    ax_i.set_ylabel("Tần suất (số mẫu)")
    ax_i.grid(axis="y", linestyle="--", alpha=0.5)

fig.tight_layout()
fig.savefig("output/bt10_4_histogram_288.png")
plt.close(fig)
print(f"288 mẫu -> TB = {temps_288.mean():.2f} °C | Độ lệch chuẩn = {temps_288.std():.2f} °C")
```

**Phân tích kỹ thuật:** Với `bins = 10`, hình dạng phân bố tổng quát hiện rõ (vùng tập trung chính quanh `25–31 °C`); khi tăng lên `bins = 20`, chi tiết cục bộ hiện rõ hơn nhưng từng cột ít mẫu hơn. Không kết luận dữ liệu tuân theo phân bố chuẩn (*Gaussian*) chỉ từ việc nhìn mắt thường một `Histogram`.

---

## 10.7. Đồ thị giám sát tích hợp ngưỡng cảnh báo, tách mẫu lỗi và lưu báo cáo `TXT`

### Ví dụ 10.5: Đồ thị giám sát nhiệt độ 24 giờ tách riêng mẫu ngoài giới hạn kỹ thuật

Khi chuỗi đo có **mẫu ngoài giới hạn kỹ thuật** (ví dụ `62.0 °C` vượt giới hạn cảm biến `0–50 °C`), nếu vẽ liền một đường `plt.plot(hours, t_raw)` sẽ tạo ra một đường nối giả nối dữ liệu tin cậy với dữ liệu hỏng. Cách làm chuẩn kỹ thuật là dùng `Boolean Mask` (Chương 9) để vẽ đường nối chỉ trên các mẫu hợp lệ, còn mẫu cảnh báo và mẫu không hợp lệ được đánh dấu riêng bằng `scatter`:

```python
t_mon = temp.copy()
t_mon[14], t_mon[15] = 35.8, 36.4   # 2 mẫu hợp lệ vượt ngưỡng cảnh báo (> 32.0 °C)
t_mon[9] = 62.0                     # 1 mẫu ngoài giới hạn kỹ thuật (> 50.0 °C)

valid_m = (t_mon >= 0.0) & (t_mon <= 50.0)
warn_m = valid_m & (t_mon > 32.0)
inv_m = ~valid_m

fig, ax = plt.subplots(figsize=(8.8, 4.6), dpi=150)
ax.plot(time_h[valid_m], t_mon[valid_m], color="#334155", linewidth=1.8, marker="o", markersize=4, label="Dữ liệu hợp lệ (0–50 °C)")
ax.axhline(32.0, color="#D97706", linestyle="--", linewidth=1.6, label="Ngưỡng cảnh báo (32.0 °C)")
ax.scatter(time_h[warn_m], t_mon[warn_m], color="#F59E0B", s=80, zorder=4, label=f"Vượt cảnh báo ({int(warn_m.sum())} mẫu)")
ax.scatter(time_h[inv_m], t_mon[inv_m], color="#DC2626", marker="X", s=110, zorder=5, label=f"Ngoài giới hạn ({int(inv_m.sum())} mẫu)")
ax.set_title("Đồ thị giám sát nhiệt độ 24 giờ: Ngưỡng cảnh báo và mẫu không hợp lệ")
ax.set_xlabel("Thời điểm đo trong ngày (giờ)")
ax.set_ylabel("Nhiệt độ (°C)")
ax.set_xticks(range(0, 24, 2))
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("output/bt10_5_monitoring_alert.png")
plt.close(fig)

# Xuất kèm báo cáo phân tích TXT (kế thừa Lab 8 & Chương 6)
with open("output/bt10_5_monitoring_report.txt", "w", encoding="utf-8") as f:
    f.write("BÁO CÁO GIÁM SÁT NHIỆT ĐỘ 24 GIỜ\n")
    f.write(f"Hợp lệ: {int(valid_m.sum())}/24 | Ngoài giới hạn: {int(inv_m.sum())} | Cảnh báo: {int(warn_m.sum())}\n")
    f.write(f"TB hợp lệ: {t_mon[valid_m].mean():.2f} °C | Max hợp lệ: {t_mon[valid_m].max():.2f} °C\n")
```

---


### Ví dụ 10.6: Biểu đồ phân tán (`Scatter`) quan hệ Nhiệt độ – Điện áp và chú thích điểm đặc biệt (`annotate`)

Khi cần khảo sát mối liên hệ giữa hai đại lượng đo (nhiệt độ `°C` và điện áp ngõ ra cảm biến `V`) đồng thời đánh dấu trực tiếp điểm đạt nhiệt độ cực đại bằng mũi tên chú thích `ax.annotate()`:

```python
fig, ax = plt.subplots(figsize=(7.8, 4.5), dpi=150)
ax.scatter(df["Temperature_C"], df["Voltage_V"], alpha=0.75, color="#0D9488", edgecolor="#134E4A")
idx_max = int(df["Temperature_C"].idxmax())
t_max, v_max = df.loc[idx_max, "Temperature_C"], df.loc[idx_max, "Voltage_V"]
ax.annotate(
    f"Cực đại: ({t_max:.1f} °C, {v_max:.2f} V)",
    xy=(t_max, v_max), xytext=(t_max - 4.0, v_max - 0.08),
    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.6),
    fontsize=9.5, color="#DC2626", fontweight="bold"
)
ax.set_title("Quan hệ giữa Nhiệt độ và Điện áp cảm biến (288 mẫu)")
ax.set_xlabel("Nhiệt độ (°C)")
ax.set_ylabel("Điện áp ngõ ra (V)")
ax.grid(True, linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig("output/bt10_scatter_temp_volt.png")
plt.close(fig)
```

---

## 10.8. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Vẽ chung `Temperature_C`, `Humidity_pct`, `Light_lux` trên một trục tung | Không để ý chênh lệch thang đo (`30 °C` vs `800 lux`) | Dùng `plt.subplots(3, 1, sharex=True)` tạo trục riêng cho từng đại lượng |
| Ảnh lưu bằng `savefig()` bị trắng tinh | Gọi `plt.show()` trước `plt.savefig()` làm xóa bộ đệm khung vẽ | Luôn gọi `fig.savefig(...)` **trước** `plt.show()` (hoặc `plt.close(fig)`) |
| Nhãn trục bị cắt mất ở mép ảnh | Tiêu đề hoặc nhãn trục dài tràn khung mặc định | Luôn gọi `fig.tight_layout()` trước khi `savefig()` |
| Đường đồ thị nối thẳng qua điểm cảm biến hỏng (`62 °C`) | Vẽ trực tiếp mảng thô chưa tách mặt nạ hợp lệ | Vẽ `plot` trên `arr[valid_m]` và vẽ `scatter` riêng cho `arr[~valid_m]` |
| Vẽ `Histogram` trên chỉ 8–10 mẫu rồi kết luận phân bố | Cỡ mẫu quá nhỏ không đủ đại diện cho tần suất khoảng | Dùng đủ 288 mẫu toàn mạng (12 trạm × 24 giờ) và thử ít nhất hai mức `bins` |

---

## 10.9. Tổng kết kiến thức và Liên kết kế thừa

- **`Matplotlib`** biến các mảng số `NumPy` thành công cụ chẩn đoán trực quan: `Line` cho xu hướng thời gian, `Subplots` cho nhiều đại lượng khác đơn vị, `Bar` cho so sánh trạm, `Histogram` cho phân bố 288 mẫu và đồ thị giám sát cho ngưỡng cảnh báo + điểm lỗi.
- **Cầu nối sang Chương 11 (`Pandas`):** Khi phải đồng thời lọc theo mã trạm, xử lý giá trị thiếu `NaN`, sắp xếp và tổng hợp bảng 7 cột trên 288 bản ghi, thao tác từng mảng rời trở nên cồng kềnh — đó là lúc ta chuyển sang quản lý dữ liệu dạng bảng với **`Pandas`** ở Chương 11.

---

## 10.10. Câu hỏi ôn tập

1. Phân biệt rõ mục đích sử dụng của bốn loại biểu đồ: `Line Chart`, `Scatter Plot`, `Bar Chart` và `Histogram`.
2. Vì sao không nên vẽ nhiệt độ (`°C`), độ ẩm (`%`) và ánh sáng (`lux`) trên cùng một trục tung? Giải pháp chuẩn trong `Matplotlib` là gì?
3. Nêu năm thành phần bắt buộc của một biểu đồ kỹ thuật đạt chuẩn.
4. Vì sao trong đồ thị giám sát cảm biến không nên nối mẫu ngoài giới hạn kỹ thuật (`62 °C`) vào đường dữ liệu hợp lệ?
5. Vì sao gọi `plt.show()` trước `plt.savefig()` thường khiến tệp ảnh xuất ra bị trắng?

---

## 10.11. Bài tập thực hành tương ứng

- **Buổi 10 (`Thuc_Hanh/Buoi_10/`):** `BT10.1` (Line 24h), `BT10.2` (3 đại lượng trên `subplots(3, 1)` kế thừa Lab 8), `BT10.3` (so sánh 3 trạm Line + Bar), `BT10.4` (Histogram 288 mẫu so sánh `bins`), `BT10.5` (đồ thị giám sát tách mẫu lỗi + lưu ảnh PNG & báo cáo `TXT`) và `HW10.1`–`HW10.3`.

---

## 10.12. Tài liệu tham khảo

1. Matplotlib Development Team, *Pyplot & Object-Oriented API Tutorials*, https://matplotlib.org/stable/tutorials/index.html.
2. Jake VanderPlas, *Python Data Science Handbook* (2nd Edition), Chapter 4: Visualization with Matplotlib, O'Reilly Media, 2023.
