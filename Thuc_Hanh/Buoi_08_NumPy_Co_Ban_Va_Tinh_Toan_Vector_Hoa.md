# BUỔI 08: NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Cấu trúc chuẩn 6 thành phần: Bối cảnh – Dữ liệu – Mục tiêu – Yêu cầu – Đầu ra – Câu hỏi phân tích


### Danh mục 5 bài tập (Tiết 1: BT8.1–8.2 | Tiết 2: BT8.3 | Tiết 3: BT8.4–8.5)


| Mã bài | Mức độ | Bối cảnh & Dữ liệu đầu vào | Yêu cầu chính & Đầu ra | Câu hỏi phân tích |
| --- | --- | --- | --- | --- |
| BT8.1 | Bắt buộc | 24 mẫu nhiệt độ (24.5 → 31.5 °C) của 1 trạm. | Tạo temperature_array; in dtype, ndim, size, shape; so sánh list vs ndarray. | Vì sao nên dùng NumPy khi xử lý dữ liệu đo lớn? |
| BT8.2 | Bắt buộc | Kế thừa mảng 24 mẫu của BT8.1. | Lấy mẫu đầu, cuối, lần đo thứ 10 (index 9), 6 đầu, 6 cuối, lần 5–12 (4:12), các thời điểm chẵn. | Quy đổi giữa thứ tự lần đo (1-based) và chỉ số mảng (0-based)? |
| BT8.3 | Bắt buộc | 12 mẫu điện áp [1.02..1.08] V có sai lệch hệ thống 0.02 V. | Tính V_corrected = V - 0.02, mảng sai lệch, khuếch đại ×2, in bảng so sánh trước/sau. | Điều gì xảy ra nếu trừ 0.02 trực tiếp trên list Python? |
| BT8.4 | Bắt buộc | 12 mẫu ADC 12 bit [1250..2200], Vref=3.3 V. | Chuyển V = ADC/4095*3.3; tính mean, max, min, std (ddof=0); in bảng ADC–V. | Ý nghĩa kỹ thuật của giá trị trung bình và độ lệch chuẩn? |
| BT8.5 | Tích hợp | 24 mẫu nhiệt độ, độ ẩm, ánh sáng của trạm S01 (data/measurements.csv). | Tạo 3 mảng; kiểm tra cùng kích thước (24); tính mean/min/max/std từng đại lượng; xuất báo cáo. | Đại lượng nào có độ biến thiên lớn nhất trong ngày? |

---

## PHẦN B. BÀI TẬP VỀ NHÀ

3 bài tập củng cố vector hóa và cầu nối sang Buổi 09


### Danh mục 3 bài tập về nhà


| Mã bài | Mục đích | Yêu cầu thực hiện |
| --- | --- | --- |
| HW8.1 | Củng cố tạo mảng, truy cập & thống kê | Phân tích 24 mẫu nhiệt độ và độ ẩm của trạm S02; trích xuất ca sáng/chiều và tính thống kê. |
| HW8.2 | Củng cố phép toán vector hóa | Chuyển đổi ADC sang điện áp bằng 2 cách (vòng lặp for vs NumPy) trên cùng bộ dữ liệu; kiểm chứng bằng np.testing.assert_allclose(). |
| HW8.3 | Cầu nối sang lọc dữ liệu Buổi 09 | Tạo 3 mảng song song (Station_ID, Temperature_C, Voltage_V) cùng số phần tử và kiểm tra liên hệ theo chỉ số (chưa yêu cầu lọc phức tạp). |
