"""
Chương 5 - Ví dụ 3: Xử lý khung hình video (theo dõi vật thể di chuyển bằng HSV
và ghi log quỹ đạo ra CSV).
Chạy mặc định bằng video mô phỏng ngắn (không yêu cầu webcam);
truyền tham số --webcam để chạy trực tiếp với camera máy tính.
"""
import argparse
import csv
from pathlib import Path
import cv2
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[2]
OUT_DIR = BASE_DIR / "data" / "output_c5"
OUT_DIR.mkdir(parents=True, exist_ok=True)
DEMO_VIDEO = OUT_DIR / "demo_bang_tai.avi"
TRACK_CSV = OUT_DIR / "quy_dao_vat_the.csv"


def tao_video_mo_phong(video_path, num_frames=40, width=480, height=240):
    """Tạo một video ngắn mô phỏng vật thể màu xanh lá di chuyển trên băng tải."""
    fourcc = cv2.VideoWriter_fourcc(*"MJPG")
    writer = cv2.VideoWriter(str(video_path), fourcc, 20.0, (width, height))
    for k in range(num_frames):
        frame = np.full((height, width, 3), (35, 35, 35), dtype=np.uint8)
        cx = int(40 + k * 10)
        cy = int(height / 2 + 40 * np.sin(k * 0.25))
        cv2.circle(frame, (cx, cy), 22, (50, 210, 60), -1)
        writer.write(frame)
    writer.release()


def theo_doi_vat_the_xanh(source, hien_thi=False):
    """Đọc từng khung hình từ video/webcam, bám theo vật thể màu xanh lá và lưu quỹ đạo."""
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        raise RuntimeError(f"Không thể mở nguồn video: {source}")

    quy_dao = []
    frame_id = 0
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame_id += 1
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            mask = cv2.inRange(hsv, (35, 80, 60), (85, 255, 255))
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            if contours:
                cnt_max = max(contours, key=cv2.contourArea)
                if cv2.contourArea(cnt_max) > 200:
                    x, y, w, h = cv2.boundingRect(cnt_max)
                    cx, cy = x + w // 2, y + h // 2
                    quy_dao.append({"frame": frame_id, "cx": cx, "cy": cy})
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

            if hien_thi:
                cv2.imshow("Theo doi vat the (nhan q de thoat)", frame)
                if cv2.waitKey(30) & 0xFF == ord("q"):
                    break
    finally:
        cap.release()
        if hien_thi:
            cv2.destroyAllWindows()

    with open(TRACK_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["frame", "cx", "cy"])
        writer.writeheader()
        writer.writerows(quy_dao)

    print(f"Đã xử lý {frame_id} khung hình, bám được {len(quy_dao)} vị trí vật thể.")
    print(f"Đã lưu quỹ đạo CSV: {TRACK_CSV}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--webcam", action="store_true", help="Mở webcam máy tính thay cho video mô phỏng")
    args = parser.parse_args()

    if args.webcam:
        theo_doi_vat_the_xanh(0, hien_thi=True)
    else:
        tao_video_mo_phong(DEMO_VIDEO)
        theo_doi_vat_the_xanh(str(DEMO_VIDEO), hien_thi=False)
