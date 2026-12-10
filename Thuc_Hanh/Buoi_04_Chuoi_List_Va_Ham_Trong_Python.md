# BUỔI 04: CHUỖI, LIST VÀ HÀM TRONG PYTHON

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 4–5 – Chuỗi, List và Hàm trong Python](../Ly_Thuyet/Chuong_05_Ham_Va_To_Chuc_Chuong_Trinh.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Chủ đề: Xây dựng và sử dụng Hàm trong Python (100% tiếng Việt)

Quy ước trình bày nhật ký chạy mẫu: phần chương trình in ra viết thường; nếu bài tập có nhập liệu từ bàn phím, phần người dùng nhập được in đậm.


### Bài 4.1 (Nền tảng – Mức M2/M3): Xây dựng hàm chuyển đổi ADC sang điện áp

Mục tiêu: Khai báo hàm có tham số, tính theo công thức ADC 12 bit (V_ref = 3.3 V) và trả kết quả bằng return.

Dữ liệu cho sẵn: adc_values = [1250, 2100, 3050, 4095, 0]

- Viết hàm adc_to_voltage(adc_value) trả về điện áp V = adc_value / 4095 * 3.3.
- Duyệt danh sách adc_values, gọi hàm cho từng giá trị và in kết quả với 3 chữ số thập phân.
Nhật ký chạy mẫu:


<pre>
ADC = 1250 -&gt; Điện áp = 1.007 V
ADC = 2100 -&gt; Điện áp = 1.692 V
ADC = 3050 -&gt; Điện áp = 2.458 V
ADC = 4095 -&gt; Điện áp = 3.300 V
ADC = 0 -&gt; Điện áp = 0.000 V
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `return`, `for`, `print`, `f-string (:.3f)`

Tiêu chí chấm (10 điểm): khai báo hàm (2đ); tham số đúng (2đ); công thức (2đ); return đúng (2đ); gọi hàm và in đủ 5 mẫu (2đ).


### Bài 4.2 (Vận dụng – Mức M3, mã khuyết): Xây dựng hàm phân loại trạng thái điện áp

Quy ước ngưỡng: LOW (V < 3.0 V), NORMAL (3.0 <= V <= 3.3 V), HIGH (V > 3.3 V).

Dữ liệu cho sẵn: voltages = [2.8, 3.0, 3.1, 3.3, 3.4, 2.9, 3.2]

Hoàn thiện đoạn mã khuyết sau:


<pre>
def classify_voltage(voltage):
    if __________________:
        return &quot;LOW&quot;
    elif __________________:
        return &quot;NORMAL&quot;
    else:
        return &quot;HIGH&quot;

voltages = [2.8, 3.0, 3.1, 3.3, 3.4, 2.9, 3.2]
for v in voltages:
    print(f&quot;{v:.1f} V -&gt; {classify_voltage(v)}&quot;)
</pre>

Nhật ký chạy mẫu:


<pre>
2.8 V -&gt; LOW
3.0 V -&gt; NORMAL
3.1 V -&gt; NORMAL
3.3 V -&gt; NORMAL
3.4 V -&gt; HIGH
2.9 V -&gt; LOW
3.2 V -&gt; NORMAL
Thống kê: LOW = 2, NORMAL = 4, HIGH = 1
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `if/elif/else`, `return`, `for`, `print`

Tiêu chí chấm (10 điểm): điều kiện đúng kể cả giá trị biên 3.0 và 3.3 (3đ); return đúng (2đ); gọi hàm (2đ); duyệt List (1đ); kết quả đúng (2đ).


### Bài 4.3 (Vận dụng – Mức M3/M4): Xây dựng hàm đếm số lần vượt ngưỡng

Dữ liệu cho sẵn: temperatures = [24.5, 25.0, 31.2, 28.5, 35.0, 29.0, 32.5, 26.0, 38.0, 27.5]

- Viết hàm count_alerts(values, threshold) đếm số phần tử lớn hơn chặt (>) ngưỡng threshold và trả về số lượng.
- Gọi hàm với hai ngưỡng 30 °C và 35 °C rồi in kết quả so sánh.
> **Lưu ý:** mẫu có giá trị bằng đúng ngưỡng (35.0 °C với ngưỡng 35 °C) KHÔNG tính là vượt ngưỡng.

Nhật ký chạy mẫu:


<pre>
Số mẫu vượt ngưỡng 30 °C: 4
Số mẫu vượt ngưỡng 35 °C: 1
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `tham số (values`, `threshold)`, `for`, `if (>)`, `biến đếm`, `return`

Tiêu chí chấm (10 điểm): định nghĩa hàm (2đ); hai tham số (2đ); duyệt và đếm đúng điều kiện > (3đ); return (1đ); kiểm thử đủ hai ngưỡng (2đ).


### Bài 4.4 (Nâng cao – Mức M4): Xây dựng bộ hàm thống kê nhiệt độ

Dữ liệu cho sẵn: temperatures = [26.1, 28.4, 30.5, 29.8, 31.2, 27.6, 30.0, 32.4]

- Viết 4 hàm độc lập bằng vòng lặp (không dùng hàm sum/min/max dựng sẵn): calculate_total(values), calculate_average(values), find_max(values), find_min(values).
- Mở rộng khuyến nghị: kiểm tra List rỗng (trả về None) trong calculate_average, find_max, find_min.
- Gọi các hàm từ chương trình chính và in báo cáo thống kê.
Nhật ký chạy mẫu:


<pre>
Số mẫu: 8
Tổng nhiệt độ: 236.0 °C
Nhiệt độ trung bình: 29.50 °C
Nhiệt độ nhỏ nhất: 26.1 °C
Nhiệt độ lớn nhất: 32.4 °C
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `for`, `len`, `return`, `None`, `if len(values) == 0`

Tiêu chí chấm (10 điểm): phân tách đúng 4 hàm (2đ); thuật toán đúng (4đ); gọi hàm đúng (2đ); báo cáo chính xác (2đ).


### Bài 4.5 (Tích hợp – Mức M4/M5): Tích hợp các hàm phân tích dữ liệu cảm biến

Dữ liệu cho sẵn: adc_values = [2500, 3120, 1800, 3000, 0, 4095]

- Xây dựng 4 hàm: adc_to_voltage(adc_value), classify_voltage(voltage), calculate_average(values), count_alerts(values, threshold).
- Viết hàm main() chuyển đổi danh sách ADC sang danh sách voltages, phân loại từng giá trị, tính điện áp trung bình và đếm số mẫu lớn hơn 2.5 V.
- In báo cáo tổng hợp rõ ràng.
Nhật ký chạy mẫu:


<pre>
ADC = 2500 -&gt; 2.015 V | Trạng thái: LOW
ADC = 3120 -&gt; 2.514 V | Trạng thái: LOW
ADC = 1800 -&gt; 1.451 V | Trạng thái: LOW
ADC = 3000 -&gt; 2.418 V | Trạng thái: LOW
ADC =    0 -&gt; 0.000 V | Trạng thái: LOW
ADC = 4095 -&gt; 3.300 V | Trạng thái: NORMAL
Điện áp trung bình: 1.950 V
Số mẫu vượt ngưỡng 2.5 V: 2
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `main()`, `append`, `for`, `if/elif/else`, `return`, `None`, `f-string`

Tiêu chí chấm (10 điểm): xây dựng đủ 4 hàm (4đ); phối hợp trong main() (2đ); xử lý List (1đ); thống kê đúng (1đ); trình bày báo cáo (2đ).

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố – Vận dụng mở rộng – Cầu nối sang Buổi 05 (Đọc/ghi tệp TXT/CSV)


### HW4.1 (Củng cố & mở rộng): Bộ hàm phân tích 8 mẫu ADC

Dữ liệu cho sẵn: adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]

- Viết các hàm: adc_to_voltage(adc_value), calculate_average(values), find_max(values), find_min(values), count_alerts(values, threshold).
- Trong chương trình chính: tính tổng ADC, trung bình ADC, min/max ADC, số mẫu ADC > 3000, số mẫu ADC == 0; đồng thời chuyển sang danh sách điện áp và in điện áp trung bình, min/max điện áp, số mẫu > 2.0 V và > 2.5 V.
- Kiểm thử riêng trường hợp List rỗng [] cho calculate_average() để chứng minh hàm trả về None và không phát sinh lỗi.
Kết quả tham chiếu:


<pre>
Tổng ADC: 18345 | Trung bình ADC: 2293.125 | Min: 0 | Max: 4095
Số mẫu ADC &gt; 3000: 3 | Số mẫu ADC == 0: 1
Điện áp trung bình: 1.848 V | Min: 0.000 V | Max: 3.300 V
Kiểm thử List rỗng: None
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `return`, `None`, `for`, `append`, `if`, `f-string`


### HW4.2 (Vận dụng kế thừa Buổi 03): Đóng gói quy trình kiểm định bản ghi thành hàm

Dữ liệu cho sẵn:


<pre>
records = [
    &quot;ST01,25.6,2500&quot;,
    &quot;ST02,27.4,3120&quot;,
    &quot;ST03,abc,3100&quot;,
    &quot;ST04,29.1,4200&quot;,
    &quot;ST05,24.8,1800&quot;,
    &quot;ST06,,2500&quot;,
    &quot;ST07,31.2,0&quot;,
]
</pre>

- Viết 4 hàm độc lập tương ứng 4 tầng kiểm tra đã học ở Buổi 03:
- 1. has_three_fields(fields): trả về True nếu len(fields) == 3, ngược lại False.
- 2. has_no_empty_field(fields): trả về True nếu không trường nào rỗng sau strip(), ngược lại False.
- 3. parse_measurements(temp_str, adc_str): chuyển kiểu float và int trong try-except ValueError, trả về (temp, adc) hoặc None nếu lỗi.
- 4. is_in_valid_range(temp, adc): kiểm tra -40 <= temp <= 125 và 0 <= adc <= 4095.
- Viết hàm main() duyệt records bằng 4 hàm trên, liệt kê mã hợp lệ, nêu rõ lý do loại bản ghi lỗi và in tổng hợp.
Kết quả tham chiếu:


<pre>
Bản ghi hợp lệ (4): [&#x27;ST01&#x27;, &#x27;ST02&#x27;, &#x27;ST05&#x27;, &#x27;ST07&#x27;]
Bản ghi không hợp lệ (3): ST03 (sai kiểu), ST04 (ADC ngoài miền), ST06 (trường rỗng)
</pre>


> **Hàm / cú pháp gợi ý:** `def`, `return True/False/None`, `strip`, `split`, `try-except ValueError`, `for`


### HW4.3 (Cầu nối sang Buổi 05 – Không viết mã đọc tệp): Thiết kế kiến trúc hàm

- Lấy bài BT4.5 làm cơ sở, vẽ sơ đồ phân rã chương trình thành các hàm (tên hàm, nhiệm vụ, tham số đầu vào, kết quả trả về).
- Chỉ ra rõ những hàm nào trong BT4.5 và HW4.2 có thể tái sử dụng nguyên vẹn khi chuyển sang đọc dữ liệu từ tệp TXT/CSV ở Buổi 05.
- Giải thích bằng 4–6 câu vì sao phần đọc tệp (I/O) không nên gộp chung vào bên trong các hàm tính toán và thống kê.
Lưu ý giới hạn: Không yêu cầu sử dụng open(), thư viện csv hay tự tạo module ở bài này.
