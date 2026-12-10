# GIÁO TRÌNH LẬP TRÌNH PYTHON ỨNG DỤNG CHO KỸ THUẬT

**Học phần:** Kỹ thuật lập trình với Python  
**Thời lượng:** 62 giờ (**32 giờ Lý thuyết** + **30 giờ Thực hành**, tương đương 3 tín chỉ — 16 tuần)  
**Đối tượng:** Sinh viên đại học khối ngành Kỹ thuật (Điện – Điện tử, Tự động hóa, Cơ điện tử, Kỹ thuật điều khiển)  
**Ngôn ngữ & Môi trường:** Python 3.10+, VS Code / Jupyter Notebook / Thonny  

---

## 1. Mục tiêu và Chuẩn đầu ra học phần (CLOs)

Sau khi hoàn thành học phần, sinh viên có khả năng:
* **CLO1:** Cài đặt môi trường phát triển, quản lý gói/môi trường ảo và vận dụng các kiểu dữ liệu chuẩn (bao gồm số phức `complex`), cấu trúc điều khiển, hàm và xử lý ngoại lệ để giải các bài toán tính toán kỹ thuật.
* **CLO2:** Sử dụng thành thạo chuỗi, các cấu trúc dữ liệu tích hợp (`list`, `tuple`, `dict`, `set`) và thao tác đọc/ghi tệp (`.txt`, `.csv`, `.json`) để xử lý và lưu trữ log dữ liệu đo đạc.
* **CLO3:** Vận dụng `NumPy`, `Matplotlib` và `SciPy` để tính toán ma trận/số phức (phân tích mạch xoay chiều), vẽ dạng sóng tín hiệu – phổ tần – đáp ứng thời gian, thực hiện biến đổi Fourier (FFT) và lọc tín hiệu cơ bản.
* **CLO4:** Hiểu biểu diễn ảnh số và vận dụng thư viện `OpenCV` để tiền xử lý ảnh, lọc nhiễu, phân ngưỡng, phát hiện biên/đường bao (đếm và đo đạc đối tượng/linh kiện) và xử lý luồng video/camera cơ bản.

---

## 2. Cấu trúc Giáo trình và Phân bổ thời lượng

| Chương | Nội dung | Tệp tài liệu | LT (giờ) | TH (giờ) | Buổi Lab |
| :-: | :--- | :--- | :-: | :-: | :-: |
| **1** | Tổng quan & Môi trường phát triển | [chuong_01_tong_quan_moi_truong.md](./chuong_01_tong_quan_moi_truong.md) | 4 | 3 | Lab 1 |
| **2** | Cấu trúc điều khiển, Hàm & Xử lý ngoại lệ | [chuong_02_dieu_khien_ham_ngoai_le.md](./chuong_02_dieu_khien_ham_ngoai_le.md) | 6 | 6 | Lab 2–3 |
| **3** | Chuỗi, Cấu trúc dữ liệu & Xử lý tệp | [chuong_03_chuoi_ctdl_xu_ly_tep.md](./chuong_03_chuoi_ctdl_xu_ly_tep.md) | 6 | 6 | Lab 4–5 |
| **4** | Tính toán khoa học, Tín hiệu & Trực quan hóa (NumPy, Matplotlib, SciPy) | [chuong_04_tinh_toan_khoa_hoc_plot.md](./chuong_04_tinh_toan_khoa_hoc_plot.md) | 8 | 9 | Lab 6–8 |
| **5** | Nhập môn Thị giác máy tính (OpenCV) | [chuong_05_thi_giac_may_tinh.md](./chuong_05_thi_giac_may_tinh.md) | 8 | 6 | Lab 9–10 |
| | **TỔNG CỘNG** | **5 Chương + 10 Bài Lab** | **32** | **30** | **10 × 3h** |

---

## 3. Tổ chức thư mục mã nguồn và dữ liệu

```text
giao_trinh/
├── README.md                              # Mục lục và hướng dẫn sử dụng giáo trình
├── requirements.txt                       # Danh sách các gói thư viện cần thiết
├── chuong_01_tong_quan_moi_truong.md      # Giáo trình Chương 1 + Lab 1
├── chuong_02_dieu_khien_ham_ngoai_le.md   # Giáo trình Chương 2 + Lab 2, Lab 3
├── chuong_03_chuoi_ctdl_xu_ly_tep.md      # Giáo trình Chương 3 + Lab 4, Lab 5
├── chuong_04_tinh_toan_khoa_hoc_plot.md   # Giáo trình Chương 4 + Lab 6, Lab 7, Lab 8
├── chuong_05_thi_giac_may_tinh.md         # Giáo trình Chương 5 + Lab 9, Lab 10
├── data/                                  # Dữ liệu đo đạc mẫu và ảnh thực hành
└── code/
    ├── chuong_01/                         # Mã nguồn minh họa Chương 1
    ├── chuong_02/                         # Mã nguồn minh họa Chương 2
    ├── chuong_03/                         # Mã nguồn minh họa Chương 3
    ├── chuong_04/                         # Mã nguồn minh họa Chương 4
    └── chuong_05/                         # Mã nguồn minh họa Chương 5
```

---

## 4. Hướng dẫn cài đặt nhanh môi trường thực hành

Mở Terminal / PowerShell tại thư mục `giao_trinh/` và chạy các lệnh sau:

```powershell
# 1. Tạo môi trường ảo (virtual environment)
python -m venv .venv

# 2. Kích hoạt môi trường ảo (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# 3. Cài đặt toàn bộ thư viện dùng trong giáo trình
pip install -r requirements.txt
```

---

## 5. Đề xuất phương án đánh giá học phần

| Thành phần | Tỷ trọng | Nội dung |
| :--- | :-: | :--- |
| **Chuyên cần & Thực hành Lab** | 20% | Nộp kết quả 10 bài Lab (chạy đúng code, có hình ảnh/file xuất). |
| **Kiểm tra giữa kỳ** | 20% | Thực hành trên máy (60–90 phút): Chương 1–3 (Python cơ bản, chuỗi, cấu trúc dữ liệu, xử lý tệp). |
| **Đồ án / Thi thực hành cuối kỳ** | 60% | Xây dựng bài toán kỹ thuật tổng hợp: đọc dữ liệu đo hoặc ảnh → xử lý bằng NumPy/SciPy/OpenCV → trực quan hóa bằng Matplotlib → xuất báo cáo CSV/ảnh. |
