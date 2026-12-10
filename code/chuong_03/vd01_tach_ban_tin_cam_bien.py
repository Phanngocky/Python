"""
Chương 3 - Ví dụ 1: Đọc tệp log văn bản sensor_log.txt, bóc tách chuỗi bản tin,
lọc lỗi bằng try/except và thống kê điện áp theo từng kênh cảm biến bằng dict.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
LOG_PATH = BASE_DIR / "data" / "sensor_log.txt"

du_lieu_theo_kenh = {}
so_dong_loi = 0

with open(LOG_PATH, "r", encoding="utf-8") as f:
    for so_dong, dong in enumerate(f, start=1):
        sach = dong.strip()
        if not sach or sach.startswith("#"):
            continue
        if not sach.startswith("$DATA,"):
            print(f"[Bỏ qua dòng {so_dong}] Không đúng header: {sach}")
            so_dong_loi += 1
            continue

        truong = sach.split(",")
        try:
            if len(truong) != 6 or truong[5] != "OK":
                raise ValueError(f"Trạng thái không hợp lệ ({truong[-1]})")
            kenh = truong[2]
            u_v = float(truong[3])
            i_a = float(truong[4])
        except ValueError as err:
            print(f"[Lỗi dòng {so_dong}] {err} -> {sach}")
            so_dong_loi += 1
            continue

        # Lưu bản ghi theo từng kênh
        du_lieu_theo_kenh.setdefault(kenh, []).append((u_v, i_a))

print("\n=== THỐNG KÊ THEO KÊNH CẢM BIẾN ===")
for kenh, ds_mau in sorted(du_lieu_theo_kenh.items()):
    ds_u = [m[0] for m in ds_mau]
    ds_i = [m[1] for m in ds_mau]
    u_tb = sum(ds_u) / len(ds_u)
    i_tb = sum(ds_i) / len(ds_i)
    print(f"Kênh {kenh}: {len(ds_mau)} mẫu | U_tb = {u_tb:.2f} V | I_tb = {i_tb:.2f} A")

print(f"Tổng số dòng lỗi/bỏ qua: {so_dong_loi}")
