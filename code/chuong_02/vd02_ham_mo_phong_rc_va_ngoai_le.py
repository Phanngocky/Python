"""
Chương 2 - Ví dụ 2: Xây dựng hàm mô phỏng nạp tụ mạch RC có nhiễu đo
và kiểm soát ngoại lệ bằng try / except.
"""
import math
import random


def dien_ap_tu_rc(t_sec, e_volt=5.0, r_ohm=10e3, c_farad=100e-6):
    """Tính điện áp lý thuyết trên tụ điện mạch RC tại thời điểm t_sec."""
    if r_ohm <= 0 or c_farad <= 0:
        raise ValueError("Giá trị R và C phải lớn hơn 0.")
    if t_sec < 0:
        raise ValueError("Thời gian t không được âm.")
    tau = r_ohm * c_farad
    return e_volt * (1.0 - math.exp(-t_sec / tau))


def mo_phong_do_rc(e_volt, r_ohm, c_farad, so_mau=10, dt=0.5, nhieu_std=0.05):
    """Mô phỏng phép đo điện áp tụ có cộng nhiễu Gaussian."""
    random.seed(42)  # Cố định seed để kết quả lặp lại được khi giảng dạy
    print(f"{'t (s)':>6} | {'Uc lý thuyết (V)':>16} | {'Uc đo được (V)':>14} | {'Sai số (mV)':>11}")
    print("-" * 58)
    for k in range(so_mau + 1):
        t = k * dt
        u_ly_thuyet = dien_ap_tu_rc(t, e_volt, r_ohm, c_farad)
        nhieu = random.gauss(0.0, nhieu_std)
        u_do = u_ly_thuyet + nhieu
        sai_so_mv = (u_do - u_ly_thuyet) * 1000.0
        print(f"{t:6.2f} | {u_ly_thuyet:16.4f} | {u_do:14.4f} | {sai_so_mv:+11.2f}")


if __name__ == "__main__":
    try:
        mo_phong_do_rc(e_volt=12.0, r_ohm=10e3, c_farad=100e-6, so_mau=8, dt=0.5)
        # Thử gọi với tham số sai để kiểm tra cơ chế bắt ngoại lệ
        print("\nKiểm thử ngoại lệ với R = -100 Ohm:")
        dien_ap_tu_rc(1.0, r_ohm=-100.0)
    except ValueError as err:
        print(f"Đã bắt được ngoại lệ hợp lệ: {err}")
