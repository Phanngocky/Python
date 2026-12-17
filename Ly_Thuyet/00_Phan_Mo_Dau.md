# PHẦN MỞ ĐẦU: LẬP TRÌNH PYTHON VÀ XỬ LÝ DỮ LIỆU KỸ THUẬT CHO SINH VIÊN NGÀNH ĐIỆN TỬ

## 1. Lời nói đầu
Trong kỹ thuật Điện – Điện tử hiện đại, dữ liệu đo lường từ cảm biến, bộ biến đổi tương tự – số (`ADC`), bo mạch vi điều khiển và hệ thống giám sát ngày càng đa dạng và có quy mô lớn. **Python** trở thành công cụ tiêu chuẩn nhờ cú pháp sáng rõ, hệ sinh thái thư viện khoa học mạnh mẽ (`NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`) và khả năng chuyển đổi nhanh từ bài toán tính toán mạch cơ bản sang quy trình phân tích – trực quan hóa – dự báo dữ liệu hoàn chỉnh.

Giáo trình này được biên soạn theo định hướng **học qua bài toán kỹ thuật (PBL)** kết hợp **lớp học đảo ngược**: mỗi buổi học trên lớp gồm **1 tiết chốt kiến thức trọng tâm + 3 tiết thực hành**, đi kèm hệ thống **12 Chương lý thuyết độc lập** đủ chiều sâu để sinh viên tự đọc trước, thực hành tại lớp và tra cứu lâu dài trong các đồ án, nghiên cứu khoa học chuyên ngành.

## 2. Đối tượng và phạm vi sử dụng
- **Đối tượng:** Sinh viên năm thứ hai ngành Điện tử, Điện tử – Viễn thông, Kỹ thuật máy tính và các ngành kỹ thuật liên quan, mới làm quen với lập trình Python. Sinh viên **đã được học qua ngôn ngữ lập trình C** (đã làm quen với các khái niệm kiểu dữ liệu, khai báo biến, biến cục bộ/toàn cục, lưu đồ thuật toán, cấu trúc điều kiện và vòng lặp, dù mức độ thành thạo có thể khác nhau). Do đó, giáo trình không lặp lại các khái niệm nhập môn quá sơ khai mà tập trung làm rõ **điểm khác biệt giữa Python và C** (kiểu động, cú pháp thụt lề, quản lý cấu trúc dữ liệu bậc cao và hệ sinh thái thư viện khoa học).
- **Phạm vi (phân loại 3 mức):**
  - *Bắt buộc:* lập trình Python nền tảng, xử lý tệp `TXT/CSV`, tổ chức dữ liệu (`Dictionary`, Python thuần), `NumPy`, `Matplotlib`, `Pandas`, phân tích chuỗi thời gian (`rolling`), hồi quy tuyến tính cơ bản (`np.polyfit()`).
  - *Mở rộng:* tối ưu hóa kỹ thuật (tuyến cáp ngang tối ưu, `Dijkstra`), `sklearn.LinearRegression`.
  - *Định hướng (không đặt thành chuẩn đầu ra):* khái niệm Học sâu (*Deep Learning*); không đưa thị giác máy tính (`OpenCV`, `CNN`) hay huấn luyện mạng nơ-ron sâu vào phạm vi bắt buộc.

## 3. Mục tiêu học tập toàn học phần
Sau khi hoàn thành giáo trình, sinh viên có khả năng:
1. Viết, giải thích và kiểm thử được các chương trình sử dụng cấu trúc lập trình cơ bản của Python (biến, kiểu dữ liệu, điều kiện, vòng lặp, chuỗi, danh sách, hàm).
2. Xây dựng chương trình tính toán các đại lượng kỹ thuật Điện – Điện tử (định luật Ohm, công suất tức thời, chuyển đổi đơn vị, quy đổi `ADC`) thông qua mô hình **hệ thống 12 trạm giám sát độ ẩm đất và điều khiển máy bơm tưới DC 12 V**.
3. Đọc, ghi, tổ chức và kiểm định được dữ liệu đo lường bằng `TXT/CSV`, `Dictionary` và quy trình Python thuần.
4. Sử dụng `NumPy` để tính toán vectơ hóa, lọc theo mặt nạ logic và phân biệt dữ liệu ngoài giới hạn kỹ thuật với dấu hiệu bất thường thống kê.
5. Sử dụng `Matplotlib` để lựa chọn đúng biểu đồ kỹ thuật và viết nhận xét định lượng từ kết quả đo.
6. Sử dụng `Pandas` để quản lý, kiểm kê/xử lý dữ liệu thiếu có căn cứ và tổng hợp dữ liệu bảng nhiều trạm.
7. Tích hợp thành quy trình hoàn chỉnh từ đầu vào đa nguồn đến báo cáo, dự báo tuyến tính cơ bản và phân tích được giới hạn khoa học của mô hình.

## 4. Hướng dẫn sử dụng giáo trình và quy định tham gia học phần
- Giáo trình lý thuyết (**12 Chương**) và hệ thống thực hành (**12 Buổi**) liên kết chặt chẽ nhưng tổ chức độc lập tương đối: một kiến thức (ví dụ `Matplotlib` hoặc hàm cơ bản) có thể được sử dụng sớm trong bài thực hành theo mã mẫu có hướng dẫn, sau đó được giải thích đầy đủ bản chất, nguyên lý và lỗi thường gặp tại chương lý thuyết tương ứng.
- Sinh viên cần đọc trước mục tiêu, nguyên lý và ví dụ của chương liên quan trước giờ lên lớp, tự chạy lại toàn bộ mã nguồn ví dụ và kiểm tra câu hỏi ôn tập cuối chương.
- **Quy định thực hành bắt buộc và điều kiện dự thi cuối kỳ:**
  - Sinh viên **bắt buộc mang theo máy tính cá nhân** trong mỗi buổi học để thực hành, hoàn thành bài tập tại lớp và **nộp bài lên hệ thống LMS theo đúng thời gian quy định**.
  - Sinh viên **phải thực hiện và nộp đầy đủ các bài tập về nhà bắt buộc sau mỗi buổi học** (**Bài A – Củng cố** và **Bài C – Chuẩn bị buổi sau**; **Bài B – Mở rộng** khuyến khích phân hóa năng lực) theo tiến độ trên LMS; việc hoàn thành đầy đủ Bài A và Bài C của 12 buổi được áp dụng làm điều kiện tham gia báo cáo đồ án (*Project*) theo đúng đề cương học phần và quy chế đánh giá đã phê duyệt.

## 5. Quy ước dữ liệu và mô hình kỹ thuật xuyên suốt học phần
- **Bối cảnh xuyên suốt:** Hệ thống giám sát gồm **12 trạm cảm biến** (`S01`–`S12`) bố trí theo lưới hình chữ nhật **4 cột × 3 hàng** ($X_m \in \{10, 20, 30, 40\}$, $Y_m \in \{10, 20, 30\}$, đơn vị `m`), mỗi trạm quản lý **01 máy bơm tưới DC 12 V riêng** (`P01`–`P12`, thông số giả định mô phỏng: điện áp định mức `12.0 V`, dòng điện định mức `1.5 A`). Không sử dụng tên thành phố hoặc địa danh có thật.
- **Cấu trúc tệp CSV chuẩn (`Thuc_Hanh/data/He_12_Tram/`):**
  - `stations.csv` (`12 dòng × 6 cột`): `Station_ID,X_m,Y_m,Pump_ID,Pump_RatedVoltage_V,Pump_RatedCurrent_A`.
  - `measurements.csv` (`288 dòng × 8 cột`, sắp xếp theo `(Timestamp, Station_ID)`): `Sample_ID,Timestamp,Station_ID,Temperature_C,SoilMoisture_pct,Pump_Command,Pump_Voltage_V,Pump_Current_A`.
  - `measurements_missing.csv` (`288 dòng × 8 cột`): giữ nguyên 288 dòng để đối chiếu 1–1, gồm `22` dòng có lỗi cố ý thuộc 5 nhóm (8 ô trống, 2 sai kiểu `"ERR"`/`"N/A"`, 3 ngoài miền, 2 mã trạm `S99` thay thế 2 dòng của `S01` nên `S01` còn `22` bản ghi, và 7 mẫu bất đồng bộ lệnh–điện).
  - `adc_measurements.csv` (`288 dòng × 5 cột`): `Sample_ID,Timestamp,Station_ID,ADC_Value,Sensor_Output_V` (tách biệt hoàn toàn điện áp tín hiệu cảm biến `0–3.3 V` với điện áp máy bơm `Pump_Voltage_V` xấp xỉ `12 V`).
  - `station_graph.csv` (`21 cạnh × 3 cột`): `Source,Target,Distance_m`.
- **Phân biệt chu kỳ lấy mẫu và thời gian chạy:** Chu kỳ ghi nhận dữ liệu vào CSV là `1 giờ/mẫu`, **không** đồng nghĩa bộ điều khiển chỉ đóng/ngắt mỗi giờ hay máy bơm chạy liên tục suốt 1 giờ khi bản ghi có `Pump_Command = ON`. Dùng **`ON_Samples` / `ON_Sample_Count`** (số mẫu ghi nhận lệnh `ON`) và **công suất tức thời DC** $P = U \times I$ (`W`); không suy diễn điện năng (`Wh`) nếu đề bài không cung cấp thời gian chạy thực tế.
- **Quy ước điều khiển vùng trễ & 3 lớp thông tin:** `SoilMoisture_pct <= 30% → ON`, `>= 40% → OFF`, trong `(30%, 40%)` giữ lệnh trước đó (mẫu đầu: `<= 30% → ON`, `> 30% → OFF`). Phân biệt độc lập 3 lớp: môi trường (`SoilMoisture_pct`, `Temperature_C`), lệnh điều khiển (`Pump_Command`) và giám sát điện (`Pump_Voltage_V`, `Pump_Current_A`; khi `OFF` bằng `0 V, 0 A`; khi `ON` trong khoảng mô phỏng bình thường `11.4–12.6 V`, `1.20–1.80 A`).
- **Quy ước ADC $N$ bit (mặc định 12 bit):** Mã nguyên `0` đến $2^N - 1$ (`0–4095`), $V_{\text{ref}} = 3{,}3\text{ V}$, mô hình quy đổi tuyến tính xấp xỉ theo quy ước hai điểm cuối $V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$.
- **Quy ước độ lệch chuẩn:** Ghi rõ `ddof=0` (tổng thể, mặc định của `NumPy`) hay `ddof=1` (mẫu, mặc định của `Pandas`) trong mọi ví dụ có tính toán số.
- **Quy ước phân biệt 3 loại ngưỡng (không dùng một khoảng giá trị thay thế cho cả ba mục đích):**
  1. *Miền làm việc/hợp lệ của cảm biến thực tế:* phụ thuộc datasheet của từng loại cảm biến cụ thể.
  2. *Miền giá trị hợp lệ của bộ dữ liệu mô phỏng:* ví dụ `Temperature_C` trong `[0, 50] °C`, `SoilMoisture_pct` trong `[0, 100]%`, `ADC_Value` trong `[0, 4095]`.
  3. *Ngưỡng cảnh báo hoặc ngưỡng điều khiển:* ví dụ cảnh báo nhiệt độ `> 32 °C` / `> 35 °C`, hoặc quy tắc vùng trễ điều khiển `30% / 40%`.
- **Quy ước bảo toàn dữ liệu:** Không ghi đè tệp đo gốc trong `data/He_12_Tram/`; mọi kết quả lọc, thống kê và biểu đồ xuất sang tệp đầu ra độc lập.
