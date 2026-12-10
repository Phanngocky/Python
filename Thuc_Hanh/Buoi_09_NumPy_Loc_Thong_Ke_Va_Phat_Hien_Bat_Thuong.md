# BUỔI 09: NUMPY – LỌC, PHÂN LOẠI VÀ KIỂM TRA CHẤT LƯỢNG DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

5 bài tập chuẩn hóa 6 thành phần (Tiết 1: BT9.1 | Tiết 2: BT9.2–9.3 | Tiết 3: BT9.4–9.5)


### Danh mục 5 bài tập trên lớp


| Mã bài | Mức độ | Dữ liệu & Quy định | Kết quả tham chiếu kiểm chứng |
| --- | --- | --- | --- |
| BT9.1 | Bắt buộc | 12 mẫu nhiệt độ [24.5..33.0]; lọc T > 30 °C; báo cáo cả chỉ số 0-based và lần đo 1-based. | 6 mẫu (50%), TB = 33.37 °C |
| BT9.2 | Bắt buộc | 14 mẫu nhiệt độ [22.5..33.2]; phân 3 nhóm (<25, 25–32, >32 °C); kiểm tra tổng nhóm = 14 (không chồng lấn). | Thấp: 3 (23.70°C) | BT: 7 (28.64°C) | CB: 4 (33.80°C) |
| BT9.3 | Bắt buộc | 12 mẫu ADC [1250..3100] chứa 5000 và -20; chỉ chuyển đổi sang V sau khi lọc [0, 4095]. | 10 hợp lệ, 2 không hợp lệ (5000, -20 tại idx 8, 9) |
| BT9.4 | Nâng cao | 12 mẫu điện áp [1.02..1.05] chứa 2.95 và 0.15; so sánh tiêu chí ±2σ và ±1σ. | ±2σ: 1 mẫu | ±1σ: 2 mẫu (gọi là bất thường thống kê) |
| BT9.5 | Tích hợp | 12 mẫu nhiệt độ [24.8..40.5]; miền kỹ thuật 0–50°C, cảnh báo >35°C; bảo toàn mảng gốc. | 10 hợp lệ (TB=28.56°C), 2 ngoài miền (-5, 52), 2 cảnh báo (39.8, 40.5) |

---

## PHẦN B. BÀI TẬP VỀ NHÀ

3 bài tập củng cố và cầu nối sang bảng dữ liệu Buổi 11


### Danh mục 3 bài tập về nhà


| Mã bài | Nội dung & Yêu cầu |
| --- | --- |
| HW9.1 | Phân loại 24 mẫu điện áp cảm biến thành thấp/bình thường/cao; tính số lượng, tỷ lệ và trung bình từng nhóm. |
| HW9.2 | So sánh tiêu chí ±1σ và ±2σ trên dữ liệu điện áp; giải thích vì sao không thể kết luận mọi mẫu bị đánh dấu đều là lỗi. |
| HW9.3 | Phân tích nhiều cảm biến bằng 2 mảng song song (station_id, temperature) cùng mặt nạ lọc; cầu nối sang Pandas (Buổi 11). |
