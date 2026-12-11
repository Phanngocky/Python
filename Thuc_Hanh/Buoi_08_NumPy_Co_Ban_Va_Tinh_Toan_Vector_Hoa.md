# BUỔI 08: NUMPY CƠ BẢN – MẢNG SỐ VÀ TÍNH TOÁN VECTOR HÓA

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Phân bổ thực hành:** Tiết 1 (`BT8.1`, `BT8.2`) · Tiết 2 (`BT8.3`) · Tiết 3 (`BT8.4`, `BT8.5` tích hợp)
- **Liên kết lý thuyết:** [Chương 9 – NumPy: Mảng số, vectơ hóa, lọc và phát hiện bất thường](../Ly_Thuyet/Chuong_09_NumPy_Mang_So_Vecto_Hoa_Va_Loc_Du_Lieu.md)
- **Dữ liệu chuẩn hệ 12 trạm (288 bản ghi):** [`data/He_12_Tram/`](data/He_12_Tram/)

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

### Bài 1 (BT8.1 – Bắt buộc) – Khởi tạo và khảo sát mảng dữ liệu cảm biến

Chuyển dữ liệu nhiệt độ đo tại 24 thời điểm của một trạm cảm biến từ danh sách Python sang mảng `NumPy` (`temperature_array`), sau đó in toàn bộ mảng và kiểm tra các thuộc tính `dtype`, `ndim`, `size`, `shape`, đồng thời so sánh kiểu dữ liệu giữa `list` và `ndarray`.

**Dữ liệu đầu vào:**
```python
temperature = [
    24.5, 24.8, 25.0, 25.2, 25.5, 26.0, 26.2, 26.5,
    27.0, 27.2, 27.5, 28.0, 28.2, 28.5, 29.0, 29.2,
    29.5, 30.0, 30.2, 30.5, 30.8, 31.0, 31.2, 31.5
]
```

**Nhật ký chạy mẫu:**
<pre>
Kiểu danh sách : &lt;class 'list'&gt;
Kiểu NumPy     : &lt;class 'numpy.ndarray'&gt;
dtype          : float64
ndim           : 1
size           : 24
shape          : (24,)
</pre>

> **Câu hỏi phân tích:** Mảng trên có bao nhiêu chiều, bao nhiêu mẫu đo và vì sao nên dùng `NumPy` khi xử lý lượng lớn dữ liệu đo?  
> **Hàm / cú pháp hữu ích:** `import numpy as np`, `np.array()`, `dtype`, `ndim`, `size`, `shape`, `type()`

---

### Bài 2 (BT8.2 – Bắt buộc) – Truy cập và trích xuất dữ liệu trong mảng

Sử dụng lại mảng `temperature_array` 24 mẫu ở **BT8.1**, trích xuất: (1) lần đo đầu tiên, (2) lần đo cuối cùng, (3) lần đo thứ 10, (4) 6 mẫu đầu tiên, (5) 6 mẫu cuối cùng, (6) các mẫu từ lần đo thứ 5 đến lần đo thứ 12, (7) các mẫu tại những thời điểm chẵn (`0, 2, 4, ...`).

> **Lưu ý quy ước chỉ số:** Thứ tự lần đo đếm từ `1`, còn chỉ số mảng Python đếm từ `0` (`chỉ số = thứ tự lần đo - 1`).

**Nhật ký chạy mẫu:**
<pre>
Lần đo 1 (idx 0)    : 24.5 °C
Lần đo cuối (idx -1): 31.5 °C
Lần đo 10 (idx 9)   : 27.2 °C
6 mẫu đầu           : [24.5 24.8 25.  25.2 25.5 26. ]
Lần đo 5 đến 12     : [25.5 26.  26.2 26.5 27.  27.2 27.5 28. ]
Số mẫu thời điểm chẵn: 12
</pre>

> **Hàm / cú pháp hữu ích:** `arr[0]`, `arr[-1]`, `arr[9]`, `arr[:6]`, `arr[-6:]`, `arr[4:12]`, `arr[::2]`

---

### Bài 3 (BT8.3 – Bắt buộc) – Tính toán và hiệu chỉnh dữ liệu bằng phép toán mảng

Một cảm biến điện áp có sai lệch hệ thống $+0{,}02	ext{ V}$. Viết chương trình tính mảng điện áp sau hiệu chỉnh $V_{	ext{corrected}} = V_{	ext{measured}} - 0{,}02$, mảng sai lệch, điện áp sau khuếch đại độ lợi $2$ và in bảng so sánh trước – sau hiệu chỉnh.

**Dữ liệu đầu vào:**
```python
voltage = np.array([1.02, 1.05, 1.08, 1.04, 1.07, 1.03,
                    1.09, 1.06, 1.01, 1.05, 1.04, 1.08])
```

**Nhật ký chạy mẫu:**
<pre>
Điện áp gốc TB        : 1.050 V
Sau hiệu chỉnh -0.02 V: 1.030 V
Sau khuếch đại x2 TB  : 2.060 V
</pre>

> **Câu hỏi phân tích:** Có cần dùng vòng lặp để trừ `0.02 V` cho từng phần tử không? Điều gì xảy ra nếu thực hiện phép trừ tương tự trên `list` Python?  
> **Hàm / cú pháp hữu ích:** phép toán vectơ hóa `-`, `*`, `np.round()`, `np.mean()`

---

### Bài 4 (BT8.4 – Bắt buộc) – Chuyển đổi ADC 12 bit và tính toán thống kê

Bộ ADC 12 bit có miền giá trị `0–4095`, điện áp tham chiếu $V_{	ext{ref}} = 3{,}3	ext{ V}$. Chuyển đổi mảng `adc` sang điện áp theo công thức $V = rac{	ext{ADC}}{4095} 	imes 3{,}3$, sau đó tính trung bình, lớn nhất, nhỏ nhất và độ lệch chuẩn (`np.std()` mặc định `ddof=0`).

**Dữ liệu đầu vào:**
```python
adc = np.array([1250, 2100, 3050, 4095, 0, 2750,
                3300, 1800, 2900, 3100, 2500, 2200])
```

**Nhật ký chạy mẫu:**
<pre>
Điện áp TB : 1.944 V
Nhỏ nhất   : 0.000 V (ADC = 0)
Lớn nhất   : 3.300 V (ADC = 4095)
Độ lệch chuẩn (ddof=0): 0.858 V
</pre>

> **Hàm / cú pháp hữu ích:** `np.mean()`, `np.min()`, `np.max()`, `np.std()`, `f-string (:.3f)`

---

### Bài 5 (BT8.5 – Tích hợp) – Phân tích dữ liệu đo 3 đại lượng của một trạm

Đọc 24 mẫu `Temperature_C`, `Humidity_pct` (độ ẩm đất), `Voltage_V` và `Current_A` (tính thêm công suất tải DC $P = U \times I$) của trạm `S01` từ [`data/He_12_Tram/measurements.csv`](data/He_12_Tram/measurements.csv) vào ba mảng `NumPy`. Kiểm tra cả ba mảng có cùng số phần tử (`24`), tính `mean`, `min`, `max`, `std` cho từng đại lượng và in báo cáo nhận xét.

> **Hàm / cú pháp hữu ích:** `np.array()`, `arr.size`, `np.mean()`, `np.min()`, `np.max()`, `np.std()`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

### Bài 1 (HW8.1 – Củng cố) – Phân tích 24 mẫu nhiệt độ và độ ẩm trạm `S02`
Trích xuất 24 mẫu nhiệt độ và độ ẩm của trạm `S02`, so sánh thống kê 12 giờ đầu ngày (`00:00–11:00`) với 12 giờ cuối ngày (`12:00–23:00`).

### Bài 2 (HW8.2 – Tối ưu) – So sánh vòng lặp Python thuần và `NumPy`
Chuyển đổi `100 000` mẫu `ADC` sang điện áp bằng hai cách (vòng lặp `for` và vectơ hóa `NumPy`), kiểm chứng kết quả tương đương bằng `np.testing.assert_allclose()` và đo thời gian lặp bằng `timeit`.

### Bài 3 (HW8.3 – Cầu nối sang Buổi 09) – Tổ chức mảng song song nhiều cảm biến
Tạo ba mảng song song cùng kích thước (`station_ids`, `temperatures`, `voltages`) cho 12 trạm tại cùng một thời điểm đo và kiểm tra sự tương ứng theo chỉ số (chưa yêu cầu lọc phức tạp).
