"""
Chương 5 - Công cụ tạo ảnh mẫu: Tạo ảnh băng tải công nghiệp chứa nhiều
linh kiện (hình tròn, hình chữ nhật) khác màu sắc & kích thước kèm nhiễu nhẹ.
"""
from pathlib import Path
import numpy as np
import cv2

OUT_PATH = Path(__file__).resolve().parents[2] / "data" / "ban_mach_linh_kien.png"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def tao_anh_mau(out_path=OUT_PATH):
    """Tạo ảnh 640x420 nền băng tải tối có các linh kiện màu đỏ, xanh lá, xanh dương."""
    rng = np.random.default_rng(42)

    # Nền băng tải màu xám tối (BGR)
    img = np.full((420, 640, 3), (38, 40, 42), dtype=np.uint8)

    # Vẽ các linh kiện màu xanh lá (BGR: 50, 195, 60)
    cv2.rectangle(img, (55, 60), (155, 130), (50, 195, 60), -1)
    cv2.circle(img, (265, 105), 38, (45, 200, 65), -1)

    # Vẽ các linh kiện màu đỏ (BGR: 45, 45, 215)
    cv2.rectangle(img, (375, 55), (495, 145), (45, 45, 215), -1)
    cv2.circle(img, (555, 240), 30, (40, 50, 220), -1)

    # Vẽ các linh kiện màu xanh dương (BGR: 215, 110, 40)
    cv2.rectangle(img, (80, 235), (200, 330), (215, 110, 40), -1)
    cv2.circle(img, (350, 290), 48, (220, 120, 45), -1)

    # Một linh kiện kích thước nhỏ (mô phỏng dị vật/linh kiện lỗi nhỏ)
    cv2.rectangle(img, (520, 340), (555, 368), (50, 195, 60), -1)

    # Cộng nhiễu Gaussian nhẹ giống ảnh camera thực tế
    noise = rng.normal(0, 6.0, img.shape)
    img_noisy = np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)

    cv2.imwrite(str(out_path), img_noisy)
    print(f"Đã tạo ảnh mẫu: {out_path} ({img_noisy.shape[1]}x{img_noisy.shape[0]})")
    return out_path


if __name__ == "__main__":
    tao_anh_mau()
