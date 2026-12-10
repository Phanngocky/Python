"""
Chương 4 - Ví dụ 2: Vẽ đa biểu đồ kỹ thuật bằng Matplotlib:
- Khung trên: Dạng sóng điện áp 3 pha 50 Hz
- Khung dưới: Đáp ứng bước đơn vị của hệ bậc 2 với 3 hệ số tắt dần zeta
"""
from pathlib import Path
import numpy as np
import matplotlib

# Dùng backend 'Agg' để tự động lưu ảnh mà không chặn cửa sổ khi chạy tự động.
# Khi chạy tương tác để xem cửa sổ đồ thị, hãy bỏ dòng dưới và bỏ chú thích plt.show().
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = Path(__file__).resolve().parents[2] / "data" / "output_c4"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FIG = OUT_DIR / "vd02_song_va_dap_ung.png"

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7))

# --- Khung 1: Điện áp 3 pha 50 Hz ---
t_ms = np.linspace(0, 40, 800)
t_s = t_ms * 1e-3
u_peak = 220.0 * np.sqrt(2)
u_a = u_peak * np.sin(2 * np.pi * 50 * t_s)
u_b = u_peak * np.sin(2 * np.pi * 50 * t_s - 2 * np.pi / 3)
u_c = u_peak * np.sin(2 * np.pi * 50 * t_s + 2 * np.pi / 3)

ax1.plot(t_ms, u_a, label="Pha A", linewidth=1.8)
ax1.plot(t_ms, u_b, label="Pha B", linewidth=1.8)
ax1.plot(t_ms, u_c, label="Pha C", linewidth=1.8)
ax1.set_title("Dạng sóng điện áp lưới 3 pha đối xứng (220 Vrms, 50 Hz)")
ax1.set_xlabel("Thời gian t (ms)")
ax1.set_ylabel("Điện áp tức thời u(t) (V)")
ax1.grid(True, linestyle="--", alpha=0.6)
ax1.legend(loc="upper right")

# --- Khung 2: Đáp ứng bước đơn vị hệ bậc 2 (wn = 10 rad/s) ---
t2 = np.linspace(0, 2.0, 600)
wn = 10.0

# 1) Dưới tắt dần (zeta = 0.25)
z1 = 0.25
wd = wn * np.sqrt(1 - z1 ** 2)
phi = np.arccos(z1)
y1 = 1.0 - (np.exp(-z1 * wn * t2) / np.sqrt(1 - z1 ** 2)) * np.sin(wd * t2 + phi)

# 2) Tắt dần tới hạn (zeta = 1.0)
y2 = 1.0 - np.exp(-wn * t2) * (1.0 + wn * t2)

# 3) Quá tắt dần (zeta = 1.5)
z3 = 1.5
s1 = -wn * (z3 - np.sqrt(z3 ** 2 - 1))
s2 = -wn * (z3 + np.sqrt(z3 ** 2 - 1))
y3 = 1.0 + (s2 * np.exp(s1 * t2) - s1 * np.exp(s2 * t2)) / (s1 - s2)

ax2.plot(t2, y1, label="Dưới tắt dần (ζ = 0.25)", linewidth=1.8)
ax2.plot(t2, y2, label="Tắt dần tới hạn (ζ = 1.0)", linewidth=1.8)
ax2.plot(t2, y3, label="Quá tắt dần (ζ = 1.5)", linewidth=1.8)
ax2.axhline(1.0, color="gray", linestyle=":", label="Giá trị xác lập")

# Đánh dấu điểm vọt lố cực đại của y1
idx_max = int(np.argmax(y1))
ax2.annotate(
    f"Vọt lố: {y1[idx_max]:.2f}",
    xy=(t2[idx_max], y1[idx_max]),
    xytext=(t2[idx_max] + 0.25, y1[idx_max] + 0.05),
    arrowprops={"arrowstyle": "->", "color": "black"},
)

ax2.set_title("Đáp ứng quá độ bước đơn vị của hệ bậc 2 (ωn = 10 rad/s)")
ax2.set_xlabel("Thời gian t (s)")
ax2.set_ylabel("Đáp ứng y(t)")
ax2.grid(True, linestyle="--", alpha=0.6)
ax2.legend(loc="lower right")

fig.tight_layout()
fig.savefig(OUT_FIG, dpi=180)
print(f"Đã lưu biểu đồ: {OUT_FIG}")
# plt.show()
