"""
Chương 4 - Ví dụ 3: Phân tích phổ FFT và lọc tín hiệu nhiễu bằng bộ lọc
thông thấp Butterworth (scipy.fft & scipy.signal).
"""
from pathlib import Path
import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy import signal
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = Path(__file__).resolve().parents[2] / "data" / "output_c4"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FIG = OUT_DIR / "vd03_fft_va_loc_tin_hieu.png"

# 1. Tạo tín hiệu mẫu: 50 Hz (gốc) + 150 Hz (hài bậc 3) + 380 Hz (nhiễu) + nhiễu trắng
np.random.seed(0)
fs = 2000.0
N = 2000
t = np.arange(N) / fs

sig_clean = 10.0 * np.sin(2 * np.pi * 50.0 * t)
sig_noisy = (
    sig_clean
    + 3.0 * np.sin(2 * np.pi * 150.0 * t)
    + 2.5 * np.sin(2 * np.pi * 380.0 * t)
    + np.random.normal(0.0, 1.2, size=N)
)

# 2. Phân tích phổ FFT của tín hiệu trước khi lọc
freqs = rfftfreq(N, d=1.0 / fs)
amp_before = (2.0 / N) * np.abs(rfft(sig_noisy))

# 3. Thiết kế bộ lọc thông thấp Butterworth bậc 4, tần số cắt fc = 90 Hz
fc = 90.0
b, a = signal.butter(N=4, Wn=fc, btype="low", fs=fs)
sig_filtered = signal.filtfilt(b, a, sig_noisy)
amp_after = (2.0 / N) * np.abs(rfft(sig_filtered))

# Đánh giá sai số RMSE so với tín hiệu 50 Hz sạch
rmse_before = np.sqrt(np.mean((sig_noisy - sig_clean) ** 2))
rmse_after = np.sqrt(np.mean((sig_filtered - sig_clean) ** 2))
print(f"RMSE trước khi lọc: {rmse_before:.3f}")
print(f"RMSE sau khi lọc  : {rmse_after:.3f}")

# 4. Vẽ 4 biểu đồ so sánh (miền thời gian & miền tần số)
fig, axes = plt.subplots(2, 2, figsize=(11, 7))
zoom = t <= 0.06  # Phóng to 60 ms đầu (3 chu kỳ 50 Hz)

axes[0, 0].plot(t[zoom] * 1000, sig_noisy[zoom], color="tab:red", alpha=0.8, label="Tín hiệu nhiễu")
axes[0, 0].plot(t[zoom] * 1000, sig_clean[zoom], "k--", linewidth=1.2, label="Tín hiệu 50 Hz chuẩn")
axes[0, 0].set_title("Miền thời gian - Trước khi lọc")
axes[0, 0].set_xlabel("Thời gian (ms)")
axes[0, 0].set_ylabel("Biên độ")
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.5)

axes[0, 1].plot(freqs, amp_before, color="tab:red")
axes[0, 1].set_xlim(0, 500)
axes[0, 1].set_title("Phổ tần FFT - Trước khi lọc")
axes[0, 1].set_xlabel("Tần số (Hz)")
axes[0, 1].set_ylabel("Biên độ phổ")
axes[0, 1].grid(True, alpha=0.5)

axes[1, 0].plot(t[zoom] * 1000, sig_filtered[zoom], color="tab:blue", linewidth=1.8, label="Sau lọc thông thấp")
axes[1, 0].plot(t[zoom] * 1000, sig_clean[zoom], "k--", linewidth=1.2, label="Tín hiệu 50 Hz chuẩn")
axes[1, 0].set_title(f"Miền thời gian - Sau lọc Butterworth (fc={fc:.0f} Hz)")
axes[1, 0].set_xlabel("Thời gian (ms)")
axes[1, 0].set_ylabel("Biên độ")
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.5)

axes[1, 1].plot(freqs, amp_after, color="tab:blue")
axes[1, 1].axvline(fc, color="green", linestyle="--", label=f"fc = {fc:.0f} Hz")
axes[1, 1].set_xlim(0, 500)
axes[1, 1].set_title("Phổ tần FFT - Sau khi lọc")
axes[1, 1].set_xlabel("Tần số (Hz)")
axes[1, 1].set_ylabel("Biên độ phổ")
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.5)

fig.tight_layout()
fig.savefig(OUT_FIG, dpi=180)
print(f"Đã lưu biểu đồ: {OUT_FIG}")
