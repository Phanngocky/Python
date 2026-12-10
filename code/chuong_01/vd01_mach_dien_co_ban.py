"""
Chương 1 - Ví dụ 1: Tính toán mạch điện trở cơ bản và định dạng xuất f-string.
"""

# Thông số mẫu (sinh viên có thể đổi sang input() để nhập từ bàn phím)
u_nguon = 24.0   # Điện áp nguồn (V)
r1_ohm = 120.0   # Điện trở R1 (Ohm)
r2_ohm = 240.0   # Điện trở R2 (Ohm)

# Mắc nối tiếp
r_noi_tiep = r1_ohm + r2_ohm
i_noi_tiep = u_nguon / r_noi_tiep
p_noi_tiep = u_nguon * i_noi_tiep

# Mắc song song
r_song_song = (r1_ohm * r2_ohm) / (r1_ohm + r2_ohm)
i_song_song = u_nguon / r_song_song
p_song_song = u_nguon * i_song_song

print("=" * 52)
print(f"THÔNG SỐ NGUỒN: U = {u_nguon:.1f} V | R1 = {r1_ohm:.1f} Ω | R2 = {r2_ohm:.1f} Ω")
print("=" * 52)
print(f"{'Cách mắc':<15} | {'R_td (Ω)':>10} | {'I (mA)':>10} | {'P (W)':>8}")
print("-" * 52)
print(f"{'Nối tiếp':<15} | {r_noi_tiep:>10.2f} | {i_noi_tiep * 1000:>10.2f} | {p_noi_tiep:>8.3f}")
print(f"{'Song song':<15} | {r_song_song:>10.2f} | {i_song_song * 1000:>10.2f} | {p_song_song:>8.3f}")
