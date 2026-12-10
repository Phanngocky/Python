# BUỔI 08 – NUMPY: MẢNG SỐ, VECTƠ HÓA VÀ XỬ LÝ DỮ LIỆU ĐO

- **Liên kết lý thuyết:** [Chương 7 – NumPy: Mảng số (`ndarray`), Vectơ hóa và Lọc dữ liệu đo](../../Ly_Thuyet/Chuong_07_NumPy_Mang_So_Va_Loc_Du_Lieu/Chuong_07_NumPy_Mang_So_Va_Loc_Du_Lieu.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (PBL + Lớp học đảo ngược)
- **Trọng tâm:** `ndarray`, `np.array`/`arange`/`linspace`, `ndim`/`shape`/`size`/`dtype`, slicing, vectơ hóa ADC 12 bit, `np.sum/mean/min/max/std`, kiểm chứng `np.testing.assert_allclose()` và làm quen Boolean Mask đơn điều kiện.
- **Giới hạn kiến thức:** Chưa dùng `Pandas`, `Matplotlib`, lọc đa điều kiện chuyên sâu (Buổi 09) hay học máy.

---

## 1. Danh mục 8 tệp chuẩn bàn giao

| STT | Tệp | Mô tả |
| :-: | :--- | :--- |
| 1 | `01_Theory.docx` | Tài liệu lý thuyết định hướng (1 tiết) |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ giảng viên (`VD8.1` → `VD8.5`) đã thực thi |
| 3 | `03_Class_Exercises.docx` | 5 bài thực hành tại lớp (`BT8.1` → `BT8.5`, 100% tiếng Việt) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW8.1`–`HW8.3`, cầu nối Boolean Mask sang Buổi 09) |
| 5 | `05_Data_Standard.docx` | Chuẩn ADC 12 bit và ghi nhận hiệu chỉnh P1 (`VD8.4 std=0.973 V`, `HW8.1 sum=28845 / 1.937 V`) |
| 6 | `06_Answer_Key.ipynb` | Đáp án tham khảo giảng viên (`BT8.1`–`BT8.5`, `HW8.1`–`HW8.3`) đã thực thi |
| 7 | `07_Test_Cases.xlsx` | `14/14` ca kiểm thử (`TC8.01`–`TC8.14`) đều đạt `PASS` |
| 8 | `08_Teaching_Guide.docx` | Phân bổ 3 tiết thực hành và câu hỏi kiểm tra bản chất |
