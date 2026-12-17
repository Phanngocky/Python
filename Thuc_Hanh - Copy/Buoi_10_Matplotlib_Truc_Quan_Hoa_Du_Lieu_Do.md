# BUỔI 10: MATPLOTLIB – TRỰC QUAN HÓA VÀ PHÂN TÍCH DỮ LIỆU ĐO LƯỜNG

> **Trạng thái kiểm định:** Đã chuẩn hóa theo Chỉ thị kỹ thuật và Phụ lục kiểm soát chất lượng.

## 1. Thông tin buổi học
- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp (150 phút)
- **Liên kết lý thuyết:** [Chương 10 – Matplotlib: Trực quan hóa và phân tích dữ liệu](../Ly_Thuyet/Chuong_10_Matplotlib_Truc_Quan_Hoa_Va_Phan_Tich_Du_Lieu.md)
- **Vị trí trong tiến trình 12 buổi:** Chuyển hóa các mảng thống kê và cờ bất thường từ Buổi 08–09 thành biểu đồ kỹ thuật chuẩn mực (chọn đúng loại đồ thị, tách trục đơn vị, đánh dấu ngưỡng/bất thường và viết nhận xét kỹ thuật).

## 2. Mục tiêu thực hành
Sau buổi học, sinh viên có khả năng:
1. Chọn đúng loại biểu đồ theo mục đích phân tích: `Line` (xu hướng theo thời gian), `Bar` (so sánh 12 trạm), `Histogram` (phân bố 288 mẫu), `Scatter` (tương quan), `Subplots` (tách trục các đại lượng khác đơn vị).
2. Trình bày biểu đồ đạt chuẩn báo cáo kỹ thuật: tiêu đề rõ ràng, nhãn trục có đơn vị, lưới tham chiếu, chú giải, đường ngưỡng `30% / 40%` và đánh dấu điểm bất thường.
3. Đọc và viết nhận xét kỹ thuật có căn cứ từ biểu đồ (không chỉ xuất hình).

## 3. Kiến thức cần chuẩn bị
| Đã học ở lý thuyết | Đã thực hành ở buổi trước | Mới dùng trong buổi này |
| :--- | :--- | :--- |
| `plt.plot`, `bar`, `hist`, `scatter`, `subplots`, `axhline`, `axhspan`, `annotate`, `savefig` (Chương 10) | Ma trận `(24, 12)`, `Boolean Mask`, cờ bất thường trên `measurements_missing.csv` (Buổi 08–09 & BT_VN_9.3) | Trực quan hóa đa góc nhìn tách trục đơn vị và diễn giải đồ thị kỹ thuật |

## 4. Công cụ và dữ liệu sử dụng
- **Thư viện:** `matplotlib.pyplot`, `numpy` (và `csv` chuẩn).
- **Dữ liệu chuẩn (thư mục làm việc `Thuc_Hanh/`):** `measurements.csv` (288 mẫu chuẩn) và `measurements_missing.csv` (288 mẫu có 22 dòng lỗi).
- **Nguyên tắc bắt buộc:** Tuyệt đối **không trộn** các đại lượng khác đơn vị/biên độ (`V`, `A`, `W`) lên cùng một trục tung duy nhất.

---

## 5. Nội dung bài tập thực hành tại lớp

### BT_TL_10.1 – Biểu đồ đường (`Line`) diễn biến nhiệt độ 24 giờ của 3 trạm `[M1 – Nhận biết | 25 phút]`
- **Bối cảnh kỹ thuật:** Quan sát quy luật biến thiên nhiệt độ ngày–đêm và mức độ chênh lệch không gian giữa 3 hàng của khu vực hình chữ nhật.
- **Mục tiêu:** Vẽ nhiều đường trên cùng một hệ trục có cùng đơn vị (`°C`), kèm chú thích điểm cực đại bằng `annotate()`.
- **Kiến thức và cú pháp sử dụng:** `plt.figure()`, `plt.plot()`, `plt.xlabel()`, `plt.ylabel()`, `plt.grid()`, `plt.legend()`, `plt.annotate()`.
- **Dữ liệu đầu vào:** Chuỗi 24 giờ `Temperature_C` của `S01`, `S06`, `S12` từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Vẽ 3 đường biểu diễn `S01`, `S06`, `S12` với kiểu nét/điểm đánh dấu phân biệt.
  2. Ghi đủ tiêu đề, trục hoành `Thời gian (giờ)`, trục tung `Nhiệt độ (°C)`, lưới và chú giải.
  3. Dùng `annotate()` chỉ mũi tên vào điểm nhiệt độ lớn nhất của `S01`.
- **Kết quả đầu ra & Kiểm thử:** Biểu đồ sắc nét, không đè chữ, biểu diễn đủ `24` mốc giờ `0..23` (có thể hiển thị nhãn trục cách nhau `2` giờ `range(0, 24, 2)` để tránh dày chữ). Tham chiếu điểm cực đại nhiệt độ: `S01` đạt cực đại `32.56 °C` lúc `13:00`; `S06` đạt cực đại `32.68 °C` lúc `14:00`; `S12` đạt cực đại `33.35 °C` lúc `14:00`; độ chênh lệch lớn nhất giữa 3 trạm tại cùng một giờ khoảng `1.19 °C` (lúc `19:00`).
- **Câu hỏi nhận xét:** Nhiệt độ cả 3 trạm đạt đỉnh vào khoảng khung giờ nào trong ngày và chênh lệch giữa 3 trạm có lớn không?
- **Bảng kiểm chất lượng thực hiện:** Vẽ đúng 3 chuỗi dữ liệu (3đ), đủ tiêu đề/nhãn/đơn vị/chú giải/lưới (3đ), `annotate()` đúng đỉnh `S01` (2đ), nhận xét có căn cứ (2đ).

> **Hàm / cú pháp gợi ý:** `plt.figure()`, `plt.plot()`, `plt.xlabel()`, `plt.ylabel()`, `plt.legend()`, `plt.annotate()`

### BT_TL_10.2 – Biểu đồ độ ẩm đất kèm dải vùng trễ `30% – 40%` và các điểm `Pump_Command == "ON"` `[M2 – Thực hiện | 30 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa mảng `s01_moist` và mặt nạ `s01_on` ở BT_VN_9.3, ta trực quan hóa trực tiếp cơ chế điều khiển vùng trễ trên đồ thị 24 giờ.
- **Mục tiêu:** Kết hợp `plot()`, `axhline()`, `axhspan()` và `scatter()` để thể hiện rõ hai ngưỡng `30%`, `40%` và các thời điểm `Pump_Command == "ON"`.
- **Kiến thức và cú pháp sử dụng:** `plt.plot()`, `plt.axhline()`, `plt.axhspan()`, `plt.scatter()`.
- **Dữ liệu đầu vào:** Chuỗi 24 giờ `SoilMoisture_pct` và `Pump_Command` của trạm `S01` từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Vẽ đường cong `SoilMoisture_pct` theo 24 giờ của trạm `S01`.
  2. Kẻ 2 đường ngang nét đứt tại `30%` (ngưỡng bật) và `40%` (ngưỡng tắt), tô nhạt vùng trễ bằng `axhspan(30, 40, alpha=0.12)`.
  3. Dùng `scatter()` đánh dấu các thời điểm có `Pump_Command == "ON"` (`6` điểm; một số điểm `ON` nằm trong vùng `30%–40%` vì bộ điều khiển giữ trạng thái trước đó theo quy tắc vùng trễ).
- **Kết quả đầu ra & Kiểm thử:** Có đúng `6` điểm `ON`, trong đó có điểm nằm trong vùng trễ (ví dụ lúc `08:00` với độ ẩm `34.49%`). Đồ thị thể hiện dữ liệu mô phỏng theo quy tắc định sẵn, không tự chứng minh thuật toán đã triển khai trong phần cứng.
- **Câu hỏi nhận xét:** Nhìn trên biểu đồ, hãy chỉ ra ít nhất một giờ nằm trong vùng `30% – 40%` có chấm `ON` và giải thích vì sao bơm chưa tắt tại giờ đó.
- **Bảng kiểm chất lượng thực hiện:** Vẽ đúng đường cong và 2 ngưỡng `30%/40%` (3đ), tô vùng trễ và chấm đúng các điểm `ON` (4đ), thẩm mỹ rõ ràng (1đ), nhận xét đúng bản chất vùng trễ (2đ).

> **Hàm / cú pháp gợi ý:** `plt.plot()`, `plt.axhline()`, `plt.axhspan()`, `plt.scatter()`, `plt.legend()`

### BT_TL_10.3 – Biểu đồ cột (`Bar`) so sánh độ ẩm đất trung bình của 12 trạm `[M3 – Kết hợp | 25 phút]`
- **Bối cảnh kỹ thuật:** Khi so sánh các đối tượng rời rạc (`S01`–`S12`), biểu đồ cột (`Bar`) phù hợp hơn biểu đồ đường.
- **Mục tiêu:** Vẽ biểu đồ cột 12 trạm, tô màu nổi bật trạm khô nhất (`S11`), gắn nhãn số trên đầu cột và kẻ đường trung bình toàn hệ thống (`36.07%`).
- **Kiến thức và cú pháp sử dụng:** `plt.bar()`, danh sách màu sắc theo điều kiện, `plt.text()`, `plt.axhline()`.
- **Dữ liệu đầu vào:** Độ ẩm đất trung bình của 12 trạm từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Tính mảng 12 giá trị độ ẩm đất trung bình bằng `NumPy` (`moist_2d.mean(axis=0)` sau khi xác nhận thứ tự `(24, 12)` từ `S01`–`S12`; chưa dùng `Pandas`).
  2. Vẽ biểu đồ cột đứng `S01`–`S12`, tô màu nổi bật (`tomato` / cam đỏ) cho trạm khô nhất `S11` (`34.23%`) khác màu với 11 trạm còn lại.
  3. Ghi giá trị số (`:.2f`) trên đỉnh từng cột và vẽ đường ngang nét đứt mức trung bình toàn hệ thống (`36.07%`).
- **Kết quả đầu ra & Kiểm thử:** 12 cột có đủ nhãn `S01`–`S12`, số liệu trên đỉnh không chồng lên tiêu đề.
- **Câu hỏi nhận xét:** Vì sao không nên dùng biểu đồ đường (`Line`) nối liền từ `S01` sang `S12` cho phép so sánh này?
- **Bảng kiểm chất lượng thực hiện:** Tính và vẽ đúng 12 cột (3đ), tô nổi bật `S11` và kẻ đường TB hệ thống (3đ), gắn nhãn giá trị gọn đẹp (2đ), nhận xét đúng loại biểu đồ (2đ).

> **Hàm / cú pháp gợi ý:** `plt.bar()`, `plt.axhline()`, `plt.text()`, `np.argmin()`

### BT_TL_10.4 – Biểu đồ tần suất (`Histogram`) phân bố độ ẩm đất và dòng điện `[M3 – Kết hợp | 30 phút]`
- **Bối cảnh kỹ thuật:** Cần quan sát phân bố tần suất xuất hiện của độ ẩm đất (288 mẫu) và dòng điện máy bơm khi `ON` (`61` mẫu).
- **Mục tiêu:** Dùng `plt.subplots(1, 2)` vẽ hai biểu đồ `Histogram` đặt cạnh nhau kèm đường tham chiếu kỹ thuật.
- **Kiến thức và cú pháp sử dụng:** `plt.subplots(1, 2)`, `ax.hist(..., bins=15, edgecolor="black")`, `ax.axvline()`.
- **Dữ liệu đầu vào:** Toàn bộ `SoilMoisture_pct` (288 mẫu) và `Pump_Current_A` khi `ON` (`61` mẫu) từ `measurements.csv`.
- **Yêu cầu thực hiện:**
  1. Trục trái: `Histogram` độ ẩm đất (288 mẫu, `bins=15`), kẻ `axvline` tại `30%` và `40%`.
  2. Trục phải: `Histogram` dòng điện khi `ON` (`61` mẫu, `bins=10`), kẻ `axvline` tại dòng định mức giả định `1.5 A` của bộ dữ liệu mô phỏng (không phải ngưỡng cảnh báo hay giới hạn bảo vệ).
  3. Đặt `tight_layout()` để hai hình không chồng chữ.
- **Kết quả đầu ra & Kiểm thử:** Cả hai hình có đủ tiêu đề con, đơn vị trục hoành và trục tung (`Số mẫu`), chú giải cho các đường tham chiếu, tổng tần số các bins bằng `288` và `61`.
- **Câu hỏi nhận xét:** Số lượng mẫu và số khoảng chia (`bins`) ảnh hưởng như thế nào đến hình dạng `Histogram`? Vì sao không thể chỉ tăng số mẫu hoặc số `bins` mà mặc nhiên kết luận biểu đồ phản ánh đúng phân bố của toàn bộ hệ thống?
- **Bảng kiểm chất lượng thực hiện:** Bố cục `subplots(1, 2)` sạch đẹp (3đ), vẽ đúng 2 `Histogram` kèm đường tham chiếu (4đ), đủ đơn vị/tiêu đề (1đ), nhận xét thuyết phục (2đ).

> **Hàm / cú pháp gợi ý:** `plt.subplots(1, 2)`, `ax.hist(..., bins=..., edgecolor="black")`, `ax.axvline()`, `plt.tight_layout()`

### BT_TL_10.5 – Hệ `Subplots` tách trục `Voltage – Current – Power` và đánh dấu dấu hiệu bất thường `[M5 – Tích hợp | 40 phút]`
- **Bối cảnh kỹ thuật:** Kế thừa kết quả lọc bất thường ở Buổi 09 trên `measurements_missing.csv`, ta cần biểu diễn đồng thời `Pump_Voltage_V`, `Pump_Current_A` và `Power_W` mà **không trộn đơn vị**.
- **Mục tiêu:** Thiết kế bảng 3 biểu đồ con xếp dọc (`3 × 1`, dùng chung trục hoành), đánh dấu nổi bật các mẫu bất thường và lưu tệp ảnh độ phân giải cao.
- **Kiến thức và cú pháp sử dụng:** `plt.subplots(3, 1, sharex=True)`, `ax.axhspan()`, `ax.scatter()`, `plt.savefig(..., dpi=150)`.
- **Dữ liệu đầu vào:** Tập `on_electrical_complete` (`59` bản ghi từ `measurements_missing.csv` có `Station_ID` thuộc `S01`–`S12`, `Pump_Command == "ON"`, và có đủ cả `Pump_Voltage_V` lẫn `Pump_Current_A` hợp lệ số — lưu ý `Sample_ID = 42` thiếu điện áp và `190` thiếu dòng điện nên không nằm trong `59` mẫu này).
- **Yêu cầu thực hiện:**
  1. Dùng `Sample_ID` làm trục hoành và vẽ bằng `scatter()` (vì các mẫu rời rạc đến từ nhiều trạm và thời điểm khác nhau, không nối thành đường tín hiệu liên tục của một máy bơm).
  2. Trục 1 (`V`): `Pump_Voltage_V`, tô dải mô phỏng `axhspan(11.4, 12.6)`, đánh dấu đỏ các mẫu ngoài dải `[11.4, 12.6] V` (`Sample_ID = [36, 143]`).
  3. Trục 2 (`A`): `Pump_Current_A`, tô dải mô phỏng `axhspan(1.20, 1.80)`, đánh dấu đỏ các mẫu mất dòng (`[16, 92]`) và ngoài dải `[1.20, 1.80] A` (`[58, 161]`).
  4. Trục 3 (`W`): `Power_W = U * I`, kẻ đường ngang `axhline(18.0)` tham chiếu theo `12 V × 1.5 A` (không phải ngưỡng giới hạn công suất thực tế); kiểm tra danh sách bất thường khớp đúng `[16, 36, 58, 92, 143, 161]` (là dấu hiệu cần kiểm tra trong dữ liệu mô phỏng, không kết luận hỏng máy bơm).
  5. Xuất ảnh `pump_diagnostics.png` (`dpi=150`, `bbox_inches="tight"`) và viết 3–4 dòng nhận xét kỹ thuật tổng hợp.
- **Kết quả đầu ra & Kiểm thử:** Tệp `pump_diagnostics.png` hiển thị rõ cả 3 trục, không bị cắt chữ, điểm bất thường nổi bật dễ nhận diện.
- **Câu hỏi nhận xét:** Vì sao một mẫu có `U = 12.0 V` bình thường ở Trục 1 nhưng `I = 0.0 A` ở Trục 2 lại khiến công suất ở Trục 3 rơi về `0 W`?
- **Bảng kiểm chất lượng thực hiện:** Tách đúng 3 trục đơn vị `V / A / W` (3đ), khoanh đúng tất cả điểm bất thường theo đáp án (3đ), xuất ảnh `dpi=150` đẹp gọn (2đ), nhận xét kỹ thuật chính xác (2đ).

> **Hàm / cú pháp gợi ý:** `plt.subplots(3, 1, sharex=True)`, `ax.axhspan()`, `ax.scatter(..., color="red")`, `plt.savefig(..., dpi=150)`

---

## 6. Bài tập về nhà (Tự nghiên cứu)

### BT_VN_10.1 (Bài A – Củng cố (bắt buộc)) – Biểu đồ phân tán (`Scatter`) giữa nhiệt độ và độ ẩm đất
- **Mục tiêu:** Rèn cách chọn biểu đồ `Scatter` để quan sát quan hệ giữa 2 đại lượng liên tục.
- **Yêu cầu & Kiểm thử:** Vẽ `Scatter` (`Temperature_C` trục hoành, `SoilMoisture_pct` trục tung) cho đủ `288` mẫu trong `measurements.csv` (`61` `ON` và `227` `OFF`), phân 2 màu riêng kèm `alpha`, đầy đủ tiêu đề, nhãn trục có đơn vị (`Nhiệt độ (°C)`, `Độ ẩm đất (%)`) và chú giải `ON`/`OFF`.
- **Câu hỏi nhận xét:** Dựa trên đám mây điểm, nhóm `ON` và `OFF` phân bố ở vùng nào và vì sao biểu đồ `Scatter` chỉ phản ánh mối liên hệ chứ không tự chứng minh quan hệ nhân quả?

> **Hàm / cú pháp gợi ý:** `plt.scatter()`, `alpha=0.7`, `plt.legend()`

### BT_VN_10.2 (Bài B – Mở rộng (khuyến khích)) – Bản đồ không gian 12 trạm trên lưới 4 × 3
- **Mục tiêu:** Biểu diễn đồng thời vị trí hình học `(X_m, Y_m)` và giá trị đo bằng thang màu (`colormap`).
- **Yêu cầu & Kiểm thử:** Đọc tọa độ `(X_m, Y_m)` từ `stations.csv`, ghép với độ ẩm đất trung bình của từng trạm **theo khóa `Station_ID`** (không ghép theo thứ tự dòng), vẽ 12 điểm với `ax.set_aspect("equal", adjustable="box")` để không méo lưới `4 × 3`, tô màu `cmap="YlGnBu"`, gắn nhãn `S01`–`S12`, nhãn trục `(m)`, tiêu đề và thanh màu `Độ ẩm đất TB (%)`.
- **Câu hỏi nhận xét:** Có xuất hiện khu vực nào trên lưới 4 × 3 khô tập trung hơn các khu vực còn lại không?

> **Hàm / cú pháp gợi ý:** `plt.scatter(x, y, c=..., cmap="YlGnBu")`, `plt.colorbar()`, `plt.annotate()`

### BT_VN_10.3 (Bài C – Chuẩn bị buổi sau (bắt buộc) – Cầu nối sang Buổi 11) – Làm quen gom nhóm nhanh bằng `Pandas`
- **Mục tiêu:** Làm quen trước với `DataFrame.groupby()` (nội dung chính sẽ học ở Chương 11 / Buổi 11; không yêu cầu giải thích toàn bộ cơ chế Pandas ở Buổi 10).
- **Yêu cầu:** Chạy 3 dòng lệnh sau (nếu chạy từ `Thuc_Hanh/` dùng `"data/He_12_Tram/measurements.csv"`, nếu chạy từ `Thuc_Hanh/Buoi_10/` dùng `"data/measurements.csv"`) và đối chiếu cột `SoilMoisture_pct` với biểu đồ cột ở BT_TL_10.3:

```python
import pandas as pd
df = pd.read_csv("data/He_12_Tram/measurements.csv")
print(df.groupby("Station_ID")[["Temperature_C", "SoilMoisture_pct"]].mean().round(2))
```

- **Câu hỏi nhận xét:** So với cách đọc CSV và tự `reshape(24, 12)` bằng NumPy, lệnh `groupby("Station_ID")` của Pandas có lợi thế gì khi số bản ghi của các trạm không bằng nhau?

> **Hàm / cú pháp gợi ý:** `import pandas as pd`, `pd.read_csv()`, `.groupby().mean()`

---

## 7. Tổng kết kiến thức, năng lực đạt được và Rubric đánh giá
- **Năng lực kỹ thuật đạt được (SK09, SK10):** Lựa chọn đúng loại đồ thị cho từng mục đích, tuân thủ tách trục đơn vị và diễn giải ý nghĩa kỹ thuật có căn cứ từ hình vẽ.
- **Quy ước đánh giá:** Rubric cuối buổi dưới đây là căn cứ chấm điểm tổng thể của buổi học; *Bảng kiểm chất lượng thực hiện* trong từng bài dùng để sinh viên tự kiểm tra (không cộng dồn thành điểm buổi học). Với bài tập về nhà: **Bài A (Củng cố)** và **Bài C (Chuẩn bị buổi sau)** là bắt buộc; **Bài B (Mở rộng)** khuyến khích cho sinh viên hoàn thành thêm.
- **Rubric chấm điểm tham khảo Buổi 10 (thang 10 điểm):**
  - Chọn đúng loại biểu đồ và tách trục chuẩn đơn vị: `2.5 đ`
  - Biểu diễn chính xác dữ liệu, ngưỡng `30%/40%` và dấu hiệu bất thường: `3.0 đ`
  - Trình bày đầy đủ tiêu đề, nhãn trục, đơn vị, chú giải, lưới, không đè chữ: `2.5 đ`
  - Viết nhận xét kỹ thuật sắc nét từ biểu đồ: `2.0 đ`
- **Phân hóa mức độ:** *Cơ bản* (BT_TL_10.1–BT_TL_10.2) | *Khá* (BT_TL_10.3–BT_TL_10.4) | *Tốt* (BT_TL_10.5 hoàn chỉnh + xuất ảnh) | *Mở rộng* (đủ BT_VN_10.1–BT_VN_10.3).
