# PHẦN PHỤ LỤC: TRA CỨU KỸ THUẬT, CÔNG THỨC VÀ THUẬT NGỮ

## Phụ lục A. Cài đặt môi trường Python và thư viện chuẩn học phần

1. **Cài đặt cục bộ (Windows / macOS / Linux):** Tải Python `3.11+` từ https://www.python.org/downloads/ (tích chọn **Add python.exe to PATH** trên Windows) và dùng **Visual Studio Code** kèm tiện ích mở rộng *Python* và *Jupyter*.
2. **Cài đặt thư viện dùng trong giáo trình:**
```bash
pip install numpy matplotlib pandas scikit-learn
```
3. **Môi trường trực tuyến (Google Colab):** Truy cập https://colab.research.google.com/ để chạy ngay mã Python trên trình duyệt mà không cần cài đặt cục bộ (đã cài sẵn `NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`).

---

## Phụ lục B. Các lệnh và cú pháp Python thường dùng

| Nhóm | Cú pháp / Hàm tiêu biểu | Ý nghĩa chính |
| :--- | :--- | :--- |
| Nhập/xuất & kiểu | `input()`, `print()`, `f"{v:.3f}"`, `int()`, `float()`, `str()`, `type()` | Tiếp nhận, chuyển kiểu và định dạng hiển thị |
| Điều khiển | `if / elif / else`, `for ... in range(...)`, `while`, `break`, `continue`, `try / except` | Rẽ nhánh, lặp và bắt lỗi dữ liệu/tệp |
| Chuỗi & List | `strip()`, `split(",")`, `join()`, `append()`, `insert()`, `pop()`, `sorted(..., key=...)` | Tách bản ghi, lưu trữ và sắp xếp |
| Hàm & Dict | `def f(x): return y`, `dict.get(k, default)`, `keys()`, `values()`, `items()` | Đóng gói chức năng và tra cứu theo khóa |
| Tệp TXT/CSV | `with open(p, mode, encoding="utf-8")`, `csv.DictReader()`, `csv.DictWriter()`, `csv.reader()` | Đọc, ghi và kiểm định tệp văn bản/bảng CSV |
| NumPy | `np.array()`, `reshape()`, `axis=0/1`, `np.mean/std(ddof=0)/ptp/argmin/argmax`, `np.isnan()`, `np.where()` | Tính toán vectơ hóa, ma trận 2D và lọc Boolean Mask |
| Matplotlib | `plt.subplots()`, `plot()`, `scatter()`, `bar()`, `hist()`, `axhline()`, `axhspan()`, `annotate()`, `savefig()` | Trực quan hóa tách trục đơn vị và lưu biểu đồ |
| Pandas & Dự báo | `read_csv()`, `to_numeric(errors="coerce")`, `isna()`, `groupby().agg()/transform()`, `merge()`, `rolling()`, `np.polyfit()` | Quản lý bảng, kết hợp nguồn và dự báo tuyến tính |

---

## Phụ lục C. Quy ước tệp dữ liệu CSV xuyên suốt (`Thuc_Hanh/data/He_12_Tram/`)

- **`stations.csv` (12 dòng × 6 cột):** `Station_ID`, `X_m`, `Y_m` ($X_m \in \{10, 20, 30, 40\}$, $Y_m \in \{10, 20, 30\}$, đơn vị `m`), `Pump_ID` (`P01`–`P12`), `Pump_RatedVoltage_V` (`12.0 V`), `Pump_RatedCurrent_A` (`1.5 A`, giả định mô phỏng).
- **`measurements.csv` (288 dòng chuẩn × 8 cột, sắp xếp theo `(Timestamp, Station_ID)`):** `Sample_ID` (`1..288`), `Timestamp` (`2026-01-01 00:00:00` → `23:00:00`), `Station_ID` (`S01`–`S12`), `Temperature_C` (`°C`), `SoilMoisture_pct` (`%`, độ ẩm đất), `Pump_Command` (`ON`/`OFF`, vùng trễ `30% / 40%`), `Pump_Voltage_V` (`V`, tại đầu vào máy bơm), `Pump_Current_A` (`A`, `0.00 A` khi `OFF`, `1.20–1.80 A` trong khoảng mô phỏng `ON`).
- **`measurements_missing.csv` (288 dòng kiểm thử × 8 cột):** giữ nguyên 288 dòng để đối chiếu 1–1; gồm `22` dòng có lỗi (8 ô trống, 2 sai kiểu `"ERR"`/`"N/A"`, 3 ngoài miền vật lý, 2 mã `S99` thay thế `S01` tại `Sample_ID = 145, 277` nên `S01` còn `22` dòng, và 7 mẫu bất đồng bộ lệnh–điện). Sau `pd.to_numeric(..., errors="coerce")` có tổng `10` ô `NaN`.
- **`adc_measurements.csv` (288 dòng × 5 cột):** `Sample_ID`, `Timestamp`, `Station_ID`, `ADC_Value` (`0–4095`), `Sensor_Output_V` (`0–3.3 V`, tách biệt hoàn toàn với `Pump_Voltage_V`).
- **`station_graph.csv` (21 cạnh × 3 cột):** `Source`, `Target`, `Distance_m` (đồ thị vô hướng, trọng số không âm).

---

## Phụ lục D. Tổng hợp các công thức kỹ thuật và toán học trong giáo trình

1. **Định luật Ohm, công suất tức thời (tải DC) và tỷ số dòng điện:** $I = \frac{U}{R}$ (`A`), $P = U \times I$ (`W`), $K_I = \frac{I}{I_{\text{rated}}}$ (không thứ nguyên). *(Lưu ý: không suy diễn điện năng `Wh` từ mẫu đo tức thời mỗi giờ nếu không biết thời gian máy bơm chạy thực tế.)*
2. **Quy đổi ADC $N$ bit (mô hình xấp xỉ tuyến tính hai điểm cuối):** $V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$ (với 12 bit, $V_{\text{ref}} = 3{,}3\text{ V}$: $V = \frac{\text{ADC}}{4095} \times 3{,}3$; chưa xét sai số lượng tử và phi tuyến phần cứng).
3. **Cảm biến nhiệt độ tuyến tính LM35 (giả thiết độ nhạy $10\text{ mV/°C}$):** $T = \frac{V_{\text{out}}}{0{,}010}$ (`°C`, với $V_{\text{out}}$ tính bằng `V`).
4. **Độ lệch chuẩn tổng thể (`ddof=0`) và mẫu (`ddof=1`):**
   $$\sigma_{\text{pop}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i - \mu)^2}, \qquad s_{\text{sample}} = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N}(x_i - \bar{x})^2}$$
5. **Tuyến cáp ngang tối ưu (Chương 8 / Buổi 07 mở rộng):** $a^* \in \arg\min_a \sum_{i=1}^{n} |y_i - a|$ (nghiệm là **trung vị** của các tọa độ $y_i$; không tính chiều dài trục cáp ngang chính).
6. **Trung bình trượt cửa sổ $M$ (Chương 12 / Buổi 12):** $MA[k] = \frac{1}{M}\sum_{i=0}^{M-1} x[k - i]$.
7. **Sai số tuyệt đối trung bình (`MAE`):** $\text{MAE} = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|$.

---

## Phụ lục E. Bảng thuật ngữ Việt – Anh thông dụng

| Thuật ngữ tiếng Việt | Thuật ngữ tiếng Anh |
| :--- | :--- |
| Trình thông dịch / Trình biên dịch | Interpreter / Compiler |
| Chuyển đổi kiểu dữ liệu | Type casting / Type conversion |
| Cắt lát (chuỗi, danh sách, mảng) | Slicing |
| Ngoại lệ / Xử lý ngoại lệ | Exception / Exception handling |
| Con trỏ tệp | File pointer |
| Từ điển lồng nhau | Nested Dictionary |
| Tính toán vectơ hóa | Vectorization |
| Mặt nạ logic | Boolean Mask |
| Độ lệch chuẩn tổng thể / mẫu | Population / Sample standard deviation |
| Dữ liệu thiếu | Missing values (`NaN`) |
| Trung bình trượt | Moving Average / Rolling mean |
| Rò rỉ dữ liệu | Data Leakage |
| Hồi quy tuyến tính | Linear Regression |
| Sai số tuyệt đối trung bình | Mean Absolute Error (`MAE`) |
| Đồ thị có trọng số | Weighted Graph |
