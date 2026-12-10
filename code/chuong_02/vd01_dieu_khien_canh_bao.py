"""
Chương 2 - Ví dụ 1: Giám sát dòng điện động cơ bằng cấu trúc điều kiện,
vòng lặp, continue (bỏ qua mẫu nhiễu) và break (ngắt bảo vệ khẩn cấp).
"""

# Chuỗi mẫu dòng điện đọc từ cảm biến (A); giá trị < 0 biểu thị lỗi cảm biến
mau_dong_dien = [4.2, 4.5, -1.0, 5.1, 6.4, 7.2, -99.0, 8.9, 10.5, 4.8]

NGUONG_CANH_BAO = 7.0   # A
NGUONG_NGAT_BAO_VE = 10.0  # A

so_mau_hop_le = 0
tong_dong = 0.0

print("=== GIÁM SÁT DÒNG ĐIỆN ĐỘNG CƠ ===")
for idx, i_do in enumerate(mau_dong_dien, start=1):
    # Bỏ qua mẫu lỗi cảm biến (giá trị âm)
    if i_do < 0:
        print(f"Mẫu #{idx:02d}: Giá trị {i_do} A không hợp lệ -> Bỏ qua (continue)")
        continue

    so_mau_hop_le += 1
    tong_dong += i_do

    if i_do >= NGUONG_NGAT_BAO_VE:
        print(f"Mẫu #{idx:02d}: I = {i_do:5.2f} A -> QUÁ DÒNG! Ngắt rơ-le bảo vệ (break)")
        break
    elif i_do >= NGUONG_CANH_BAO:
        print(f"Mẫu #{idx:02d}: I = {i_do:5.2f} A -> CẢNH BÁO tải cao")
    else:
        print(f"Mẫu #{idx:02d}: I = {i_do:5.2f} A -> Bình thường")
else:
    print("Hoàn tất toàn bộ chu kỳ đo an toàn (không kích hoạt ngắt bảo vệ).")

if so_mau_hop_le > 0:
    print(f"Dòng trung bình ({so_mau_hop_le} mẫu hợp lệ): {tong_dong / so_mau_hop_le:.2f} A")
