"""
Chương 5 - Ví dụ 1: Tiền xử lý ảnh với OpenCV (Grayscale, GaussianBlur,
Otsu Thresholding, Hình thái học và lọc đối tượng theo không gian màu HSV).
"""
from pathlib import Path
import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from tao_anh_mau_linh_kien import tao_anh_mau

BASE_DIR = Path(__file__).resolve().parents[2]
IMG_PATH = BASE_DIR / "data" / "ban_mach_linh_kien.png"
OUT_DIR = BASE_DIR / "data" / "output_c5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FIG = OUT_DIR / "vd01_tien_xu_ly_hsv.png"

if not IMG_PATH.exists():
    tao_anh_mau(IMG_PATH)

# 1. Đọc ảnh BGR và chuyển sang RGB / Gray / HSV
img_bgr = cv2.imread(str(IMG_PATH))
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

# 2. Lọc Gaussian khử nhiễu
gray_blur = cv2.GaussianBlur(img_gray, (5, 5), 0)

# 3. Phân ngưỡng tự động Otsu
otsu_val, mask_otsu = cv2.threshold(gray_blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 4. Làm sạch mặt nạ bằng phép toán hình thái học (Opening + Closing)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
mask_morph = cv2.morphologyEx(mask_otsu, cv2.MORPH_OPEN, kernel)
mask_morph = cv2.morphologyEx(mask_morph, cv2.MORPH_CLOSE, kernel)

# 5. Lọc riêng linh kiện màu xanh dương trong không gian màu HSV
mask_blue = cv2.inRange(img_hsv, (95, 80, 60), (135, 255, 255))
only_blue_rgb = cv2.bitwise_and(img_rgb, img_rgb, mask=mask_blue)

print(f"Ngưỡng Otsu tự động tìm được: {otsu_val:.1f}")

# 6. Hiển thị so sánh 6 khung bằng Matplotlib
fig, axes = plt.subplots(2, 3, figsize=(12, 7))
items = [
    (img_rgb, "1. Ảnh gốc (RGB)", None),
    (img_gray, "2. Ảnh mức xám (Grayscale)", "gray"),
    (gray_blur, "3. Sau lọc Gaussian (5x5)", "gray"),
    (mask_otsu, f"4. Phân ngưỡng Otsu (T={otsu_val:.0f})", "gray"),
    (mask_morph, "5. Sau Hình thái học (Open+Close)", "gray"),
    (only_blue_rgb, "6. Lọc riêng màu xanh dương (HSV)", None),
]

for ax, (im, title, cmap) in zip(axes.ravel(), items):
    ax.imshow(im, cmap=cmap)
    ax.set_title(title)
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT_FIG, dpi=180)
print(f"Đã lưu hình so sánh: {OUT_FIG}")
