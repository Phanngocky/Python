"""
Sinh 3 bộ slide PowerPoint (.pptx) cho Chương 1, Chương 2 và Chương 3
của Giáo trình Kỹ thuật lập trình với Python.
"""
from pathlib import Path
from slide_theme import (
    add_cards_slide,
    add_cover_slide,
    add_table_slide,
    add_two_col_code_slide,
    new_deck,
    save_deck,
)

SLIDES_DIR = Path(__file__).resolve().parent


def build_chuong_1():
    prs = new_deck("Chương 1: Tổng quan & Môi trường")

    add_cover_slide(
        prs,
        chapter_tag="CHƯƠNG 1",
        title="Tổng quan & Môi trường phát triển Python",
        subtitle="Cài đặt, quản lý gói (venv/pip), kiểu dữ liệu chuẩn, số phức mạch RLC và nhập/xuất",
        meta_items=[
            "Thời lượng: 4 giờ Lý thuyết + 3 giờ Thực hành (Tuần 1–2)",
            "Đối tượng: Sinh viên Kỹ thuật Điện – Điện tử / Tự động hóa",
            "Thực hành kèm theo: Lab 1 (Thiết lập môi trường & Tính toán mạch điện)",
        ],
    )

    add_cards_slide(
        prs,
        "Mục tiêu học tập & Nội dung Chương 1",
        [
            {
                "heading": "Mục tiêu cần đạt (CLOs)",
                "bullets": [
                    "Hiểu vai trò của Python trong tính toán mạch điện, tín hiệu và thị giác máy tính.",
                    "Cài đặt Python, lựa chọn IDE, tạo môi trường ảo venv và quản lý gói pip.",
                    "Sử dụng chính xác biến, 5 kiểu dữ liệu chuẩn (đặc biệt số phức complex) và toán tử.",
                    "Nhập/xuất dữ liệu chuẩn với f-string và nhận diện 3 loại lỗi cơ bản.",
                ],
            },
            {
                "heading": "Nội dung chính (4h LT + 3h TH)",
                "bullets": [
                    ("1.1.", "Tổng quan Python, IDE và quản lý gói (pip, venv)."),
                    ("1.2.", "Biến, ghi chú lệnh và các kiểu dữ liệu cơ bản."),
                    ("1.3.", "Toán tử số học, so sánh, logic và thứ tự ưu tiên."),
                    ("1.4.", "Nhập/xuất dữ liệu chuẩn và các loại lỗi thường gặp."),
                    ("Lab 1.", "Cầu phân áp, cảm biến ADC–LM35 và mạch RLC số phức."),
                ],
            },
        ],
    )

    add_cards_slide(
        prs,
        "1.1. Vì sao kỹ sư nên học Python?",
        [
            {
                "heading": "Ngôn ngữ thân thiện & nhanh triển khai",
                "bullets": [
                    "Cú pháp ngắn gọn, gần với ký hiệu toán học kỹ thuật.",
                    "Mã nguồn mở, miễn phí hoàn toàn (khác phần mềm bản quyền).",
                    "Đa nền tảng: chạy thống nhất trên Windows, Linux, Raspberry Pi, Jetson.",
                ],
            },
            {
                "heading": "Hệ sinh thái thư viện kỹ thuật mạnh",
                "bullets": [
                    ("NumPy / SciPy:", "Ma trận, số phức, giải mạch, FFT, lọc tín hiệu."),
                    ("Matplotlib:", "Vẽ dạng sóng, phổ tần, đáp ứng quá độ chuẩn báo cáo."),
                    ("OpenCV:", "Thị giác máy tính công nghiệp (đếm, đo, kiểm tra linh kiện)."),
                    ("pyserial:", "Giao tiếp trực tiếp vi điều khiển Arduino / STM32 / ESP32."),
                ],
            },
        ],
        note="Mục tiêu học phần không chỉ là viết cú pháp mà là dùng Python giải quyết bài toán kỹ thuật thực tế.",
    )

    add_table_slide(
        prs,
        "1.1. Cài đặt Python & So sánh các công cụ lập trình (IDE)",
        headers=["Công cụ / IDE", "Ưu điểm nổi bật", "Phù hợp sử dụng khi nào?"],
        rows=[
            ["VS Code", "Nhẹ, mạnh, hỗ trợ tốt Python, Jupyter, Git và debug.", "Khuyến nghị dùng xuyên suốt học phần & đồ án."],
            ["Jupyter / Colab", "Chạy mã theo từng ô (cell), hiển thị ngay đồ thị và ảnh.", "Rất trực quan cho Chương 4 (Plot/FFT) & Chương 5 (Ảnh)."],
            ["Thonny", "Cực nhẹ, cài sẵn Python, xem giá trị biến từng bước.", "Người mới bắt đầu hoặc nạp MicroPython cho ESP32/Pico."],
            ["PyCharm", "IDE chuyên sâu cho Python, quản lý dự án lớn tốt.", "Dự án phần mềm nhiều tệp, nhiều module."],
        ],
        col_widths=[2.4, 5.2, 4.63],
        note="Khi cài Python 3.10+ trên Windows từ python.org, BẮT BUỘC tích chọn 'Add python.exe to PATH'.",
    )

    add_two_col_code_slide(
        prs,
        "1.1. Quản lý môi trường ảo (venv) và gói thư viện (pip)",
        left_heading="Tại sao cần môi trường ảo?",
        bullets=[
            ("Cô lập thư viện:", "Mỗi dự án giữ bộ phiên bản gói riêng, không xung đột lẫn nhau."),
            ("Dễ chia sẻ:", "Xuất danh sách gói ra requirements.txt để chạy lại trên máy khác."),
            ("Lệnh kiểm tra:", "Luôn xác nhận python --version và pip --version trước khi cài."),
            ("Lưu ý PowerShell:", "Nếu bị chặn script, chạy Set-ExecutionPolicy RemoteSigned cho CurrentUser."),
        ],
        code_title="PowerShell — Khởi tạo môi trường chuẩn",
        code_text="""# 1. Tạo môi trường ảo tên .venv
python -m venv .venv

# 2. Kích hoạt trên Windows PowerShell
.\\.venv\\Scripts\\Activate.ps1

# 3. Cài đặt thư viện cho học phần
pip install numpy matplotlib scipy opencv-python

# 4. Xuất và cài lại danh sách gói
pip freeze > requirements.txt
pip install -r requirements.txt

# 5. Thoát môi trường ảo khi xong
deactivate""",
        code_font_size=12,
    )

    add_table_slide(
        prs,
        "1.2. Biến và 5 kiểu dữ liệu chuẩn trong Python",
        headers=["Kiểu dữ liệu", "Tên kiểu", "Ví dụ", "Ứng dụng kỹ thuật tiêu biểu"],
        rows=[
            ["Số nguyên", "int", "50, -12, 4095", "Giá trị ADC 12-bit, số mẫu, chỉ số vòng lặp"],
            ["Số thực", "float", "220.5, 47e-6", "Điện áp, dòng điện, điện dung (47 µF = 47e-6 F)"],
            ["Số phức", "complex", "60 - 1.04j", "Tổng trở phức Z = R + jX, biên độ & pha tín hiệu"],
            ["Luận lý", "bool", "True, False", "Trạng thái rơ-le, cờ báo quá dòng / quá nhiệt"],
            ["Chuỗi ký tự", "str", "'CH1', \"24.5 C\"", "Tên thiết bị, bản tin cảm biến, đường dẫn tệp"],
        ],
        col_widths=[2.1, 1.4, 2.3, 6.43],
        note="Đặt tên biến theo kiểu snake_case kèm đơn vị (r_ohm, c_farad, u_rms) để tránh nhầm đơn vị đo.",
    )

    add_two_col_code_slide(
        prs,
        "1.2. Ứng dụng kiểu số phức (complex) phân tích mạch RLC",
        left_heading="Biểu diễn mạch xoay chiều",
        bullets=[
            "Python dùng ký hiệu j cho đơn vị ảo, trùng quy ước Kỹ thuật điện.",
            ("Cảm kháng:", "Z_L = 1j * omega * L."),
            ("Dung kháng:", "Z_C = 1 / (1j * omega * C)."),
            ("Thuộc tính sẵn có:", "Z.real, Z.imag, abs(Z), Z.conjugate()."),
            ("Góc pha:", "Dùng cmath.phase(Z) trả về radian."),
        ],
        code_title="code/chuong_01/vd02_mach_rlc_so_phuc.py",
        code_text="""import cmath, math

u_rms, f_hz = 220.0, 50.0
r_ohm, l_h, c_f = 60.0, 0.25, 40e-6
omega = 2.0 * math.pi * f_hz

z_tong = complex(r_ohm, 0) + 1j*omega*l_h + 1/(1j*omega*c_f)
i_phuc = u_rms / z_tong
s_phuc = u_rms * i_phuc.conjugate()  # P + jQ

print(f"|Z| = {abs(z_tong):.2f} Ω, I = {abs(i_phuc):.3f} A")
print(f"phi = {math.degrees(cmath.phase(z_tong)):.2f}°")
print(f"P = {s_phuc.real:.2f} W, Q = {s_phuc.imag:.2f} VAr")""",
        code_font_size=11.5,
        note="Kết quả chạy mẫu: |Z| = 60.01 Ω, I = 3.666 A, phi = -0.99°, P = 806.43 W, f0 = 50.33 Hz.",
    )

    add_table_slide(
        prs,
        "1.3. Các toán tử thường dùng & Thứ tự ưu tiên",
        headers=["Nhóm toán tử", "Ký hiệu", "Ví dụ", "Lưu ý kỹ thuật"],
        rows=[
            ["Số học cơ bản", "+, -, *, /", "7 / 2 -> 3.5", "Phép chia / luôn trả về float."],
            ["Chia nguyên & dư", "//, %", "7 // 2 -> 3; 7 % 2 -> 1", "Hữu ích khi chia nhóm hoặc kiểm tra chẵn/lẻ."],
            ["Lũy thừa", "**", "2 ** 12 -> 4096", "Ưu tiên cao hơn *, /, +, -."],
            ["Gán kết hợp", "+=, -=, *=, /=", "tong += p_watt", "Viết gọn phép cộng dồn năng lượng / mẫu đo."],
            ["So sánh & Logic", "==, !=, <, <=, and, or, not", "198 <= u <= 242", "Hỗ trợ so sánh chuỗi liên tiếp như toán học."],
        ],
        col_widths=[2.4, 2.5, 3.0, 4.33],
        note="Luôn dùng ngoặc đơn () trong công thức kỹ thuật: viết (R1 * R2) / (R1 + R2) thay vì R1 * R2 / R1 + R2.",
    )

    add_two_col_code_slide(
        prs,
        "1.4. Nhập/xuất chuẩn (input, f-string) & Các loại lỗi",
        left_heading="Nhập/xuất & 3 nhóm lỗi chính",
        bullets=[
            ("input():", "Luôn trả về str — phải ép kiểu float() / int() trước khi tính."),
            ("f-string:", "Định dạng số thập phân (.3f), căn lề (>10.2f), khoa học (.2e)."),
            ("SyntaxError:", "Lỗi cú pháp / thụt lề — xảy ra trước khi chạy."),
            ("RuntimeError:", "ZeroDivisionError, ValueError, TypeError, NameError."),
            ("Logic Error:", "Chạy xong nhưng kết quả sai do nhầm công thức hoặc đơn vị."),
        ],
        code_title="Định dạng bảng kết quả bằng f-string",
        code_text="""u = float(input("Nhập điện áp U (V): "))
r = float(input("Nhập điện trở R (Ohm): "))
i = u / r
p = u * i

print(f"Dòng điện I  = {i:.3f} A ({i*1000:.1f} mA)")
print(f"Công suất P  = {p:8.2f} W")
print(f"Điện dung C  = {47e-6:.2e} F")
print(f"Hiệu suất    = {0.885:.1%}")

# Cẩn thận lỗi thường gặp:
# "220" + 5       -> TypeError
# float("220V")   -> ValueError
# u / 0           -> ZeroDivisionError""",
        code_font_size=12,
    )

    add_cards_slide(
        prs,
        "Hướng dẫn Thực hành — LAB 1 (3 giờ)",
        [
            {
                "heading": "Phần 1: Môi trường & Tính toán cơ bản",
                "bullets": [
                    ("Bài 1.1 (30p):", "Tạo môi trường ảo .venv trên VS Code, cài numpy và xuất requirements.txt."),
                    ("Bài 1.2 (45p):", "Tính mạch cầu phân áp V_out, dòng I (A & mA) và công suất tỏa nhiệt P1, P2."),
                    ("Bài 1.3 (45p):", "Chuyển đổi giá trị ADC 12-bit (0..4095, Vref=3.3V) sang điện áp và nhiệt độ cảm biến LM35 (°C, K, °F)."),
                ],
            },
            {
                "heading": "Phần 2: Phân tích mạch RLC số phức",
                "bullets": [
                    ("Bài 1.4 (60p):", "Nhập U, f, R (Ω), L (mH), C (µF) và đổi sang đơn vị chuẩn SI."),
                    "Tính tổng trở phức Z, dòng điện phức I và điện áp rơi U_R, U_L, U_C.",
                    "Tính công suất tác dụng P (W), phản kháng Q (VAr), biểu kiến S (VA) và tần số cộng hưởng f0.",
                    ("Yêu cầu nộp:", "Tệp .py chạy sạch, định dạng kết quả bảng rõ ràng kèm đơn vị."),
                ],
            },
        ],
    )

    save_deck(prs, SLIDES_DIR / "Chuong_01_Tong_quan_Moi_truong.pptx")


def build_chuong_2():
    prs = new_deck("Chương 2: Điều khiển, Hàm & Ngoại lệ")

    add_cover_slide(
        prs,
        chapter_tag="CHƯƠNG 2",
        title="Cấu trúc điều khiển, Hàm và Xử lý ngoại lệ",
        subtitle="Rẽ nhánh bảo vệ, vòng lặp mô phỏng mạch RC, thiết kế hàm kỹ thuật và try/except",
        meta_items=[
            "Thời lượng: 6 giờ Lý thuyết + 6 giờ Thực hành (Tuần 3–5)",
            "Nội dung trọng tâm: if/elif/else, for/while, def/lambda, try/except",
            "Thực hành kèm theo: Lab 2 (Điều khiển & Vòng lặp) và Lab 3 (Hàm & PID)",
        ],
    )

    add_cards_slide(
        prs,
        "Mục tiêu học tập & Lộ trình Chương 2",
        [
            {
                "heading": "Mục tiêu cần đạt",
                "bullets": [
                    "Viết điều kiện logic chính xác, biết xử lý sai số khi so sánh số thực float.",
                    "Dùng for, while, break, continue cho mô phỏng rời rạc & quét tham số linh kiện.",
                    "Đóng gói bài toán kỹ thuật thành hàm tái sử dụng kèm Docstring và tham số mặc định.",
                    "Dùng try/except/finally để chương trình không bị dừng đột ngột khi dữ liệu lỗi.",
                ],
            },
            {
                "heading": "Phân bổ 3 tuần học",
                "bullets": [
                    ("2.1.", "Cấu trúc rẽ nhánh if/elif/else, pass, toán tử 3 ngôi, so sánh float."),
                    ("2.2.", "Vòng lặp for/while, break, continue, vòng lặp lồng nhau."),
                    ("2.3.", "Hàm (def), phạm vi biến, lambda, đệ quy & module chuẩn."),
                    ("2.4.", "Xử lý ngoại lệ try / except / else / finally và raise."),
                    ("Lab 2–3.", "Bảo vệ lưới điện, nạp tụ RC, quét E12 và mô phỏng PID rời rạc."),
                ],
            },
        ],
    )

    add_two_col_code_slide(
        prs,
        "2.1. Cấu trúc rẽ nhánh if / elif / else",
        left_heading="Quy tắc & ứng dụng giám sát",
        bullets=[
            "Python dùng thụt lề 4 dấu cách sau dấu : để phân định khối lệnh.",
            "Kiểm tra điều kiện từ trên xuống, chỉ thực thi nhánh đầu tiên đúng.",
            ("pass:", "Lệnh giữ chỗ cho nhánh chưa cài đặt."),
            ("Toán tử 3 ngôi:", "x = val1 if cond else val2 viết gọn phép gán có điều kiện."),
        ],
        code_title="Giám sát nhiệt độ cuộn dây động cơ",
        code_text="""nhiet_do = 78.5  # Độ C

if nhiet_do >= 90.0:
    print("NGUY HIỂM: Ngắt nguồn khẩn cấp!")
elif nhiet_do >= 75.0:
    print("CẢNH BÁO: Bật quạt mức tối đa.")
elif nhiet_do >= 55.0:
    print("THÔNG BÁO: Bật quạt mức trung bình.")
else:
    print("BÌNH THƯỜNG: Vận hành ổn định.")

# Toán tử 3 ngôi
quat = "ON" if nhiet_do >= 60.0 else "OFF"
print("Trạng thái quạt:", quat)""",
        code_font_size=12,
    )

    add_two_col_code_slide(
        prs,
        "2.1. Lưu ý quan trọng khi so sánh số thực (float)",
        left_heading="Tại sao 0.1 + 0.2 != 0.3?",
        bullets=[
            "Máy tính biểu diễn số thực theo chuẩn nhị phân IEEE 754 nên nhiều số thập phân bị làm tròn vô hạn.",
            "So sánh trực tiếp == giữa hai kết quả tính toán float rất dễ sai logic.",
            ("Cách chuẩn 1:", "Dùng math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)."),
            ("Cách chuẩn 2:", "Kiểm tra abs(a - b) < eps với ngưỡng dung sai phù hợp."),
        ],
        code_title="So sánh số thực an toàn trong kỹ thuật",
        code_text="""import math

a = 0.1 + 0.2
b = 0.3

print("Giá trị a:", repr(a))        # 0.30000000000000004
print("a == b   :", a == b)         # False !

# Cách so sánh đúng
print("isclose  :", math.isclose(a, b))          # True
print("|a-b|<eps:", abs(a - b) < 1e-9)           # True

# Ví dụ kiểm tra cộng hưởng mạch RLC (X_L ≈ X_C)
x_l, x_c = 31.4159, 31.4160
cong_huong = math.isclose(x_l, x_c, rel_tol=1e-3)
print("Cộng hưởng:", cong_huong)""",
        code_font_size=12,
        note="Không bao giờ dùng == để kiểm tra hai biến float đã qua phép tính số học.",
    )

    add_two_col_code_slide(
        prs,
        "2.2. Vòng lặp for & while trong mô phỏng mạch RC",
        left_heading="Khi nào dùng for hay while?",
        bullets=[
            ("for + range():", "Dùng khi biết trước số bước lặp (ví dụ mô phỏng 0..5 s theo bước dt)."),
            ("while:", "Dùng khi lặp đến khi thỏa điều kiện hội tụ (ví dụ đạt 99% điện áp nguồn) hoặc kiểm tra nhập hợp lệ."),
            "Chú ý luôn cập nhật biến điều kiện trong while để tránh vòng lặp vô hạn.",
        ],
        code_title="Mô phỏng nạp tụ mạch RC: Uc(t) = E(1 - exp(-t/tau))",
        code_text="""import math

E, tau = 12.0, 0.5  # Nguồn 12V, tau = R*C = 0.5s

# 1) Dùng for in bảng điện áp từ 0 đến 2.0s
for k in range(0, 11):
    t = k * 0.2
    u_c = E * (1.0 - math.exp(-t / tau))
    print(f"t={t:4.1f}s -> Uc={u_c:6.3f} V")

# 2) Dùng while tìm thời điểm đạt 99% E
t, dt, u_c = 0.0, 0.01, 0.0
while u_c < 0.99 * E:
    t += dt
    u_c = E * (1.0 - math.exp(-t / tau))
print(f"Đạt 99% E sau t = {t:.2f} s")""",
        code_font_size=11.5,
    )

    add_two_col_code_slide(
        prs,
        "2.2. Điều khiển lặp: break, continue & vòng lặp lồng nhau",
        left_heading="Kiểm soát luồng lặp",
        bullets=[
            ("continue:", "Bỏ qua phần còn lại của lượt hiện tại (lọc bỏ mẫu cảm biến âm/nhiễu)."),
            ("break:", "Thoát ngay khỏi vòng lặp (ngắt bảo vệ khi phát hiện quá dòng)."),
            ("for/else:", "Khối else chỉ chạy khi vòng lặp hoàn tất mà không gặp break."),
            ("Lặp lồng nhau:", "Quét tổ hợp 2 tham số (cặp điện trở R1–R2 chuẩn E12)."),
        ],
        code_title="code/chuong_02/vd01_dieu_khien_canh_bao.py",
        code_text="""mau_dong = [4.2, -1.0, 6.4, 7.2, 10.5, 4.8]

for idx, i_do in enumerate(mau_dong, start=1):
    if i_do < 0:
        print(f"Mẫu #{idx}: lỗi cảm biến -> bỏ qua")
        continue
    if i_do >= 10.0:
        print(f"Mẫu #{idx}: I={i_do}A -> NGẮT RƠ-LE!")
        break
    elif i_do >= 7.0:
        print(f"Mẫu #{idx}: I={i_do}A -> Cảnh báo cao")
    else:
        print(f"Mẫu #{idx}: I={i_do}A -> Bình thường")
else:
    print("Chu kỳ đo kết thúc an toàn.")""",
        code_font_size=12,
    )

    add_two_col_code_slide(
        prs,
        "2.3. Xây dựng hàm (def), Docstring & Tham số mặc định",
        left_heading="Nguyên tắc viết hàm chuẩn",
        bullets=[
            "Mỗi hàm đảm nhận một nhiệm vụ rõ ràng, nhận dữ liệu qua tham số và trả kết quả bằng return.",
            ("Tham số mặc định:", "Đặt sau tham số bắt buộc (ví dụ f_hz=50.0)."),
            ("Trả nhiều giá trị:", "return p_w, q_var, s_va rồi giải nén p, q, s = ..."),
            ("Docstring:", "Mô tả rõ mục đích, tham số, đơn vị đo và giá trị trả về."),
        ],
        code_title="Hàm tính tổng trở phức và công suất mạch RLC",
        code_text="""import math

def tong_tro_rlc(r_ohm, l_h, c_f, f_hz=50.0):
    \"\"\"Trả về tổng trở phức Z (Ohm) của mạch RLC nối tiếp.\"\"\"
    w = 2.0 * math.pi * f_hz
    return complex(r_ohm, 0) + 1j*w*l_h + 1/(1j*w*c_f)

def cong_suat_ac(u_rms, z_phuc):
    \"\"\"Trả về bộ (P_watt, Q_var, S_va).\"\"\"
    i_phuc = u_rms / z_phuc
    s_phuc = u_rms * i_phuc.conjugate()
    return s_phuc.real, s_phuc.imag, abs(s_phuc)

z = tong_tro_rlc(60, 0.25, 40e-6)  # dùng f_hz mặc định 50 Hz
P, Q, S = cong_suat_ac(220.0, z)
print(f"P={P:.1f} W, Q={Q:.1f} VAr, S={S:.1f} VA")""",
        code_font_size=11.5,
    )

    add_cards_slide(
        prs,
        "2.3. Phạm vi biến, Lambda, Đệ quy & Thư viện chuẩn",
        [
            {
                "heading": "Phạm vi biến & Lambda",
                "bullets": [
                    ("Local vs Global:", "Biến trong hàm là cục bộ; hạn chế sửa biến global, ưu tiên truyền tham số và return."),
                    ("Lambda:", "Hàm ẩn danh 1 dòng: c_to_k = lambda tc: tc + 273.15."),
                    ("Đệ quy:", "Hàm tự gọi lại chính nó và bắt buộc có điều kiện dừng (base case)."),
                ],
            },
            {
                "heading": "Module chuẩn hữu ích cho kỹ sư",
                "bullets": [
                    ("math:", "sin, cos, sqrt, exp, log10, radians, degrees, isclose."),
                    ("cmath:", "phase, polar, rect cho đại lượng phức xoay chiều."),
                    ("time:", "perf_counter() đo thời gian thực thi, sleep() tạo trễ."),
                    ("random:", "uniform(), gauss(0, sigma) mô phỏng nhiễu đo lường."),
                ],
            },
        ],
    )

    add_two_col_code_slide(
        prs,
        "2.4. Xử lý ngoại lệ (try / except / else / finally)",
        left_heading="Bảo vệ chương trình trước dữ liệu lỗi",
        bullets=[
            ("try:", "Chứa đoạn mã có thể phát sinh lỗi khi chạy."),
            ("except:", "Bắt đúng loại lỗi (ValueError, ZeroDivisionError, FileNotFoundError)."),
            ("raise:", "Chủ động phát lỗi khi vi phạm điều kiện vật lý (như R <= 0)."),
            ("else / finally:", "else chạy khi không lỗi; finally luôn chạy để đóng tệp/cổng COM."),
        ],
        code_title="Hàm nhập điện trở an toàn & kiểm tra điều kiện",
        code_text="""def tinh_dong_dien(u_volt, r_ohm):
    if r_ohm <= 0:
        raise ValueError("Điện trở R phải lớn hơn 0!")
    return u_volt / r_ohm

try:
    u = float(input("Nhập U (V): "))
    r = float(input("Nhập R (Ohm): "))
    i = tinh_dong_dien(u, r)
except ValueError as err:
    print(f"Lỗi dữ liệu: {err}")
except ZeroDivisionError:
    print("Lỗi: Không thể chia cho 0!")
else:
    print(f"Dòng điện đo được: I = {i:.3f} A")
finally:
    print("Kết thúc chu kỳ đo.")""",
        code_font_size=12,
    )

    add_cards_slide(
        prs,
        "Hướng dẫn Thực hành — LAB 2 & LAB 3 (6 giờ)",
        [
            {
                "heading": "LAB 2 (3 giờ): Điều khiển & Vòng lặp",
                "bullets": [
                    ("Bài 2.1:", "Phân loại chất lượng điện áp lưới (Bình thường / Cảnh báo / Ngắt rơ-le) theo U và f."),
                    ("Bài 2.2:", "Mô phỏng nạp/xả tụ RC bằng for và tìm thời điểm đạt 95% E bằng while."),
                    ("Bài 2.3:", "Vòng lặp lồng nhau quét dãy điện trở chuẩn E12 tìm cặp ghép song song sai số nhỏ nhất."),
                ],
            },
            {
                "heading": "LAB 3 (3 giờ): Hàm, Module & Ngoại lệ",
                "bullets": [
                    ("Bài 3.1:", "Viết hàm nhập số thực dương an toàn lặp vô hạn với try/except ValueError."),
                    ("Bài 3.2:", "Tách thư viện mach_dien.py (4 hàm RLC + raise ValueError) và gọi từ main_lab3.py."),
                    ("Bài 3.3:", "Mô phỏng bộ điều khiển PID rời rạc 50 bước điều khiển nhiệt độ lò (25°C → 100°C)."),
                ],
            },
        ],
    )

    save_deck(prs, SLIDES_DIR / "Chuong_02_Dieu_khien_Ham_Ngoai_le.pptx")


def build_chuong_3():
    prs = new_deck("Chương 3: Chuỗi, CTDL & Xử lý tệp")

    add_cover_slide(
        prs,
        chapter_tag="CHƯƠNG 3",
        title="Chuỗi, Cấu trúc dữ liệu và Xử lý tệp",
        subtitle="Bóc tách bản tin cảm biến, list/tuple/dict/set và đọc/ghi log đo đạc (.txt, .csv, .json)",
        meta_items=[
            "Thời lượng: 6 giờ Lý thuyết + 6 giờ Thực hành (Tuần 6–8)",
            "Dữ liệu thực hành: data/sensor_log.txt và data/do_dien_ap.csv",
            "Thực hành kèm theo: Lab 4 (Chuỗi & CTDL) và Lab 5 (Xử lý tệp đo đạc)",
        ],
    )

    add_cards_slide(
        prs,
        "Mục tiêu học tập & Nội dung Chương 3",
        [
            {
                "heading": "Mục tiêu cần đạt",
                "bullets": [
                    "Xử lý thành thạo chuỗi (str) để bóc tách bản tin UART/cảm biến và làm sạch dữ liệu.",
                    "Lựa chọn đúng list, tuple, dict, set và viết gọn bằng list comprehension.",
                    "Đọc, ghi, lọc lỗi và lưu trữ nhật ký đo đạc với tệp .txt, .csv, .json.",
                    "Quản lý đường dẫn và duyệt nhiều tệp tự động bằng thư viện chuẩn pathlib.",
                ],
            },
            {
                "heading": "Nội dung chính (6h LT + 6h TH)",
                "bullets": [
                    ("3.1.", "Chuỗi ký tự: indexing, slicing và các phương thức xử lý chuỗi."),
                    ("3.2.", "Cấu trúc dữ liệu: list, list comprehension, tuple, dict, set."),
                    ("3.3.", "Đọc/ghi tệp văn bản (.txt), bảng (.csv) và cấu trúc (.json)."),
                    ("3.4.", "Quản lý đường dẫn và duyệt thư mục với pathlib."),
                    ("Lab 4–5.", "Giải mã bản tin UART, bộ lọc trung bình trượt, gộp log CSV."),
                ],
            },
        ],
    )

    add_table_slide(
        prs,
        "3.1. Các phương thức xử lý chuỗi (str) thông dụng",
        headers=["Nhóm thao tác", "Phương thức Python", "Ví dụ nhanh"],
        rows=[
            ["Chữ hoa / thường", "upper(), lower(), title()", "'ok'.upper()  ->  'OK'"],
            ["Xóa khoảng trắng", "strip(), lstrip(), rstrip()", "'  24.5\\n'.strip()  ->  '24.5'"],
            ["Kiểm tra đầu/cuối", "startswith(), endswith()", "fname.endswith('.csv')  ->  True"],
            ["Tìm, đếm, thay thế", "find(), count(), replace()", "'220V'.replace('V', '')  ->  '220'"],
            ["Căn lề báo cáo", "ljust(w), rjust(w), center(w)", "'U(V)'.center(10, '-')  ->  '--U(V)---'"],
            ["Tách & nối chuỗi", "split(sep), sep.join(list)", "'10,20'.split(',')  ->  ['10', '20']"],
        ],
        col_widths=[2.6, 4.2, 5.43],
        note="Chuỗi (str) trong Python là bất biến (immutable): mọi phương thức đều trả về một chuỗi mới.",
    )

    add_two_col_code_slide(
        prs,
        "3.1. Ứng dụng: Bóc tách bản tin cảm biến UART",
        left_heading="Quy trình làm sạch chuỗi đo",
        bullets=[
            ("Bước 1:", "Dùng strip() loại bỏ khoảng trắng và ký tự xuống dòng \\r\\n."),
            ("Bước 2:", "Kiểm tra header bằng startswith('$DATA,') để loại dòng rác."),
            ("Bước 3:", "Dùng split(',') tách các trường dữ liệu thành list."),
            ("Bước 4:", "Ép kiểu sang float trong khối try/except để an toàn trước lỗi ADC."),
        ],
        code_title="Bóc tách bản tin: $DATA,time,CH,U,I,STATUS",
        code_text="""ban_tin = "  $DATA,08:00:01,CH1,221.4,4.82,OK  \\n"
sach = ban_tin.strip()

if sach.startswith("$DATA,"):
    truong = sach.split(",")
    if len(truong) == 6 and truong[5] == "OK":
        thoi_gian = truong[1]
        kenh = truong[2]
        u_v = float(truong[3])
        i_a = float(truong[4])
        p_w = u_v * i_a
        print(f"[{thoi_gian}] {kenh}: P = {p_w:.1f} W")""",
        code_font_size=12,
    )

    add_two_col_code_slide(
        prs,
        "3.2. Danh sách (list) và List Comprehension",
        left_heading="Thao tác cốt lõi với list",
        bullets=[
            "Danh sách có thứ tự, thay đổi được (mutable), hỗ trợ chỉ số âm và slicing [start:stop:step].",
            ("Phương thức:", "append(), insert(), remove(), pop(), sort(), reverse()."),
            ("List comprehension:", "Biến đổi và lọc dữ liệu gọn trong 1 dòng, nhanh hơn vòng for thường."),
            ("List đa chiều:", "Biểu diễn bảng dữ liệu nhiều hàng × nhiều cột."),
        ],
        code_title="Thao tác list & chuyển đổi nhanh mảng ADC",
        code_text="""mau_u = [219.5, 220.1, 221.4, 218.9]
mau_u.append(222.0)
mau_u.sort()
print("3 giá trị nhỏ nhất:", mau_u[:3])

# List comprehension: ADC 12-bit (Vref=3.3V) -> Volt
adc_raw = [500, 1500, 2048, 3500, 4095]
volts = [round(d * 3.3 / 4095, 3) for d in adc_raw]

# Lọc các mẫu điện áp vượt ngưỡng 1.5 V
volts_cao = [v for v in volts if v > 1.5]
print("Điện áp > 1.5V:", volts_cao)""",
        code_font_size=12,
    )

    add_table_slide(
        prs,
        "3.2. So sánh 4 cấu trúc dữ liệu: list, tuple, dict, set",
        headers=["Cấu trúc", "Ký hiệu", "Đặc tính chính", "Ứng dụng kỹ thuật tiêu biểu"],
        rows=[
            ["list", "[a, b, c]", "Có thứ tự, thay đổi được, cho phép trùng", "Chuỗi mẫu đo thời gian, danh sách kết quả"],
            ["tuple", "(x, y)", "Có thứ tự, BẤT BIẾN (an toàn, nhẹ)", "Tọa độ tâm (cx, cy), kích thước ảnh (H, W)"],
            ["dict", "{k: v}", "Cặp khóa–giá trị, tra cứu cực nhanh O(1)", "Cấu hình thiết bị, bản ghi đo, dữ liệu JSON"],
            ["set", "{a, b}", "KHÔNG trùng lặp, hỗ trợ giao/hợp/hiệu", "Lọc mã cảm biến duy nhất, tập mã lỗi"],
        ],
        col_widths=[1.6, 1.8, 4.1, 4.73],
        note="Truy xuất dict an toàn bằng d.get('khoa', mac_dinh) để tránh lỗi KeyError khi khóa chưa tồn tại.",
    )

    add_two_col_code_slide(
        prs,
        "3.3. Đọc và ghi tệp văn bản (.txt) với with open()",
        left_heading="Nguyên tắc làm việc với tệp",
        bullets=[
            ("with open():", "Tự động đóng tệp ngay cả khi xảy ra ngoại lệ — không cần gọi close()."),
            ("Chế độ mở:", "'r' (đọc), 'w' (ghi mới/đè), 'a' (ghi nối tiếp cuối tệp)."),
            ("encoding='utf-8':", "Bắt buộc khai báo để đọc/ghi tiếng Việt không lỗi font."),
            "Duyệt trực tiếp for line in f tiết kiệm RAM với tệp log lớn.",
        ],
        code_title="Ghi và đọc nhật ký đo đạc (.txt)",
        code_text="""# Ghi nhật ký đo ra tệp văn bản
with open("nhat_ky.txt", "w", encoding="utf-8") as f:
    f.write("08:00:00 | CH1 | U=220.4V | I=4.12A\\n")
    f.write("08:00:05 | CH1 | U=221.1V | I=4.15A\\n")

# Đọc từng dòng kèm số thứ tự dòng
with open("nhat_ky.txt", "r", encoding="utf-8") as f:
    for so_dong, dong in enumerate(f, start=1):
        print(f"Dòng {so_dong:02d}: {dong.strip()}")""",
        code_font_size=12,
    )

    add_two_col_code_slide(
        prs,
        "3.3. Xử lý bảng dữ liệu đo đạc với module csv",
        left_heading="Ưu điểm của định dạng CSV",
        bullets=[
            "Định dạng bảng nhẹ, phổ biến nhất để lưu dữ liệu đo và mở trực tiếp bằng Excel / NumPy.",
            ("csv.DictReader:", "Đọc từng dòng thành dict truy xuất theo tên cột (row['voltage_v'])."),
            ("csv.DictWriter:", "Ghi danh sách dict kèm dòng tiêu đề cột tự động."),
            ("newline='':", "Luôn truyền khi mở CSV trên Windows để không sinh dòng trống."),
        ],
        code_title="code/chuong_03/vd02_xu_ly_log_csv_json.py (trích)",
        code_text="""import csv

ban_ghi = []
with open("data/do_dien_ap.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        u = float(row["voltage_v"])
        i = float(row["current_a"])
        p = round(u * i * float(row["cos_phi"]), 2)
        ban_ghi.append({"time": row["timestamp"], "u": u, "p_w": p})

with open("ket_qua.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["time", "u", "p_w"])
    writer.writeheader()
    writer.writerows(ban_ghi)""",
        code_font_size=11.5,
    )

    add_two_col_code_slide(
        prs,
        "3.3–3.4. Lưu cấu hình JSON & Duyệt thư mục bằng pathlib",
        left_heading="JSON và pathlib trong tự động hóa",
        bullets=[
            ("JSON:", "Ánh xạ trực tiếp sang dict/list Python — chuẩn cho cấu hình thiết bị và báo cáo tổng hợp."),
            ("json.dump():", "Dùng ensure_ascii=False, indent=2 để xuất tệp tiếng Việt dễ đọc."),
            ("pathlib.Path:", "Nối đường dẫn bằng toán tử /, độc lập Windows/Linux."),
            ("glob('*.csv'):", "Tự động quét hàng loạt tệp dữ liệu trong thư mục."),
        ],
        code_title="Lưu báo cáo JSON & quét tệp bằng pathlib",
        code_text="""import json
from pathlib import Path

bao_cao = {
    "tram_do": "Tram_01",
    "u_tb_v": 220.88,
    "so_canh_bao": 2,
    "kenh": ["CH1", "CH2", "CH3"],
}
with open("bao_cao.json", "w", encoding="utf-8") as f:
    json.dump(bao_cao, f, ensure_ascii=False, indent=2)

# Quét tất cả tệp .csv trong thư mục data/
data_dir = Path("data")
for tep in sorted(data_dir.glob("*.csv")):
    print(tep.name, "->", tep.stat().st_size, "bytes")""",
        code_font_size=11.5,
    )

    add_cards_slide(
        prs,
        "Hướng dẫn Thực hành — LAB 4 & LAB 5 (6 giờ)",
        [
            {
                "heading": "LAB 4 (3 giờ): Chuỗi & Cấu trúc dữ liệu",
                "bullets": [
                    ("Bài 4.1:", "Giải mã danh sách bản tin UART ($SENS,...), dùng set lọc mã cảm biến và dict tính thống kê."),
                    ("Bài 4.2:", "Quản lý kho linh kiện bằng list[dict], dùng list comprehension lọc hàng sắp hết và sắp xếp."),
                    ("Bài 4.3:", "Cài đặt bộ lọc trung bình trượt (Moving Average) bằng slicing trên list."),
                ],
            },
            {
                "heading": "LAB 5 (3 giờ): Xử lý tệp dữ liệu đo đạc",
                "bullets": [
                    ("Bài 5.1:", "Đọc data/sensor_log.txt, lọc lỗi sang sensor_errors.log và xuất dữ liệu sạch ra CSV."),
                    ("Bài 5.2:", "Đọc data/do_dien_ap.csv, tính điện năng tiêu thụ (Wh), số mẫu vượt ngưỡng và xuất JSON."),
                    ("Bài 5.3:", "Dùng pathlib.Path.glob('*.csv') tự động gộp nhiều tệp đo theo ngày thành 1 tệp tổng hợp."),
                ],
            },
        ],
    )

    save_deck(prs, SLIDES_DIR / "Chuong_03_Chuoi_CTDL_Xu_ly_tep.pptx")


if __name__ == "__main__":
    build_chuong_1()
    build_chuong_2()
    build_chuong_3()
