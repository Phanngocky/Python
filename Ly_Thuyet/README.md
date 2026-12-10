# THƯ MỤC LÝ THUYẾT — GIÁO TRÌNH PYTHON CHO SINH VIÊN KỸ THUẬT

- **Kho lưu trữ:** https://github.com/Phanngocky/Python
- **Mô hình giảng dạy:** Project-Based Learning (PBL) kết hợp Lớp học đảo ngược (Flipped Classroom).
- **Nguyên tắc tổ chức:** Tách bạch **2 cấu trúc độc lập nhưng liên kết**:
  - `Ly_Thuyet/` tổ chức theo **8 Chương kiến thức khoa học** (tài liệu chuẩn sách giáo khoa phục vụ sinh viên tự đọc trước ở nhà và tra cứu lâu dài).
  - `Thuc_Hanh/` tổ chức theo **12 Buổi thực hành PBL** (`Buoi_01` → `Buoi_12`, mỗi buổi 1 tiết định hướng + 3 tiết thực hành, bàn giao đủ 8 tệp chuẩn).

---

## 1. Cấu trúc 8 Chương Lý thuyết & Bảng quản lý liên kết Lý thuyết – Thực hành

| Chương Lý thuyết | Thư mục | Buổi thực hành sử dụng | Nhóm A (Chính thức) | Nhóm B / C (Cầu nối / Hỗ trợ) |
| :-: | :--- | :-: | :--- | :--- |
| **Chương 1** | `Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat` | Buổi 01 | Biến, `int/float/str/bool`, `input()`, chuyển kiểu, toán tử, `print()`, f-string | Nhận diện lỗi kiểu dữ liệu & lỗi miền giá trị (`HW1.3`) |
| **Chương 2** | `Chuong_02_Cau_Truc_Dieu_Khien_Va_Kiem_Tra_Du_Lieu` | Buổi 02 | `if/elif/else`, toán tử logic, `for/while`, biến đếm/tích lũy, `try/except ValueError` | Quan sát nhu cầu lưu nhiều mẫu vào danh sách |
| **Chương 3** | `Chuong_03_Chuoi_Va_Danh_Sach` | Buổi 03 | `str` (`strip`, `split`, `upper`, `replace`), `list`, duyệt, lọc, cập nhật dãy mẫu đo, phát hiện mã trùng | Nhận diện thao tác lặp lại để dẫn sang Hàm (`HW3.3`) |
| **Chương 4** | `Chuong_04_Xu_Ly_Tep_TXT_CSV` | Buổi 05 | `with open`, đọc/ghi TXT và CSV, lọc bản ghi lỗi, xuất báo cáo | Tái sử dụng các hàm xử lý đã viết ở Buổi 04 |
| **Chương 5** | `Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh` | Buổi 04 & 06 | `def`, tham số, `return` vs `print()`, phạm vi biến, `main()` (B04); tái cấu trúc chương trình đọc tệp thành bộ hàm (B06) | Chuẩn bị tách phần đọc tệp khỏi phần xử lý (`HW4.3`) |
| **Chương 6** | `Chuong_06_Dictionary_Va_Du_Lieu_Nhieu_Cam_Bien` | Buổi 07 | `dict`, `List of Dicts`, `Nested Dict`, truy xuất & thống kê đa cảm biến | Chuẩn bị dữ liệu mảng số cho tính toán hàng loạt |
| **Chương 7** | `Chuong_07_NumPy_Mang_So_Va_Loc_Du_Lieu` | Buổi 08 – 09 | `ndarray`, vector hóa chuyển đổi ADC (B08); Boolean Mask, lọc đa điều kiện & phát hiện bất thường thống kê (B09) | Đối chiếu Python thuần vs NumPy |
| **Chương 8** | `Chuong_08_Matplotlib_Pandas_Va_Nhap_Mon_ML_DL` | Buổi 10 – 12 | Matplotlib trực quan hóa (B10); Pandas `DataFrame`, xử lý thiếu, `groupby` (B11); Pipeline ML/MLP `Normal/Warning` (B12) | Khung mã hướng dẫn `StandardScaler` & `MLPClassifier` |

---

## 2. Cấu trúc chuẩn 14 thành phần cho mỗi Chương Lý thuyết

1. Giới thiệu chương
2. Mục tiêu học tập
3. Kiến thức tiên quyết
4. Nội dung lý thuyết theo các mục và tiểu mục
5. Giải thích khái niệm và bản chất
6. Cú pháp và nguyên tắc sử dụng
7. Ví dụ minh họa từng bước
8. Ví dụ ứng dụng trong kỹ thuật Điện – Điện tử
9. Phân tích kết quả và ý nghĩa
10. Lỗi thường gặp và cách khắc phục
11. Tổng kết kiến thức
12. Câu hỏi ôn tập
13. Bài tập vận dụng
14. Tài liệu tham khảo

---

## 3. Quy ước dữ liệu kỹ thuật xuyên suốt & Giải trình trình tự xoắn ốc

### 3.1. Chuẩn dữ liệu kỹ thuật chung (Buổi 01 → Buổi 12)
- **Bộ chuyển đổi ADC:** 12 bit nguyên không âm (`0` đến `4095`), điện áp tham chiếu $V_{ref} = 3.3\text{ V}$, công thức lý tưởng $V = \frac{\text{ADC}}{4095} \times 3.3$. Giá trị `ADC = 0` (`0.000 V`) và `ADC = 4095` (`3.300 V`) là **hai giá trị biên hợp lệ**.
- **Trường dẫn xuất:** `voltage_v` luôn được tính từ `adc_value`, không xem là phép đo độc lập; khi `adc_value` thay đổi phải tính lại `voltage_v`.
- **Phân biệt hai quy ước miền nhiệt độ:**
  - *Miền cảm biến công nghiệp (`[-40, 125] °C`):* áp dụng ở Buổi 02, Buổi 03, Buổi 04 (ngữ cảnh IC cảm biến nhiệt độ công nghiệp).
  - *Miền đo phòng thí nghiệm (`[0, 60] °C`):* áp dụng ở Buổi 05, Buổi 06, Buổi 07 (ngữ cảnh bài đo nhiệt độ môi trường phòng); các tài liệu đều ghi chú rõ đây là quy ước thực hành, không phải giới hạn vật lý của mọi cảm biến.
- **Định danh bản ghi & Dữ liệu thiếu:** Khóa nhận diện bản ghi theo thời gian là tổ hợp `(timestamp, sensor_id)` (một `sensor_id` xuất hiện nhiều lần là hợp lệ); với dữ liệu thiếu dùng `None` / `NaN`, không tự ý thay bằng `0`.

### 3.2. Giải trình trình tự xoắn ốc Buổi 04 – 05 – 06
- **Buổi 04** (liên kết Chương 5): học nền tảng `def`, tham số, `return` vs `print()` trên `list` trong bộ nhớ để tránh quá tải cú pháp.
- **Buổi 05** (liên kết Chương 4): tập trung hoàn toàn vào `with open()`, chế độ `r/w/a`, đọc từng dòng CSV và xử lý `FileNotFoundError`.
- **Buổi 06** (liên kết Chương 5): nâng cấp Hàm lên mức kỹ sư (hàm trả Boolean, trả nhiều giá trị, hàm gọi hàm) và **tái cấu trúc trực tiếp** chương trình xử lý tệp của Buổi 05.
