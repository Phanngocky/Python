"""
Chương 3 - Ví dụ 2: Đọc dữ liệu đo từ CSV, tính công suất, phát hiện bất thường
và xuất tệp kết quả CSV mới cùng báo cáo tổng hợp JSON.
"""
import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
INPUT_CSV = BASE_DIR / "data" / "do_dien_ap.csv"
OUT_DIR = BASE_DIR / "data" / "output_c3"
OUT_DIR.mkdir(parents=True, exist_ok=True)

OUT_CSV = OUT_DIR / "ket_qua_phan_tich.csv"
OUT_JSON = OUT_DIR / "bao_cao_tong_hop.json"

ban_ghi_moi = []
canh_bao = []

with open(INPUT_CSV, "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        u = float(row["voltage_v"])
        i = float(row["current_a"])
        cos_phi = float(row["cos_phi"])
        p_w = round(u * i * cos_phi, 2)

        if u < 209.0:
            trang_thai = "THAP_AP"
            canh_bao.append({"timestamp": row["timestamp"], "loai": trang_thai, "voltage_v": u})
        elif u > 231.0:
            trang_thai = "QUA_AP"
            canh_bao.append({"timestamp": row["timestamp"], "loai": trang_thai, "voltage_v": u})
        else:
            trang_thai = "BINH_THUONG"

        ban_ghi_moi.append({
            "timestamp": row["timestamp"],
            "voltage_v": u,
            "current_a": i,
            "cos_phi": cos_phi,
            "power_w": p_w,
            "status": trang_thai,
        })

# 1. Xuất CSV đã bổ sung cột công suất và trạng thái
with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
    cot = ["timestamp", "voltage_v", "current_a", "cos_phi", "power_w", "status"]
    writer = csv.DictWriter(f, fieldnames=cot)
    writer.writeheader()
    writer.writerows(ban_ghi_moi)

# 2. Xuất báo cáo tổng hợp JSON
ds_u = [r["voltage_v"] for r in ban_ghi_moi]
ds_p = [r["power_w"] for r in ban_ghi_moi]
bao_cao = {
    "tong_so_mau": len(ban_ghi_moi),
    "dien_ap_tb_v": round(sum(ds_u) / len(ds_u), 2),
    "dien_ap_min_v": min(ds_u),
    "dien_ap_max_v": max(ds_u),
    "cong_suat_tb_w": round(sum(ds_p) / len(ds_p), 2),
    "so_mau_canh_bao": len(canh_bao),
    "chi_tiet_canh_bao": canh_bao,
}

with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(bao_cao, f, ensure_ascii=False, indent=2)

print(f"Đã xuất CSV:  {OUT_CSV}")
print(f"Đã xuất JSON: {OUT_JSON}")
print(json.dumps(bao_cao, ensure_ascii=False, indent=2))
