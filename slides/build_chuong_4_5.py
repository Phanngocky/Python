"""
Sinh 2 bộ slide PowerPoint (.pptx) cho Chương 4 (NumPy, Matplotlib, SciPy)
và Chương 5 (Thị giác máy tính OpenCV) có nhúng trực tiếp các biểu đồ và ảnh kết quả.
"""
from pathlib import Path
from slide_theme import (
    add_cards_slide,
    add_cover_slide,
    add_full_image_slide,
    add_image_split_slide,
    add_table_slide,
    add_two_col_code_slide,
    new_deck,
    save_deck,
)

SLIDES_DIR = Path(__file__).resolve().parent
DATA_DIR = SLIDES_DIR.parent / "data"


def build_chuong_4():
    prs = new_deck("Chương 4: NumPy, Matplotlib & SciPy")

    add_cover_slide(
        prs,
        chapter_tag="CHƯƠNG 4",
        title="Tính toán khoa học, Xử lý tín hiệu & Trực quan hóa dữ liệu",
        subtitle="Ma trận & số phức với NumPy, vẽ dạng sóng/đáp ứng với Matplotlib, FFT & lọc tín hiệu với SciPy",
        meta_items=[
            "Thời lượng: 8 giờ Lý thuyết + 9 giờ Thực hành (Tuần 9–12)",
            "Thư viện chính: numpy, matplotlib, scipy (tùy chọn pandas)",
            "Thực hành kèm theo: Lab 6 (NumPy), Lab 7 (Matplotlib) và Lab 8 (SciPy FFT/Lọc)",
        ],
    )

    add_cards_slide(
        prs,
        "Mục tiêu học tập & Ba trụ cột tính toán khoa học",
        [
            {
                "heading": "4.1. NumPy (3h LT + 3h TH)",
                "bullets": [
                    "Mảng đa chiều ndarray, vector hóa phép tính (không cần vòng for).",
                    "Phép toán ma trận (@, linalg.solve) & số phức giải mạch xoay chiều.",
                    "Đọc dữ liệu số trực tiếp từ tệp CSV (np.loadtxt).",
                ],
            },
            {
                "heading": "4.2. Matplotlib (3h LT + 3h TH)",
                "bullets": [
                    "Kiến trúc chuẩn Figure – Axes (plt.subplots).",
                    "Vẽ dạng sóng tín hiệu, đáp ứng quá độ, đặc tuyến Bode, histogram.",
                    "Tùy biến tiêu đề, đơn vị, lưới, chú thích và xuất ảnh báo cáo.",
                ],
            },
            {
                "heading": "4.3. SciPy (2h LT + 3h TH)",
                "bullets": [
                    "Tích phân số (quad) tính RMS, giải phương trình phi tuyến.",
                    "Biến đổi Fourier nhanh (rfft) phân tích phổ tần & sóng hài.",
                    "Bộ lọc số Butterworth (butter + filtfilt) khử nhiễu không lệch pha.",
                ],
            },
        ],
    )

    add_two_col_code_slide(
        prs,
        "4.1. Mảng NumPy (ndarray) & Phép toán vector hóa",
        left_heading="Ưu thế của NumPy so với list thuần",
        bullets=[
            "Lưu trữ đồng nhất kiểu dữ liệu trong vùng nhớ liên tục, tính toán nhanh gấp hàng chục lần.",
            ("Tạo trục thời gian:", "np.linspace(0, T, N) hoặc np.arange(0, T, dt)."),
            ("Vector hóa:", "Tính sin, bình phương, RMS trên toàn bộ mảng trong 1 dòng."),
            ("Boolean Masking:", "Lọc nhanh mẫu vượt ngưỡng bằng u[u > 250]."),
        ],
        code_title="Tính RMS và lọc mẫu vượt ngưỡng trong 1 dòng",
        code_text="""import numpy as np

# Tạo trục thời gian 1 chu kỳ lưới 50 Hz (20 ms, 1000 điểm)
t = np.linspace(0.0, 0.02, 1000)
u = 220.0 * np.sqrt(2) * np.sin(2 * np.pi * 50 * t)

# Vector hóa: không cần viết vòng for
u_rms = np.sqrt(np.mean(u ** 2))
u_max = np.max(u)
so_mau_cao = u[u > 250.0].size

print(f"U_rms = {u_rms:.2f} V | U_peak = {u_max:.2f} V")
print(f"Số mẫu > 250V: {so_mau_cao} / {u.size}")""",
        code_font_size=12,
    )

    add_two_col_code_slide(
        prs,
        "4.1. Giải mạch xoay chiều bằng ma trận số phức NumPy",
        left_heading="Phương pháp dòng điện vòng Z · I = E",
        bullets=[
            ("Lưu ý toán tử:", "A * B là nhân từng phần tử; A @ B là nhân ma trận."),
            ("np.linalg.solve(Z, E):", "Giải trực tiếp hệ phương trình tuyến tính trên trường số phức."),
            ("np.allclose():", "Kiểm chứng lại kết quả Z @ I == E với sai số số học."),
            "Mở rộng dễ dàng cho mạch 3 vòng, 4 vòng hay n nút.",
        ],
        code_title="code/chuong_04/vd01_numpy_mach_xoay_chieu.py",
        code_text="""import numpy as np

w = 2 * np.pi * 50.0
Z1 = 10.0 + 1j * w * 0.05           # R1 + j*w*L1
Z2 = 20.0 + 1.0 / (1j * w * 100e-6) # R2 + 1/(j*w*C2)
Z3 = 15.0 + 0j

Z_mat = np.array([[Z1 + Z3, -Z3],
                  [-Z3,      Z2 + Z3]], dtype=complex)
E_vec = np.array([220.0 + 0j, 0.0 + 0j], dtype=complex)

I = np.linalg.solve(Z_mat, E_vec)
for k, iv in enumerate(I, 1):
    print(f"I{k} = {abs(iv):.3f} A ∠ {np.degrees(np.angle(iv)):+.2f}°")
print("Kiểm chứng:", np.allclose(Z_mat @ I, E_vec))""",
        code_font_size=11.5,
        note="Kết quả: I1 = 8.850 A ∠ -30.21°, I2 = 2.806 A ∠ +12.07°, I3 = I1 - I2 = 7.033 A ∠ -45.78°.",
    )

    add_table_slide(
        prs,
        "4.2. Các loại biểu đồ kỹ thuật phổ biến trong Matplotlib",
        headers=["Loại biểu đồ", "Lệnh Matplotlib", "Ứng dụng kỹ thuật tiêu biểu"],
        rows=[
            ["Biểu đồ đường", "ax.plot(t, y)", "Dạng sóng điện áp/dòng điện, đáp ứng quá độ hệ thống"],
            ["Biểu đồ cột", "ax.bar(x, h)", "So sánh biên độ sóng hài, công suất từng tải/kênh đo"],
            ["Biểu đồ phân tán", "ax.scatter(x, y)", "Đường đặc tuyến thực nghiệm I–V diode, pin mặt trời"],
            ["Lược đồ tần suất", "ax.hist(x, bins=20)", "Phân bố sai số cảm biến, histogram mức xám ảnh số"],
            ["Biểu đồ logarit", "ax.semilogx(f, db)", "Biểu đồ Bode biên độ (dB) và pha của mạch lọc RC"],
            ["Hiển thị ảnh", "ax.imshow(img)", "Hiển thị ảnh số RGB/Gray (dùng xuyên suốt Chương 5)"],
        ],
        col_widths=[2.5, 3.1, 6.63],
        note="Biểu đồ chuẩn kỹ thuật luôn đủ 5 yếu tố: Tiêu đề, Nhãn trục kèm đơn vị, Chú thích (legend), Lưới (grid) và tight_layout().",
    )

    add_two_col_code_slide(
        prs,
        "4.2. Vẽ đa biểu đồ (subplots) & chú thích điểm đặc biệt",
        left_heading="Kiến trúc Figure – Axes chuẩn",
        bullets=[
            ("fig, (ax1, ax2) = plt.subplots(2, 1):", "Tạo 2 khung biểu đồ xếp dọc dễ so sánh."),
            ("ax.axhline():", "Vẽ đường tham chiếu (ngưỡng an toàn, giá trị xác lập)."),
            ("ax.annotate():", "Chỉ mũi tên đánh dấu độ vọt lố hoặc đỉnh cộng hưởng."),
            ("fig.savefig(..., dpi=180):", "Xuất ảnh sắc nét chèn vào báo cáo Word/LaTeX."),
        ],
        code_title="code/chuong_04/vd02_matplotlib_song_va_dap_ung.py (trích)",
        code_text="""import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7))

# Khung 1: Điện áp 3 pha 50 Hz
t_ms = np.linspace(0, 40, 800)
t = t_ms * 1e-3
for ten, pha in [("Pha A", 0), ("Pha B", -2*np.pi/3), ("Pha C", 2*np.pi/3)]:
    ax1.plot(t_ms, 311*np.sin(2*np.pi*50*t + pha), label=ten)
ax1.set_title("Dạng sóng 3 pha 50 Hz")
ax1.set_xlabel("Thời gian (ms)"); ax1.set_ylabel("u(t) (V)")
ax1.grid(True, linestyle="--"); ax1.legend()

fig.tight_layout()
fig.savefig("vd02_song_va_dap_ung.png", dpi=180)""",
        code_font_size=11.5,
    )

    add_full_image_slide(
        prs,
        "4.2. Kết quả minh họa: Dạng sóng 3 pha & Đáp ứng quá độ bậc 2",
        DATA_DIR / "output_c4" / "vd02_song_va_dap_ung.png",
        takeaway="Hình xuất trực tiếp từ vd02_matplotlib_song_va_dap_ung.py — minh họa subplots, nhãn trục đơn vị, lưới và annotate vọt lố.",
    )

    add_two_col_code_slide(
        prs,
        "4.3. SciPy: Tích phân số & Phân tích phổ tần FFT",
        left_heading="Từ miền thời gian sang miền tần số",
        bullets=[
            ("scipy.integrate.quad:", "Tính tích phân số xác định — áp dụng tính RMS của dạng sóng bất kỳ."),
            ("scipy.fft.rfft:", "Biến đổi Fourier nhanh cho tín hiệu thực, trả về phổ một phía [0, fs/2]."),
            ("Định lý Nyquist:", "Tần số lấy mẫu fs phải lớn hơn 2 lần tần số cao nhất (fs > 2·f_max)."),
            ("Chuẩn hóa biên độ:", "Nhân (2 / N) * np.abs(rfft(sig)) để đọc đúng biên độ đỉnh."),
        ],
        code_title="Tích phân RMS & Phân tích phổ FFT bằng SciPy",
        code_text="""import numpy as np
from scipy import integrate
from scipy.fft import rfft, rfftfreq

# 1) Tính RMS bằng tích phân số trên 1 chu kỳ T = 0.02 s
T = 0.02
u_fn = lambda t: 311.127 * np.sin(2 * np.pi * 50 * t)
tp, _ = integrate.quad(lambda t: u_fn(t) ** 2, 0, T)
print("U_rms =", np.sqrt(tp / T))  # ≈ 220.0 V

# 2) Phân tích phổ FFT tín hiệu nhiều tần số
fs, N = 2000.0, 2000
t = np.arange(N) / fs
sig = 10*np.sin(2*np.pi*50*t) + 3*np.sin(2*np.pi*150*t)
freqs = rfftfreq(N, d=1.0 / fs)
amps = (2.0 / N) * np.abs(rfft(sig))""",
        code_font_size=11.5,
    )

    add_two_col_code_slide(
        prs,
        "4.3. SciPy: Thiết kế bộ lọc số khử nhiễu (Butterworth)",
        left_heading="Lọc tín hiệu đo không lệch pha",
        bullets=[
            ("signal.butter(N, Wn, btype, fs):", "Thiết kế hệ số (b, a) bộ lọc Butterworth bậc N, tần số cắt Wn (Hz)."),
            ("Các chế độ lọc:", "'low' (thông thấp), 'high' (thông cao), 'bandpass' (thông dải)."),
            ("signal.filtfilt(b, a, sig):", "Lọc xuôi rồi lọc ngược → triệt tiêu hoàn toàn độ trễ pha."),
            ("Đánh giá hiệu quả:", "So sánh sai số RMSE trước và sau lọc so với tín hiệu chuẩn."),
        ],
        code_title="code/chuong_04/vd03_scipy_fft_va_loc_tin_hieu.py (trích)",
        code_text="""from scipy import signal
import numpy as np

# Tín hiệu 50 Hz bị lẫn hài 150 Hz + nhiễu 380 Hz + nhiễu trắng
# Thiết kế bộ lọc thông thấp Butterworth bậc 4, fc = 90 Hz
fc = 90.0
b, a = signal.butter(N=4, Wn=fc, btype="low", fs=fs)

# Lọc không lệch pha
sig_filtered = signal.filtfilt(b, a, sig_noisy)

# Đánh giá giảm nhiễu bằng RMSE
rmse_before = np.sqrt(np.mean((sig_noisy - sig_clean) ** 2))
rmse_after  = np.sqrt(np.mean((sig_filtered - sig_clean) ** 2))
print(f"RMSE: {rmse_before:.3f} -> {rmse_after:.3f}")
# Kết quả chạy thực tế: 3.034 -> 0.370 (giảm > 8 lần!)""",
        code_font_size=11.5,
    )

    add_full_image_slide(
        prs,
        "4.3. Kết quả minh họa: Phân tích phổ FFT & Lọc thông thấp Butterworth",
        DATA_DIR / "output_c4" / "vd03_fft_va_loc_tin_hieu.png",
        takeaway="Sau lọc Butterworth (fc = 90 Hz), thành phần hài 150 Hz & nhiễu 380 Hz bị triệt tiêu hoàn toàn, RMSE giảm từ 3.034 xuống 0.370.",
    )

    add_cards_slide(
        prs,
        "Hướng dẫn Thực hành — LAB 6, LAB 7 & LAB 8 (9 giờ)",
        [
            {
                "heading": "LAB 6 (3h): NumPy & Mạch AC",
                "bullets": [
                    ("Bài 6.1:", "Vector hóa tính p(t), P, U_rms, I_rms cho sóng sin lệch pha."),
                    ("Bài 6.2:", "Giải mạch xoay chiều 3 vòng bằng ma trận số phức 3×3 & np.allclose."),
                    ("Bài 6.3:", "Đọc do_dien_ap.csv bằng np.loadtxt, tìm đỉnh công suất bằng argmax."),
                ],
            },
            {
                "heading": "LAB 7 (3h): Matplotlib Plot",
                "bullets": [
                    ("Bài 7.1:", "Vẽ biểu đồ điện áp & công suất từ CSV kèm 2 đường ngưỡng an toàn."),
                    ("Bài 7.2:", "Vẽ họ 4 đường cong đáp ứng bậc 2 & annotate điểm vọt lố."),
                    ("Bài 7.3:", "Vẽ biểu đồ Bode (biên độ dB & pha) mạch lọc RC trên trục semilogx."),
                ],
            },
            {
                "heading": "LAB 8 (3h): SciPy FFT & Lọc",
                "bullets": [
                    ("Bài 8.1:", "Tính RMS và độ méo hài THD của sóng chứa hài bậc 3, 5 bằng quad."),
                    ("Bài 8.2:", "Phân tích phổ FFT tín hiệu đa tần bị nhiễu & tìm đỉnh bằng find_peaks."),
                    ("Bài 8.3:", "Thiết kế lọc thông thấp (50 Hz) & thông dải (150 Hz) bằng butter + filtfilt."),
                ],
            },
        ],
    )

    save_deck(prs, SLIDES_DIR / "Chuong_04_Tinh_toan_Khoa_hoc_Plot.pptx")


def build_chuong_5():
    prs = new_deck("Chương 5: Thị giác máy tính (OpenCV)")

    add_cover_slide(
        prs,
        chapter_tag="CHƯƠNG 5",
        title="Nhập môn Thị giác máy tính (Computer Vision ứng dụng)",
        subtitle="Biểu diễn ảnh số với OpenCV, lọc màu HSV, phân ngưỡng, đếm/đo linh kiện bằng Contours và xử lý Video",
        meta_items=[
            "Thời lượng: 8 giờ Lý thuyết + 6 giờ Thực hành (Tuần 13–16)",
            "Thư viện chính: opencv-python (cv2), numpy, matplotlib, csv",
            "Thực hành kèm theo: Lab 9 (Tiền xử lý & HSV) và Lab 10 (Đếm linh kiện & Video)",
        ],
    )

    add_cards_slide(
        prs,
        "Mục tiêu chương & Pipeline Thị giác máy tính công nghiệp",
        [
            {
                "heading": "Mục tiêu cần đạt",
                "bullets": [
                    "Hiểu ảnh số là mảng NumPy uint8 và thao tác thành thạo với OpenCV + Matplotlib.",
                    "Áp dụng tiền xử lý: không gian màu HSV, lọc khử nhiễu, Otsu và hình thái học.",
                    "Tìm đường bao (Contours), đo kích thước (mm), đếm và phân loại linh kiện PASS/NG.",
                    "Xử lý khung hình Video/Webcam và xuất nhật ký kết quả ra tệp CSV.",
                ],
            },
            {
                "heading": "Quy trình chuẩn 5 bước trên băng tải",
                "bullets": [
                    ("Bước 1:", "Thu nhận ảnh / khung hình từ tệp hoặc camera (imread / VideoCapture)."),
                    ("Bước 2:", "Tiền xử lý & khử nhiễu (GaussianBlur / medianBlur)."),
                    ("Bước 3:", "Tách đối tượng khỏi nền (Otsu / inRange HSV) + Hình thái học."),
                    ("Bước 4:", "Tìm đường bao (findContours), tính tâm, diện tích, khung bao."),
                    ("Bước 5:", "Đánh nhãn lên ảnh (PASS/NG) và xuất bảng thống kê ra CSV."),
                ],
            },
        ],
    )

    add_table_slide(
        prs,
        "5.1. Biểu diễn ảnh số bằng mảng NumPy & Lưu ý hệ màu",
        headers=["Loại ảnh", "Kích thước mảng (shape)", "Kiểu & miền giá trị", "Cách đọc / chuyển đổi trong OpenCV"],
        rows=[
            ["Ảnh nhị phân", "(H, W)", "uint8: chỉ 0 hoặc 255", "Kết quả sau cv2.threshold() hoặc cv2.inRange()"],
            ["Ảnh mức xám", "(H, W)", "uint8: 0 (đen) → 255 (trắng)", "cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)"],
            ["Ảnh màu BGR", "(H, W, 3)", "uint8: 3 kênh B, G, R", "Mặc định của cv2.imread('anh.png')"],
            ["Ảnh màu RGB", "(H, W, 3)", "uint8: 3 kênh R, G, B", "cv2.cvtColor(img, cv2.COLOR_BGR2RGB) cho Matplotlib"],
            ["Ảnh màu HSV", "(H, W, 3)", "H:0..179, S:0..255, V:0..255", "cv2.cvtColor(img, cv2.COLOR_BGR2HSV) để lọc màu"],
        ],
        col_widths=[2.1, 2.3, 3.1, 4.73],
        note="OpenCV đọc ảnh theo thứ tự BGR — luôn chuyển sang RGB trước khi dùng plt.imshow() để không bị đảo màu xanh/đỏ!",
    )

    add_image_split_slide(
        prs,
        "5.1. Ảnh thực hành mẫu: Băng tải linh kiện tổng hợp",
        DATA_DIR / "ban_mach_linh_kien.png",
        side_heading="Thao tác cơ bản trên ảnh số",
        bullets=[
            ("Tạo tự động:", "Chạy code/chuong_05/tao_anh_mau_linh_kien.py (640×420, 7 linh kiện có nhiễu nhẹ)."),
            ("Cắt ROI bằng slicing:", "roi = img[y1:y2, x1:x2] — lưu ý trục y (hàng) đứng trước x (cột)."),
            ("Thay đổi kích thước:", "cv2.resize(img, (W_new, H_new))."),
            ("Vẽ đánh dấu:", "cv2.rectangle(), cv2.circle(), cv2.putText() để hiển thị kết quả đo."),
        ],
        caption="Ảnh mẫu data/ban_mach_linh_kien.png (nền băng tải xám tối + 7 linh kiện khác màu & kích thước)",
    )

    add_two_col_code_slide(
        prs,
        "5.2. Tiền xử lý: Lọc nhiễu, Otsu, Hình thái học & Màu HSV",
        left_heading="Tác dụng từng kỹ thuật cốt lõi",
        bullets=[
            ("GaussianBlur:", "Làm mượt nhiễu Gaussian trước khi phân ngưỡng / tìm biên."),
            ("medianBlur:", "Cực kỳ hiệu quả với nhiễu muối tiêu (chấm đen/trắng)."),
            ("Otsu Threshold:", "Tự động tìm ngưỡng tách nền tối ưu từ phân bố histogram."),
            ("MORPH_OPEN / CLOSE:", "OPEN xóa đốm nhiễu trắng nhỏ; CLOSE lấp lỗ đen trong vật."),
            ("HSV inRange:", "Tách đối tượng theo dải sắc độ màu H ít bị ảnh hưởng ánh sáng."),
        ],
        code_title="code/chuong_05/vd01_tien_xu_ly_va_loc_mau_hsv.py (trích)",
        code_text="""import cv2

img_bgr = cv2.imread("data/ban_mach_linh_kien.png")
gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
hsv  = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

# 1) Khử nhiễu Gaussian + Phân ngưỡng tự động Otsu
blur = cv2.GaussianBlur(gray, (5, 5), 0)
T, mask = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 2) Dọn mặt nạ bằng Hình thái học
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

# 3) Tách riêng linh kiện màu xanh dương bằng HSV
mask_blue = cv2.inRange(hsv, (95, 80, 60), (135, 255, 255))""",
        code_font_size=11.5,
    )

    add_full_image_slide(
        prs,
        "5.2. Kết quả minh họa: 6 bước tiền xử lý ảnh & lọc màu HSV",
        DATA_DIR / "output_c5" / "vd01_tien_xu_ly_hsv.png",
        takeaway="Hình xuất từ vd01_tien_xu_ly_va_loc_mau_hsv.py — Otsu tự tìm T = 75 tách sạch 7 linh kiện; HSV tách riêng 2 linh kiện màu xanh dương.",
    )

    add_two_col_code_slide(
        prs,
        "5.3. Phát hiện biên (Canny) & Đo đạc bằng Contours",
        left_heading="Trích xuất thông số hình học đối tượng",
        bullets=[
            ("cv2.Canny(blur, t1, t2):", "Phát hiện đường biên mảnh, ít nhiễu."),
            ("cv2.findContours():", "Tìm tập đường bao khép kín từ mặt nạ nhị phân."),
            ("Lọc nhiễu:", "Bỏ qua đường bao có cv2.contourArea(cnt) < min_area."),
            ("Đo kích thước thực:", "Nhân (w, h) với hệ số hiệu chuẩn mm_per_pixel."),
            ("Nhận dạng hình dạng:", "cv2.approxPolyDP() đếm số đỉnh (4 đỉnh → Hình chữ nhật)."),
        ],
        code_title="code/chuong_05/vd02_dem_va_do_linh_kien_contours.py (trích)",
        code_text="""contours, _ = cv2.findContours(
    mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)
for cnt in contours:
    area_px = cv2.contourArea(cnt)
    if area_px < 300:
        continue
    x, y, w, h = cv2.boundingRect(cnt)
    M = cv2.moments(cnt)
    cx, cy = int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])

    # Đổi sang mm (hiệu chuẩn 0.2 mm/pixel)
    area_mm2 = area_px * (0.2 ** 2)
    ket_luan = "PASS" if area_mm2 >= 100.0 else "NG_NHO"
    color = (0, 255, 0) if ket_luan == "PASS" else (0, 0, 255)
    cv2.rectangle(img_out, (x, y), (x + w, y + h), color, 2)""",
        code_font_size=11.5,
    )

    add_image_split_slide(
        prs,
        "5.3. Kết quả thực tế: Đếm & phân loại 7/7 linh kiện",
        DATA_DIR / "output_c5" / "vd02_ket_qua_dem_linh_kien.png",
        side_heading="Kết quả kiểm tra tự động (CSV)",
        bullets=[
            ("Tổng phát hiện:", "Chính xác 7/7 linh kiện (4 Hình chữ nhật, 3 Hình tròn)."),
            ("Phân loại màu HSV:", "3 Xanh lá, 2 Xanh dương, 2 Đỏ — đạt độ chính xác 100%."),
            ("Kiểm tra ngoại quan:", "6 linh kiện PASS (khung xanh) và 1 linh kiện lỗi nhỏ #6 NG_NHO (khung đỏ, S = 39.2 mm²)."),
            ("Xuất tự động:", "Lưu đồng thời ảnh kết quả PNG và bảng thống kê bao_cao_linh_kien.csv."),
        ],
        caption="Ảnh kết quả xuất từ vd02_dem_va_do_linh_kien_contours.py (hiệu chuẩn 0.2 mm/pixel)",
    )

    add_two_col_code_slide(
        prs,
        "5.4. Xử lý Video và Camera thời gian thực (VideoCapture)",
        left_heading="Vòng lặp xử lý khung hình liên tiếp",
        bullets=[
            ("cv2.VideoCapture(0):", "Mở webcam mặc định; hoặc truyền đường dẫn tệp .mp4 / .avi."),
            ("ret, frame = cap.read():", "Đọc từng khung hình; dừng khi ret là False (hết video)."),
            ("cv2.waitKey(1):", "Cho phép hiển thị cửa sổ mượt và bắt phím 'q' thoát an toàn."),
            ("finally:", "Luôn gọi cap.release() và cv2.destroyAllWindows() để giải phóng camera."),
        ],
        code_title="Theo dõi vật thể xanh trên video/webcam & lưu CSV",
        code_text="""import cv2

cap = cv2.VideoCapture(0)  # Hoặc "demo_bang_tai.avi"
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (35, 80, 60), (85, 255, 255))
        cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                   cv2.CHAIN_APPROX_SIMPLE)
        if cnts:
            x, y, w, h = cv2.boundingRect(max(cnts, key=cv2.contourArea))
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.imshow("Theo doi vat the", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    cap.release(); cv2.destroyAllWindows()""",
        code_font_size=11,
    )

    add_cards_slide(
        prs,
        "5.4. Ứng dụng nhận diện cơ bản bằng mô hình có sẵn",
        [
            {
                "heading": "Đọc mã QR công nghiệp",
                "bullets": [
                    "Tích hợp sẵn trong OpenCV: cv2.QRCodeDetector().",
                    "Hàm detectAndDecode(frame) trả về chuỗi mã sản phẩm và tọa độ 4 góc.",
                    "Ứng dụng truy xuất nguồn gốc linh kiện trên dây chuyền.",
                ],
            },
            {
                "heading": "Phát hiện bằng Haar Cascade",
                "bullets": [
                    "Bộ phân loại nhẹ, chạy mượt trên CPU / Raspberry Pi.",
                    "Sẵn tệp XML trong cv2.data.haarcascades (khuôn mặt, mắt...).",
                    "Chỉ cần gọi detectMultiScale(gray, 1.1, 5) — không cần OOP.",
                ],
            },
            {
                "heading": "Mở rộng mô hình Học sâu sẵn có",
                "bullets": [
                    "Dùng cv2.dnn.readNet() hoặc ultralytics (YOLOv8) tải trọng số tiền huấn luyện.",
                    "Nhận diện đa vật thể thời gian thực với vài dòng gọi hàm.",
                    "Kết nối dễ dàng kết quả nhận diện sang log CSV hoặc cổng Serial/PLC.",
                ],
            },
        ],
        note="Tất cả công cụ trên đều gọi trực tiếp theo phong cách hướng thủ tục/hàm, phù hợp với sinh viên kỹ thuật.",
    )

    add_cards_slide(
        prs,
        "Hướng dẫn Thực hành — LAB 9 & LAB 10 (6 giờ)",
        [
            {
                "heading": "LAB 9 (3 giờ): Tiền xử lý ảnh & Lọc màu HSV",
                "bullets": [
                    ("Bài 9.1:", "Tạo ảnh mẫu ban_mach_linh_kien.png, cắt ROI, cân bằng Histogram và vẽ biểu đồ 2×2 bằng Matplotlib."),
                    ("Bài 9.2:", "Thêm 2% nhiễu muối tiêu vào ảnh xám; so sánh blur, GaussianBlur, medianBlur và phân ngưỡng Otsu."),
                    ("Bài 9.3:", "Dùng HSV inRange tạo 3 mặt nạ tách riêng nhóm linh kiện Đỏ, Xanh lá và Xanh dương."),
                ],
            },
            {
                "heading": "LAB 10 (3 giờ): Đếm/đo linh kiện & Video",
                "bullets": [
                    ("Bài 10.1:", "Hoàn thiện pipeline đếm, đo kích thước (mm), nhận dạng hình dạng/màu sắc, phân loại PASS/NG và xuất ảnh + CSV."),
                    ("Bài 10.2:", "Dùng VideoCapture theo dõi vật thể màu di chuyển trên video/webcam, tính FPS, lưu quỹ đạo (cx, cy) ra CSV và vẽ quỹ đạo bằng Matplotlib."),
                ],
            },
        ],
    )

    save_deck(prs, SLIDES_DIR / "Chuong_05_Thi_giac_May_tinh.pptx")


if __name__ == "__main__":
    build_chuong_4()
    build_chuong_5()
