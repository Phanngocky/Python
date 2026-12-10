# BUỔI 12 – ỨNG DỤNG PYTHON TRONG PHÂN TÍCH, DỰ BÁO VÀ TỐI ƯU HÓA BÀI TOÁN KỸ THUẬT

- **Liên kết lý thuyết:** [Chương 8 – Trực quan hóa (`Matplotlib`), Dữ liệu bảng (`Pandas`) và Phân tích – Dự báo dữ liệu](../../Ly_Thuyet/Chuong_08_Matplotlib_Pandas_Va_Nhap_Mon_ML_DL/Chuong_08_Matplotlib_Pandas_Va_Nhap_Mon_ML_DL.md)
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Dữ liệu chuẩn:** Mạng lưới 12 trạm cảm biến (`data/stations.csv`, `data/measurements.csv`, `data/station_graph.csv`)
- **Trọng tâm:** `pd.merge()` phát hiện khóa không khớp (`S99`), phân tích chuỗi thời gian (`pd.to_datetime`, `sort_values`), làm mượt trung bình trượt (`rolling`), dự báo bằng **Hồi quy tuyến tính** (chia Train/Test **theo thời gian**, tính **MAE** = `1.11 °C`, **RMSE** = `1.29 °C`), tối ưu hóa tuyến kiểm tra bằng **Dijkstra** (`BT12.5` mở rộng: `S01 → S06 → S07 → S12` = `365 m`) và giới thiệu khái niệm Deep Learning định hướng (không huấn luyện mạng nơ-ron).

---

## Danh mục 8 tệp chuẩn & sản phẩm xuất thực (`output/`)
- `01_Theory.docx`, `02_Lecture_Examples.ipynb`, `03_Class_Exercises.docx`, `04_Homework.docx`, `05_Data_Standard.docx`, `06_Answer_Key.ipynb`, `07_Test_Cases.xlsx` (`6/6 PASS`), `08_Teaching_Guide.docx`.
- Kết quả đã chạy thực: `merged_measurements.csv`, `unmatched_stations.csv`, `hourly_zone_analysis.csv`, `forecast_report.csv`, `bt12_3_trend_smoothing.png`, `bt12_4_linear_forecast.png`, `bt12_5_dijkstra_route.png`.
