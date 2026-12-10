# BUỔI 09 – NUMPY: LỌC DỮ LIỆU, THỐNG KÊ VÀ PHÁT HIỆN GIÁ TRỊ BẤT THƯỜNG

- **Liên kết lý thuyết:** [Chương 7 – NumPy: Mảng số (`ndarray`), Vectơ hóa và Lọc dữ liệu đo](../../Ly_Thuyet/Chuong_07_NumPy_Mang_So_Va_Loc_Du_Lieu/Chuong_07_NumPy_Mang_So_Va_Loc_Du_Lieu.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (PBL + Lớp học đảo ngược)
- **Trọng tâm:** Boolean Mask, kết hợp đa điều kiện `&`/`|`/`~`, `np.count_nonzero()`, `np.where(mask)[0]`, phân biệt 3 nhóm trạng thái (cảnh báo, ngoài giới hạn kỹ thuật, khác biệt thống kê $|x_i - \mu| > k\sigma$) và bảo toàn dữ liệu gốc.

---

## 1. Danh mục 8 tệp chuẩn bàn giao

| STT | Tệp | Mô tả |
| :-: | :--- | :--- |
| 1 | `01_Theory.docx` | Lý thuyết Boolean Mask, lọc đa điều kiện và 4 trạng thái xử lý dữ liệu |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ giảng viên (`VD9.1` → `VD9.5`) đã thực thi |
| 3 | `03_Class_Exercises.docx` | 5 bài thực hành tại lớp (`BT9.1` → `BT9.5`, 100% tiếng Việt) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW9.1`–`HW9.3`, cầu nối sang Buổi 10–11) |
| 5 | `05_Data_Standard.docx` | Quy ước miền lọc và đính chính P1 (`BT9.1`, `BT9.2`, `BT9.3`, `HW9.2`) |
| 6 | `06_Answer_Key.ipynb` | Đáp án tham khảo giảng viên (`BT9.1`–`BT9.5`, `HW9.1`–`HW9.3`) đã thực thi |
| 7 | `07_Test_Cases.xlsx` | `12/12` ca kiểm thử (`TC9.01`–`TC9.12`) đạt `PASS` |
| 8 | `08_Teaching_Guide.docx` | Phân bổ 3 tiết thực hành, rubric và điểm nhấn sư phạm |
