"""
Chương 5 - Ví dụ 2: Ứng dụng phát hiện đường bao (findContours) để đếm,
đo kích thước, phân loại màu sắc & hình dạng linh kiện, sau đó lưu ảnh kết quả
và xuất báo cáo thống kê ra tệp CSV.
"""
import csv
from pathlib import Path
import cv2
import numpy as np

from tao_anh_mau_linh_kien import tao_anh_mau

BASE_DIR = Path(__file__).resolve().parents[2]
IMG_PATH = BASE_DIR / "data" / "ban_mach_linh_kien.png"
OUT_DIR = BASE_DIR / "data" / "output_c5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_IMG = OUT_DIR / "vd02_ket_qua_dem_linh_kien.png"
OUT_CSV = OUT_DIR / "bao_cao_linh_kien.csv"

MM_PER_PIXEL = 0.2  # Giả sử tỷ lệ hiệu chuẩn camera: 1 pixel = 0.2 mm


def phan_loai_mau_hsv(h_val):
    """Phân loại tên màu cơ bản dựa trên giá trị Hue (0..179) của OpenCV."""
    if h_val < 12 or h_val >= 165:
        return "Do"
    if 35 <= h_val <= 85:
        return "Xanh la"
    if 95 <= h_val <= 135:
        return "Xanh duong"
    return "Khac"


if not IMG_PATH.exists():
    tao_anh_mau(IMG_PATH)

img_bgr = cv2.imread(str(IMG_PATH))
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
img_out = img_bgr.copy()

# Tách nền linh kiện khỏi nền băng tải tối bằng phân ngưỡng tự động Otsu trên ảnh xám
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
gray_blur = cv2.GaussianBlur(img_gray, (5, 5), 0)
_, mask = cv2.threshold(gray_blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

# Tìm đường bao ngoài cùng của từng linh kiện
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Sắp xếp từ trái sang phải theo tọa độ x để đánh số gọn gàng
contours = sorted(contours, key=lambda c: cv2.boundingRect(c)[0])

ket_qua = []
for cnt in contours:
    area_px = cv2.contourArea(cnt)
    if area_px < 300:
        continue

    x, y, w, h = cv2.boundingRect(cnt)
    M = cv2.moments(cnt)
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])

    # Ước lượng hình dạng bằng số đỉnh đa giác xấp xỉ
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)
    hinh_dang = "Chu nhat" if len(approx) == 4 else "Tron"

    # Đọc giá trị Hue tại tâm đối tượng để phân loại màu
    mau = phan_loai_mau_hsv(int(img_hsv[cy, cx, 0]))

    w_mm = round(w * MM_PER_PIXEL, 1)
    h_mm = round(h * MM_PER_PIXEL, 1)
    area_mm2 = round(area_px * (MM_PER_PIXEL ** 2), 1)
    dat_chuan = "PASS" if area_mm2 >= 100.0 else "NG_NHO"

    idx = len(ket_qua) + 1
    ket_qua.append({
        "id": idx,
        "mau": mau,
        "hinh_dang": hinh_dang,
        "cx_px": cx,
        "cy_px": cy,
        "rong_mm": w_mm,
        "cao_mm": h_mm,
        "dien_tich_mm2": area_mm2,
        "ket_luan": dat_chuan,
    })

    # Vẽ khung bao, tâm và nhãn lên ảnh kết quả
    box_color = (0, 255, 0) if dat_chuan == "PASS" else (0, 0, 255)
    cv2.rectangle(img_out, (x, y), (x + w, y + h), box_color, 2)
    cv2.circle(img_out, (cx, cy), 4, (255, 255, 255), -1)
    nhan = f"#{idx} {mau} ({dat_chuan})"
    cv2.putText(img_out, nhan, (x, max(20, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.48, box_color, 1, cv2.LINE_AA)

cv2.imwrite(str(OUT_IMG), img_out)

with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
    cot = ["id", "mau", "hinh_dang", "cx_px", "cy_px", "rong_mm", "cao_mm", "dien_tich_mm2", "ket_luan"]
    writer = csv.DictWriter(f, fieldnames=cot)
    writer.writeheader()
    writer.writerows(ket_qua)

print(f"Tổng số linh kiện phát hiện được: {len(ket_qua)}")
for r in ket_qua:
    print(f"  #{r['id']}: {r['mau']:<10} | {r['hinh_dang']:<8} | {r['rong_mm']}x{r['cao_mm']} mm | S={r['dien_tich_mm2']} mm2 | {r['ket_luan']}")
print(f"\nĐã lưu ảnh kết quả: {OUT_IMG}")
print(f"Đã xuất báo cáo CSV: {OUT_CSV}")
