# HỆ THỐNG BÀI TẬP THỰC HÀNH THEO TỪNG BUỔI (BUỔI 01 – BUỔI 12)

> **Quy định thực hành bắt buộc:**
> - Sinh viên **phải mang theo máy tính cá nhân** mỗi buổi học để làm bài tập tại lớp và **nộp bài lên hệ thống LMS theo đúng thời gian quy định**.
> - Sinh viên **phải làm và nộp đầy đủ các bài tập về nhà bắt buộc sau mỗi buổi học** (**Bài A – Củng cố** và **Bài C – Chuẩn bị buổi sau**; **Bài B – Mở rộng** là bài khuyến khích phân hóa năng lực); hoàn thành đầy đủ Bài A và Bài C của 12 buổi là **điều kiện bắt buộc để được tham gia bài kiểm tra cuối kỳ bằng hình thức báo cáo đồ án (*Project*)**.

> **Bối cảnh kỹ thuật xuyên suốt (Buổi 01 – Buổi 12):**
> **Hệ thống 12 trạm giám sát độ ẩm đất và điều khiển máy bơm tưới DC 12 V** (`S01`–`S12` bố trí 4 cột × 3 hàng, mỗi trạm quản lý 1 máy bơm riêng `P01`–`P12`, giả định mô phỏng `12.0 V / 1.5 A`, điều khiển vùng trễ `30% / 40%`, chu kỳ lấy mẫu `1 giờ × 24 giờ = 288 bản ghi`). Xem đặc tả chi tiết tại [`data/He_12_Tram/Data_Dictionary_12_Stations.md`](data/He_12_Tram/Data_Dictionary_12_Stations.md).


> **Trạng thái kiểm định:** Đã hiệu chỉnh đồng bộ 12 buổi theo *Bản góp ý chuyên môn* và kiểm định 4 vòng tự động trên bộ dữ liệu chuẩn 288 dòng (`(Timestamp, Station_ID)`); sẵn sàng cho bước giảng thử và nghiệm thu xuất bản. (Quy ước thư mục làm việc: `Thuc_Hanh/`, không ghi đè tệp trong `data/He_12_Tram/`).

Mỗi tệp `Buoi_XX_...md` chứa đầy đủ **5 bài tập chính tại lớp** (riêng Buổi 12 có thêm **1 bài mở rộng không bắt buộc** `BT_TL_12.6 – Dijkstra`) và **3 bài tập về nhà** theo quy ước thống nhất (**Bài A & C bắt buộc, Bài B khuyến khích**). Bộ dữ liệu chuẩn nằm tại [`data/He_12_Tram/`](data/He_12_Tram/) và cấu hình môi trường tại [`requirements.txt`](requirements.txt).

| Buổi | Nội dung thực hành | Chương lý thuyết liên kết |
| :---: | :--- | :--- |
| **01** | [PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT](Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md) | [Chương 1 – Tổng quan Python & Môi trường](../Ly_Thuyet/Chuong_01_Tong_Quan_Python_Va_Moi_Truong_Lap_Trinh.md) & [Chương 2 – Biến, Kiểu dữ liệu & Nhập/xuất](../Ly_Thuyet/Chuong_02_Bien_Kieu_Du_Lieu_Bieu_Thuc_Va_Nhap_Xuat.md) |
| **02** | [CẤU TRÚC ĐIỀU KIỆN VÀ XỬ LÝ LOGIC](Buoi_02_Cau_Truc_Dieu_Kien_Va_Xu_Ly_Logic.md) | [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) |
| **03** | [CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU](Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md) | [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md) |
| **04** | [CHUỖI, LIST VÀ HÀM TRONG PYTHON](Buoi_04_Chuoi_List_Va_Ham_Trong_Python.md) | [Chương 4 – Chuỗi & List](../Ly_Thuyet/Chuong_04_Chuoi_List_Va_To_Chuc_Du_Lieu.md) & [Chương 5 – Hàm trong Python](../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md) |
| **05** | [ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV](Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) | [Chương 6 – Đọc, ghi và xử lý tệp TXT, CSV](../Ly_Thuyet/Chuong_06_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) |
| **06** | [DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU CẢM BIẾN](Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md) | [Chương 7 – Dictionary và tổ chức dữ liệu nhiều đối tượng](../Ly_Thuyet/Chuong_07_Dictionary_Va_To_Chuc_Du_Lieu_Nhieu_Doi_Tuong.md) |
| **07** | [XỬ LÝ DỮ LIỆU BẰNG PYTHON THUẦN](Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) | [Chương 8 – Xử lý dữ liệu bằng Python thuần](../Ly_Thuyet/Chuong_08_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) |
| **08** | [NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA](Buoi_08_NumPy_Co_Ban_Va_Tinh_Toan_Vector_Hoa.md) | [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md) |
| **09** | [NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU](Buoi_09_NumPy_Loc_Thong_Ke_Va_Phat_Hien_Bat_Thuong.md) | [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md) |
| **10** | [MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG](Buoi_10_Matplotlib_Truc_Quan_Hoa_Du_Lieu_Do.md) | [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md) |
| **11** | [PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG](Buoi_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md) | [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md) |
| **12** | [ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT](Buoi_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Toi_Uu_Hoa.md) | [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md) |

---

## RUBRIC ĐÁNH GIÁ PROJECT CUỐI KỲ

> **Công bố từ đầu học phần** để người học nắm rõ tiêu chí đánh giá và chủ động xây dựng kế hoạch học tập xuyên suốt 12 buổi. Đề bài chi tiết lưu riêng tại [`De_Bai_Tap_Ket_Thuc_Hoc_Phan.md`](De_Bai_Tap_Ket_Thuc_Hoc_Phan.md) (*chỉ công bố khi giảng viên giao bài*).

### 1. Cấu trúc đánh giá

| Thành phần | Nội dung | Điểm tối đa |
| :---: | :--- | :---: |
| **P1** | Sản phẩm Project | **10,0** |
| **P2.1** | Vấn đáp và bảo vệ sản phẩm | **8,0** |
| **P2.2** | Sáng tạo, mở rộng và cải tiến | **2,0** |
| | **Tổng P2** | **10,0** |

Điểm cuối cùng:

$$
P = \frac{P1 + P2}{2}
$$

Trong đó:

$$
P2 = P_{\text{vấn đáp}} + P_{\text{sáng tạo}}
$$

### 2. Rubric đánh giá sản phẩm Project (P1 – 10,0 điểm)

| Tiêu chí | Nội dung đánh giá | Điểm |
| :--- | :--- | :---: |
| **1. Tạo và quản lý dữ liệu** | Tạo dữ liệu, đọc/ghi tệp, tổ chức cấu trúc dữ liệu | 2,5 |
| **2. Xây dựng chức năng** | Chương trình có các chức năng đúng yêu cầu, sử dụng hàm và cấu trúc điều khiển phù hợp | 2,0 |
| **3. Xử lý và phân tích dữ liệu** | Lọc, tìm kiếm, thống kê, tổng hợp và đánh giá dữ liệu | 2,0 |
| **4. Trực quan hóa dữ liệu** | Biểu đồ chính xác, phù hợp, có nhãn và đơn vị | 1,5 |
| **5. Tích hợp và hoàn thiện** | Các chức năng liên kết, chương trình chạy ổn định, có kiểm tra lỗi | 2,0 |
| **Tổng** | | **10,0** |

### 3. Rubric đánh giá năng lực cá nhân qua vấn đáp (P2.1 – 8,0 điểm)

| Tiêu chí | Nội dung đánh giá | Điểm |
| :--- | :--- | :---: |
| **Hiểu cấu trúc chương trình** | Giải thích được các thành phần và luồng xử lý | 1,5 |
| **Hiểu cấu trúc dữ liệu** | Giải thích cách sử dụng List, Dictionary, CSV và các thư viện | 1,5 |
| **Hiểu thuật toán** | Giải thích được phương pháp tính toán và xử lý dữ liệu | 2,0 |
| **Phân tích và giải quyết vấn đề** | Phân tích kết quả, nhận diện lỗi và lựa chọn cách xử lý | 1,5 |
| **Khả năng vận dụng** | Thực hiện thay đổi hoặc bổ sung một yêu cầu nhỏ theo đề nghị của giảng viên | 1,5 |
| **Tổng** | | **8,0** |

### 4. Rubric đánh giá sáng tạo, mở rộng và cải tiến (P2.2 – 2,0 điểm)

| Tiêu chí | Nội dung đánh giá | Điểm |
| :--- | :--- | :---: |
| **Ý tưởng** | Có ý tưởng mở rộng phù hợp với bài toán | 0,50 |
| **Triển khai** | Chức năng cải tiến thực hiện được | 0,75 |
| **Hiệu quả** | Có giá trị bổ sung hoặc cải thiện chương trình | 0,50 |
| **Giải thích, kiểm chứng** | Giải thích được nguyên lý và kết quả | 0,25 |
| **Tổng** | | **2,00** |

### 5. Ma trận liên hệ giữa nội dung học và năng lực Project

| Nội dung học | Năng lực hình thành | Khả năng vận dụng |
| :--- | :--- | :--- |
| Python cơ bản | Viết chương trình | Tạo và kiểm tra dữ liệu |
| Điều kiện, vòng lặp | Xây dựng logic xử lý | Xử lý nhiều bản ghi |
| Hàm | Tổ chức chương trình | Xây dựng chức năng độc lập |
| TXT, CSV | Quản lý dữ liệu | Đọc và lưu dữ liệu |
| List, Dictionary | Tổ chức dữ liệu | Quản lý dữ liệu theo trạm |
| Xử lý dữ liệu Python | Tìm kiếm, lọc, thống kê | Phân tích dữ liệu |
| NumPy | Tính toán trên mảng | Phân tích chuỗi đo |
| Matplotlib | Trực quan hóa | Biểu diễn dữ liệu |
| Pandas | Xử lý dữ liệu dạng bảng | Tổng hợp dữ liệu toàn hệ thống |
| Tích hợp | Giải quyết bài toán tổng thể | Xây dựng Project hoàn chỉnh |

### 6. Các mức độ đánh giá

| Mức độ | Biểu hiện năng lực |
| :--- | :--- |
| **Chưa đạt** | Chương trình chưa thực hiện được các chức năng cơ bản |
| **Đạt** | Hoàn thành các chức năng chính, có thể giải thích một phần |
| **Khá** | Chương trình hoạt động đúng, tổ chức hợp lý, giải thích được cách xử lý |
| **Tốt** | Làm chủ chương trình, phân tích được kết quả và xử lý tình huống |
| **Xuất sắc** | Có khả năng tích hợp, đánh giá và đề xuất cải tiến có giá trị |
