# BUỔI 03: CẤU TRÚC LẶP VÀ XỬ LÝ CHUỖI DỮ LIỆU

- **Thời lượng:** 1 tiết lý thuyết định hướng + 3 tiết thực hành tại lớp
- **Liên kết lý thuyết:** [Chương 3 – Cấu trúc điều khiển: Điều kiện, vòng lặp & ngoại lệ](../Ly_Thuyet/Chuong_03_Cau_Truc_Dieu_Khien_Dieu_Kien_Va_Vong_Lap.md)
- **Quy ước nhật ký chạy mẫu:** Phần chương trình in ra hiển thị chữ thường; phần dữ liệu người dùng nhập từ bàn phím được **in đậm**.

---

## PHẦN A. BÀI TẬP THỰC HÀNH TẠI LỚP

Xử lý chuỗi (String) và danh sách (List) | Thời lượng: 3 tiết (150 phút)

> **Lưu ý chung:** Không sử dụng hàm def, từ điển (Dictionary) hay đọc/ghi tệp trong các bài bắt buộc. Trong nhật ký chạy mẫu bên dưới, phần chương trình in ra viết chữ thường còn (dữ liệu người dùng nhập được in đậm).


### Bài 1 (BT3.1) – Chuẩn hóa mã cảm biến [20 phút]

Viết chương trình đọc mã cảm biến từ bàn phím, loại bỏ khoảng trắng hai đầu và chuyển sang chữ hoa. In mã sau chuẩn hóa và độ dài; nếu chuỗi không rỗng thì in thêm ký tự đầu và ký tự cuối, nếu rỗng thì thông báo lỗi. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập mã cảm biến: <b>  st01  </b>
Mã sau chuẩn hóa: ST01
Độ dài: 4
Ký tự đầu: S
Ký tự cuối: 1

Nhập mã cảm biến: <b>   </b>
Lỗi: Mã cảm biến rỗng
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `strip`, `upper`, `len`, `chỉ số s[0]`, `s[-1]`, `if`, `else`, `print`


### Bài 2 (BT3.2) – Tách và kiểm tra bản ghi đo [30 phút]

Viết chương trình đọc một bản ghi dạng sensor_id,temperature_c,adc_value, chuẩn hóa và tách theo dấu phẩy. Kiểm tra theo đúng thứ tự: đủ 3 trường → không trường rỗng → chuyển kiểu bằng try-except ValueError → miền nhiệt độ -40 đến 125 °C và ADC 0 đến 4095. Nếu hợp lệ, tính điện áp V = ADC / 4095 × 3.3 và in kết quả. Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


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


> **Hàm / cú pháp gợi ý:** `input`, `strip`, `split`, `len`, `float`, `int`, `try`, `except ValueError`, `if`, `elif`, `print`, `f-string`


### Bài 3 (BT3.3) – Quản lý dãy mẫu ADC [30 phút]

Cho sẵn danh sách adc_values = [1200, 1800, 2500, 3200, 2800]. Viết chương trình: in danh sách và số mẫu; in mẫu đầu, mẫu cuối và ba mẫu đầu tiên; tính tổng, trung bình; đếm số mẫu lớn hơn 2500; tìm giá trị lớn nhất và nhỏ nhất bằng vòng lặp (không dùng hàm min/max); đếm số mẫu ngoài miền 0–4095. Kết quả chạy mẫu:


<pre>
Danh sách ADC: [1200, 1800, 2500, 3200, 2800]
Số lượng mẫu: 5
Mẫu đầu: 1200 | Mẫu cuối: 2800 | Ba mẫu đầu: [1200, 1800, 2500]
Tổng: 11500 | Trung bình: 2300.00
Số mẫu lớn hơn 2500: 2
Lớn nhất: 3200 | Nhỏ nhất: 1200
Số mẫu ngoài miền 0-4095: 0
</pre>


> **Hàm / cú pháp gợi ý:** `list`, `len`, `chỉ số [0]`, `[-1]`, `slicing [:3]`, `for`, `if`, `biến đếm/tích lũy`, `print`, `f-string`


### Bài 4 (BT3.4) – Cập nhật danh sách mẫu đo [25 phút]

Cho sẵn values = [1200, 1800, 2500, 3000]. Thực hiện đúng thứ tự 6 bước sau và in trạng thái danh sách sau từng bước: (1) In ban đầu; (2) Thay phần tử ở chỉ số 1 thành 2000; (3) append(2800); (4) insert(1, 1500); (5) Xóa giá trị 3000 bằng remove(); (6) Dùng pop() lấy và xóa phần tử cuối. Kết quả chạy mẫu:


<pre>
Ban đầu  : [1200, 1800, 2500, 3000]
Cập nhật : [1200, 2000, 2500, 3000]
Append   : [1200, 2000, 2500, 3000, 2800]
Insert   : [1200, 1500, 2000, 2500, 3000, 2800]
Remove   : [1200, 1500, 2000, 2500, 2800]
Pop      : [1200, 1500, 2000, 2500] (giá trị lấy ra: 2800)
</pre>


> **Hàm / cú pháp gợi ý:** `list`, `gán chỉ số values[i]`, `append`, `insert`, `in`, `remove`, `pop`, `print`


### Bài 5 (BT3.5) – Phân tích dữ liệu nhiều cảm biến [45 phút]

Cho sẵn 8 bản ghi chuỗi (gồm các bản ghi hợp lệ, sai kiểu, ngoài miền, rỗng và có mã cảm biến lặp). Viết chương trình duyệt từng bản ghi, kiểm định đầy đủ (3 trường, không rỗng, đúng kiểu, nhiệt độ -40..125 °C, ADC 0..4095), lưu bản ghi hợp lệ đồng bộ vào 3 danh sách song song (valid_ids, valid_temperatures, valid_adc), phát hiện mã trùng (không xóa bản ghi hợp lệ), tính nhiệt độ trung bình và đếm số bản ghi có nhiệt độ lớn hơn 30 °C. Kết quả chạy mẫu:


<pre>
Tổng số bản ghi: 8
Số bản ghi hợp lệ: 5
Số bản ghi không hợp lệ: 3
Danh sách mã cảm biến trùng: [&#x27;ST02&#x27;, &#x27;ST01&#x27;]
Nhiệt độ hợp lệ: [25.6, 31.2, 28.5, 30.5, 24.8]
Nhiệt độ trung bình: 28.12 °C
Số bản ghi có nhiệt độ lớn hơn 30 °C: 2
</pre>


> **Hàm / cú pháp gợi ý:** `for`, `strip`, `split`, `len`, `try`, `except ValueError`, `if`, `continue`, `append`, `in`, `not in`, `print`, `f-string`

---

## PHẦN B. BÀI TẬP VỀ NHÀ

Củng cố (HW3.1) · Vận dụng (HW3.2) · Cầu nối sang Hàm (HW3.3)


### Bài 1 (HW3.1 – Củng cố) – Phân tích chuỗi dữ liệu đo có khoảng trắng thừa

Viết chương trình đọc một bản ghi chuỗi (có thể chứa khoảng trắng thừa quanh dấu phẩy, ví dụ '  ST08 , 27.5 , 2850  '), chuẩn hóa từng trường, kiểm định cấu trúc/rỗng/kiểu/miền, tính điện áp (V = ADC / 4095 × 3.3) và hiển thị báo cáo có đơn vị. Thử nghiệm đủ 5 trường hợp (hợp lệ, trường rỗng, sai kiểu, ADC ngoài miền, thiếu trường). Nhật ký chạy mẫu (dữ liệu người dùng nhập được in đậm):


<pre>
Nhập bản ghi: <b>  ST08 , 27.5 , 2850  </b>
Mã cảm biến: ST08
Nhiệt độ: 27.5 °C
ADC: 2850
Điện áp: 2.297 V

Nhập bản ghi: <b>ST08,,2850</b>
Lỗi: Trường dữ liệu bị rỗng
</pre>


> **Hàm / cú pháp gợi ý:** `input`, `strip`, `split`, `len`, `float`, `int`, `try`, `except ValueError`, `if`, `print`, `f-string`


### Bài 2 (HW3.2 – Vận dụng) – Phân tích dãy nhiệt độ và lọc mẫu HIGH

Cho sẵn temperatures = [24.5, 25.0, 31.2, 28.5, 35.0, 29.0, 32.5, 26.0, 38.0, 27.5]. Viết chương trình in số mẫu, tính trung bình, tìm min/max bằng vòng lặp, đếm 3 mức (LOW < 20; NORMAL 20..30; HIGH > 30), tạo một danh sách mới chỉ chứa các mẫu HIGH (giữ nguyên danh sách gốc) và in vị trí chỉ số cùng giá trị từng mẫu HIGH. Kết quả chạy mẫu:


<pre>
Số lượng mẫu: 10 | Trung bình: 29.72 °C
Nhỏ nhất: 24.5 °C | Lớn nhất: 38.0 °C
LOW: 0 | NORMAL: 6 | HIGH: 4
Danh sách mẫu HIGH: [31.2, 35.0, 32.5, 38.0]
Vị trí các mẫu HIGH: chỉ số 2 (31.2 °C), chỉ số 4 (35.0 °C), chỉ số 6 (32.5 °C), chỉ số 8 (38.0 °C)
</pre>


> **Hàm / cú pháp gợi ý:** `list`, `len`, `for`, `range`, `if`, `elif`, `else`, `append`, `print`, `f-string`


### Bài 3 (HW3.3 – Cầu nối) – Từ thao tác lặp lại đến ý tưởng xây dựng hàm

Đọc lại lời giải Bài 5 (BT3.5) và hoàn thành các yêu cầu phân tích sau (chưa yêu cầu viết từ khóa def hay gọi hàm tự định nghĩa):

- Liệt kê các thao tác bị lặp lại cho từng bản ghi trong BT3.5.
- Đề xuất ít nhất 3 nhóm thao tác có thể tách thành các khối xử lý độc lập (ví dụ: chuyển ADC sang điện áp, kiểm tra một bản ghi, tính thống kê danh sách).
- Viết giả mã (pseudocode) 7 bước kiểm tra một bản ghi cảm biến.
- Giải thích lợi ích khi đóng gói các khối thao tác đó thành hàm tái sử dụng.

> **Hàm / cú pháp gợi ý:** `Tư duy phân rã bài toán và viết giả mã (chuẩn bị cho Chương Hàm)`
