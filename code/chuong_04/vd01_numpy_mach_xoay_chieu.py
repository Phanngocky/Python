"""
Chương 4 - Ví dụ 1: Dùng NumPy giải mạch xoay chiều 2 vòng bằng ma trận số phức
và kiểm chứng kết quả bằng định luật Kirchhoff.
"""
import numpy as np

# Thông số mạch xoay chiều f = 50 Hz
f_hz = 50.0
omega = 2.0 * np.pi * f_hz

R1, R2, R3 = 10.0, 20.0, 15.0  # Ohm
L1 = 0.05                      # 50 mH
C2 = 100e-6                    # 100 uF
E1 = 220.0 + 0.0j              # Nguồn xoay chiều pha 0 độ (V)

# Tổng trở phức từng nhánh
Z1 = R1 + 1j * omega * L1
Z2 = R2 + 1.0 / (1j * omega * C2)
Z3 = complex(R3, 0.0)

# Hệ phương trình dòng điện vòng: Z_mat @ I_vec = E_vec
Z_mat = np.array([
    [Z1 + Z3, -Z3],
    [-Z3,      Z2 + Z3],
], dtype=complex)
E_vec = np.array([E1, 0.0 + 0.0j], dtype=complex)

# Giải hệ phương trình phức
I_vong = np.linalg.solve(Z_mat, E_vec)
I1, I2 = I_vong[0], I_vong[1]
I3 = I1 - I2  # Dòng qua nhánh chung Z3

print("=== KẾT QUẢ GIẢI MẠCH XOAY CHIỀU 2 VÒNG ===")
for ten, dong in [("I1 (vòng 1)", I1), ("I2 (vòng 2)", I2), ("I3 (nhánh chung)", I3)]:
    print(f"{ten:<18}: {abs(dong):6.3f} A ∠ {np.degrees(np.angle(dong)):+7.2f}°  | {dong.real:+.3f}{dong.imag:+.3f}j A")

# Kiểm chứng lại bằng phép nhân ma trận @
kiem_tra = np.allclose(Z_mat @ I_vong, E_vec)
print(f"\nKiểm chứng Z_mat @ I_vong == E_vec: {kiem_tra}")
