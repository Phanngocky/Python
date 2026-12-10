# BUỔI 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

5 bài tập chuẩn 6 thành phần (giữ lại biểu đồ 3 đại lượng & xuất báo cáo TXT từ Lab 8 gốc)


### Danh mục 5 bài tập trên lớp


| Mã bài | Mức độ | Yêu cầu chính & Sản phẩm |
| --- | --- | --- |
| BT10.1 | Bắt buộc | Line Chart nhiệt độ 24 giờ [24.0..25.0] °C; có marker, lưới, đơn vị, nhận xét giờ max/min -> bt10_1_line_24h.png |
| BT10.2 | Bắt buộc | 3 đại lượng (Nhiệt độ, Độ ẩm, Ánh sáng) trạm S01 trên plt.subplots(3,1) (không gộp trục tung) -> bt10_2_three_quantities_s01.png |
| BT10.3 | Bắt buộc | So sánh 3 trạm S01, S02, S03: Line Chart 24h + Bar Chart trung bình -> bt10_3_compare_s01_s02_s03.png |
| BT10.4 | Nâng cao | Histogram trên đủ 288 mẫu (12 trạm × 24h), so sánh bins=10 và 20, phân biệt Histogram vs Bar -> bt10_4_histogram_288.png |
| BT10.5 | Tích hợp | Đồ thị giám sát có ngưỡng 32°C, không nối mẫu lỗi 62°C vào đường hợp lệ, lưu PNG & báo cáo TXT -> bt10_5_monitoring_alert.png |

---

## PHẦN B. BÀI TẬP VỀ NHÀ

3 bài tập củng cố 3 đại lượng, so sánh 12 trạm và xuất đồ thị giám sát


### Danh mục 3 bài tập về nhà


| Mã bài | Yêu cầu thực hiện |
| --- | --- |
| HW10.1 | Vẽ 3 đồ thị riêng cho nhiệt độ, độ ẩm, ánh sáng (24h) của trạm S04 và nhận xét xu hướng. |
| HW10.2 | Tính nhiệt độ trung bình cả 12 trạm, sắp xếp và vẽ Bar Chart; xác định trạm cao nhất/thấp nhất. |
| HW10.3 | Vẽ đồ thị giám sát có đường ngưỡng, đánh dấu bất thường, lưu file ảnh PNG và viết nhận xét kỹ thuật. |
