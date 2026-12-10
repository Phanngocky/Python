"""
Chương 1 - Ví dụ 2: Ứng dụng kiểu số phức (complex) phân tích mạch RLC nối tiếp.
"""
import cmath
import math

# Thông số mạch RLC nối tiếp
u_rms = 220.0     # Điện áp hiệu dụng nguồn (V)
f_hz = 50.0       # Tần số lưới điện (Hz)
r_ohm = 60.0      # Điện trở (Ohm)
l_henry = 0.25    # Độ tự cảm L = 250 mH = 0.25 H
c_farad = 40e-6   # Điện dung C = 40 uF

omega = 2.0 * math.pi * f_hz

# Biểu diễn tổng trở phức của từng phần tử
z_r = complex(r_ohm, 0.0)
z_l = 1j * omega * l_henry
z_c = 1.0 / (1j * omega * c_farad)

# Tổng trở phức tương đương và dòng điện phức
z_tong = z_r + z_l + z_c
i_phuc = u_rms / z_tong

# Độ lớn và góc pha
z_mag = abs(z_tong)
phi_rad = cmath.phase(z_tong)
phi_deg = math.degrees(phi_rad)
i_rms = abs(i_phuc)

# Công suất phức S_phuc = U * conj(I) = P + jQ
s_phuc = u_rms * i_phuc.conjugate()
p_watt = s_phuc.real
q_var = s_phuc.imag
s_va = abs(s_phuc)
cos_phi = math.cos(phi_rad)
f_cong_huong = 1.0 / (2.0 * math.pi * math.sqrt(l_henry * c_farad))

print("=== PHÂN TÍCH MẠCH RLC NỐI TIẾP ===")
print(f"Tổng trở phức Z     = {z_tong.real:.2f} + ({z_tong.imag:.2f})j Ω")
print(f"Mô-đun |Z|          = {z_mag:.2f} Ω")
print(f"Góc lệch pha phi    = {phi_deg:.2f}° (cos(phi) = {cos_phi:.4f})")
print(f"Dòng hiệu dụng I    = {i_rms:.3f} A")
print(f"Công suất tác dụng P= {p_watt:.2f} W")
print(f"Công suất phản kháng= {q_var:.2f} VAr")
print(f"Công suất biểu kiến = {s_va:.2f} VA")
print(f"Tần số cộng hưởng f0= {f_cong_huong:.2f} Hz")
