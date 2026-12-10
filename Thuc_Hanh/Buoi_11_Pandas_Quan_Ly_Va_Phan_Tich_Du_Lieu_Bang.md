# BUỔI 11: PANDAS – QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 11 – Pandas: Quản lý và phân tích dữ liệu dạng bảng](../Ly_Thuyet/Chuong_11_Pandas_Quan_Ly_Va_Phan_Tich_Du_Lieu_Bang.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

5 bài tập chuẩn 6 thành phần trên bộ dữ liệu 288 bản ghi (measurements.csv & measurements_missing.csv)


### Danh mục 5 bài tập trên lớp


| Mã bài | Mức độ | Yêu cầu chính & Sản phẩm |
| --- | --- | --- |
| BT11.1 | Bắt buộc | Tạo DataFrame từ List & Dictionary (giải thích quan hệ Dictionary ↔ DataFrame, kế thừa Lab 9); lấy cột/hàng, xem shape/columns. |
| BT11.2 | Bắt buộc | Đọc measurements.csv (288×7); head/tail, info, describe, isna, nunique (giải thích vì sao không chỉ dựa vào describe). |
| BT11.3 | Bắt buộc | Lọc S01, lọc T > 30°C & V > 1.3 V, sắp xếp tăng/giảm, tìm max bằng idxmax(), xuất CSV -> bt11_3_filtered_sorted.csv. |
| BT11.4 | Bắt buộc | Đọc measurements_missing.csv; đếm thiếu theo cột (6 Temp, 4 Volt), tách dropna (không fillna(0)), groupby('Station_ID') tính tỷ lệ thiếu. |
| BT11.5 | Tích hợp | Quy trình đầy đủ: đọc → kiểm tra → lọc cảnh báo → tổng hợp theo trạm → xuất temperature_warning.csv & sensor_summary.csv. |

---

## PHẦN B. BÀI TẬP VỀ NHÀ

3 bài tập quản lý điện áp, so sánh 12 trạm và chuẩn bị dữ liệu đầu vào


### Danh mục 3 bài tập về nhà


| Mã bài | Yêu cầu thực hiện |
| --- | --- |
| HW11.1 | Đọc data/voltage_measurements.csv, phân loại điện áp theo ngưỡng, lọc mẫu cao, tính TB theo trạm và xuất kết quả. |
| HW11.2 | Thống kê 12 trạm: số mẫu, nhiệt độ TB/min/max, số mẫu cảnh báo và tỷ lệ cảnh báo trên số mẫu hợp lệ. |
| HW11.3 | Tạo sensor_dataset.csv gồm (Temperature_C, Humidity_pct, Voltage_V, Status), kiểm tra thiếu và thống kê số mẫu từng nhãn (chưa huấn luyện mô hình). |
