# TỪ ĐIỂN DỮ LIỆU CHUẨN – HỆ THỐNG 12 TRẠM GIÁM SÁT & ĐIỀU KHIỂN TƯỚI TỰ ĐỘNG

## 1. Mô hình hai chức năng của mỗi trạm cảm biến (`S01`–`S12`)
1. **Thu thập dữ liệu môi trường:** đo nhiệt độ môi trường (`Temperature_C`, `°C`) và **độ ẩm đất** (`Humidity_pct`, `%`, phân biệt với độ ẩm không khí `%RH`).
2. **Giám sát và điều khiển thiết bị:** khi độ ẩm đất thấp hơn ngưỡng tưới (`< 45.0 %`), bộ điều khiển kích hoạt máy bơm DC `12 V` (`Pump_Status = ON`) và ghi nhận điện áp cấp (`Voltage_V`, `V`), dòng điện tiêu thụ (`Current_A`, `A`).

## 2. Cấu trúc tệp `measurements.csv` (288 bản ghi = 12 trạm × 24 giờ)
| Cột | Kiểu | Đơn vị | Ý nghĩa |
| :--- | :---: | :---: | :--- |
| `Timestamp` | `str` | — | Thời điểm đo (`00:00` → `23:00`) |
| `Station_ID` | `str` | — | Mã trạm (`S01`–`S12`) |
| `Temperature_C` | `float` | `°C` | Nhiệt độ môi trường tại trạm |
| `Humidity_pct` | `float` | `%` | Độ ẩm đất (cảm biến độ ẩm đất đã quy đổi `%`) |
| `Voltage_V` | `float` | `V` | Điện áp cấp cho máy bơm / tải DC (`~11.6–12.1 V`) |
| `Current_A` | `float` | `A` | Dòng điện tiêu thụ (`~0.05 A` khi `OFF`, `0.70–1.18 A` khi `ON`) |
| `Pump_Status` | `str` | — | Trạng thái máy bơm (`ON` / `OFF`) |

> **Công thức công suất điện (tải DC):** $P = U \times I$ (`W`) là công suất tức thời theo mô hình tải DC đơn giản. Với động cơ xoay chiều (AC), cần xét thêm hệ số công suất $\cos\varphi$ và phép đo công suất tác dụng thực.
