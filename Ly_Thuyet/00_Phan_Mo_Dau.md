# PHẦN MỞ ĐẦU: LẬP TRÌNH PYTHON VÀ XỬ LÝ DỮ LIỆU KỸ THUẬT CHO SINH VIÊN NGÀNH ĐIỆN TỬ

## 1. Lời nói đầu
Trong kỹ thuật Điện – Điện tử hiện đại, dữ liệu đo lường từ cảm biến, bộ biến đổi tương tự – số (`ADC`), bo mạch vi điều khiển và hệ thống giám sát ngày càng đa dạng và có quy mô lớn. **Python** trở thành công cụ tiêu chuẩn nhờ cú pháp sáng rõ, hệ sinh thái thư viện khoa học mạnh mẽ (`NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`) và khả năng chuyển đổi nhanh từ bài toán tính toán mạch cơ bản sang quy trình phân tích – trực quan hóa – dự báo dữ liệu hoàn chỉnh.

Giáo trình này được biên soạn theo định hướng **học qua bài toán kỹ thuật (PBL)** kết hợp **lớp học đảo ngược**: mỗi buổi học trên lớp gồm **1 tiết chốt kiến thức trọng tâm + 3 tiết thực hành**, đi kèm hệ thống **12 Chương lý thuyết độc lập** đủ chiều sâu để sinh viên tự đọc trước, thực hành tại lớp và tra cứu lâu dài trong các đồ án, nghiên cứu khoa học chuyên ngành.

## 2. Đối tượng và phạm vi sử dụng
- **Đối tượng:** Sinh viên năm thứ hai ngành Điện tử, Điện tử – Viễn thông, Kỹ thuật máy tính và các ngành kỹ thuật liên quan, mới làm quen với lập trình Python. Sinh viên **đã được học qua ngôn ngữ lập trình C** nên đã có nền tảng tư duy lập trình cơ bản và hiểu rõ các khái niệm như kiểu dữ liệu, khai báo biến, biến cục bộ, biến toàn cục, lưu đồ thuật toán, cấu trúc điều kiện và vòng lặp. Do đó, giáo trình không lặp lại các khái niệm nhập môn quá sơ khai mà tập trung làm rõ **điểm khác biệt giữa Python và C** (kiểu động, cú pháp thụt lề, quản lý cấu trúc dữ liệu bậc cao và hệ sinh thái thư viện khoa học).
- **Phạm vi:** Tập trung vào lập trình Python nền tảng, xử lý tệp `TXT/CSV`, tổ chức dữ liệu, `NumPy`, `Matplotlib`, `Pandas`, phân tích chuỗi thời gian, hồi quy tuyến tính cơ bản, bài toán tối ưu hóa kỹ thuật (tuyến cáp ngang tối ưu và `Dijkstra` mở rộng) và định hướng khái niệm Học sâu (*Deep Learning*). Không đưa thị giác máy tính (`OpenCV`, `CNN`) hay huấn luyện mạng nơ-ron sâu vào phạm vi bắt buộc.

## 3. Mục tiêu học tập toàn học phần
Sau khi hoàn thành giáo trình, sinh viên có khả năng:
1. Hiểu và vận dụng vững các cấu trúc lập trình cơ bản của Python (biến, kiểu dữ liệu, điều kiện, vòng lặp, chuỗi, danh sách, hàm).
2. Xây dựng chương trình giải quyết các bài toán tính toán kỹ thuật Điện – Điện tử (định luật Ohm, công suất, chuyển đổi đơn vị, quy đổi `ADC`).
3. Tổ chức, đọc, ghi và kiểm định dữ liệu đo lường bằng `TXT/CSV`, `Dictionary` và quy trình Python thuần.
4. Sử dụng `NumPy` để tính toán vectơ hóa, lọc theo mặt nạ logic và phân biệt dữ liệu ngoài giới hạn kỹ thuật với bất thường thống kê.
5. Sử dụng `Matplotlib` để lựa chọn đúng biểu đồ kỹ thuật và diễn giải định lượng kết quả đo.
6. Sử dụng `Pandas` để quản lý, xử lý dữ liệu thiếu có căn cứ và tổng hợp dữ liệu bảng nhiều trạm.
7. Tích hợp thành quy trình hoàn chỉnh từ đầu vào đa nguồn đến báo cáo, dự báo tuyến tính cơ bản và nhận thức rõ giới hạn khoa học của mô hình.

## 4. Hướng dẫn sử dụng giáo trình và quy định tham gia học phần
- Giáo trình lý thuyết (**12 Chương**) và hệ thống thực hành (**12 Buổi**) liên kết chặt chẽ nhưng tổ chức độc lập tương đối: một kiến thức (ví dụ `Matplotlib` hoặc hàm cơ bản) có thể được sử dụng sớm trong bài thực hành theo mã mẫu có hướng dẫn, sau đó được giải thích đầy đủ bản chất, nguyên lý và lỗi thường gặp tại chương lý thuyết tương ứng.
- Sinh viên cần đọc trước mục tiêu, nguyên lý và ví dụ của chương liên quan trước giờ lên lớp, tự chạy lại toàn bộ mã nguồn ví dụ và kiểm tra câu hỏi ôn tập cuối chương.
- **Quy định thực hành bắt buộc và điều kiện dự thi cuối kỳ:**
  - Sinh viên **bắt buộc mang theo máy tính cá nhân** trong mỗi buổi học để thực hành, hoàn thành bài tập tại lớp và **nộp bài lên hệ thống LMS theo đúng thời gian quy định**.
  - Sinh viên **phải thực hiện và nộp đầy đủ bài tập tự nghiên cứu sau mỗi buổi học** theo tiến độ trên LMS; việc hoàn thành đầy đủ chuỗi bài tập này là **điều kiện bắt buộc để được tham gia bài kiểm tra cuối kỳ bằng hình thức báo cáo đồ án (*Project*)**.

## 5. Quy ước trình bày mã nguồn, đơn vị và dữ liệu xuyên suốt
- **Bối cảnh xuyên suốt:** Hệ thống giám sát gồm **12 trạm cảm biến** (`S01`–`S12`) bố trí trong khu vực hình chữ nhật ($X \in \{10, 20, 30, 40\}$, $Y \in \{10, 20, 30\}$, đơn vị `m`), thực hiện **hai chức năng**: (1) **thu thập dữ liệu môi trường** gồm nhiệt độ (`Temperature_C`, `°C`) và **độ ẩm đất** (`Humidity_pct`, `%`, phân biệt với độ ẩm không khí `%RH`); (2) **giám sát và điều khiển thiết bị** (máy bơm tưới DC `12 V`: trạng thái `Pump_Status` `ON/OFF`, điện áp cấp `Voltage_V` `V` và dòng điện tiêu thụ `Current_A` `A`) trong `24` thời điểm (`00:00` → `23:00`) = **`288` bản ghi** (`Timestamp,Station_ID,Temperature_C,Humidity_pct,Voltage_V,Current_A,Pump_Status`). Công suất tiêu thụ tức thời tải DC tính bằng $P = U \times I$ (`W`); với động cơ AC cần xét thêm hệ số công suất $\cos\varphi$. Không sử dụng tên thành phố hoặc địa danh có thật.
- **Quy ước ADC $N$ bit (mặc định 12 bit):** Mã nguyên từ `0` đến $2^N - 1$ (`0–4095`), $V_{\text{ref}} = 3{,}3\text{ V}$, công thức quy đổi toàn thang mã $V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$.
- **Quy ước độ lệch chuẩn:** Ghi rõ `ddof=0` (tổng thể, mặc định của `NumPy`) hay `ddof=1` (mẫu, mặc định của `Pandas`) trong mọi ví dụ có tính toán số.
- **Quy ước bảo toàn dữ liệu:** Không ghi đè tệp đo gốc; mọi kết quả lọc, thống kê và biểu đồ phải xuất sang tệp đầu ra độc lập.
