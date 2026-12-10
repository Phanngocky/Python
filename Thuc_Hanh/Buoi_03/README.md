# THỰC HÀNH BUỔI 03: XỬ LÝ CHUỖI (STRING) VÀ DANH SÁCH (LIST)

- **Thời lượng:** 1 tiết lý thuyết (45 phút) + 3 tiết thực hành (150 phút)
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp và xử lý ngoại lệ](../../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra viết chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.
- **Giới hạn kiến thức:** Chưa sử dụng hàm `def`, `dict`, đọc/ghi tệp `open()`, `csv`, `NumPy`, `Pandas` hay `Matplotlib`.

---

## Phần A – Bài tập thực hành trên lớp (`03_Class_Exercises.docx`)

### Bài 1 (BT3.1) – Chuẩn hóa mã cảm biến *(20 phút)*

Viết chương trình đọc mã cảm biến từ bàn phím, dùng `strip()` và `upper()` chuẩn hóa, in độ dài cùng ký tự đầu/cuối nếu không rỗng (nếu rỗng thì báo lỗi). Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập mã cảm biến: <b>  st01  </b>
Mã sau chuẩn hóa: ST01
Độ dài: 4
Ký tự đầu: S
Ký tự cuối: 1

Nhập mã cảm biến: <b>   </b>
Lỗi: Mã cảm biến rỗng
</pre>

**Hàm / cú pháp gợi ý:** `input`, `strip`, `upper`, `len`, chỉ số `s[0]`, `s[-1]`, `if`, `else`, `print`

---

### Bài 2 (BT3.2) – Tách và kiểm tra bản ghi đo *(30 phút)*

Viết chương trình đọc bản ghi dạng `sensor_id,temperature_c,adc_value`, kiểm tra tuần tự: đủ 3 trường → không trường rỗng → chuyển kiểu (`try-except ValueError`) → miền nhiệt độ `-40..125 °C` và ADC `0..4095`. Nếu hợp lệ, tính điện áp $V = ADC / 4095 \times 3.3$. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập bản ghi: <b>ST01,25.6,2500</b>
Mã cảm biến: ST01
Nhiệt độ: 25.6 °C
ADC: 2500
Điện áp: 2.015 V
Trạng thái bản ghi: HỢP LỆ

Nhập bản ghi: <b>ST01,25.6</b>
Trạng thái bản ghi: KHÔNG HỢP LỆ (sai số trường)

Nhập bản ghi: <b>ST01,,2500</b>
Trạng thái bản ghi: KHÔNG HỢP LỆ (trường rỗng)

Nhập bản ghi: <b>ST01,abc,2500</b>
Trạng thái bản ghi: KHÔNG HỢP LỆ (sai kiểu dữ liệu)

Nhập bản ghi: <b>ST01,25.6,5000</b>
Trạng thái bản ghi: KHÔNG HỢP LỆ (ADC ngoài miền 0-4095)
</pre>

**Hàm / cú pháp gợi ý:** `input`, `strip`, `split`, `len`, `float`, `int`, `try`, `except ValueError`, `if`, `elif`, `print`, `f-string`

---

### Bài 3 (BT3.3) – Quản lý dãy mẫu ADC *(30 phút)*

Cho sẵn `adc_values = [1200, 1800, 2500, 3200, 2800]`. In danh sách, số mẫu, mẫu đầu/cuối, ba mẫu đầu; tính tổng, trung bình; đếm mẫu lớn hơn `2500`; tìm lớn nhất/nhỏ nhất bằng vòng lặp (không dùng `min()`/`max()`); đếm số mẫu ngoài miền `0–4095`. Kết quả chạy mẫu:

<pre>
Danh sách ADC: [1200, 1800, 2500, 3200, 2800]
Số lượng mẫu: 5
Mẫu đầu: 1200 | Mẫu cuối: 2800 | Ba mẫu đầu: [1200, 1800, 2500]
Tổng: 11500 | Trung bình: 2300.00
Số mẫu lớn hơn 2500: 2
Lớn nhất: 3200 | Nhỏ nhất: 1200
Số mẫu ngoài miền 0-4095: 0
</pre>

**Hàm / cú pháp gợi ý:** `list`, `len`, `[0]`, `[-1]`, `[:3]`, `for`, `if`, biến đếm/tích lũy, `print`, `f-string`

---

### Bài 4 (BT3.4) – Cập nhật danh sách mẫu đo *(25 phút)*

Cho `values = [1200, 1800, 2500, 3000]`. Thực hiện lần lượt: thay chỉ số `1` thành `2000` → `append(2800)` → `insert(1, 1500)` → `remove(3000)` → `pop()`, in danh sách sau mỗi bước. Kết quả chạy mẫu:

<pre>
Ban đầu  : [1200, 1800, 2500, 3000]
Cập nhật : [1200, 2000, 2500, 3000]
Append   : [1200, 2000, 2500, 3000, 2800]
Insert   : [1200, 1500, 2000, 2500, 3000, 2800]
Remove   : [1200, 1500, 2000, 2500, 2800]
Pop      : [1200, 1500, 2000, 2500] (giá trị lấy ra: 2800)
</pre>

**Hàm / cú pháp gợi ý:** `list`, `values[i]`, `append`, `insert`, `in`, `remove`, `pop`, `print`

---

### Bài 5 (BT3.5) – Phân tích dữ liệu nhiều cảm biến *(45 phút)*

Cho 8 bản ghi chuỗi (`ST01..ST06`, gồm hợp lệ, sai kiểu, ngoài miền, rỗng và mã lặp). Kiểm định từng bản ghi, lưu đồng bộ vào 3 danh sách song song (`valid_ids`, `valid_temperatures`, `valid_adc`), phát hiện mã trùng mà không xóa bản ghi hợp lệ, tính nhiệt độ trung bình và đếm mẫu lớn hơn `30 °C`. Kết quả chạy mẫu:

<pre>
Tổng số bản ghi: 8
Số bản ghi hợp lệ: 5
Số bản ghi không hợp lệ: 3
Danh sách mã cảm biến trùng: ['ST02', 'ST01']
Nhiệt độ hợp lệ: [25.6, 31.2, 28.5, 30.5, 24.8]
Nhiệt độ trung bình: 28.12 °C
Số bản ghi có nhiệt độ lớn hơn 30 °C: 2
</pre>

**Hàm / cú pháp gợi ý:** `for`, `strip`, `split`, `len`, `try`, `except ValueError`, `if`, `continue`, `append`, `in`, `not in`, `print`, `f-string`

---

## Phần B – Bài tập về nhà (`04_Homework.docx`)

### Bài 1 (HW3.1 – Củng cố) – Phân tích chuỗi dữ liệu đo có khoảng trắng thừa

Nhập bản ghi có khoảng trắng thừa quanh dấu phẩy, chuẩn hóa từng trường, kiểm định 5 dạng lỗi và tính điện áp. Nhật ký chạy mẫu (dữ liệu người dùng nhập được **in đậm**):

<pre>
Nhập bản ghi: <b>  ST08 , 27.5 , 2850  </b>
Mã cảm biến: ST08
Nhiệt độ: 27.5 °C
ADC: 2850
Điện áp: 2.297 V

Nhập bản ghi: <b>ST08,,2850</b>
Lỗi: Trường dữ liệu bị rỗng
</pre>

**Hàm / cú pháp gợi ý:** `input`, `strip`, `split`, `len`, `float`, `int`, `try`, `except ValueError`, `if`, `print`, `f-string`

---

### Bài 2 (HW3.2 – Vận dụng) – Phân tích dãy nhiệt độ và lọc mẫu HIGH

Cho `temperatures = [24.5, 25.0, 31.2, 28.5, 35.0, 29.0, 32.5, 26.0, 38.0, 27.5]`. Tính trung bình, tìm min/max bằng vòng lặp, đếm 3 mức (`LOW`/`NORMAL`/`HIGH`), tạo danh sách mới chỉ chứa mẫu `HIGH` (không đổi danh sách gốc) và in vị trí chỉ số từng mẫu `HIGH`. Kết quả chạy mẫu:

<pre>
Số lượng mẫu: 10 | Trung bình: 29.72 °C
Nhỏ nhất: 24.5 °C | Lớn nhất: 38.0 °C
LOW: 0 | NORMAL: 6 | HIGH: 4
Danh sách mẫu HIGH: [31.2, 35.0, 32.5, 38.0]
Vị trí các mẫu HIGH: chỉ số 2 (31.2 °C), chỉ số 4 (35.0 °C), chỉ số 6 (32.5 °C), chỉ số 8 (38.0 °C)
</pre>

**Hàm / cú pháp gợi ý:** `list`, `len`, `for`, `range`, `if`, `elif`, `else`, `append`, `print`, `f-string`

---

### Bài 3 (HW3.3 – Cầu nối) – Từ thao tác lặp lại đến ý tưởng xây dựng hàm

Từ lời giải `BT3.5`, liệt kê các thao tác bị lặp lại cho từng bản ghi, chọn ít nhất 3 nhóm thao tác có thể tách thành khối độc lập, viết giả mã 7 bước kiểm tra một bản ghi và giải thích lợi ích khi đóng gói thành hàm (chưa sử dụng `def`).
