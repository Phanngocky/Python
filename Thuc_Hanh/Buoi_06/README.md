# BUỔI 06 – TỔ CHỨC VÀ TÁI CẤU TRÚC CHƯƠNG TRÌNH XỬ LÝ DỮ LIỆU ĐO BẰNG HÀM

- **Liên kết lý thuyết:** [Chương 5 – Hàm trong Python và Tổ chức chương trình xử lý dữ liệu đo](../../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (PBL + Lớp học đảo ngược)
- **Trọng tâm:** Hàm kiểm tra trả Boolean (`is_valid_adc`), hàm trả nhiều giá trị (`validate_record` → `(bool, str)`), hàm gọi hàm (`convert_adc_list`), tái cấu trúc chương trình đọc/ghi tệp từ Buổi 05 (`HW6.2`) và kiểm thử đơn vị 3 nhóm ca (`T01`–`T19`).
- **Giới hạn kiến thức:** Chưa dùng `Dictionary`, `class`/OOP, đệ quy, `lambda` hay tách nhiều tệp module.

---

## 1. Danh mục 8 tệp chuẩn & dữ liệu mẫu

| STT | Tệp / Thư mục | Mô tả |
| :-: | :--- | :--- |
| 0 | `data/sensor_data.csv` | Dữ liệu 7 bản ghi (`ST01`–`ST07`) phục vụ tái cấu trúc `HW6.2` |
| 1 | `01_Theory.docx` | Tài liệu lý thuyết mở rộng: hàm trả nhiều giá trị & phân rã chương trình xử lý tệp |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ giảng viên (`VD6.1` → `VD6.5`) đã chạy kèm kết quả thực |
| 3 | `03_Class_Exercises.docx` | 5 bài tập tại lớp (`BT6.1`–`BT6.3` bắt buộc; `BT6.4`–`BT6.5` vận dụng) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW6.1` củng cố, `HW6.2` tái cấu trúc tệp Buổi 05, `HW6.3` cầu nối sang Dictionary) |
| 5 | `05_Data_Standard.docx` | Chuẩn dữ liệu, quy ước trả về `(bool, str)` và khuyến nghị thiết kế `BT6.5` |
| 6 | `06_Answer_Key.ipynb` | Đáp án tham khảo giảng viên (`BT6.1`–`BT6.5` & `HW6.2`) đã thực thi |
| 7 | `07_Test_Cases.xlsx` | `19/19` ca kiểm thử đơn vị (`T01`–`T19`, đủ 7 cột chuẩn) đều đạt `PASS` |
| 8 | `08_Teaching_Guide.docx` | Kế hoạch 3 tiết thực hành, rubric 10 điểm và câu hỏi vấn đáp |
