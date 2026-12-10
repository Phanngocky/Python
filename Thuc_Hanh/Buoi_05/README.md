# BUỔI 05 – ĐỌC, GHI VÀ XỬ LÝ DỮ LIỆU ĐO TỪ TỆP (TXT VÀ CSV)

- **Liên kết lý thuyết:** [Chương 4 – Đọc, ghi và xử lý dữ liệu đo từ tệp (TXT và CSV)](../../Ly_Thuyet/Chuong_04_Xu_Ly_Tep_TXT_CSV/Chuong_04_Xu_Ly_Tep_TXT_CSV.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (PBL + Lớp học đảo ngược)
- **Trọng tâm:** `with open()`, chế độ `"r"`/`"w"`/`"a"`, `encoding="utf-8"`, `read()`, `readline()`, `readlines()`, `for line in file`, `write()`, `writelines()`, `FileNotFoundError`.
- **Giới hạn kiến thức:** Chưa dùng thư viện `csv`, `NumPy`, `Pandas`, đọc Excel hay `Dictionary` (học ở các buổi sau).

---

## 1. Danh mục 8 tệp chuẩn & thư mục dữ liệu mẫu

| STT | Tệp / Thư mục | Mô tả |
| :-: | :--- | :--- |
| 0 | `data/` | 12 tệp dữ liệu đầu vào mẫu (`TXT` và `CSV`) cho `VD5.1`–`VD5.5`, `BT5.1`–`BT5.5`, `HW5.1`–`HW5.2` |
| 1 | `01_Theory.docx` | Tài liệu lý thuyết định hướng (1 tiết) |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ giảng viên (`VD5.1` → `VD5.5`) đã chạy thực tế trên `data/` |
| 3 | `03_Class_Exercises.docx` | 5 bài thực hành tại lớp (`BT5.1` → `BT5.5`, 100% tiếng Việt) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW5.1` → `HW5.3`, có bài cầu nối tái cấu trúc Buổi 06) |
| 5 | `05_Data_Standard.docx` | Chuẩn đặt tên tệp, cấu trúc CSV, miền kiểm định và ghi nhận hiệu chỉnh P1 |
| 6 | `06_Answer_Key.ipynb` | Đáp án tham khảo giảng viên (`BT5.1`–`BT5.5`, `HW5.1`–`HW5.2`) đã thực thi |
| 7 | `07_Test_Cases.xlsx` | 5 sheet (`File_Read`, `Data_Validation`, `File_Write`, `Calculation`, `Expected_Results`), `25/25` ca kiểm thử đạt `PASS` |
| 8 | `08_Teaching_Guide.docx` | Kế hoạch 3 tiết thực hành, 5 lỗi thường gặp và 7 câu hỏi vấn đáp |

---

## 2. Báo cáo đầu ra chuẩn bài tích hợp `BT5.5` (`output/sensor_report.txt`)

<pre>
BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN
--------------------------------
Tổng số bản ghi dữ liệu: 8
Bản ghi hợp lệ: 6
Bản ghi không hợp lệ: 2
Nhiệt độ trung bình: 28.32 °C | Nhỏ nhất: 24.80 °C | Lớn nhất: 32.40 °C | > 30 °C: 2
ADC trung bình: 2419.17 | Điện áp trung bình: 1.950 V
</pre>
