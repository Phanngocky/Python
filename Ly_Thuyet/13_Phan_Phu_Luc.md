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
| Tệp TXT/CSV | `with open(p, mode, encoding="utf-8")`, `csv.reader()`, `csv.writer()`, `os.replace()` | Đọc, ghi, nối thêm và cập nhật tệp an toàn |
| NumPy | `np.array()`, `dtype/ndim/shape/size`, `np.mean/std/min/max`, `& \| ~`, `np.where()` | Tính toán vectơ hóa và lọc Boolean Mask |
| Matplotlib | `plt.subplots()`, `plot()`, `scatter()`, `bar()`, `hist()`, `axhline()`, `annotate()`, `savefig()` | Trực quan hóa và lưu biểu đồ kỹ thuật |
| Pandas & ML | `read_csv()`, `info()`, `isna()`, `dropna(subset=...)`, `groupby().agg()`, `merge()`, `rolling()`, `LinearRegression()` | Quản lý bảng, kết hợp nguồn và dự báo tuyến tính |

---

## Phụ lục C. Quy ước tệp dữ liệu CSV xuyên suốt (Hệ 12 trạm × 24 giờ)

- **`stations.csv` (12 dòng):** `Station_ID`, `X`, `Y` ($X \in \{10, 20, 30, 40\}$, $Y \in \{10, 20, 30\}$, đơn vị `m`).
- **`measurements.csv` (288 dòng chuẩn):** `Timestamp` (`00:00` → `23:00`), `Station_ID` (`S01`–`S12`), `Temperature_C` (`°C`, nhiệt độ môi trường), `Humidity_pct` (`%`, độ ẩm đất — phân biệt với độ ẩm không khí `%RH`), `Voltage_V` (`V`, điện áp cấp máy bơm DC `12 V`), `Current_A` (`A`, dòng điện tiêu thụ tải), `Pump_Status` (`ON`/`OFF`).
- **`measurements_missing.csv` (290 dòng kiểm thử):** chứa 6 ô thiếu `Temperature_C`, 4 ô thiếu `Voltage_V` và 2 bản ghi mã trạm `S99` không có trong `stations.csv`.
- **`station_graph.csv` (21 cạnh):** `Source`, `Target`, `Distance_m` (trọng số không âm, tính theo khoảng cách Euclid).

---

## Phụ lục D. Tổng hợp các công thức kỹ thuật và toán học trong giáo trình

1. **Định luật Ohm và công suất điện (tải DC):** $I = \frac{U}{R}$ (`A`), $P = U \times I = \frac{U^2}{R} = I^2 R$ (`W`). *(Lưu ý: với động cơ xoay chiều AC, cần xét thêm hệ số công suất $\cos\varphi$ và phép đo công suất tác dụng thực.)*
2. **Quy đổi ADC $N$ bit (toàn thang mã):** $V = \frac{\text{ADC}}{2^N - 1} V_{\text{ref}}$ (với 12 bit, $V_{\text{ref}} = 3{,}3\text{ V}$: $V = \frac{\text{ADC}}{4095} \times 3{,}3$).
3. **Cảm biến nhiệt độ tuyến tính LM35 (giả thiết chuyên biệt):** $T = \frac{V_{\text{out}}}{0{,}010}$ (`°C`, ứng với độ nhạy $10\text{ mV/°C}$).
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
