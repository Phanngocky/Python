# HỒ SƠ ÁNH XẠ 9 LAB GỐC VÀ HIỆU CHỈNH HỆ THỐNG 12 BUỔI THỰC HÀNH

**Học phần:** Python và Ứng dụng (Khối ngành Kỹ thuật Điện – Điện tử, Vi điện tử và các ngành kỹ thuật liên quan)  
**Thời lượng:** 12 buổi × (1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp)  
**Tiến trình năng lực:** Lập trình cơ bản → Tổ chức dữ liệu → Đọc và xử lý tệp → Xử lý dữ liệu số (`NumPy`) → Trực quan hóa (`Matplotlib`) → Quản lý dữ liệu bảng (`Pandas`) → Phân tích xu hướng → Dự báo (`Linear Regression`) → Tối ưu hóa mở rộng (`Dijkstra`).

---

## 1. Nguyên tắc tổ chức Lý thuyết và Thực hành & Phân loại kiến thức (Loại A / B / C)

Lộ trình **Lý thuyết** (8 Chương trong `Ly_Thuyet/`) và **Thực hành** (12 Buổi trong `Thuc_Hanh/`) được tổ chức **độc lập tương đối**, có liên kết chặt chẽ nhưng không ép buộc 1 chương lý thuyết tương ứng 1 buổi thực hành.

Trong mỗi bài thực hành, mọi kiến thức sử dụng đều được phân loại rõ thành 3 nhóm:

| Phân loại | Ý nghĩa | Yêu cầu đối với sinh viên | Nguyên tắc đánh giá |
|---|---|---|---|
| **Loại A – Đã học** | Kiến thức đã được giảng dạy chính thức ở buổi hiện tại hoặc các buổi trước | Hiểu bản chất, tự viết, kiểm thử và giải thích | Nội dung chấm điểm chính |
| **Loại B – Được giới thiệu để vận dụng** | Chưa học chuyên sâu ở lý thuyết nhưng cần dùng trong bài tập; có hướng dẫn ngắn (mục đích, cú pháp, ví dụ, giới hạn) | Vận dụng đúng theo hướng dẫn để hoàn thành bài tập | Chỉ đánh giá mức sử dụng đúng hướng dẫn, không chấm lý thuyết sâu |
| **Loại C – Kiến thức mới / Mở rộng** | Kỹ thuật phức tạp hoặc tích hợp nâng cao (ví dụ: `merge()`, hồi quy tuyến tính, `Dijkstra`) | Làm theo khung mã (starter code) hoặc ví dụ mẫu của giảng viên | Phân hóa / cộng điểm mở rộng, không gây quá tải phần bắt buộc |

**Những nội dung đã loại bỏ dứt khoát khỏi lộ trình:**
- Không đưa OpenCV, xử lý ảnh, ảnh xám/RGB, histogram ảnh, Sobel, Canny hay CNN.
- Không biến Buổi 12 thành buổi huấn luyện mạng nơ-ron sâu (`MLPClassifier` / backpropagation); Deep Learning chỉ giới thiệu ngắn ở mức khái niệm và vai trò chất lượng dữ liệu đầu vào.
- Không sử dụng tên thành phố hoặc quận/huyện có thật; toàn bộ bối cảnh nhiều đối tượng được chuẩn hóa thành **mạng lưới 12 trạm cảm biến (`S01`–`S12`) trong khu vực hình chữ nhật**.

---

## 2. Bảng ánh xạ từ 9 Lab gốc sang 12 Buổi thực hành

Nguồn gốc kiểm kê: `markdown/Lab1.md` đến `markdown/Lab9.md`.

| Lab gốc | Nội dung cốt lõi của Lab gốc | Phân phối vào 12 Buổi | Phương án xử lý | Lý do và điều chỉnh kỹ thuật |
|---|---|---|---|---|
| **Lab 1** (Ex 1–5) | Biến, `input()`, `int()`/`float()`, toán tử số học (`+ - * / // %`), hiển thị kết quả | **Buổi 01** | Giữ, chỉnh ngữ cảnh | Chuyển sang tính toán kỹ thuật: ADC 12 bit ($0\text{–}4095$, $V_{\text{ref}} = 3{,}3\text{ V}$, $V = \text{ADC}/4095 \times 3{,}3$), điện áp, dòng điện, công suất, nhiệt độ; chuẩn hóa đơn vị đo. |
| **Lab 2** (Ex 1–7) | `if/elif/else`, biểu thức so sánh và toán tử logic (`and/or/not`) | **Buổi 02** | Giữ, chỉnh ngữ cảnh | Chuyển từ trò chơi toán học sang phân loại ngưỡng nhiệt độ (thấp/bình thường/cảnh báo), điện áp thấp, kiểm tra giá trị tại đúng biên và điều kiện kết hợp. |
| **Lab 3** (Ex 1–5) | Vòng lặp `while`/`for`, `break`, nhập liệu an toàn, tính tổng/trung bình/min/max | **Buổi 02–03** | Giữ, phân tách hợp lý | Nhập liệu an toàn & vòng lặp `sentinel` củng cố ở Buổi 02; xử lý chuỗi nhiều phép đo và thống kê cơ bản ở Buổi 03. |
| **Lab 4** (Ex 1–10) | Xử lý chuỗi (`split`, `join`, `rfind`) và danh sách (`List`) | **Buổi 03–04** | Giữ, chỉnh ngữ cảnh | Chuyển từ tách đường dẫn tệp sang tách bản ghi cảm biến (`"S01,28.5,3.25"`), chuyển kiểu, quản lý danh sách phép đo và kiểm tra trùng. |
| **Lab 7** (Ex 1–4) | Định nghĩa hàm `def`, tham số, `return`, chuyển đổi nhiệt độ C/F, đệ quy | **Buổi 04** | Chuyển sớm & lược bỏ đệ quy | Đưa hàm lên Buổi 04 (trước xử lý tệp) để sinh viên đóng gói `adc_to_voltage()`, `compute_average()` và tái sử dụng từ Buổi 05–07; bỏ yêu cầu đệ quy bắt buộc. |
| **Lab 5** (Ex 1–6) | Đọc tệp văn bản (`with open`), đếm phần tử, tính trung bình trên `short.txt`/`long.txt` | **Buổi 05** | Giữ, mở rộng chuẩn CSV | Chuẩn hóa đọc/ghi TXT & CSV có dòng tiêu đề, xử lý `FileNotFoundError`, lọc dòng sai định dạng và xuất báo cáo văn bản. |
| **Lab 6** (Ex 1–7) | Đọc dữ liệu nhiều đối tượng (`Da Nang 32.5`, `Ha Noi 34.1`...), quản lý bằng `Dictionary` | **Buổi 06** | Chỉnh ngữ cảnh hoàn toàn | Loại bỏ tên thành phố có thật; thay bằng mạng lưới trạm cảm biến (`S01`–`S12`), tọa độ và đại lượng đo; làm rõ `Dictionary`, `List of Dictionaries` và `Nested Dictionary`. |
| **Lab 9** (Ex 1–3, phần lọc/sắp xếp) | Tạo CSV, lọc điều kiện, tìm cực trị, sắp xếp, thống kê tổng hợp | **Buổi 07**, **Buổi 11**, **Buổi 12** | Tách 3 tầng xoắn ốc | **Buổi 07:** triển khai bằng Python thuần (`List`/`Dict`) làm mốc đối chiếu; **Buổi 11:** triển khai lại bằng `Pandas` trên bộ dữ liệu 12 trạm (576 bản ghi); **Buổi 12:** mở rộng sang phân tích thời gian, xu hướng và dự báo. |
| **Nội dung mới** | Mảng 1 chiều `NumPy`, vector hóa, Boolean Mask và phát hiện bất thường thống kê | **Buổi 08–09** | Bổ sung cốt lõi | Tạo nền tảng xử lý mảng số trước khi học `Matplotlib` (Buổi 10) và `Pandas` (Buổi 11); đối chiếu tốc độ và kết quả với Buổi 07 bằng `np.testing.assert_allclose()`. |
| **Lab 8** (Ex 1–6) | `Matplotlib`: biểu đồ đường, nhiều chuỗi, cột, phân bố | **Buổi 10** | Giữ & nâng cấp phân tích | Gắn trực tiếp dữ liệu mảng Buổi 08–09; bắt buộc tiêu đề, đơn vị, chú giải, đường ngưỡng (`axhline`), **Histogram (`BT10.4`)**, đánh dấu mẫu bất thường (`BT10.5`) và nhận xét kỹ thuật. |
| **Nội dung tích hợp** | Kết hợp bảng (`merge`), chuỗi thời gian, trung bình trượt, hồi quy tuyến tính, `Dijkstra`, giới thiệu DL | **Buổi 12** | Xây dựng lại hoàn chỉnh | Thay hoàn toàn bài huấn luyện `MLPClassifier` cũ bằng quy trình phân tích mạng lưới 12 trạm (576 bản ghi): `merge()` → thời gian → `rolling` → Hồi quy tuyến tính (chia theo thời gian, MAE/RMSE) → `Dijkstra` (mở rộng) → khái niệm Deep Learning định hướng. |

---

## 3. Bộ dữ liệu chuẩn xuyên suốt (Buổi 8–12)

Thư mục dữ liệu dùng chung: [`Thuc_Hanh/data_standard/`](data_standard/) (được đồng bộ vào `Buoi_10/data/`, `Buoi_11/data/`, `Buoi_12/data/`).

- **`stations.csv`**: 12 trạm cảm biến (`S01`–`S12`) phân bố trên khu vực hình chữ nhật $300\text{ m} \times 200\text{ m}$ (`Sensor_ID`, `X`, `Y`, `Area` gồm `Zone_A`, `Zone_B`, `Zone_C`).
- **`measurements.csv`**: **576 bản ghi chuẩn** (12 trạm × 48 thời điểm đo cách nhau 1 giờ, từ `2026-03-01 00:00` đến `2026-03-02 23:00`) + các bản ghi lỗi/thiếu/bất thường/không khớp có chủ đích được ghi rõ trong [`data_standard/Data_Dictionary_12_Stations.md`](data_standard/Data_Dictionary_12_Stations.md).
- **`station_graph.csv`**: Đồ thị có trọng số không âm (khoảng cách mét dọc hành lang kỹ thuật giữa 12 trạm `S01`–`S12`) phục vụ bài toán tối ưu tuyến kiểm tra bằng thuật toán **Dijkstra** (`BT12.5`).

---

## 4. Checklist kiểm tra 14 tiêu chí chuyên môn (Phần VII)

| STT | Tiêu chí chuyên môn | Trạng thái áp dụng |
|---|---|---|
| 1 | Công thức ADC 12 bit thống nhất ($0\text{–}4095$, $V_{\text{ref}} = 3{,}3\text{ V}$, mẫu số `4095`) | Áp dụng xuyên suốt Buổi 01–12 & Chương 1–8 |
| 2 | Mọi đại lượng đo đều kèm đơn vị (`°C`, `V`, `%`, `m`, `bit`) | Đã chuẩn hóa trong bảng, biểu đồ và báo cáo |
| 3 | Thống kê kiểm tra mảng/danh sách rỗng trước khi tính | Áp dụng từ Buổi 03–12 |
| 4 | Lọc NumPy dùng `&`, `\|`, `~` có ngoặc đơn và giữ vị trí mẫu (`np.where`) | Bắt buộc ở Buổi 09 |
| 5 | Phân biệt rõ 3 nhóm: vượt ngưỡng cảnh báo, ngoài phạm vi kỹ thuật, bất thường thống kê ($|x_i-\mu|>k\sigma$) | Bắt buộc ở Buổi 09, 10, 11 |
| 6 | Biểu đồ Matplotlib đủ tiêu đề, nhãn trục + đơn vị, chú giải, đường ngưỡng và nhận xét | Bắt buộc ở Buổi 10, 12 |
| 7 | Pandas kiểm tra `dtypes`, `isna()`, khóa nhận diện (`Sensor_ID`, `Timestamp`) | Bắt buộc ở Buổi 11, 12 |
| 8 | `merge()` kiểm tra trùng khóa và báo cáo `Sensor_ID` không khớp (`S99`) | Bắt buộc ở Buổi 12 (`BT12.1`) |
| 9 | Chuỗi thời gian chuyển `pd.to_datetime()` và `sort_values()` trước khi phân tích | Bắt buộc ở Buổi 12 (`BT12.2`) |
| 10 | Trung bình trượt quy định rõ kích thước cửa sổ (`window`) và cách xử lý mẫu đầu (`NaN` / `min_periods`) | Bắt buộc ở Buổi 12 (`BT12.3`) |
| 11 | Dự báo chia Train/Test **theo thứ tự thời gian** (không `shuffle`) | Bắt buộc ở Buổi 12 (`BT12.4`) |
| 12 | Đánh giá dự báo bằng **MAE** (kèm **RMSE**) và nhận xét giới hạn mô hình tuyến tính | Bắt buộc ở Buổi 12 (`BT12.4`) |
| 13 | Dijkstra dùng trọng số không âm; phân biệt đường đi ngắn nhất giữa 2 trạm với bài toán qua toàn bộ trạm (TSP) | Áp dụng ở Buổi 12 (`BT12.5` mở rộng) |
| 14 | Mã nguồn, đáp án (`.ipynb`), dữ liệu (`.csv`) và bộ kiểm thử (`.xlsx`) khớp 100% sau khi chạy thực | Xác nhận chạy thực tự động trên toàn bộ Buổi 10–12 |
