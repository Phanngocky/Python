# BUỔI 04 – XÂY DỰNG VÀ SỬ DỤNG HÀM TRONG PYTHON

- **Liên kết lý thuyết:** [Chương 5 – Hàm trong Python và Tổ chức chương trình xử lý dữ liệu đo](../../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (PBL + Lớp học đảo ngược)
- **Trọng tâm:** `def`, tham số/đối số, `return` vs `print()`, `None` khi List rỗng, phạm vi biến cơ bản và phân rã chương trình bằng `main()`.
- **Giới hạn kiến thức:** Không yêu cầu đệ quy, `lambda`, decorator, OOP/class, đóng gói module hay đọc/ghi tệp `open()` (học ở Buổi 05).

---

## 1. Danh mục 8 tệp chuẩn bàn giao

| STT | Tệp | Mô tả |
| :-: | :--- | :--- |
| 1 | `01_Theory.docx` | Tài liệu lý thuyết định hướng (1 tiết) |
| 2 | `02_Lecture_Examples.ipynb` | 5 ví dụ giảng viên (`VD4.1` → `VD4.5`) đã chạy kèm kết quả thực |
| 3 | `03_Class_Exercises.docx` | 5 bài thực hành tại lớp (`BT4.1` → `BT4.5`, 100% tiếng Việt) |
| 4 | `04_Homework.docx` | 3 bài tập về nhà (`HW4.1` → `HW4.3`, có bài cầu nối sang Buổi 05) |
| 5 | `05_Data_Standard.docx` | Chuẩn ADC 12 bit (`V_ref = 3.3 V`), ngưỡng điện áp và ghi nhận hiệu chỉnh P1 |
| 6 | `06_Answer_Key.ipynb` | Đáp án tham khảo giảng viên (`BT4.1`–`BT4.5`, `HW4.1`–`HW4.2`) đã thực thi |
| 7 | `07_Test_Cases.xlsx` | Ma trận `16/16` ca kiểm thử đơn vị (đều đạt `PASS`) |
| 8 | `08_Teaching_Guide.docx` | Kịch bản 45 phút lý thuyết, 135 phút thực hành và 9 tiêu chí quan sát |

---

## 2. Tóm tắt bài tập thực hành tại lớp (`BT4.1` → `BT4.5`)

- **BT4.1:** Viết hàm `adc_to_voltage(adc_value)` chuyển đổi `[1250, 2100, 3050, 4095, 0]` (`1.007 V`, `1.692 V`, `2.458 V`, `3.300 V`, `0.000 V`).  
  *Hàm / cú pháp gợi ý:* `def`, `return`, `for`, `print`, f-string (`:.3f`).
- **BT4.2:** Hoàn thiện mã khuyết hàm `classify_voltage(voltage)` (`LOW < 3.0`, `NORMAL [3.0, 3.3]`, `HIGH > 3.3`) trên 7 mẫu điện áp (`LOW = 2`, `NORMAL = 4`, `HIGH = 1`).  
  *Hàm / cú pháp gợi ý:* `def`, `if/elif/else`, `return`, `for`, `print`.
- **BT4.3:** Viết hàm `count_alerts(values, threshold)` đếm số mẫu lớn hơn chặt (`>`) ngưỡng `30 °C` (`4` mẫu) và `35 °C` (`1` mẫu).  
  *Hàm / cú pháp gợi ý:* `def`, tham số `(values, threshold)`, `for`, `if (>)`, `return`.
- **BT4.4:** Xây dựng bộ 4 hàm thống kê (`calculate_total`, `calculate_average`, `find_max`, `find_min`) bằng vòng lặp trên 8 mẫu nhiệt độ (`tổng = 236.0 °C`, `TB = 29.50 °C`, `min = 26.1 °C`, `max = 32.4 °C`).  
  *Hàm / cú pháp gợi ý:* `def`, `for`, `len`, `return`, `None`.
- **BT4.5:** Tích hợp 4 hàm trong `main()` phân tích 6 mẫu ADC (`TB = 1.950 V`, `2` mẫu vượt `2.5 V`).  
  *Hàm / cú pháp gợi ý:* `def`, `main()`, `append`, `for`, `if/elif/else`, `return`, `None`.

---

## 3. Nhật ký chạy mẫu bài tích hợp `BT4.5`

<pre>
ADC = 2500 -> 2.015 V | Trạng thái: LOW
ADC = 3120 -> 2.514 V | Trạng thái: LOW
ADC = 1800 -> 1.451 V | Trạng thái: LOW
ADC = 3000 -> 2.418 V | Trạng thái: LOW
ADC =    0 -> 0.000 V | Trạng thái: LOW
ADC = 4095 -> 3.300 V | Trạng thái: NORMAL
Điện áp trung bình: 1.950 V
Số mẫu vượt ngưỡng 2.5 V: 2
</pre>
