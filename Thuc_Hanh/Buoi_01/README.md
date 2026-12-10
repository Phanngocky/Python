# THỰC HÀNH BUỔI 01: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết (45 phút) + 3 tiết thực hành (150 phút)
- **Liên kết lý thuyết:** [Chương 1 – Python cơ bản và các đại lượng kỹ thuật](../../Ly_Thuyet/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat/Chuong_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md)
- **Thông số chuẩn:** ADC 12 bit (`0–4095`), $V_{\text{ref}} = 3.3\text{ V}$, công thức lý tưởng $V = \frac{ADC}{4095} \times 3.3$.
- **Giới hạn kiến thức:** Toàn bộ bài tập viết theo chương trình **tuần tự**; không sử dụng `if`, `for`, `while`, `list`, `dict`, `def`, `try/except` hay đọc/ghi tệp trong yêu cầu bắt buộc.

---

## 1. Danh mục 8 tệp bàn giao Buổi 01

| # | Tệp | Nội dung |
| :-: | :--- | :--- |
| 1 | `01_Theory.docx` | Tài liệu lý thuyết cốt lõi cho 1 tiết |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ minh họa của giảng viên (`VD1.1`–`VD1.5`, đã chạy kiểm chứng) |
| 3 | `03_Class_Exercises.docx` | 5 bài tập thực hành trên lớp (`BT1.1`–`BT1.5`, phân bổ 150 phút) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW1.1` củng cố, `HW1.2` vận dụng, `HW1.3` cầu nối Buổi 2) |
| 5 | `05_Data_Standard.docx` | Quy định thông số ADC 12 bit, dữ liệu chuẩn và đơn vị |
| 6 | `06_Answer_Key.ipynb` | Đáp án và mã nguồn tham khảo chạy sạch cho toàn bộ bài tập |
| 7 | `07_Test_Cases.xlsx` | Bảng kiểm thử chuẩn 8 cột, 12 ca kiểm thử (**12/12 PASS**) |
| 8 | `08_Teaching_Guide.docx` | Hướng dẫn giảng dạy, 6 câu hỏi kiểm tra nhanh và checklist nghiệm thu |

---

## 2. Tóm tắt 5 bài tập trên lớp (150 phút)

| Mã bài | Tên bài | Mức độ | Thời lượng | Đầu vào & Kết quả kiểm thử chuẩn |
| :-: | :--- | :-: | :-: | :--- |
| **BT1.1** | Nhập và hiển thị thông tin phép đo | M2 | 15 phút | `ST01`, `25.6` → `Sensor: ST01` / `Temperature: 25.60 C` |
| **BT1.2** | Chuyển đổi ADC thành điện áp | M3 | 25 phút | `0 → 0.000 V`; `1000 → 0.806 V`; `2500 → 2.015 V`; `4095 → 3.300 V` |
| **BT1.3** | Tính dòng điện theo định luật Ohm | M3 | 25 phút | `V = 5.0 V`, `R = 1000 Ω` → `0.0050 A` (`5.00 mA`) |
| **BT1.4** | Tính tổng và trung bình năm phép đo | M3 | 35 phút | Nhập riêng `24.5, 25.0, 25.5, 26.0, 24.0` → Tổng `125.00 C`, TB `25.00 C` |
| **BT1.5** | Tổng hợp thông tin ba cảm biến | M4 | 35 phút | Nhập 3 cảm biến (`ST01:24.5, ST02:25.1, ST03:26.3`) → Bảng + TB `25.30 C` |

*(15 phút cuối: kiểm tra, sửa lỗi và tổng kết.)*

---

## 3. Tóm tắt 3 bài tập về nhà

- **HW1.1 (Củng cố):** Nhập riêng 5 giá trị ADC (`500, 1200, 2000, 2800, 3500`), tính 5 điện áp (`0.403, 0.967, 1.612, 2.256, 2.821 V`) và điện áp trung bình (`1.612 V`).
- **HW1.2 (Vận dụng):** Nhập riêng 5 phép đo nhiệt độ (`23.8, 24.2, 24.5, 25.1, 24.9 °C`), tính tổng (`122.50 C`), trung bình (`24.50 C`) và độ chênh lệch $t_5 - t_1 = 1.10\text{ }^\circ\text{C}$.
- **HW1.3 (Cầu nối sang Buổi 2):** Phân tích 5 đầu vào (`2500`, `abc`, `-10`, `5000`, `2500.5`), phân biệt rõ **lỗi kiểu dữ liệu** với **lỗi miền giá trị** và đề xuất quy trình kiểm tra trước khi tính (chưa viết mã `if` hay `try-except`).
