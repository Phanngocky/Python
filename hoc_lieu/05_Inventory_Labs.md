# KIỂM KÊ VÀ CHUẨN HÓA BỘ LAB GỐC (Inventory of Labs) — v0.1

- **Học phần:** Python và ứng dụng (SV năm 2 ngành Điện – Điện tử)
- **Nguồn kiểm kê:** `giao_trinh/markdown/Lab1.md` (bản gộp 2.090 dòng) đối chiếu với các tệp tách lẻ `Lab 2.md` … `Lab10.md`, `Lab8 ex6.md`, `Kiểm tra kết thúc.md`
- **Trạng thái:** Bản kiểm kê để giảng viên xác nhận. **Chưa khóa** ma trận Lab × 12 buổi, trọng số điểm và cấu hình ADC.
- **Ký hiệu quyết định:** `GIỮ` · `CHỈNH` (đổi ngữ cảnh/dữ liệu/yêu cầu) · `CHUYỂN` (đổi giai đoạn) · `KẾT HỢP` (gộp với bài khác) · `MỞ RỘNG` (giữ, chỉ làm bài D/E hoặc về nhà) · `LƯỢC BỎ`

---

## 0. Xác định ranh giới Lab (giải quyết điểm chưa rõ trong Lab1.md)

Trong bản gộp `Lab1.md`, hai phần không có tiêu đề. Đối chiếu với tệp tách lẻ, ranh giới chính thức như sau:

| Lab | Tệp tách lẻ | Vị trí trong `Lab1.md` | Tiêu đề đề xuất bổ sung |
| :-: | :--- | :--- | :--- |
| 6 | `Lab6.md` (7 bài) | Bắt đầu tại `## Exercise 1` (dòng 773), ngay sau "Files to download" của Lab 5 | **Lab 6: Tệp có cấu trúc, đếm tần suất và CSV** |
| 9 | `Lab9.md` (6 bài) | Bắt đầu tại "Exercise 1. Create and Read a CSV File", sau Lab 8 | **Lab 9: CSV, lọc–sắp xếp và bài toán tọa độ trạm** |
| 10 | `Lab10.md` (3 bài) | Phần Dictionary/Nested Dictionary ở cuối `Lab1.md` | **Lab 10: Dictionary và Nested Dictionary** (nội dung trùng đề giữa kỳ) |

> [!IMPORTANT]
> Bộ gốc thực tế là **10 Lab + Lab 8 Ex6 (giếng dầu) + Đồ án cuối kỳ V1–V5**, không phải 9 Lab. Phần Dictionary mà bản kiểm kê trước gộp vào "Lab 9" thực chất là Lab 10 riêng. Tổng số bài gốc: **58 bài**.

---

## 1. Kiểm kê chi tiết từng bài

Cột **Gđ** = giai đoạn đề xuất (G1 Nền tảng B1–4 · G2 Tệp & tổ chức dữ liệu B5–7 · G3 Phân tích & trực quan hóa B8–11 · G4 Tích hợp B12). Cột **M** = mức tự chủ khi dùng ở vị trí mới.

### Lab 1 — Biến, toán tử, nhập/xuất (5 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L1.1 | Tổng/hiệu/tích/thương/`//`/`%` hai số nguyên | 03 | CHỈNH | Đổi thành phép tính trên số đo: chia ADC count cho bước lượng tử, `//` và `%` để tách phần nguyên/dư | G1-B1 | M2 |
| L1.2 | Đổi °C → °F | 01,03,10 | GIỮ | Giữ làm "bài toán gốc" chuyển đổi đơn vị; sẽ quay lại ở L4.3, L7.2 (hàm), B8 (NumPy) | G1-B1 | M3 |
| L1.3 | Tính hóa đơn nhà hàng | 03 | CHỈNH | Đổi ngữ cảnh: tính công suất – điện năng – tiền điện thiết bị (P = U·I, kWh, đơn giá) | G1-B1 | M3 |
| L1.4 | Trả tiền thừa theo mệnh giá VNĐ | 02,03 | MỞ RỘNG | **Lỗi gốc:** mẫu in `50000` hai lần, thiếu `20000/5000`, không có `2000/1000` khớp đề → sửa log. Dùng làm bài D (tư duy chia lấy dư); đề xuất song song bài "phân tích giá trị ADC thành các bit/trọng số" | G1-B1 | M4 |
| L1.5 | In chuỗi trong khung | 03 | CHỈNH | **Lỗi gốc:** khung mẫu lệch độ dài. Đổi thành in nhãn thiết bị/thẻ cảm biến; gắn f-string căn lề | G1-B1 | M3 |

### Lab 2 — Điều kiện, `math`, định dạng (7 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L2.1 | Luyện phép cộng ngẫu nhiên cho trẻ | 02,03 | CHỈNH | `random` là **làm quen trước**: sinh giá trị ADC giả lập, SV dự đoán điện áp | G1-B1/B2 | M1→M2 |
| L2.2 | So sánh diện tích hai hình chữ nhật | 02 | CHỈNH | So sánh hai điện trở/hai nguồn (công suất tiêu tán) – có trường hợp bằng nhau | G1-B2 | M3 |
| L2.3 | Điều kiện lái xe | 02 | LƯỢC BỎ | Thay bằng phân loại trạng thái cảm biến lồng nhau (có tín hiệu? → trong dải? → mức cảnh báo) | G1-B2 | M3 |
| L2.4 | Phương trình bậc hai | 01,02 | GIỮ | **Lỗi gốc:** đề ghi `a2 + bx + c` → sửa `ax² + bx + c`. Gắn ngữ cảnh mạch RLC (đặc trưng nghiệm) ở bài mở rộng | G1-B2 | M3 |
| L2.5 | Đổi giây → ngày/giờ/phút/giây | 02,03 | GIỮ | Ngữ cảnh: thời gian chạy thiết bị/uptime cảm biến | G1-B2 | M3 |
| L2.6 | BMI + bảng phân loại | 02 | CHỈNH | Cùng cấu trúc `if–elif` nhiều ngưỡng nhưng đổi sang **phân loại nhiệt độ/điện áp pin theo bảng ngưỡng**. **Lỗi gốc:** thiếu công thức BMI. BMI giữ làm bài về nhà phụ | G1-B2 | M3 |
| L2.7 | Bảng thông tin người + tuổi + BMI | 03 | CHỈNH | Thành "bảng thông số 1 bản ghi cảm biến"; tiền thân của định dạng bảng dữ liệu | G1-B2 | M4 |

### Lab 3 — Vòng lặp (5 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L3.1 | Nhập lại đến khi số dương | 08 | GIỮ | Đổi thành nhập số mẫu/ngưỡng hợp lệ trong dải vật lý | G1-B3 | M3 |
| L3.2 | Tổng 1..N | 02 | KẾT HỢP | Gộp với L3.3 thành 1 bài luyện biến tích lũy (bài A) | G1-B3 | M4 |
| L3.3 | Giai thừa | 02 | KẾT HỢP | Như trên; quay lại ở L7.1 (hàm) | G1-B3 | M4 |
| L3.4 | Fibonacci + hậu tố st/nd/rd/th | 02 | MỞ RỘNG | Giữ làm bài D (xử lý trường hợp biên 11th/12th/13th) | G1-B3 | M5 |
| L3.5 | Nhập dãy đến 0: count/min/max/sum/avg | 02,06 | GIỮ — **bài lõi** | Đổi thành dãy số đo nhiệt độ, sentinel `-999` (vì 0 °C hợp lệ); thêm đếm số lần vượt ngưỡng. Đây là "bài toán thống kê gốc" sẽ lặp lại ở L5.3, L7 (hàm), B8 (NumPy), B10 (Pandas) | G1-B3 | M3 |

### Lab 4 — Chuỗi và List (10 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L4.1 | Tách tên tệp/thư mục (2 cách) | 04 | GIỮ | Giữ yêu cầu "2 phiên bản" (List vs String) – đúng tinh thần giải lại bằng phương pháp khác | G1-B4 | M3 |
| L4.2 | min/max từ chuỗi số cách nhau 1 dấu cách | 04,06 | CHỈNH | Đổi thành **parse gói tin UART** `"ST01;28.5;65.2;420"`; `min()/max()` đã làm quen trước ở B3 | G1-B4 | M3 |
| L4.3 | Đổi nhiệt độ theo chuỗi `20°C`/`100°F` | 04,08 | GIỮ | Lần lặp 2 của L1.2: thêm parse chuỗi + báo lỗi thang đo | G1-B4 | M3 |
| L4.4 | Điểm trung bình 3 quý + xếp loại | 02,04 | LƯỢC BỎ | Trùng cấu trúc L2.6 + L4.2; đưa về bài về nhà nếu cần | — | — |
| L4.5 | Nhập 5 số phân biệt (`in`) | 04 | KẾT HỢP | Gộp với L4.6 thành bài "danh sách mã cảm biến không trùng" | G1-B4 | M3 |
| L4.6 | Loại trùng từ chuỗi | 04 | KẾT HỢP | Như trên; `set` làm quen trước | G1-B4 | M3 |
| L4.7 | Tách chẵn/lẻ (nhập từng số) | 04 | KẾT HỢP | Gộp với L4.8; đổi thành tách mẫu hợp lệ / không hợp lệ | G1-B4 | M3 |
| L4.8 | Tách chẵn/lẻ (nhập 1 chuỗi) | 04 | KẾT HỢP | Như trên (phiên bản 2 cách nhập) | G1-B4 | M4 |
| L4.9 | Vé xổ số Pháp | 04 | LƯỢC BỎ | Không gắn kỹ thuật; kỹ năng `sort/join` đã có ở L4.2 | — | — |
| L4.10 | Sàng Eratosthenes | 02,04 | MỞ RỘNG | Bài E cho SV khá; không bắt buộc | G1-B4 | M5 |

### Lab 5 — Tệp TXT (6 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L5.1 | Đọc số nguyên/dòng: count + avg (`short.txt`, `long.txt`) | 05,06 | GIỮ | Thay dữ liệu bằng chuỗi ADC count một kênh; giữ 2 tệp ngắn/dài | G2-B5 | M3 |
| L5.2 | Định dạng lại tệp Avengers (3 dòng/bản ghi) | 05 | CHỈNH | Đổi thành tệp log 3 dòng/bản ghi (`sensor_id`/`timestamp`/`value`) → ghi lại dạng có nhãn | G2-B5 | M3 |
| L5.3 | L5.1 + min/max, **chỉ dùng while** | 05,06 | KẾT HỢP | Gộp L5.3 + L5.4 thành 1 bài "đọc tệp bằng 2 cách và so sánh" (lần lặp 2 của L3.5) | G2-B5 | M4 |
| L5.4 | L5.3 nhưng dùng for + readline | 05 | KẾT HỢP | Như trên; giữ câu hỏi "vì sao cần readline?" | G2-B5 | M4 |
| L5.5 | Ghép `cities.txt` + `temperatures.txt` | 05 | GIỮ | Đổi thành ghép `sensor_ids.txt` + `readings.txt`; kiểm tra số dòng không khớp (SK08) | G2-B5 | M4 |
| L5.6 | Tệp giờ làm việc → 1 dòng/nhân viên | 05,04 | CHỈNH | Đổi thành nhóm các mẫu đo theo từng cảm biến (cấu trúc tiền thân của dict); thuật toán giữ nguyên | G2-B5 | M4 |

### Lab 6 — Tệp có cấu trúc, tần suất, CSV (7 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L6.1 | Đọc `tên tp + nhiệt độ`, in 2 cột sắp xếp | 05,06 | GIỮ | Xử lý tên có dấu cách (`rsplit(' ',1)`) là điểm kỹ thuật tốt; giữ | G2-B6 | M3 |
| L6.2 | Nhập 12 tháng, min/max/avg, tháng trên TB | 06 | KẾT HỢP | Trùng L3.5; chuyển thành bài củng cố về nhà dùng List song song | G2-B6 | M4 |
| L6.3 | Đếm tần suất nhiệt độ (không dict) | 06 | GIỮ | Phiên bản 1 dùng List – để so sánh với L6.5 | G2-B6 | M3 |
| L6.5 | Đếm tần suất bằng **dict** | 04,06 | GIỮ — **cặp đôi L6.3** | Bài chính thức nhập Dictionary. **Lỗi gốc:** số liệu mẫu L6.3 và L6.5 khác nhau dù cùng tệp → thống nhất | G2-B6 | M3 |
| L6.4 | Chuyển vị CSV (năm × tháng) | 05 | CHUYỂN | Làm bằng List lồng ở G2 (mở rộng); làm lại bằng `.T` NumPy ở G3 để so sánh | G2→G3 | M4 |
| L6.6 | Nhóm thành phố theo lượng mưa, truy vấn `[x, y[` | 04,06 | KẾT HỢP | Gộp vào Lab 10 (dict) làm bài truy vấn khoảng; đổi dữ liệu sang dữ liệu cảm biến | G2-B7 | M4 |
| L6.7 | Shakespeare/Bacon – tần suất từ, khoảng cách | 06 | LƯỢC BỎ (bắt buộc) | Giữ trong ngân hàng bài E cho SV giỏi; phạm vi vượt nhập môn | — | M5 |

### Lab 7 — Hàm (4 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L7.1 | 8 hàm: sum, fact (for/đệ quy), fib, xấp xỉ e | 02,04 | CHỈNH | Giữ 3 hàm (sum, fact1, expo2) làm bài A; đệ quy → MỞ RỘNG | G2-B7* | M3 |
| L7.2 | Bảng °C → °F bằng hàm | 04 | GIỮ | Lần lặp 3 của L1.2 | G2-B7* | M3 |
| L7.3 | Chọn chiều chuyển đổi, kiểm tra đầu vào | 04,08 | GIỮ | Gộp với L7.2 thành bài C | G2-B7* | M4 |
| L7.4 | Trò chơi đoán số 3 hàm | 04 | MỞ RỘNG | Bài D; bài chính thay bằng **refactor L3.5/L5.3 thành `calculate_average`, `find_min`, `find_max`, `count_above_threshold`, `adc_to_voltage`** | G2-B7* | M4 |

> \* **Đề xuất quan trọng:** đưa *Hàm* lên sớm hơn vị trí Lab 7 (xem mục 3, điểm cần chốt C2).

### Lab 8 — Matplotlib (5 bài + Ex6)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L8.1 | `plot` nhiệt độ 12 ngày | 09 | GIỮ | Thêm yêu cầu đơn vị trục, lưới | G3-B9 | M2 |
| L8.2 | `scatter` độ ẩm + `np.arange` | 09 | GIỮ | `np.arange` là làm quen trước nếu NumPy chưa dạy | G3-B9 | M2 |
| L8.3 | `bar` ánh sáng ngẫu nhiên `np.random.uniform` | 09,07 | GIỮ | Bắt buộc đặt `seed` (SK11) | G3-B9 | M3 |
| L8.4 | Sinh → ghi TXT → đọc → 4 biểu đồ | 05,09 | GIỮ — **bài C** | **Lỗi gốc:** đề nói "ba giá trị" nhưng định dạng có 4 cột → sửa | G3-B9 | M4 |
| L8.5 | Menu phân tích + highlight max/min/avg | 04,06,09 | GIỮ — **bài tích hợp** | **Lỗi gốc:** đánh số yêu cầu nhảy 9 → 19 → sửa | G3-B9 | M4 |
| L8.6 | Giếng dầu: đường ống tối ưu (trung vị) | 06,10 | KẾT HỢP | Trùng nội dung L9.5–L9.6 → gộp, giữ một phiên bản (trạm phát sóng) | G3 | M4 |

### Lab 9 — CSV, lọc–sắp xếp, tọa độ trạm (6 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L9.1 | Sinh 360 ngày → `environment.csv` → TB tháng → 2 subplot | 05,06,09 | GIỮ — **bài lõi CSV** | Thay bằng bộ dữ liệu chuẩn xuyên suốt (mục 2); dùng `csv` module | G2-B6/G3 | M3 |
| L9.2 | Thêm cột LightIntensity → v2 | 05 | GIỮ | **Lỗi gốc:** ghi "Exercise 6" nhưng ý là Ex1 → sửa tham chiếu. Nguyên tắc không ghi đè tệp gốc (SK11) | G2-B6 | M4 |
| L9.3 | Lọc ngưỡng, cực trị, sắp xếp top 5, đa điều kiện | 06 | GIỮ | Làm bằng Python thuần ở G2; làm lại bằng Boolean mask NumPy/Pandas ở G3 → so sánh | G2→G3 | M4 |
| L9.4 | `stations.csv` 6 trạm, scatter + annotate | 05,09,10 | GIỮ | Tham chiếu "Exercise 8" sai → sửa | G3-B9 | M3 |
| L9.5 | Tuyến cáp do người dùng nhập, so sánh 2 tuyến | 06,10 | MỞ RỘNG | Bài D/về nhà; giữ vì gắn kỹ thuật viễn thông | G3 | M4 |
| L9.6 | Tuyến cáp tối ưu = trung vị | 06,10 | MỞ RỘNG | Bài E; **Lỗi gốc:** công thức `L_min` LaTeX hỏng → sửa | G3 | M5 |

### Lab 10 — Dictionary / Nested Dictionary (3 bài)

| Mã | Nội dung gốc | SK | Quyết định | Hiệu chỉnh cụ thể | Gđ | M |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| L10.1 | Nhập 5 TP → CSV → dict lồng → tìm/sửa/sắp xếp (8 phần) | 04,05,06 | CHỈNH | Quá dài (8 phần) → tách: phần 1–3 về B6 (CSV), phần 4–7 về B7 (dict) | G2-B6/B7 | M3 |
| L10.2 | Thao tác dict 1 cấp + dict 12 tháng | 04 | KẾT HỢP | Trùng ~60% L10.1 → giữ phần 6–7 (dict tháng) làm bài A | G2-B7 | M3 |
| L10.3 | Nested dict đầy đủ | 04,06 | KẾT HỢP | Trùng ~70% L10.1 phần 4–7 → gộp, chỉ giữ phần nested khác biệt | G2-B7 | M4 |

> **Lỗi gốc chung Lab 10:** `region_code` trong ví dụ là `"C"`, `"N"` nhưng bảng quy định là mã vùng điện thoại `24`, `236`… → thống nhất.

---

## 2. Tổng hợp quyết định

| Quyết định | Số bài | Danh sách |
| :--- | :-: | :--- |
| GIỮ | 22 | L1.2, L2.4, L2.5, L3.1, L3.5, L4.1, L4.3, L5.1, L5.5, L6.1, L6.3, L6.5, L7.2, L7.3, L8.1–L8.5, L9.1–L9.4 |
| CHỈNH | 13 | L1.1, L1.3, L1.5, L2.1, L2.2, L2.6, L2.7, L4.2, L5.2, L5.6, L7.1, L10.1 |
| KẾT HỢP | 14 | L3.2+L3.3, L4.5+L4.6, L4.7+L4.8, L5.3+L5.4, L6.2, L6.6, L8.6, L10.2, L10.3 |
| CHUYỂN | 1 | L6.4 |
| MỞ RỘNG | 7 | L1.4, L3.4, L4.10, L7.4, L9.5, L9.6, (L6.7 ngân hàng) |
| LƯỢC BỎ | 3 | L2.3, L4.4, L4.9 |

**Lỗi kỹ thuật/biên tập phát hiện trong bản gốc (P1/P2 cần sửa khi biên soạn):** L1.4 (log mệnh giá sai), L1.5 (khung lệch), L2.4 (`a2`), L2.6 (thiếu công thức BMI), L6.3↔L6.5 (số liệu mẫu lệch), L8.4 ("ba giá trị" vs 4 cột), L8.5 (đánh số 9→19), L9.2/L9.4/L9.5 (tham chiếu "Exercise 6/8" sai), L9.6 (LaTeX hỏng), L10 (`region_code` mâu thuẫn).

---

## 3. Chuỗi bài toán kế thừa xác định được từ bộ gốc

Bộ gốc đã có sẵn 3 chuỗi "cùng bài toán – đổi phương pháp". Đây là xương sống để lập ma trận 12 buổi:

| Chuỗi | B1–4 (Python thuần) | B5–7 (Tệp, hàm, dict) | B8–11 (NumPy, Matplotlib, Pandas) | B12 |
| :--- | :--- | :--- | :--- | :--- |
| **C-Đơn vị** | L1.2 công thức → L4.3 parse chuỗi | L7.2/L7.3 hàm + bảng | Vector hóa cả mảng | — |
| **C-Thống kê** | L3.5 nhập tay | L5.1/L5.3 từ tệp → hàm `calculate_*` → L6.3/L6.5 tần suất | NumPy `axis` → Pandas `groupby` → L8.5 vẽ | Sản phẩm cuối kỳ |
| **C-Dữ liệu môi trường** | L2.7 1 bản ghi | L9.1/L9.2 CSV → L9.3 lọc → L10 dict | L8.4 vẽ → L9.4 bản đồ trạm → (mở rộng L9.5–9.6) | V1–V5 cuối kỳ |

---

## 4. Ba điểm cần giảng viên chốt trước khi lập ma trận Lab × 12 buổi

**C1. Cấu hình ADC chuẩn (khóa dữ liệu).** Đề xuất 2 phương án:

| Phương án | Độ phân giải | `V_ref` | Công thức | Ghi chú |
| :-: | :-: | :-: | :--- | :--- |
| **A (khuyến nghị)** | 12 bit | 3,3 V | `voltage_v = adc_value × 3.3 / 4095` | Khớp STM32F407 SV học song song; `adc_value=2048 → 1,650 V` |
| B | 10 bit | 5,0 V | `voltage_v = adc_value × 5.0 / 1023` | Khớp Arduino; `512 → 2,502 V` (không phải 2,50) |

Kèm theo: `voltage_v` là **dữ liệu dẫn xuất**; khóa bản ghi `(timestamp, sensor_id)`; dữ liệu mô phỏng cố định `seed`.

**C2. Vị trí dạy chính thức *Hàm*.** Bộ gốc đặt ở Lab 7 (sau tệp và dict). Đề xuất: *làm quen* `adc_to_voltage()` từ B1 (M1), **học chính thức ở B4 hoặc B5**, để từ B5 trở đi mọi bài xử lý tệp được viết bằng hàm. Nếu giữ ở B7, các bài L5/L6 sẽ phải viết mã tuyến tính dài.

**C3. Mạch dữ liệu xuyên suốt.** Đề xuất lấy **dữ liệu cảm biến điện tử** (ADC, điện áp, nhiệt độ, độ ẩm, ánh sáng) làm mạch chính; dữ liệu *khí hậu thành phố* chỉ dùng ở Lab 10 (dict) như ví dụ phụ; *tọa độ trạm/tuyến cáp* làm bài mở rộng G3.

Sau khi chốt C1–C3, bước tiếp theo là **Curriculum Mapping – 12 Sessions** (phân bổ từng mã bài ở trên vào Bài A–E và bài về nhà của từng buổi, kèm trạng thái *làm quen / chính thức / kế thừa* cho mỗi kỹ thuật).
