# CURRICULUM MAPPING — 12 BUỔI (v0.1)

> [!WARNING]
> **BẢN NHÁP – chờ nghiệm thu GĐ1 (Kiểm kê) và GĐ2 (Ma trận năng lực).** Chỉ dùng để tham khảo hướng đi; không dùng làm căn cứ biên soạn cho đến khi hai giai đoạn trước được duyệt.

- **Căn cứ:** [05_Inventory_Labs.md](./05_Inventory_Labs.md) và đặc tả biên soạn (skill `engineering-curriculum-author`)
- **Quyết định đã chốt:**
  1. ADC **12 bit, V_ref = 3,3 V**, công thức `voltage_v = adc_value × 3.3 / 4095`; `voltage_v` là dữ liệu dẫn xuất; khóa bản ghi `(timestamp, sensor_id)`; dữ liệu mô phỏng cố định `seed`.
  2. **Hàm** được làm quen từ B1 và học chính thức ở **B5**. Từ B6, các bài xử lý tệp đều viết bằng hàm.
  3. Mạch dữ liệu chính là **dữ liệu cảm biến điện tử**. Dữ liệu khí hậu và tọa độ trạm chỉ dùng làm bài phụ hoặc mở rộng.
- **Thời lượng mỗi buổi:** 1 tiết lý thuyết + 3 tiết thực hành tại lớp, kèm khoảng 4 giờ tự học.
- **Ký hiệu:** `L3.5` = Lab 3 bài 5 gốc · `MỚI` = bài mới · `[A–C]` bắt buộc · `[D–E]` mở rộng · `HW` bài về nhà

---

## 1. Ma trận trạng thái kỹ thuật

`○` Làm quen trước (chạy, đọc, dự đoán, đổi tham số) · `●` Học chính thức · `◆` Vận dụng kế thừa

| Kỹ thuật | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | B11 | B12 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Biến, kiểu dữ liệu, toán tử, f-string | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| `if–elif–else` | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| `while`, `for`, `range`, biến đếm/tích lũy |  | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| `sum()`, `min()`, `max()`, `len()` |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| `random` (sinh dữ liệu, `seed`) |  | ○ | ○ |  |  | ◆ | ● | ◆ | ◆ | ◆ | ◆ | ◆ |
| String (`split`, slicing, `strip`) |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |  |  |
| List, `sort`/`sorted`, `in`, `set` |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| Hàm `def`, tham số, `return`, docstring | ○ | ○ | ○ | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| `try/except`, kiểm tra đầu vào |  |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ | ◆ |
| Tệp TXT (`with open`, đọc/ghi) |  |  |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ |  |  |
| CSV (`csv.reader/writer`) |  |  |  |  |  | ○ | ● | ◆ | ◆ | ◆ |  |  |
| Dictionary, Nested Dictionary |  |  |  |  |  | ○ | ● | ◆ | ◆ | ◆ | ◆ |  |
| Kiểm tra chất lượng dữ liệu (lỗi / vượt ngưỡng / bất thường) |  |  | ○ |  | ○ |  | ○ | ● | ◆ | ◆ | ◆ | ◆ |
| Matplotlib (`plot`, `scatter`, `bar`, `subplots`, `annotate`) |  |  |  |  |  |  |  | ○ | ● | ◆ | ◆ | ◆ |
| NumPy (`array`, `axis`, mask, vector hóa) |  |  |  |  |  |  |  |  | ○ | ● | ◆ | ◆ |
| Pandas (`read_csv`, `isna`, `groupby`) |  |  |  |  |  |  |  |  |  | ○ | ● | ◆ |
| Hồi quy tuyến tính, chia tập theo thời gian, MAE |  |  |  |  |  |  |  |  |  |  | ○ | ● (mở rộng) |

**Kiểm tra ràng buộc:** mỗi buổi có tối đa 2 kỹ thuật làm quen mới. B1 có 2 (`if`, gọi hàm); các buổi khác có 1–2.

---

## 2. Phiên bản dữ liệu theo giai đoạn

| Tệp | Nội dung | Buổi |
| :--- | :--- | :-: |
| (nhập tay / list trong mã) | Vài giá trị ADC, nhiệt độ | B1–B4 |
| `sample_data.csv` / `.txt` | 1 cảm biến, 20–30 dòng, sạch | B5–B6 |
| `clean_data.csv` | 4 cảm biến (`S01–S04`) × 48 mẫu, sạch | B7 |
| `error_data.csv` | Như trên + dòng thiếu, sai kiểu, sai định dạng thời gian, ngoài dải, bản ghi trùng `(timestamp, sensor_id)` | B8 |
| `sensor_24h.csv` | 4 cảm biến × 24 h × 1 mẫu/10 phút = 576 dòng, có một số lỗi và một đoạn bất thường thật (ví dụ ánh sáng tăng vọt khi mở cửa) | B9–B12 |

Các trường: `timestamp` (`YYYY-MM-DD HH:MM:SS`), `sensor_id`, `adc_value` (0–4095), `voltage_v` (dẫn xuất), `temperature_c`, `humidity_pct`, `light_lux`. Toàn bộ dữ liệu đặt ở `Shared_Data/`, sinh bằng một script có `seed` cố định.

---

## 3. Phân bổ chi tiết từng buổi

### B1 — Biến, toán tử và chuyển đổi đơn vị
- **Bài toán chủ đạo:** đổi giá trị ADC sang điện áp, đổi đơn vị nhiệt độ, tính công suất và điện năng.
- **Chính thức:** biến, `int/float/str`, toán tử (`/`, `//`, `%`, `**`), `input`, `print`, f-string, `round`.
- **Làm quen:** `if` (chương trình kiểm tra điện áp quá ngưỡng: SV dự đoán kết quả khi đổi điện áp); gọi hàm `adc_to_voltage()` có sẵn.
- **[A]** L1.2 đổi °C → °F (M3) · **[B]** MỚI đổi ADC → điện áp 12 bit/3,3 V (M2) · **[C]** L1.3 đã chỉnh: công suất, kWh, tiền điện (M3) · **[D]** L1.4 đã sửa log: tách tiền thừa / tách giá trị ADC thành trọng số bit (M4) · **[E]** L1.5 đã chỉnh: in nhãn cảm biến trong khung (M3)
- **HW:** L1.1 đã chỉnh (bước lượng tử, `//`, `%`); bài sai số dấu phẩy động `0.1 + 0.2`.
- **Sản phẩm:** `b01_conversions.py`.

### B2 — Rẽ nhánh và phân loại trạng thái
- **Bài toán chủ đạo:** phân loại điện áp pin và nhiệt độ theo bảng ngưỡng.
- **Chính thức:** `if–elif–else`, toán tử so sánh và logic, `import math`.
- **Làm quen:** `for … in range` (in bảng 5 mức ngưỡng); `random.randint` (sinh ADC giả lập).
- **[A]** L2.2 đã chỉnh: so sánh công suất tiêu tán hai điện trở (M3) · **[B]** L2.6 đã chỉnh: phân loại nhiệt độ theo 6 mức (M3) · **[C]** MỚI thay L2.3: phân loại lồng nhau (có tín hiệu? → trong dải? → mức cảnh báo) (M3) · **[D]** L2.4 phương trình bậc hai, đã sửa `ax²` (M3) · **[E]** L2.1 đã chỉnh: sinh ADC ngẫu nhiên, SV tính điện áp (M2)
- **HW:** L2.5 thời gian chạy thiết bị (uptime); L2.7 đã chỉnh: bảng thông số một bản ghi cảm biến.
- **Sản phẩm:** `b02_classify.py`.

### B3 — Vòng lặp và thống kê chuỗi phép đo
- **Bài toán chủ đạo:** nhập một chuỗi phép đo, tính thống kê và đếm số lần vượt ngưỡng.
- **Chính thức:** `while`, `for`, `range`, `break`, biến đếm, biến tích lũy, giá trị dừng (sentinel).
- **Làm quen:** list (`readings.append`) và `min/max/sum` dùng để đối chiếu với kết quả tự tính.
- **[A]** L3.1 đã chỉnh: nhập lại cho đến khi giá trị nằm trong dải vật lý (M3) · **[B]** L3.2+L3.3 kết hợp: tích lũy tổng và tích (M4) · **[C]** **L3.5 bài lõi**: nhập nhiệt độ đến khi gặp `-999`, tính count/min/max/avg và số lần vượt ngưỡng (M3) · **[D]** L3.4 Fibonacci, xử lý hậu tố 11th/12th/13th (M5) · **[E]** MỚI mô phỏng nạp tụ RC, tìm thời điểm đạt 99 % (M4)
- **HW:** bảng tra °C ↔ °F theo dải tăng hoặc giảm (tiền thân của L7.2); bài L3.5 làm lại với `for` và số mẫu N cho trước.
- **Sản phẩm:** `b03_stats_loop.py`.

### B4 — String và List: xử lý gói tin cảm biến
- **Bài toán chủ đạo:** tách gói tin UART `"S01;2048;28.5;65.2;420"` thành các trường.
- **Chính thức:** `split`, `strip`, `join`, slicing, list, `append`, `sort`/`sorted`, `in`, `sum/min/max/len`.
- **Làm quen:** `def` (một hàm `parse_packet()` có sẵn, SV gọi và đổi đầu vào); `try/except ValueError` trong mã mẫu.
- **[A]** L4.1 tách đường dẫn tệp log, làm 2 phiên bản (M3) · **[B]** L4.2 đã chỉnh: tách gói tin, tính min/max (M3) · **[C]** L4.3: đổi nhiệt độ từ chuỗi `20°C`/`100°F`, báo lỗi thang đo (M3) · **[D]** L4.7+L4.8 kết hợp: tách mẫu hợp lệ và không hợp lệ (M4) · **[E]** L4.10 sàng Eratosthenes (M5)
- **HW:** L4.5+L4.6 kết hợp: danh sách mã cảm biến không trùng (`set` ở mức làm quen); làm lại L3.5 với list có sẵn.
- **Sản phẩm:** `b04_packets.py`.

### B5 — Hàm và xử lý lỗi: tái cấu trúc mã đã viết
- **Bài toán chủ đạo:** viết lại bài L3.5 và L4.2 thành thư viện `sensor_utils.py`.
- **Chính thức:** `def`, tham số, giá trị mặc định, `return`, docstring, `import` module tự viết, `try/except`.
- **Làm quen:** `with open(...)` đọc `sample_data.txt` (mã mẫu đọc sẵn vào list).
- **[A]** L7.1 rút gọn: `sum_n`, `factorial`, `approx_e` (M3) · **[B]** MỚI: tự viết lại `adc_to_voltage(adc_value, v_ref, resolution_bits)` và kiểm tra đầu vào không hợp lệ (M3) · **[C]** MỚI thay L7.4: tách `calculate_average`, `find_min`, `find_max`, `count_above_threshold` từ bài L3.5 (M4) · **[D]** L7.2+L7.3: bảng chuyển đổi hai chiều dùng hàm (M4) · **[E]** L7.4 trò chơi đoán số với 3 hàm (M4)
- **HW:** `read_float_safe(prompt, lo, hi)` dùng chung cho mọi bài sau; so sánh `factorial` viết bằng vòng lặp và đệ quy.
- **Sản phẩm:** `sensor_utils.py` (được dùng lại từ B6 đến B12).

### B6 — Tệp TXT: đọc, ghi và ghép dữ liệu đo
- **Bài toán chủ đạo:** xử lý tệp log của một cảm biến.
- **Chính thức:** `with open`, các chế độ `r/w/a`, đọc theo dòng, `readline`, ghi tệp, đường dẫn tương đối.
- **Làm quen:** module `csv` (đọc `sample_data.csv` bằng mã mẫu); dict dùng để đếm (mã mẫu).
- **[A]** L5.1: đọc ADC count, tính count/avg trên tệp ngắn và tệp dài (M3) · **[B]** L5.3+L5.4 kết hợp: đọc bằng `while` và `for` rồi so sánh (đây là lần lặp 2 của chuỗi C-Thống kê, gọi hàm từ `sensor_utils`) (M4) · **[C]** L5.5 đã chỉnh: ghép `sensor_ids.txt` với `readings.txt`, phát hiện số dòng không khớp (M4) · **[D]** L5.6 đã chỉnh: gom các mẫu theo cảm biến, mỗi cảm biến một dòng (M4)
- **HW:** L5.2 đã chỉnh: log 3 dòng mỗi bản ghi → định dạng có nhãn; ghi báo cáo thống kê ra `report.txt`.
- **Sản phẩm:** `b06_txt_io.py`, `report.txt`.

### B7 — CSV và Dictionary: dữ liệu nhiều cảm biến
- **Bài toán chủ đạo:** đọc `clean_data.csv` (4 cảm biến) và tổ chức theo từng cảm biến.
- **Chính thức:** `csv.reader/writer`, `DictReader`, dict, nested dict, `.get`, `.items`, `sorted(key=lambda)`, sinh dữ liệu với `random.seed`.
- **Làm quen:** kiểm tra chất lượng dữ liệu (một hàm `validate_row()` có sẵn, SV chạy và đổi ngưỡng).
- **[A]** L6.1: hai cột sắp xếp theo tên và theo giá trị (xử lý tên có dấu cách) (M3) · **[B]** L6.3 → L6.5: đếm tần suất bằng list rồi bằng dict, so sánh hai cách (M3) · **[C]** L9.1 đã chỉnh + L10.1 phần 1–4: sinh CSV, đọc, tạo nested dict `{sensor_id: {...}}`, tính trung bình theo cảm biến (M3) · **[D]** L9.2: thêm cột mới sang tệp v2, không ghi đè tệp gốc (M4) · **[E]** L6.6 đã chỉnh: truy vấn khoảng `[x, y[` lặp đến khi bỏ trống (M4)
- **HW:** L10.2 phần 6–7: dict 12 tháng, sắp xếp, lọc; L6.4 chuyển vị CSV bằng list lồng (mở rộng).
- **Sản phẩm:** `b07_csv_dict.py`, `clean_v2.csv`.

### B8 — Kiểm tra chất lượng, lọc và sắp xếp dữ liệu
- **Bài toán chủ đạo:** làm sạch `error_data.csv` trước khi phân tích.
- **Chính thức:** phân loại *lỗi* (thiếu, sai kiểu, sai định dạng, trùng khóa), *vượt ngưỡng kỹ thuật* và *bất thường có thể là thật*; lọc theo nhiều điều kiện; tìm cực trị; sắp xếp mà vẫn giữ liên kết giữa các trường.
- **Làm quen:** `matplotlib.pyplot.plot` (mã mẫu vẽ chuỗi trước và sau khi làm sạch).
- **[A]** MỚI: `validate_row()` tự viết, đếm từng loại lỗi (M4) · **[B]** MỚI: phát hiện bản ghi trùng `(timestamp, sensor_id)` (M3) · **[C]** L9.3 đã chỉnh: lọc theo ngưỡng, cực trị, top 5, lọc đa điều kiện trên dữ liệu đã làm sạch (M4) · **[D]** L10.3 phần nested: thêm/sửa/xóa cảm biến và tham số (M4)
- **HW:** báo cáo chất lượng dữ liệu (`quality_report.txt`) kèm nhận xét: những dòng nào bị loại, vì sao, giá trị nào giữ lại dù bất thường.
- **Sản phẩm:** `b08_quality.py`, `quality_report.txt`, `cleaned_data.csv`.
- *Gợi ý: kiểm tra giữa kỳ đặt ở cuối B8, phạm vi B1–B8.*

### B9 — Trực quan hóa dữ liệu với Matplotlib
- **Bài toán chủ đạo:** dashboard cho một và nhiều cảm biến từ `sensor_24h.csv`.
- **Chính thức:** `plot`, `scatter`, `bar`, `subplots`, `annotate`, nhãn trục có đơn vị, chú thích, `savefig`; đọc và diễn giải biểu đồ.
- **Làm quen:** `np.arange`, `np.random.default_rng(seed)`.
- **[A]** L8.1 + L8.2: `plot` và `scatter` có đơn vị và lưới (M2) · **[B]** L8.3: `bar` dữ liệu ngẫu nhiên có `seed` (M3) · **[C]** L8.4 đã sửa: đọc tệp và vẽ 4 biểu đồ trong một figure (M4) · **[D]** L8.5 đã sửa: menu, đánh dấu max/min/trên trung bình (M4) · **[E]** L9.4: bản đồ trạm `scatter` + `annotate`, tỷ lệ trục bằng nhau (M3)
- **HW:** so sánh 2–4 cảm biến trên cùng một biểu đồ kèm 3 nhận xét kỹ thuật có căn cứ; L9.5 tuyến cáp do người dùng nhập (mở rộng).
- **Sản phẩm:** `b09_plots.py`, `figures/*.png`.

### B10 — NumPy: vector hóa và thống kê mảng
- **Bài toán chủ đạo:** làm lại các bài thống kê B6–B8 bằng mảng.
- **Chính thức:** `np.array`, `shape`, `dtype`, slicing, `axis`, Boolean mask, `mean/std/min/max`, broadcasting, chuẩn hóa Min-Max và Z-score.
- **Làm quen:** `pd.read_csv` (mã mẫu để so sánh với `csv`).
- **[A]** MỚI: chuyển cả cột ADC sang điện áp bằng một phép tính (đây là lần lặp 4 của chuỗi C-Đơn vị) (M3) · **[B]** MỚI: mảng `(4, 144)` cảm biến × mẫu, thống kê theo `axis` (M3) · **[C]** L9.3 làm lại bằng Boolean mask, so sánh với kết quả B8 (M4) · **[D]** L6.4 chuyển vị bằng `.T`; đo thời gian giữa vòng lặp và vector hóa (M4) · **[E]** L9.6 tuyến cáp tối ưu bằng trung vị (đã sửa LaTeX) (M5)
- **HW:** chuẩn hóa ma trận đặc trưng, vẽ histogram trước và sau chuẩn hóa; nhận xét ý nghĩa.
- **Sản phẩm:** `b10_numpy.py`.

### B11 — Pandas: phân tích dữ liệu bảng
- **Bài toán chủ đạo:** phân tích `sensor_24h.csv` theo cảm biến và theo khung giờ.
- **Chính thức:** `read_csv`, `info`, `describe`, `isna`, `dropna/fillna` có lý do, `duplicated`, lọc, `groupby`, `resample` theo giờ, vẽ từ DataFrame.
- **Làm quen:** `LinearRegression` (mã mẫu khớp đường xu hướng nhiệt độ; SV đổi khoảng thời gian và quan sát).
- **[A]** MỚI: mô tả cấu trúc dữ liệu và đếm giá trị thiếu, trùng (M3) · **[B]** MỚI: làm lại bài làm sạch B8 bằng Pandas, đối chiếu kết quả (M3) · **[C]** MỚI: `groupby(sensor_id)` và trung bình theo giờ, vẽ biểu đồ so sánh (M4) · **[D]** MỚI: tìm và giải thích đoạn bất thường thật trong dữ liệu (M5)
- **HW:** bảng so sánh "Python thuần – NumPy – Pandas" trên cùng một bài toán (số dòng mã, thời gian chạy, độ dễ đọc).
- **Sản phẩm:** `b11_pandas.ipynb`.

### B12 — Tích hợp và sản phẩm cuối kỳ
- **Bài toán chủ đạo:** notebook phân tích dữ liệu cảm biến theo thời gian.
- **Chính thức (phần mở rộng có hướng dẫn):** chia tập huấn luyện và kiểm tra theo trình tự thời gian, `LinearRegression` theo khung mã, MAE, giới hạn của dự báo.
- **Tại lớp:** hướng dẫn cấu trúc notebook nộp bài; SV hoàn thiện phần bắt buộc; demo và vấn đáp 3–5 phút mỗi SV (sửa trực tiếp một chi tiết trong mã).
- **Phần bắt buộc:** đọc và mô tả dữ liệu → kiểm tra chất lượng → xử lý theo tiêu chí → thống kê → lọc và so sánh → ít nhất 2 biểu đồ có đơn vị → nhận xét kỹ thuật.
- **Phần mở rộng:** dự báo một thông số, MAE, nhận xét giới hạn.
- **Sản phẩm:** `final_<MSSV>.ipynb`, `figures/`, báo cáo ngắn.

---

## 4. Theo dõi các chuỗi kế thừa

| Chuỗi | Lần 1 | Lần 2 | Lần 3 | Lần 4 | Lần 5 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-Đơn vị** (ADC → V, °C ↔ °F) | B1 công thức | B4 tách chuỗi | B5 hàm | B10 vector hóa | B12 tiền xử lý |
| **C-Thống kê** (count/min/max/avg/vượt ngưỡng) | B3 nhập tay | B5 hàm | B6 từ tệp | B10 NumPy `axis` | B11 Pandas `groupby` |
| **C-Dữ liệu môi trường** | B2 một bản ghi | B7 CSV và dict | B8 làm sạch | B9 trực quan hóa | B11–B12 phân tích |

---

## 5. Phạm vi và các điểm còn mở

1. **Thị giác máy tính (OpenCV):** đặc tả 12 buổi hiện chưa có. Nếu cần giữ theo định hướng ban đầu, có hai phương án: (a) thay B11 Pandas bằng *Ảnh số là mảng NumPy + OpenCV cơ bản*; (b) giữ nguyên lộ trình, đưa OpenCV vào bài E của B10 và chủ đề tự chọn ở B12.
2. **Trọng số điểm:** chưa khóa, cần đối chiếu với quy định đánh giá của học phần.
3. **Các bài lược bỏ (L2.3, L4.4, L4.9) và L6.7:** giữ trong ngân hàng bài tập, không xóa.

**Bước tiếp theo:** sau khi xác nhận ma trận này, tạo `Shared_Data/` (script sinh dữ liệu có `seed` và 4 tệp dữ liệu), sau đó biên soạn gói học liệu B01 theo cấu trúc `Buoi_XX/` để làm mẫu chuẩn.
