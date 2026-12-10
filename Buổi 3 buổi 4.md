BUỔI 3 – XỬ LÝ CHUỖI (STRING) VÀ DANH SÁCH (LIST) TRONG PYTHON
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành · Đối tượng: Sinh viên đã hoàn thành Buổi 1 và Buổi 2
1. Vị trí và mục tiêu của buổi học
Buổi 3 chuyển từ việc xử lý từng giá trị riêng lẻ sang xử lý dữ liệu có cấu trúc và nhiều mẫu đo. Bối cảnh xuyên suốt là dữ liệu cảm biến.

Ví dụ một bản ghi:
ST01,25.6,2500


Trong đó:
- ST01: mã cảm biến.
- 25.6: nhiệt độ, đơn vị °C.
- 2500: giá trị ADC.
Sau buổi học, sinh viên cần làm được:
1. Hiểu và thao tác được với chuỗi ký tự.
2. Tách một bản ghi thành các trường dữ liệu.
3. Kiểm tra số trường, trường rỗng và chuyển đổi kiểu.
4. Khởi tạo, truy cập, cập nhật, thêm và xóa phần tử trong List.
5. Duyệt List để tính toán, thống kê và lọc dữ liệu.
6. Phát hiện mã cảm biến trùng mà không tự ý xóa bản ghi.
7. Kết hợp String và List để giải quyết một bài toán xử lý dữ liệu đo.
Kiến thức đầu vào: biến, int, float, str, if/elif/else, for, while, bộ đếm, biến tích lũy, chuyển kiểu và try-except ValueError ở mức cơ bản.

Giới hạn: Chưa dạy def, Dictionary, đọc/ghi tệp open(), thư viện csv, NumPy, Pandas hoặc Matplotlib. Dữ liệu được khai báo trực tiếp trong chương trình hoặc nhập từ bàn phím. Đọc/ghi TXT và CSV thuộc buổi học về tệp sau đó. Buoi_3_Ho_so_bien_soan_chi_tiet.md

2. Nội dung lý thuyết – 45 phút
2.1. Kiểu String
String (str) là kiểu dữ liệu biểu diễn một dãy ký tự.
sensor_id = "ST01"record = "ST01,25.6,2500"adc_text = "2500"adc_value = int(adc_text)



Cần phân biệt "2500" là chuỗi, còn 2500 là số nguyên. Chuỗi chứa chữ số chưa thể dùng trực tiếp trong phép tính số học.

Các thao tác cần dạy:
Cú pháp	Ý nghĩa	Ví dụ
len(s)	Độ dài chuỗi	len("ST01") → 4
s[i]	Truy cập ký tự	"ST01"[0] → S
s[-1]	Ký tự cuối	"ST01"[-1] → 1
s[a:b]	Cắt chuỗi	"ST01,25.6"[0:4]
s.strip()	Bỏ khoảng trắng hai đầu	" ST01 ".strip()
s.split(",")	Tách theo dấu phẩy	"ST01,25.6".split(",")
s.upper()	Chuyển chữ hoa	"st01".upper()
s.lower()	Chuyển chữ thường	"WARNING".lower()
s.replace(a,b)	Thay chuỗi con	"25,6".replace(",", ".")

Các điểm cần nhấn mạnh:
- Chỉ số chuỗi bắt đầu từ 0; chỉ số âm đếm từ cuối.
- Slicing lấy từ start đến trước stop.
- strip() chỉ loại khoảng trắng ở hai đầu, không xóa khoảng trắng ở giữa.
- split() trả về một List các chuỗi.
- String là bất biến: không thể sửa trực tiếp một ký tự bằng phép gán s[0] = "A".
Ví dụ:
record = "ST01,25.6,2500"fields = record.split(",")print(fields)print(fields[0])print(fields[1])print(fields[2])



Kết quả:
['ST01', '25.6', '2500']
ST01
25.6
2500


Ba trường vẫn là chuỗi. Muốn tính toán phải chuyển kiểu:
sensor_id = fields[0].strip()temperature = float(fields[1].strip())adc_value = int(fields[2].strip())



2.2. Quy trình xử lý một bản ghi
Đây là phần quan trọng nhất của nội dung String, cần hướng dẫn sinh viên theo đúng thứ tự:
1. Nhận chuỗi bản ghi.
2. Dùng strip() để chuẩn hóa khoảng trắng.
3. Dùng split(",") để tách trường.
4. Kiểm tra số lượng trường.
5. Kiểm tra trường rỗng.
6. Chuyển kiểu dữ liệu.
7. Kiểm tra miền giá trị.
8. Chỉ sử dụng dữ liệu sau khi đã hợp lệ.
Ví dụ các dạng lỗi:
Bản ghi	Lỗi
ST01,25.6	Thiếu trường
ST01,,2500	Trường nhiệt độ rỗng
ST01,abc,2500	Nhiệt độ sai kiểu
ST01,25.6,5000	ADC ngoài miền

Ở đây chỉ tái sử dụng try-except ValueError đã học; không mở rộng thành xử lý ngoại lệ phức tạp.
2.3. Kiểu List
List dùng để lưu nhiều phần tử trong cùng một biến. List có thứ tự, có thể thay đổi và cho phép phần tử trùng nhau.
temperatures = [23.8, 24.2, 24.5, 25.1, 24.9]sensor_ids = ["ST01", "ST02", "ST03"]



Các thao tác cần dạy:
Cú pháp	Chức năng
len(values)	Số phần tử
values[i]	Truy cập phần tử
values[a:b]	Cắt List
values[i] = x	Cập nhật phần tử
append(x)	Thêm cuối List
insert(i,x)	Chèn tại vị trí
remove(x)	Xóa phần tử theo giá trị
pop(i)	Xóa theo vị trí và trả về phần tử bị xóa
x in values	Kiểm tra phần tử có trong List

Ví dụ:
values = [1200, 1800, 2500, 3000]values[1] = 2000values.append(3200)values.insert(1, 1500)values.remove(3000)removed_value = values.pop()print(values)print(removed_value)



Phải phân biệt rõ:
- append() thêm phần tử vào cuối.
- insert() chèn phần tử tại vị trí chỉ định.
- remove() xóa theo giá trị.
- pop() xóa theo vị trí và trả lại phần tử bị xóa.
Lưu ý: remove() với giá trị không tồn tại sẽ gây ValueError; pop() trên List rỗng sẽ gây lỗi. Không nên xóa phần tử trong khi duyệt cùng List nếu chưa kiểm soát sự thay đổi chỉ số.
2.4. Duyệt List để xử lý dữ liệu
Tận dụng vòng lặp, điều kiện, bộ đếm và biến tích lũy đã học.
temperatures = [23.8, 24.2, 31.5, 29.0]total = 0count_warning = 0for value in temperatures:    total += value    if value > 30:        count_warning += 1average = total / len(temperatures)print("Average:", average)print("Warning count:", count_warning)



Khi List có thể rỗng, phải kiểm tra trước khi tính trung bình.

Tìm min/max bằng cách duyệt List:
values = [23.8, 24.2, 31.5, 29.0]maximum = values[0]minimum = values[0]for value in values:    if value > maximum:        maximum = value    if value < minimum:        minimum = value



Cần giải thích vì sao khởi tạo min/max bằng phần tử đầu tiên phù hợp hơn việc mặc định bằng 0: dữ liệu kỹ thuật có thể toàn số âm hoặc toàn số dương.
2.5. Phát hiện phần tử trùng
sensor_ids = ["ST01", "ST02", "ST03", "ST02", "ST01"]seen = []duplicates = []for sensor_id in sensor_ids:    if sensor_id in seen:        if sensor_id not in duplicates:            duplicates.append(sensor_id)    else:        seen.append(sensor_id)print("Seen:", seen)print("Duplicates:", duplicates)



Kết quả:
Seen: ['ST01', 'ST02', 'ST03']
Duplicates: ['ST02', 'ST01']


Phải phân biệt phát hiện trùng với loại bỏ trùng. Một cảm biến có thể gửi nhiều lần đo hợp lệ; mã cảm biến lặp không có nghĩa là bản ghi đo sai.
2.6. Câu hỏi kiểm tra nhanh
1. Vì sao "2500" khác 2500?
2. split(",") trả về kiểu dữ liệu gì?
3. Với s = "ST01", s[0] và s[-1] là gì?
4. String và List khác nhau thế nào khi cập nhật phần tử?
5. Phân biệt append(), remove() và pop().
6. Vì sao cần kiểm tra List không rỗng trước khi tính trung bình?
7. Phát hiện mã cảm biến trùng có đồng nghĩa phải xóa bản ghi không?
3. Ví dụ minh họa của giảng viên
Mỗi ví dụ nên được trình diễn trực tiếp trên IDE hoặc Notebook, theo trình tự: mục tiêu → dữ liệu → yêu cầu → mã nguồn → kết quả → phân tích.
VD3.1 – Chuẩn hóa mã cảm biến
Mục tiêu: Dùng strip(), upper(), len() và truy cập ký tự.
sensor_id = "  st01  "clean_id = sensor_id.strip().upper()print("Original:", repr(sensor_id))print("Clean ID:", clean_id)print("Length:", len(clean_id))if len(clean_id) > 0:    print("First:", clean_id[0])    print("Last:", clean_id[-1])



Kết quả:
Original: '  st01  '
Clean ID: ST01
Length: 4
First: S
Last: 1


Câu hỏi: Vì sao sensor_id ban đầu không thay đổi?
VD3.2 – Tách một bản ghi cảm biến
record = "ST01,25.6,2500"fields = record.strip().split(",")if len(fields) != 3:    print("Invalid record")else:    sensor_id = fields[0].strip()    temperature = float(fields[1].strip())    adc_value = int(fields[2].strip())    voltage = adc_value / 4095 * 3.3    print("Sensor:", sensor_id)    print("Temperature:", temperature, "°C")    print("ADC:", adc_value)    print(f"Voltage: {voltage:.3f} V")



Điện áp dự kiến: khoảng 2.015 V.

Điểm cần phân tích: split() chỉ tách chuỗi, không tự chuyển kiểu.
VD3.3 – Kiểm tra bản ghi sai
Dữ liệu:
records = [    "ST01,25.6,2500",    "ST02,,2600",    "ST03,abc,2700",    "ST04,28.0"]



Yêu cầu: kiểm tra số trường, trường rỗng và kiểu số.
for record in records:    fields = record.strip().split(",")    if len(fields) != 3:        print(record, "-> INVALID: wrong number of fields")        continue    if fields[0].strip() == "" or fields[1].strip() == "" or fields[2].strip() == "":        print(record, "-> INVALID: empty field")        continue    try:        temperature = float(fields[1])        adc_value = int(fields[2])        print(fields[0], "-> VALID", temperature, adc_value)    except ValueError:        print(record, "-> INVALID: wrong data type")



Kết quả:
ST01 -> VALID 25.6 2500
ST02,,2600 -> INVALID: empty field
ST03,abc,2700 -> INVALID: wrong data type
ST04,28.0 -> INVALID: wrong number of fields


VD3.4 – Tính thống kê dãy nhiệt độ
temperatures = [23.8, 24.2, 24.5, 25.1, 24.9]total = 0count_above_25 = 0maximum = temperatures[0]minimum = temperatures[0]for value in temperatures:    total += value    if value > 25:        count_above_25 += 1    if value > maximum:        maximum = value    if value < minimum:        minimum = valueaverage = total / len(temperatures)print(f"Average: {average:.2f} °C")print(f"Maximum: {maximum:.1f} °C")print(f"Minimum: {minimum:.1f} °C")print("Number above 25 °C:", count_above_25)



Kết quả: tổng 122.5; trung bình 24.50 °C; lớn nhất 25.1 °C; nhỏ nhất 23.8 °C; số mẫu trên 25 °C là 1.
VD3.5 – Phát hiện mã cảm biến trùng
Dữ liệu:
sensor_ids = ["ST01", "ST02", "ST03", "ST02", "ST04", "ST01"]



Yêu cầu: tạo List mã đã gặp và List mã trùng. Không sửa List ban đầu.

Kết quả:
Unique IDs: ['ST01', 'ST02', 'ST03', 'ST04']
Duplicate IDs: ['ST02', 'ST01']


4. Bài tập thực hành trên lớp
Sinh viên làm cá nhân. Dữ liệu khai báo trực tiếp hoặc nhập từ bàn phím; không đọc/ghi tệp. Có 5 bài theo mức độ tăng dần.
BT3.1 – Chuẩn hóa mã cảm biến
Dữ liệu kiểm thử: st01, ST02, st-03.

Yêu cầu:
1. Nhập mã cảm biến.
2. Dùng strip() và upper().
3. In mã sau chuẩn hóa và độ dài.
4. Nếu không rỗng, in ký tự đầu và cuối.
5. Nếu rỗng, thông báo lỗi.
Không cần kiểm tra mã có đúng mẫu STxx hay không.

Kết quả mẫu:
Enter sensor ID:   st01
Normalized ID: ST01
Length: 4
First character: S
Last character: 1


Chấm 10 điểm: chuẩn hóa 3; kiểm tra rỗng 2; độ dài 2; truy cập ký tự 2; trình bày 1.
BT3.2 – Tách và kiểm tra bản ghi đo
Định dạng: sensor_id,temperature_c,adc_value.

Ví dụ: ST01,25.6,2500.

Yêu cầu:
1. Nhập bản ghi.
2. Chuẩn hóa và tách chuỗi.
3. Kiểm tra đúng 3 trường.
4. Kiểm tra trường rỗng.
5. Chuyển nhiệt độ sang float, ADC sang int.
6. Dùng try-except ValueError.
7. Kiểm tra miền nhiệt độ từ -40 đến 125 °C và ADC từ 0 đến 4095.
8. Nếu hợp lệ, tính điện áp theo \(V=ADC/4095\times3.3\).
Các trường hợp cần thử:
Đầu vào	Kết quả
ST01,25.6,2500	Hợp lệ
ST01,25.6	Sai số trường
ST01,,2500	Trường rỗng
ST01,abc,2500	Sai kiểu
ST01,150,2500	Nhiệt độ ngoài miền
ST01,25.6,5000	ADC ngoài miền

Kết quả mẫu với bản ghi hợp lệ:
Sensor ID: ST01
Temperature: 25.6 °C
ADC: 2500
Voltage: 2.015 V
Record status: VALID


Chấm 10 điểm: tách đúng 2; kiểm tra cấu trúc và rỗng 2; chuyển kiểu 2; kiểm tra miền 2; tính điện áp và trình bày 2.
BT3.3 – Quản lý dãy mẫu ADC
Dữ liệu:
adc_values = [1200, 1800, 2500, 3200, 2800]



Yêu cầu:
1. In List và số lượng mẫu.
2. In mẫu đầu, cuối và ba mẫu đầu.
3. Tính tổng và trung bình.
4. Đếm mẫu lớn hơn 2500.
5. Tìm min/max bằng vòng lặp, không dùng min() hoặc max().
6. Kiểm tra số mẫu ngoài miền ADC 0–4095.
Kết quả tham chiếu:
Đại lượng	Kết quả
Số mẫu	5
Tổng	11300
Trung bình	2260
Số mẫu lớn hơn 2500	2
Lớn nhất	3200
Nhỏ nhất	1200
Số mẫu ngoài miền	0

Chấm 10 điểm: khởi tạo và hiển thị 1; truy cập/slicing 2; tổng/trung bình 2; đếm 1.5; min/max 1.5; kiểm tra miền 2.
BT3.4 – Cập nhật danh sách mẫu đo
List ban đầu:
values = [1200, 1800, 2500, 3000]



Thực hiện đúng thứ tự:
1. In List ban đầu.
2. Thay phần tử ở chỉ số 1 bằng 2000.
3. append(2800).
4. insert(1, 1500).
5. Xóa 3000 bằng remove().
6. Dùng pop() lấy và xóa phần tử cuối.
7. In trạng thái List sau từng thao tác.
Kết quả từng bước:
Thao tác	List sau thao tác
Ban đầu	[1200, 1800, 2500, 3000]
Cập nhật	[1200, 2000, 2500, 3000]
Append	[1200, 2000, 2500, 3000, 2800]
Insert	[1200, 1500, 2000, 2500, 3000, 2800]
Remove	[1200, 1500, 2000, 2500, 2800]
Pop	[1200, 1500, 2000, 2500]

Giá trị lấy ra bởi pop() là 2800.

Chấm 10 điểm: đúng thứ tự 4; đúng phương thức 3; kiểm tra trước khi xóa 2; hiển thị và giải thích 1.
BT3.5 – Phân tích dữ liệu nhiều cảm biến
Dữ liệu:
records = [    "ST01,25.6,2500",    "ST02,31.2,3200",    "ST03,28.5,2100",    "ST02,30.5,3000",    "ST04,abc,1800",    "ST05,26.0,5000",    "ST06,,2200",    "ST01,24.8,2400"]



Quy ước:
- Đúng 3 trường.
- Mã cảm biến không rỗng.
- Nhiệt độ chuyển được sang float, nằm trong -40 đến 125 °C.
- ADC chuyển được sang int, nằm trong 0–4095.
- Sai bất kỳ điều kiện nào thì bản ghi không hợp lệ.
- Mã cảm biến lặp không làm cho bản ghi trở thành không hợp lệ.
Yêu cầu:
1. Duyệt từng bản ghi.
2. Tách và kiểm tra số trường.
3. Kiểm tra trường rỗng.
4. Chuyển kiểu và bắt lỗi.
5. Kiểm tra miền.
6. Lưu bản ghi hợp lệ vào ba List song song: valid_ids, valid_temperatures, valid_adc.
7. Đếm số bản ghi hợp lệ và không hợp lệ.
8. Phát hiện mã trùng, mỗi mã chỉ liệt kê một lần.
9. Tính nhiệt độ trung bình.
10. Đếm số bản ghi có nhiệt độ lớn hơn 30 °C.
11. In báo cáo.
Kết quả tham chiếu:
- Tổng bản ghi: 8.
- Hợp lệ: 5.
- Không hợp lệ: 3.
- Mã trùng: ST02, ST01.
- Nhiệt độ hợp lệ: 25.6, 31.2, 28.5, 30.5, 24.8.
- Nhiệt độ trung bình: 28.12 °C.
- Số bản ghi có nhiệt độ trên 30 °C: 2.
Chấm 10 điểm: tách và kiểm tra cấu trúc 2; trường rỗng/kiểu/miền 2; lưu ba List đồng bộ 2; thống kê hợp lệ 1; phát hiện trùng 1; trung bình và đếm ngưỡng 1; báo cáo 1.
5. Bài tập về nhà
Ba bài có ba vai trò: củng cố thao tác, mở rộng phân tích và chuẩn bị tư duy cho Buổi 4.
HW3.1 – Phân tích chuỗi dữ liệu đo
Dữ liệu:
record = "  ST08 , 27.5 , 2850  "



Yêu cầu:
1. Loại khoảng trắng hai đầu.
2. Tách theo dấu phẩy.
3. Chuẩn hóa từng trường.
4. Chuyển nhiệt độ sang float, ADC sang int.
5. Tính điện áp.
6. In báo cáo có nhãn và đơn vị.
7. Thử các bản ghi: hợp lệ, trường rỗng, sai kiểu, ADC ngoài miền và thiếu trường.
8. Lập bảng mô tả loại lỗi mà chương trình cần phát hiện.
Kết quả tham chiếu:
- Nhiệt độ: 27.5 °C.
- ADC: 2850.
- Điện áp: khoảng 2.297 V.
Bản ghi	Lỗi
ST08,27.5,2850	Không lỗi
ST08,,2850	Trường rỗng
ST08,abc,2850	Sai kiểu
ST08,27.5,5000	ADC ngoài miền
ST08,27.5	Sai số trường

HW3.2 – Phân tích dãy nhiệt độ và phát hiện mẫu bất thường
Dữ liệu:
temperatures = [24.5, 25.0, 31.2, 28.5, 35.0,                29.0, 32.5, 26.0, 38.0, 27.5]



Quy ước:
- LOW: \(T<20\) °C.
- NORMAL: \(20\leq T\leq30\) °C.
- HIGH: \(T>30\) °C.
Yêu cầu:
1. In số lượng mẫu.
2. Tính trung bình.
3. Tìm min/max bằng vòng lặp.
4. Đếm LOW, NORMAL, HIGH.
5. Tạo List mới chỉ chứa mẫu HIGH, không làm thay đổi List gốc.
6. In chỉ số và giá trị của từng mẫu HIGH.
7. Giải thích vì sao nên giữ dữ liệu gốc khi tạo danh sách lọc.
Kết quả tham chiếu:
- Số mẫu: 10.
- Trung bình: 29.72 °C.
- LOW: 0.
- NORMAL: 6.
- HIGH: 4.
- List HIGH: [31.2, 35.0, 32.5, 38.0].
HW3.3 – Từ thao tác lặp lại đến ý tưởng xây dựng hàm
Đây là bài cầu nối sang Buổi 4, chưa yêu cầu viết def.

Yêu cầu:
1. Đọc lại lời giải BT3.5.
2. Liệt kê các thao tác được lặp lại cho từng bản ghi.
3. Chọn ít nhất ba nhóm thao tác có thể tách thành các khối độc lập.
4. Viết giả mã quy trình kiểm tra một bản ghi.
5. Giải thích lợi ích nếu các nhóm thao tác được đóng gói thành hàm.
Gợi ý trình tự:
NHẬN một bản ghi
TÁCH bản ghi theo dấu phẩy
KIỂM TRA số trường
KIỂM TRA trường rỗng
CHUYỂN kiểu dữ liệu
KIỂM TRA miền giá trị
GHI NHẬN trạng thái hợp lệ hoặc không hợp lệ


Không yêu cầu def, tham số, return, phạm vi biến hoặc gọi hàm tự định nghĩa.
6. Quy chuẩn dữ liệu và kiểm thử
Trường	Kiểu	Đơn vị	Miền
sensor_id	str	–	Không rỗng
temperature_c	float	°C	-40 đến 125
adc_value	int	count	0–4095
voltage_v	float	V	Tính từ ADC

Công thức ADC:
\[
V=\frac{ADC}{4095}\times3.3
\]

Giả thiết ADC 12-bit, điện áp tham chiếu 3.3 V và mô hình chuyển đổi lý tưởng. ADC = 0 và ADC = 4095 đều hợp lệ.

Bộ kiểm thử cần có:
- Dữ liệu bình thường.
- Dữ liệu biên: nhiệt độ -40, 125; ADC 0, 4095.
- Dữ liệu thiếu trường.
- Dữ liệu có trường rỗng.
- Dữ liệu sai kiểu.
- Dữ liệu ngoài miền.
- Dữ liệu có mã cảm biến trùng.
- List rỗng đối với phần mở rộng tính toán.
7. Tổ chức giảng dạy
Tiết lý thuyết – 45 phút
Thời gian	Nội dung
0–5 phút	Đặt vấn đề bằng bản ghi cảm biến
5–15 phút	String, chỉ số, slicing, strip(), split()
15–25 phút	List, truy cập, cập nhật, thêm và xóa
25–35 phút	Duyệt List, bộ đếm, tích lũy, min/max
35–40 phút	Phát hiện trùng và xử lý lỗi
40–45 phút	Tổng kết và giao nhiệm vụ

Thực hành 1 – String và tách bản ghi
- Trình diễn VD3.1, VD3.2.
- Sinh viên làm BT3.1, BT3.2.
- Kiểm thử dữ liệu đúng, sai số trường, trường rỗng và sai kiểu.
- Chốt nguyên tắc: kiểm tra cấu trúc trước khi chuyển kiểu.
Thực hành 2 – List và xử lý dãy mẫu
- Trình diễn VD3.4.
- Sinh viên làm BT3.3, BT3.4.
- Yêu cầu in trạng thái List sau từng thao tác.
- Chốt sự khác nhau giữa cập nhật, thêm, chèn và xóa.
Thực hành 3 – Bài toán tích hợp
- Trình diễn VD3.3, VD3.5.
- Sinh viên làm BT3.5.
- Kiểm tra chéo kết quả theo bộ test.
- Sinh viên giải thích cách giữ đồng bộ ba List song song và phát hiện mã trùng.
- Giao HW3.1–HW3.3.
Các lỗi cần quan sát:
1. Quên rằng split() trả về List các chuỗi.
2. Truy cập fields[2] trước khi kiểm tra số trường.
3. Chuyển kiểu trước khi kiểm tra trường rỗng.
4. Nhầm remove() và pop().
5. Khởi tạo min/max không phù hợp.
6. Chia cho 0 khi List rỗng.
7. Cập nhật không đồng bộ các List song song.
8. Nhầm phát hiện trùng với loại bỏ trùng.
9. Tính trung bình trên tổng số bản ghi thay vì số bản ghi hợp lệ.
Tiêu chí đạt cuối buổi: Sinh viên tách và chuyển đổi được một bản ghi; thao tác được với List; duyệt List để thống kê; giải thích được cách kiểm tra dữ liệu và phát hiện mã trùng.

BUỔI 4 – XÂY DỰNG VÀ SỬ DỤNG HÀM TRONG PYTHON
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành · Trọng tâm: def, tham số, return, phạm vi biến và tổ chức chương trình

Lưu ý về việc khôi phục nội dung: Mình tìm được hồ sơ chi tiết Buổi 3, nhưng chưa tìm thấy một hồ sơ Buổi 4 hoàn chỉnh đã lưu trong phiên 5. Phần dưới đây khôi phục những nội dung Buổi 4 đã được thống nhất trong trao đổi trước, đồng thời triển khai thành giáo án chi tiết để bạn có thể tiếp tục rà soát. Những ví dụ classify_voltage() và count_alerts() là các nội dung đã xuất hiện trong trao đổi; các bài tập và đáp án bổ sung bên dưới là phần hệ thống hóa, không phải nguyên văn một hồ sơ cũ.
1. Vị trí và mục tiêu của buổi học
Buổi 3 đã giúp sinh viên biết:
- Tách một bản ghi cảm biến thành các trường dữ liệu.
- Chuyển đổi kiểu dữ liệu và kiểm tra dữ liệu.
- Lưu nhiều giá trị trong List.
- Duyệt List để thống kê và lọc dữ liệu.
Tuy nhiên, khi chương trình xử lý nhiều cảm biến, nhiều bản ghi, các đoạn mã kiểm tra và tính toán thường bị lặp lại. Nếu viết tất cả trong một khối lệnh, chương trình sẽ dài, khó sửa và khó kiểm thử.

Buổi 4 giải quyết vấn đề đó bằng cách đóng gói một nhiệm vụ thành hàm có tên, có đầu vào và có kết quả đầu ra.

Sau buổi học, sinh viên cần:
1. Giải thích được hàm là gì và vì sao cần sử dụng hàm.
2. Khai báo hàm bằng def.
3. Sử dụng tham số để truyền dữ liệu vào hàm.
4. Phân biệt print() và return.
5. Gọi hàm và sử dụng kết quả trả về.
6. Hiểu phạm vi biến cục bộ và biến toàn cục ở mức cơ bản.
7. Chia một chương trình xử lý dữ liệu đo thành các hàm nhỏ.
8. Viết được chương trình có nhiều hàm phối hợp để xử lý dữ liệu cảm biến.
Kiến thức đầu vào: biến, điều kiện, vòng lặp, String, List, chuyển kiểu, try-except ValueError, bộ đếm và biến tích lũy.

Giới hạn kiến thức:
- Không yêu cầu đệ quy.
- Không yêu cầu lambda, decorator, OOP, class.
- Không yêu cầu module/package tự xây dựng.
- Không yêu cầu đọc/ghi tệp trong bài bắt buộc.
- Không đưa các cấu trúc dữ liệu nâng cao vào trọng tâm.
- Không yêu cầu sinh viên tối ưu thuật toán phức tạp.
2. Nội dung lý thuyết – 45 phút
2.1. Vì sao cần xây dựng hàm?
Xét chương trình cần phân loại điện áp của nhiều lần đo:
voltages = [3.1, 3.2, 3.4, 2.9, 3.3]for voltage in voltages:    if voltage < 3.0:        print("LOW")    elif voltage <= 3.3:        print("NORMAL")    else:        print("HIGH")



Nếu một chương trình khác cũng cần phân loại điện áp theo cùng quy tắc, sinh viên phải viết lại đoạn điều kiện.

Khi ngưỡng thay đổi, phải tìm và sửa tất cả các vị trí có đoạn mã tương tự. Điều này dễ gây sai sót.

Ta có thể đóng gói quy tắc phân loại thành hàm:
def classify_voltage(voltage):    if voltage < 3.0:        return "LOW"    elif voltage <= 3.3:        return "NORMAL"    else:        return "HIGH"



Sử dụng:
voltages = [3.1, 3.2, 3.4, 2.9, 3.3]for voltage in voltages:    status = classify_voltage(voltage)    print(voltage, status)



Điểm cần nhấn mạnh: hàm không thay thế điều kiện hoặc vòng lặp. Hàm giúp tổ chức các điều kiện và vòng lặp thành những nhiệm vụ có thể gọi lại.
2.2. Khai báo và gọi hàm
Cú pháp:
def function_name():    statements



Ví dụ:
def show_message():    print("Sensor monitoring system")show_message()



Cần phân biệt:
- Khai báo hàm: định nghĩa hàm thực hiện công việc gì.
- Gọi hàm: yêu cầu chương trình thực hiện công việc đó.
- Phần thân hàm chỉ được thực thi khi hàm được gọi.
2.3. Hàm có tham số
Tham số cho phép hàm nhận dữ liệu từ bên ngoài.
def show_temperature(value):    print("Temperature:", value, "°C")show_temperature(25.6)show_temperature(31.2)



Trong ví dụ này, value là tham số; 25.6 và 31.2 là các đối số được truyền vào khi gọi hàm.

Ví dụ có hai tham số:
def calculate_voltage(adc_value, vref):    voltage = adc_value / 4095 * vref    print(f"Voltage: {voltage:.3f} V")calculate_voltage(2500, 3.3)



Cần làm rõ:
- Tham số là biến nhận dữ liệu trong định nghĩa hàm.
- Đối số là giá trị thực tế được truyền khi gọi hàm.
- Thứ tự đối số phải phù hợp với thứ tự tham số khi dùng cách truyền theo vị trí.
2.4. Giá trị trả về bằng return
Đây là nội dung trọng tâm của Buổi 4.

So sánh hai hàm:
def calculate_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    print(voltage)



và:
def calculate_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltage



Hàm thứ nhất chỉ hiển thị kết quả. Hàm thứ hai trả kết quả để chương trình bên ngoài có thể tiếp tục sử dụng.

Ví dụ:
def calculate_voltage(adc_value):    return adc_value / 4095 * 3.3voltage = calculate_voltage(2500)print(f"Voltage: {voltage:.3f} V")



Kết quả:
Voltage: 2.015 V


Một điểm cần dạy kỹ: return kết thúc việc thực hiện hàm tại vị trí nó được thực thi.

Ví dụ:
def classify_voltage(voltage):    if voltage < 3.0:        return "LOW"    return "NORMAL"



Nếu điều kiện đầu tiên đúng, hàm trả về "LOW" và kết thúc. Nếu không, chương trình thực hiện câu lệnh return tiếp theo.
2.5. Hàm có nhiều tham số và kết quả trả về
Ví dụ:
def count_alerts(voltages, threshold):    count = 0    for voltage in voltages:        if voltage > threshold:            count += 1    return count



Gọi hàm:
voltages = [3.1, 3.2, 3.4, 2.9, 3.3]alert_count = count_alerts(voltages, 3.3)print("Alert count:", alert_count)



Kết quả:
Alert count: 1


Ở đây:
- voltages nhận một List.
- threshold nhận ngưỡng cần kiểm tra.
- count là biến đếm bên trong hàm.
- return count trả kết quả cho chương trình gọi.
Đây là cách tái sử dụng một thuật toán với các bộ dữ liệu và ngưỡng khác nhau.
2.6. Phạm vi biến
Sinh viên cần hiểu hai khái niệm cơ bản:

Biến cục bộ: được khai báo bên trong hàm và thông thường chỉ sử dụng được trong hàm đó.
def calculate_average(values):    total = 0    for value in values:        total += value    average = total / len(values)    return average



total và average là các biến cục bộ.

Biến toàn cục: được khai báo bên ngoài hàm.
vref = 3.3def calculate_voltage(adc_value):    voltage = adc_value / 4095 * vref    return voltage



Hàm có thể đọc biến vref bên ngoài. Tuy nhiên, trong thiết kế chương trình, nên ưu tiên truyền dữ liệu qua tham số để hàm rõ ràng và dễ kiểm thử.

Không cần đi sâu vào từ khóa global trong buổi này.
2.7. Tổ chức chương trình thành các hàm
Một chương trình xử lý dữ liệu đo có thể được chia thành:
Chương trình chính
│
├── Nhập hoặc nhận dữ liệu
│
├── Tính điện áp
│
├── Phân loại trạng thái
│
├── Đếm số cảnh báo
│
└── Hiển thị báo cáo


Ví dụ:
def calculate_voltage(adc_value):    return adc_value / 4095 * 3.3def classify_voltage(voltage):    if voltage < 3.0:        return "LOW"    elif voltage <= 3.3:        return "NORMAL"    else:        return "HIGH"def count_alerts(voltages, threshold):    count = 0    for voltage in voltages:        if voltage > threshold:            count += 1    return countdef main():    adc_values = [2500, 3000, 3500, 2800]    voltages = []    for adc in adc_values:        voltage = calculate_voltage(adc)        voltages.append(voltage)    for voltage in voltages:        status = classify_voltage(voltage)        print(f"{voltage:.3f} V - {status}")



Mục tiêu của ví dụ không phải dạy sinh viên viết chương trình lớn ngay lập tức, mà giúp họ thấy các hàm có thể phối hợp với nhau.
2.8. Các lỗi thường gặp
Lỗi	Nguyên nhân
Quên gọi hàm	Chỉ khai báo mà không gọi
Sai số đối số	Gọi hàm không đúng số tham số
Sai thứ tự đối số	Truyền nhầm dữ liệu
Dùng print() thay cho return	Hàm chỉ hiển thị, không trả dữ liệu
Quên return	Hàm trả về None
Dùng biến ngoài hàm không rõ ràng	Chưa hiểu phạm vi biến
Đặt return trong vòng lặp không đúng chỗ	Hàm kết thúc sớm
Hàm thực hiện quá nhiều nhiệm vụ	Chưa phân tách chức năng

2.9. Câu hỏi kiểm tra nhanh
1. Khai báo hàm bằng từ khóa nào?
2. Khi nào một hàm được thực thi?
3. Phân biệt tham số và đối số.
4. print() và return khác nhau như thế nào?
5. Nếu hàm không có return, kết quả trả về là gì?
6. Vì sao nên truyền dữ liệu qua tham số?
7. Một hàm có thể được gọi nhiều lần với các giá trị đầu vào khác nhau không?
8. Vì sao không nên viết toàn bộ chương trình trong một hàm duy nhất?
3. Ví dụ minh họa của giảng viên
VD4.1 – Xây dựng hàm không có tham số
Mục tiêu: Hiểu khai báo và gọi hàm.
def show_system_info():    print("Environmental Sensor System")    print("ADC resolution: 12 bit")    print("Reference voltage: 3.3 V")show_system_info()



Yêu cầu giảng viên giải thích:
- Hàm được khai báo ở đâu?
- Hàm được gọi ở đâu?
- Điều gì xảy ra nếu bỏ câu lệnh gọi hàm?
VD4.2 – Hàm tính điện áp ADC
Mục tiêu: Truyền tham số và trả về kết quả.
def adc_to_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltageadc = 2500voltage = adc_to_voltage(adc)print(f"ADC: {adc}")print(f"Voltage: {voltage:.3f} V")



Kết quả:
ADC: 2500
Voltage: 2.015 V


Thử gọi hàm với các giá trị ADC khác nhau và nhận xét: cùng một hàm có thể xử lý nhiều lần đo mà không phải viết lại công thức.
VD4.3 – Hàm phân loại điện áp
Mục tiêu: Đóng gói điều kiện thành một hàm có kết quả trả về.

Quy ước trong ví dụ:
- LOW: \(V<3.0\) V.
- NORMAL: \(3.0\leq V\leq3.3\) V.
- HIGH: \(V>3.3\) V.
def classify_voltage(voltage):    if voltage < 3.0:        return "LOW"    elif voltage <= 3.3:        return "NORMAL"    else:        return "HIGH"voltages = [3.1, 3.2, 3.4, 2.9, 3.3]for voltage in voltages:    status = classify_voltage(voltage)    print(f"{voltage:.1f} V -> {status}")



Kết quả:
3.1 V -> NORMAL
3.2 V -> NORMAL
3.4 V -> HIGH
2.9 V -> LOW
3.3 V -> NORMAL


Câu hỏi cần đặt ra: Vì sao classify_voltage() trả về chuỗi thay vì trực tiếp in kết quả?
VD4.4 – Hàm đếm số lần vượt ngưỡng
Mục tiêu: Kết hợp hàm, List, vòng lặp và điều kiện.
def count_alerts(voltages, threshold):    count = 0    for voltage in voltages:        if voltage > threshold:            count += 1    return countvoltages = [3.1, 3.2, 3.4, 2.9, 3.3]print(count_alerts(voltages, 3.0))print(count_alerts(voltages, 3.3))



Kết quả:
4
1


Điểm cần nhấn mạnh: thuật toán không thay đổi, chỉ thay đổi ngưỡng đầu vào.
VD4.5 – Hàm tính trung bình có kiểm tra dữ liệu
Mục tiêu: Xử lý trường hợp List rỗng và trả về kết quả có thể sử dụng tiếp.
def calculate_average(values):    if len(values) == 0:        return None    total = 0    for value in values:        total += value    return total / len(values)temperatures = [25.6, 27.4, 29.1, 24.8]average = calculate_average(temperatures)if average is not None:    print(f"Average: {average:.2f} °C")else:    print("No data available")



Kết quả:
Average: 26.73 °C


Giảng viên cần giải thích:
- Tại sao phải kiểm tra List rỗng?
- Vì sao trả về None trong trường hợp không có dữ liệu?
- Tại sao chương trình gọi cần kiểm tra average is not None?
4. Bài tập thực hành trên lớp
Các bài tập được thiết kế theo nguyên tắc giảm dần mức độ hỗ trợ: ban đầu sinh viên đọc hiểu mã mẫu, sau đó điền phần còn thiếu và cuối cùng tự xây dựng hàm.
BT4.1 – Xây dựng hàm chuyển ADC thành điện áp
Mục tiêu: Biết khai báo hàm có tham số và return.

Dữ liệu:
adc_values = [1250, 2100, 3050, 4095, 0]



Yêu cầu:
1. Viết hàm adc_to_voltage(adc_value).
2. Hàm nhận giá trị ADC và trả về điện áp.
3. Duyệt List ADC.
4. Gọi hàm với từng phần tử.
5. In ADC và điện áp tương ứng.
Công thức:
\[
V=\frac{ADC}{4095}\times3.3
\]

Mã tham khảo:
def adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3adc_values = [1250, 2100, 3050, 4095, 0]for adc in adc_values:    voltage = adc_to_voltage(adc)    print(f"ADC={adc}, Voltage={voltage:.3f} V")



Kết quả tham chiếu:
ADC	Điện áp xấp xỉ
1250	1.008 V
2100	1.692 V
3050	2.458 V
4095	3.300 V
0	0.000 V

Chấm 10 điểm: khai báo hàm 2; tham số đúng 2; công thức 2; return 2; gọi hàm và trình bày 2.
BT4.2 – Xây dựng hàm phân loại trạng thái điện áp
Mục tiêu: Đóng gói điều kiện thành hàm.

Quy ước:
- LOW: \(V<3.0\) V.
- NORMAL: \(3.0\leq V\leq3.3\) V.
- HIGH: \(V>3.3\) V.
Dữ liệu:
voltages = [2.8, 3.0, 3.1, 3.3, 3.4, 2.9, 3.2]



Yêu cầu:
1. Hoàn thiện hàm classify_voltage(voltage).
2. Hàm phải trả về "LOW", "NORMAL" hoặc "HIGH".
3. Duyệt toàn bộ List.
4. Gọi hàm cho từng giá trị.
5. In giá trị và trạng thái.
Mã khuyết dành cho sinh viên:
def classify_voltage(voltage):    if __________________:        return "LOW"    elif __________________:        return "NORMAL"    else:        return "HIGH"voltages = [2.8, 3.0, 3.1, 3.3, 3.4, 2.9, 3.2]for voltage in voltages:    status = classify_voltage(voltage)    print(voltage, status)



Kết quả tham chiếu:
Điện áp	Trạng thái
2.8	LOW
3.0	NORMAL
3.1	NORMAL
3.3	NORMAL
3.4	HIGH
2.9	LOW
3.2	NORMAL

Thống kê: LOW = 2, NORMAL = 4, HIGH = 1.

Chấm 10 điểm: điều kiện đúng 3; return đúng 2; gọi hàm 2; duyệt List 1; kết quả đúng 2.
BT4.3 – Xây dựng hàm đếm số lần vượt ngưỡng
Mục tiêu: Hàm có nhiều tham số, kết hợp vòng lặp và bộ đếm.

Dữ liệu:
temperatures = [24.5, 25.0, 31.2, 28.5, 35.0,                29.0, 32.5, 26.0, 38.0, 27.5]



Yêu cầu:
1. Viết hàm count_alerts(values, threshold).
2. Hàm nhận List và ngưỡng.
3. Đếm số phần tử lớn hơn ngưỡng.
4. Trả về số lượng.
5. Gọi hàm với ngưỡng 30 °C và 35 °C.
6. So sánh kết quả.
Mã tham khảo:
def count_alerts(values, threshold):    count = 0    for value in values:        if value > threshold:            count += 1    return counttemperatures = [24.5, 25.0, 31.2, 28.5, 35.0,                29.0, 32.5, 26.0, 38.0, 27.5]print("Above 30:", count_alerts(temperatures, 30))print("Above 35:", count_alerts(temperatures, 35))



Kết quả:
Above 30: 4
Above 35: 1


Lưu ý: điều kiện là > chứ không phải >=. Mẫu bằng ngưỡng không được tính là vượt ngưỡng.

Chấm 10 điểm: định nghĩa hàm 2; tham số 2; duyệt và đếm 3; trả kết quả 1; kiểm thử hai ngưỡng 2.
BT4.4 – Xây dựng các hàm thống kê nhiệt độ
Mục tiêu: Tách một bài toán thống kê thành nhiều hàm nhỏ.

Dữ liệu:
temperatures = [26.1, 28.4, 30.5, 29.8, 31.2,                27.6, 30.0, 32.4]



Yêu cầu xây dựng:
1. calculate_total(values): trả về tổng.
2. calculate_average(values): trả về trung bình.
3. find_max(values): trả về giá trị lớn nhất.
4. find_min(values): trả về giá trị nhỏ nhất.
5. Chương trình chính gọi các hàm và in báo cáo.
Kết quả tham chiếu:
Đại lượng	Kết quả
Số mẫu	8
Tổng	236.0
Trung bình	29.5 °C
Nhỏ nhất	26.1 °C
Lớn nhất	32.4 °C

Lưu ý: Với bài bắt buộc, có thể giả định List không rỗng theo dữ liệu đã cho. Phần mở rộng yêu cầu sinh viên kiểm tra List rỗng trước khi tính.

Chấm 10 điểm: phân tách nhiệm vụ 2; viết hàm đúng 4; gọi hàm đúng 2; kết quả và báo cáo 2.
BT4.5 – Tích hợp các hàm thành chương trình phân tích dữ liệu cảm biến
Mục tiêu: Vận dụng hàm, tham số, return, List và vòng lặp để xây dựng chương trình có cấu trúc.

Dữ liệu:
adc_values = [2500, 3120, 1800, 3000, 0, 4095]



Yêu cầu:
1. Viết hàm adc_to_voltage(adc_value).
2. Viết hàm classify_voltage(voltage).
3. Viết hàm calculate_average(values).
4. Viết hàm count_alerts(values, threshold).
5. Trong chương trình chính:
   - Chuyển ADC thành điện áp.
   - Lưu điện áp vào một List mới.
   - Phân loại từng điện áp.
   - Tính điện áp trung bình.
   - Đếm số điện áp lớn hơn 2.5 V.
6. In báo cáo tổng hợp.
Mã tham khảo:
def adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3def classify_voltage(voltage):    if voltage < 3.0:        return "LOW"    elif voltage <= 3.3:        return "NORMAL"    else:        return "HIGH"def calculate_average(values):    if len(values) == 0:        return None    total = 0    for value in values:        total += value    return total / len(values)def count_alerts(values, threshold):    count = 0    for value in values:        if value > threshold:            count += 1    return countdef main():



Kết quả tham chiếu:
ADC	Điện áp xấp xỉ	Phân loại
2500	2.015 V	LOW
3120	2.514 V	LOW
1800	1.451 V	LOW
3000	2.418 V	LOW
0	0.000 V	LOW
4095	3.300 V	NORMAL

- Điện áp trung bình: khoảng 1.950 V.
- Số điện áp lớn hơn 2.5 V: 2.
Chấm 10 điểm: xây dựng các hàm 4; phối hợp và gọi hàm 2; xử lý List 1; thống kê 1; kết quả và trình bày 2.
5. Bài tập về nhà
HW4.1 – Mở rộng hàm chuyển đổi ADC
Vai trò: Củng cố và tối ưu.

Dữ liệu:
adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]



Yêu cầu:
1. Viết hàm chuyển ADC thành điện áp.
2. Viết hàm tính điện áp trung bình.
3. Viết hàm tìm điện áp lớn nhất và nhỏ nhất.
4. Viết hàm đếm số điện áp lớn hơn ngưỡng.
5. Chương trình chính gọi các hàm để lập báo cáo.
6. Thử thay đổi ngưỡng và so sánh kết quả.
7. Kiểm tra trường hợp List rỗng cho hàm tính trung bình.
Kết quả tham chiếu cho ADC:
- Tổng ADC: 18345.
- Trung bình ADC: 2293.125.
- Min: 0.
- Max: 4095.
- Số mẫu lớn hơn 3000: 3.
- Số mẫu bằng 0: 1.
HW4.2 – Xây dựng hàm kiểm tra và phân loại dữ liệu cảm biến
Vai trò: Vận dụng và mở rộng.

Dữ liệu:
records = [    "ST01,25.6,2500",    "ST02,27.4,3120",    "ST03,abc,3100",    "ST04,29.1,4200",    "ST05,24.8,1800",    "ST06,,2500",    "ST07,31.2,0"]



Yêu cầu:
1. Viết hàm kiểm tra bản ghi có đúng 3 trường.
2. Viết hàm kiểm tra trường rỗng.
3. Viết hàm chuyển đổi và kiểm tra kiểu số.
4. Viết hàm kiểm tra miền nhiệt độ và ADC.
5. Viết chương trình chính duyệt dữ liệu và thống kê số bản ghi hợp lệ, không hợp lệ.
Bài này sử dụng lại quy trình xử lý chuỗi của Buổi 3, nhưng chuyển từng nhiệm vụ thành hàm.

Kết quả tham chiếu:
- Bản ghi hợp lệ: ST01, ST02, ST05, ST07.
- Không hợp lệ: ST03 sai kiểu; ST04 ADC ngoài miền; ST06 trường rỗng.
- Tổng hợp: 4 hợp lệ, 3 không hợp lệ.
HW4.3 – Thiết kế chương trình theo cấu trúc hàm
Vai trò: Cầu nối sang Buổi 5.

Yêu cầu:
1. Lấy bài BT4.5 làm cơ sở.
2. Vẽ sơ đồ phân rã chương trình thành các hàm.
3. Với mỗi hàm, mô tả:
   - Tên hàm.
   - Nhiệm vụ.
   - Tham số đầu vào.
   - Kết quả trả về.
4. Chỉ ra hàm nào có thể dùng lại trong các buổi sau khi đọc dữ liệu từ TXT/CSV.
5. Giải thích vì sao phần đọc tệp không nên gộp chung với phần tính toán và thống kê.
Không yêu cầu tự xây dựng module hoặc đọc/ghi tệp trong bài này.
6. Bộ kiểm thử cho Buổi 4
Hàm	Dữ liệu thử	Kết quả mong đợi
adc_to_voltage()	0	0.000 V
adc_to_voltage()	4095	3.300 V
classify_voltage()	2.9	LOW
classify_voltage()	3.0	NORMAL
classify_voltage()	3.3	NORMAL
classify_voltage()	3.4	HIGH
count_alerts()	[2.0, 2.5, 3.0], ngưỡng 2.5	1
calculate_average()	[10, 20, 30]	20
calculate_average()	[]	None hoặc thông báo không có dữ liệu

Các bài kiểm thử cần chú ý:
- Giá trị đúng tại ngưỡng.
- Giá trị thấp hơn ngưỡng.
- Giá trị cao hơn ngưỡng.
- List có một phần tử.
- List rỗng.
- Nhiều lần gọi cùng một hàm với các tham số khác nhau.
7. Phân bổ thời gian giảng dạy
Tiết lý thuyết – 45 phút
Thời gian	Nội dung
0–5 phút	Vấn đề lặp lại mã lệnh
5–12 phút	Khai báo và gọi hàm
12–20 phút	Tham số và đối số
20–30 phút	return, phân biệt print() và return
30–36 phút	Phạm vi biến
36–42 phút	Tổ chức chương trình bằng nhiều hàm
42–45 phút	Kiểm tra nhanh và tổng kết

Thực hành 1 – Làm quen với hàm
- VD4.1, VD4.2.
- BT4.1.
- Tập trung vào khai báo, tham số, trả về kết quả và gọi hàm.
Thực hành 2 – Hàm xử lý điều kiện và thống kê
- VD4.3, VD4.4, VD4.5.
- BT4.2, BT4.3, BT4.4.
- Tập trung vào việc đóng gói thuật toán và sử dụng kết quả trả về.
Thực hành 3 – Tích hợp chương trình
- BT4.5.
- Kiểm thử các hàm độc lập.
- Kiểm thử sự phối hợp giữa các hàm.
- Sinh viên giải thích vai trò từng hàm trong chương trình.
- Giao HW4.1–HW4.3.
8. Các điểm cần giảng viên quan sát
1. Sinh viên có phân biệt khai báo hàm và gọi hàm không?
2. Sinh viên có hiểu tham số và đối số không?
3. Sinh viên có hiểu return khác print() không?
4. Sinh viên có biết dùng kết quả trả về để tính toán tiếp không?
5. Sinh viên có chia nhiệm vụ thành các hàm hợp lý không?
6. Sinh viên có tránh dùng quá nhiều biến toàn cục không?
7. Sinh viên có kiểm thử hàm riêng trước khi tích hợp không?
8. Sinh viên có kiểm tra List rỗng trước khi tính trung bình không?
9. Sinh viên có kiểm tra các giá trị đúng tại ngưỡng không?

TỔNG KẾT MỐI LIÊN KẾT GIỮA BUỔI 3 VÀ BUỔI 4
Nội dung	Buổi 3	Buổi 4
Chuỗi	Học và sử dụng split(), strip()	Đóng gói thao tác xử lý chuỗi thành hàm
List	Tạo, truy cập, cập nhật, duyệt	Truyền List vào hàm để xử lý
Điều kiện	Kiểm tra và phân loại trực tiếp	Đóng gói điều kiện thành hàm
Vòng lặp	Duyệt và thống kê trực tiếp	Đặt vòng lặp trong hàm khi phù hợp
Tính toán	Tính trực tiếp trong chương trình	Tạo hàm tính toán và trả kết quả
Tổ chức chương trình	Một chương trình xử lý theo trình tự	Chia chương trình thành các nhiệm vụ độc lập
Sản phẩm	Chương trình xử lý dữ liệu đo bằng String/List	Chương trình có cấu trúc hàm, dễ kiểm thử và tái sử dụng

Mạch phát triển năng lực:
Buổi 3 – Xử lý dữ liệu

String → tách trường → List → kiểm tra → thống kê


Buổi 4 – Tổ chức chương trình

Hàm → tham số → return → tái sử dụng → tích hợp


Buổi 5 – Làm việc với tệp

Đọc TXT/CSV → kiểm tra → xử lý → ghi báo cáo


Nhận xét về tiến độ và mức độ tải
Mình đề xuất giữ rõ ranh giới giữa hai buổi:
- Buổi 3 tập trung vào bản chất String và List. Không đưa hàm vào bài bắt buộc.
- Buổi 4 tập trung vào hàm. Không dành lại quá nhiều thời gian giảng String/List mà chỉ tái sử dụng chúng.
- Buổi 5 mới đưa thao tác đọc/ghi tệp vào chương trình.
Điểm quan trọng nhất của Buổi 4 không phải là sinh viên nhớ được nhiều cú pháp def, mà là biết phân rã một bài toán kỹ thuật thành các nhiệm vụ nhỏ, xác định đầu vào, đầu ra và kiểm thử từng nhiệm vụ.

Đây sẽ là nền tảng để sinh viên xây dựng chương trình xử lý dữ liệu TXT/CSV ở Buổi 5 và tổ chức các chương trình phân tích dữ liệu lớn hơn ở những buổi sau.