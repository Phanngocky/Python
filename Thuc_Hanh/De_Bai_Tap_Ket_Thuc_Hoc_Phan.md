# BÀI TẬP KẾT THÚC HỌC PHẦN PYTHON

> **Lưu ý phát hành:** Đề bài **chỉ công bố khi giảng viên giao bài** (Rubric đánh giá chi tiết đã được công bố từ đầu học phần tại [`README.md#rubric-đánh-giá-project-cuối-kỳ`](README.md#rubric-đánh-giá-project-cuối-kỳ)).

**Tên bài tập:** Xây dựng chương trình quản lý và phân tích dữ liệu hệ thống 12 trạm cảm biến.

---

## 1. Dữ liệu đầu vào

Sinh viên xây dựng chương trình Python để tạo và xử lý dữ liệu mô phỏng cho **hệ thống 12 trạm cảm biến giám sát độ ẩm đất và điều khiển máy bơm tưới DC 12 V** bố trí trong một khu vực hình chữ nhật (**4 cột × 3 hàng**, `S01`–`S12`, mỗi trạm quản lý 01 máy bơm riêng `P01`–`P12`).

Chương trình cần tạo hai tệp dữ liệu chuẩn:

- **`stations.csv`** (12 dòng × 6 cột): `Station_ID, X_m, Y_m, Pump_ID, Pump_RatedVoltage_V, Pump_RatedCurrent_A` (tọa độ `X_m ∈ {10, 20, 30, 40} m`, `Y_m ∈ {10, 20, 30} m`, thông số giả định mô phỏng `12.0 V`, `1.5 A`).
- **`measurements.csv`** (`12 trạm × 30 ngày × 24 giờ = 8.640` bản ghi × 8 cột, chu kỳ lấy mẫu `1 giờ`, sắp xếp theo `(Timestamp, Station_ID)`): `Sample_ID, Timestamp, Station_ID, Temperature_C, SoilMoisture_pct, Pump_Command, Pump_Voltage_V, Pump_Current_A`.

**Quy định tạo dữ liệu mô phỏng:**
- Nhiệt độ môi trường (`Temperature_C`, `°C`): biến thiên có quy luật ngày–đêm hợp lý trong miền vật lý (ví dụ `18 – 38 °C`).
- Độ ẩm đất (`SoilMoisture_pct`, `%`): biến thiên liên tục theo thời gian trong `[0, 100]%`.
- Lệnh điều khiển máy bơm (`Pump_Command`): áp dụng mô hình vùng trễ đơn giản hóa (`<= 30% → ON`, `>= 40% → OFF`, trong `(30%, 40%)` giữ trạng thái mẫu trước đó; mẫu đầu tiên `<= 30% → ON`, `> 30% → OFF`).
- Thông số điện tại đầu vào máy bơm: khi `OFF` thì `Pump_Voltage_V = 0.00 V`, `Pump_Current_A = 0.00 A`; khi `ON` thì nằm trong khoảng mô phỏng bình thường (`11.4 – 12.6 V`, `1.20 – 1.80 A`, có thể chèn có chủ đích một vài mẫu bất thường có ghi chú để kiểm thử).
- Lưu ý: dùng `ON_Samples` (số mẫu ghi nhận lệnh `ON`) và công suất tức thời `P = U × I` (`W`), không tự suy diễn thời gian chạy thực tế hay điện năng (`Wh`) khi chưa có trường thời lượng chạy.

---

## 2. Yêu cầu thực hiện

### Version 1 – Tạo và quản lý dữ liệu (4,5 điểm)
- Tạo hai tệp `stations.csv` và `measurements.csv` theo đúng cấu trúc quy định.
- Đọc và tổ chức dữ liệu bằng `Dictionary` kết hợp `List`.
- Xây dựng menu cho phép chọn trạm (`S01`–`S12`), thông số đo và khoảng thời gian (theo ngày/giờ).
- Hiển thị dữ liệu đã chọn và tính `Min`, `Max`, `Average` (kèm đơn vị chuẩn).
- Kiểm tra dữ liệu nhập từ người dùng và xử lý lỗi cơ bản (mã trạm không tồn tại, khoảng thời gian sai, nhập sai kiểu).

### Version 2 – Xử lý và tổng hợp dữ liệu (1,5 điểm)
- Lọc, tìm kiếm và sắp xếp dữ liệu theo tiêu chí kỹ thuật (ví dụ lọc mẫu đất khô `<= 30%`, lọc lệnh `ON`, tìm kiếm theo ngưỡng).
- Tính toán, thống kê (`Temp_Mean`, `Moist_Mean`, `ON_Samples`, công suất tức thời TB khi `ON`) và xếp hạng 12 trạm.
- Xuất báo cáo tổng hợp ra tệp `TXT`.
- Hỗ trợ cả hai chế độ ghi mới (`mode="w"`) và ghi nối tiếp (`mode="a"`) cho tệp báo cáo.

### Version 3 – Trực quan hóa dữ liệu một trạm (1,0 điểm)
- Cho phép chọn một trạm và một thông số đo (kèm khoảng thời gian phù hợp để đồ thị dễ quan sát).
- Vẽ biểu đồ đường (`Line`) và biểu đồ phân tán (`Scatter`).
- Đánh dấu nổi bật giá trị `Min` và `Max` trên biểu đồ.
- Hiển thị đầy đủ tiêu đề, nhãn trục, đơn vị, lưới và chú giải.

### Version 4 – So sánh dữ liệu nhiều trạm (1,0 điểm)
- Cho phép chọn tối đa `4` trạm để so sánh.
- Biểu diễn diễn biến dữ liệu theo thời gian của các trạm đã chọn.
- Xây dựng biểu đồ cột (`Bar`) so sánh giá trị trung bình giữa các trạm.
- Sử dụng `Subplot` để hiển thị ít nhất hai thông số khác đơn vị trên các trục độc lập (không trộn đơn vị trên cùng một trục tung).

### Version 5 – Tích hợp chương trình (2,0 điểm)
- Tích hợp toàn bộ các chức năng từ Version 1 đến Version 4 vào một chương trình thống nhất.
- Hiển thị sơ đồ bố trí 12 trạm trên khu vực hình chữ nhật.
- Đọc tọa độ `(X_m, Y_m)` trực tiếp từ `stations.csv`.
- Sử dụng `imshow()`, `scatter()` và `text()` để biểu diễn nền phân bố, vị trí và nhãn 12 trạm.
- Xác định và đánh dấu nổi bật trạm có nhiệt độ trung bình cao nhất.
- Xây dựng giao diện menu rõ ràng để truy cập đầy đủ các chức năng và thoát chương trình an toàn.

---

## 3. Yêu cầu chung

- Sử dụng các kiến thức Python đã học trong học phần (`Python cơ bản`, `List/Dictionary`, `TXT/CSV`, `NumPy`, `Matplotlib`, `Pandas`).
- Chương trình được tổ chức thành các hàm có chức năng rõ ràng, tách biệt khâu đọc dữ liệu, xử lý và hiển thị.
- Toàn bộ dữ liệu xử lý và trực quan hóa phải được đọc từ tệp CSV; **không** khai báo cố định (hard-code) dữ liệu đo và tọa độ trạm bên trong các hàm xử lý.
- Có kiểm tra dữ liệu đầu vào và xử lý các trường hợp không hợp lệ (tránh dừng chương trình đột ngột).
- Chương trình phải chạy ổn định và có kết quả kiểm chứng cụ thể.

---

## 4. Sản phẩm cần nộp

Sinh viên đóng gói và nộp lên hệ thống LMS theo đúng thời gian quy định gồm:
1. Mã nguồn chương trình Python (`.py` hoặc `.ipynb`).
2. Hai tệp dữ liệu CSV (`stations.csv` và `measurements.csv`).
3. Tệp báo cáo văn bản `TXT` do chương trình xuất ra.
4. Các tệp ảnh biểu đồ kết quả (độ phân giải rõ nét).
5. Tệp `README.md` hướng dẫn cài đặt thư viện và cách chạy chương trình.

---

## 5. Đánh giá

| Nội dung | Điểm tối đa |
| :--- | :---: |
| Sản phẩm Project ($P_{\text{sản phẩm}}$) | **10,0** |
| Vấn đáp, bảo vệ sản phẩm | **8,0** |
| Sáng tạo, mở rộng và cải tiến | **2,0** |
| **Điểm phần đánh giá cá nhân ($P_{\text{cá nhân}}$)** | **10,0** |

Điểm cuối cùng:

$$
P = \frac{P_{\text{sản phẩm}} + P_{\text{cá nhân}}}{2}
$$

Chi tiết các tiêu chí chấm điểm và thang mức độ xem tại [Rubric đánh giá Project cuối kỳ](README.md#rubric-đánh-giá-project-cuối-kỳ).
