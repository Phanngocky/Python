# HỆ THỐNG BÀI TẬP THỰC HÀNH THEO TỪNG BUỔI (BUỔI 01 – BUỔI 12)

> **Quy định thực hành bắt buộc:**
> - Sinh viên **phải mang theo máy tính cá nhân** mỗi buổi học để làm bài tập tại lớp và **nộp bài lên hệ thống LMS theo đúng thời gian quy định**.
> - Sinh viên **phải làm và nộp đầy đủ bài tập tự nghiên cứu sau mỗi buổi học**; đây là **điều kiện bắt buộc để được tham gia bài kiểm tra cuối kỳ bằng hình thức báo cáo đồ án (*Project*)**.

> **Bối cảnh kỹ thuật xuyên suốt (Buổi 01 – Buổi 12):**
> **Hệ thống 12 trạm giám sát độ ẩm đất và điều khiển máy bơm tưới DC 12 V** (`S01`–`S12` bố trí 4 cột × 3 hàng, mỗi trạm quản lý 1 máy bơm riêng `P01`–`P12`, giả định mô phỏng `12.0 V / 1.5 A`, điều khiển vùng trễ `30% / 40%`, chu kỳ lấy mẫu `1 giờ × 24 giờ = 288 bản ghi`). Xem đặc tả chi tiết tại [`data/He_12_Tram/Data_Dictionary_12_Stations.md`](data/He_12_Tram/Data_Dictionary_12_Stations.md).


> **Trạng thái kiểm soát chất lượng (QA):** **Toàn bộ 12 buổi thực hành (Buổi 01 – Buổi 12)** đã được nâng cấp đồng bộ theo *Phụ lục tiêu chuẩn kiểm soát chất lượng* (đủ 7 phần buổi học, 10 thành phần mỗi bài tập, kiểm thử biên/lỗi, câu hỏi nhận xét, dòng `Hàm / cú pháp gợi ý` dưới mỗi bài và Rubric thang 10 điểm) cùng bộ dữ liệu chuẩn 288 dòng sắp xếp theo `(Timestamp, Station_ID)`.

Mỗi tệp `Buoi_XX_...md` chứa đầy đủ **Bài tập thực hành tại lớp (5 bài)** và **Bài tập về nhà (3 bài)** của buổi tương ứng. Bộ dữ liệu chuẩn nằm tại [`data/He_12_Tram/`](data/He_12_Tram/).

| Buổi | Nội dung thực hành | Chương lý thuyết liên kết |
| :---: | :--- | :--- |
| **01** | [PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT](Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md) | [Chương 1–2 – Tổng quan Python, Biến, Kiểu dữ liệu & Nhập/xuất](../Ly_Thuyet/Chuong_02_Bien_Kieu_Du_Lieu_Bieu_Thuc_Va_Nhap_Xuat.md) |
| **02** | [CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC](Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md) | [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) |
| **03** | [CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU](Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md) | [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) |
| **04** | [CHUỖI, LIST VÀ HÀM TRONG PYTHON](Buoi_04_Chuoi_List_Va_Ham_Trong_Python.md) | [Chương 4–5 – Chuỗi, List và Hàm trong Python](../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md) |
| **05** | [ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV](Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) | [Chương 6 – Đọc, ghi và xử lý tệp TXT, CSV](../Ly_Thuyet/Chuong_06_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) |
| **06** | [DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU CẢM BIẾN](Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md) | [Chương 7 – Dictionary và tổ chức dữ liệu nhiều đối tượng](../Ly_Thuyet/Chuong_07_Dictionary_Va_To_Chuc_Du_Lieu_Nhieu_Doi_Tuong.md) |
| **07** | [XỬ LÝ DỮ LIỆU BẰNG PYTHON THUẦN](Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) | [Chương 8 – Xử lý dữ liệu bằng Python thuần](../Ly_Thuyet/Chuong_08_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) |
| **08** | [NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA](Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md) | [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md) |
| **09** | [NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU](Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md) | [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md) |
| **10** | [MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG](Buoi_10_Matplotlib_Truc_Quan_Hoa_Du_Lieu_Do.md) | [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md) |
| **11** | [PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG](Buoi_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md) | [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md) |
| **12** | [ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT](Buoi_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Toi_Uu_Hoa.md) | [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md) |
