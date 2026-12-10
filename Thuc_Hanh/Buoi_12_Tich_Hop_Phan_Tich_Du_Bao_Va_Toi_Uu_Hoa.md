# BUỔI 12: ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ GIẢI QUYẾT BÀI TOÁN KỸ THUẬT

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 12 – Tích hợp quy trình phân tích, dự báo và ứng dụng kỹ thuật](../Ly_Thuyet/Chuong_12_Tich_Hop_Phan_Tich_Du_Bao_Va_Ung_Dung_Ky_Thuat.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

BT12.1–BT12.3 bắt buộc | BT12.4 tích hợp có hướng dẫn | BT12.5 mở rộng riêng (không nằm trong 3 tiết bắt buộc)


### Danh mục 5 bài tập


| Mã bài | Mức độ | Yêu cầu chính & Sản phẩm |
| --- | --- | --- |
| BT12.1 | Bắt buộc | merge(measurements_missing, stations, on='Station_ID', how='outer', indicator=True); kiểm tra cả 3 trường hợp khóa (both, left_only S99, right_only). |
| BT12.2 | Bắt buộc | Phân tích theo 3 góc nhìn: theo trạm (stats_by_station.csv), theo thời gian (stats_by_time.csv) và toàn hệ thống (288 bản ghi). |
| BT12.3 | Bắt buộc | Sắp xếp 24h S01 theo thời gian; tính Moving_Average với rolling(window=3).mean(); vẽ so sánh đường gốc và làm trơn -> bt12_3_moving_average_w3.png. |
| BT12.4 | Tích hợp có hướng dẫn | LinearRegression trên 24h S01: chia theo thời gian 18 mẫu đầu (Train) / 6 mẫu cuối (Test); tính MAE; vẽ & nhận xét giới hạn -> bt12_4_linear_forecast_18_6.png. |
| BT12.5 | Mở rộng riêng | Đọc tọa độ (X, Y) từ stations.csv + kết nối từ station_graph.csv; tính khoảng cách Euclid; tìm đường đi ngắn nhất S01→S12 bằng Dijkstra -> bt12_5_dijkstra_route.png. |

---

## PHẦN B. BÀI TẬP VỀ NHÀ

3 bài tập tổng hợp 12 trạm, dự báo xu hướng và mở rộng đồ thị


### Danh mục 3 bài tập về nhà


| Mã bài | Yêu cầu thực hiện |
| --- | --- |
| HW12.1 | Báo cáo tổng hợp hệ thống 12 trạm: đọc 2 file, merge, kiểm tra mã trạm, thống kê theo trạm, tìm trạm TB cao nhất và xuất CSV. |
| HW12.2 | Chọn một trạm khác (S05), vẽ nhiệt độ 24h, tính trung bình trượt, chạy hồi quy tuyến tính chia 18/6, tính MAE và nhận xét hạn chế. |
| HW12.3 | Mở rộng mạng kết nối trạm: tính trọng số cạnh từ tọa độ (X, Y), tìm đường đi ngắn nhất giữa cặp trạm mới (S01 → S08) và biểu diễn trên sơ đồ. |
