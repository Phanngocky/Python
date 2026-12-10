Buổi 5, sau đó mới chuyển sang Buổi 6. Mỗi buổi sẽ được xem xét trong mối liên hệ với toàn bộ lộ trình 12 buổi, chứ không xây dựng như một bài thực hành độc lập.

Với mỗi buổi, mình sẽ trình bày đầy đủ: vị trí trong chương trình, mục tiêu, kiến thức lý thuyết, ví dụ giảng viên, bài tập trên lớp, bài tập về nhà, dữ liệu chuẩn, đáp án tham khảo, bộ kiểm thử, tiến trình giảng dạy và yêu cầu đối với tám tài liệu thành phần.
BUỔI 5 – ĐỌC, GHI VÀ XỬ LÝ DỮ LIỆU ĐO TỪ TỆP
1 tiết lý thuyết + 3 tiết bài tập
1. Vị trí và định hướng của Buổi 5
1.1. Vị trí trong lộ trình
Bốn buổi đầu đã hình thành các năng lực nền tảng:
Buổi	Nội dung đã học	Năng lực hình thành
1	Biến, kiểu dữ liệu, nhập và xuất	Nhập và biểu diễn dữ liệu
2	Cấu trúc điều kiện và kiểm tra dữ liệu	Đánh giá điều kiện, kiểm tra miền giá trị
3	Vòng lặp và xử lý nhiều phép đo	Xử lý một dãy phép đo
4	String, List và xử lý dữ liệu	Tách trường, chuyển kiểu, lọc và sắp xếp dữ liệu

Như vậy, sinh viên đã biết cách xử lý một bản ghi dữ liệu và nhiều bản ghi đang được lưu trong bộ nhớ. Tuy nhiên, dữ liệu nhập từ bàn phím hoặc khai báo trực tiếp trong chương trình chưa đáp ứng được yêu cầu xử lý dữ liệu đo thực tế.

Buổi 5 chuyển trọng tâm từ xử lý dữ liệu trong bộ nhớ sang xử lý dữ liệu được lưu trong tệp.

Đây là bước chuyển quan trọng: sinh viên bắt đầu xây dựng chương trình có khả năng tiếp nhận dữ liệu từ một nguồn lưu trữ, xử lý dữ liệu và ghi kết quả ra một tệp khác để sử dụng về sau.
1.2. Định hướng kỹ thuật
Sử dụng dữ liệu cảm biến và đo lường làm ngữ cảnh xuyên suốt.

Quy trình tổng quát:
Tệp dữ liệu đầu vào

sensor_log.csv


Đọc dữ liệu từ tệp

open(), with open(), read(), readline(), readlines()


Phân tích và kiểm tra dữ liệu

strip() → split() → chuyển kiểu → kiểm tra hợp lệ


Tổng hợp và xử lý

List, vòng lặp, thống kê, lọc dữ liệu


Ghi kết quả ra tệp

summary.txt


1.3. Mục tiêu học tập
Sau buổi học, sinh viên cần đạt được:

Về kiến thức
- Hiểu vai trò của tệp trong lưu trữ dữ liệu.
- Phân biệt tệp văn bản thông thường và tệp dữ liệu dạng CSV.
- Hiểu cách mở tệp, đọc nội dung, ghi dữ liệu và đóng tệp.
- Phân biệt các chế độ mở tệp r, w, a.
- Hiểu cách dữ liệu trong tệp được đọc thành chuỗi và cần được phân tích trước khi xử lý.
Về kỹ năng
- Đọc dữ liệu từ tệp văn bản.
- Đọc từng dòng và xử lý nhiều bản ghi.
- Tách trường dữ liệu bằng split().
- Chuyển đổi dữ liệu sang kiểu số và kiểm tra miền giá trị.
- Bỏ qua hoặc ghi nhận những dòng dữ liệu không hợp lệ.
- Tính toán các đại lượng thống kê từ dữ liệu đọc được.
- Ghi kết quả xử lý ra một tệp mới.
- Phân biệt ghi đè và ghi nối tiếp vào tệp.
Về tư duy kỹ thuật

Sinh viên cần hình thành được quy trình:
1. Xác định cấu trúc dữ liệu đầu vào.
2. Đọc dữ liệu từ nguồn lưu trữ.
3. Kiểm tra cấu trúc và tính hợp lệ.
4. Chỉ xử lý những dữ liệu đáp ứng yêu cầu.
5. Tổng hợp kết quả.
6. Lưu kết quả để có thể sử dụng lại.

2. Phạm vi kiến thức của Buổi 5
Đây là phần cần kiểm soát chặt để tránh quá tải. Buổi 5 không nên biến thành một buổi học toàn bộ kỹ thuật xử lý tệp trong Python.
2.1. Kiến thức bắt buộc
Nhóm	Nội dung	Mức độ
Mở tệp	open()	Hiểu và sử dụng
Quản lý tệp	with open()	Sử dụng thành thạo ở mức cơ bản
Đọc tệp	read()	Hiểu và thực hành
Đọc tệp	readline()	Hiểu và thực hành
Đọc tệp	readlines()	Hiểu, biết sử dụng
Đọc từng dòng	for line in file	Sử dụng thành thạo
Ghi tệp	write()	Sử dụng thành thạo
Ghi nhiều dòng	writelines()	Biết sử dụng
Chế độ tệp	r, w, a	Phân biệt rõ
Xử lý dòng	strip(), split()	Vận dụng kiến thức Buổi 4
Chuyển kiểu	int(), float()	Vận dụng kiến thức cũ
Xử lý dữ liệu	List, vòng lặp, điều kiện	Vận dụng kiến thức cũ

2.2. Những nội dung chưa đưa vào buổi này
- Thư viện csv.
- Thư viện pandas, numpy.
- Đọc và ghi tệp Excel.
- Xử lý nhiều thư mục và nhiều cấp thư mục.
- Tổ chức chương trình thành nhiều hàm.
- Xử lý dữ liệu dạng Dictionary hoặc List of Dictionaries.
- Đọc dữ liệu từ Internet, cơ sở dữ liệu hoặc thiết bị theo thời gian thực.
- Xử lý ngoại lệ phức tạp.
Lý do: sinh viên cần hiểu bản chất việc đọc và ghi tệp trước khi sử dụng thư viện chuyên dụng. Đặc biệt, việc tự đọc một dòng CSV bằng strip() và split() giúp sinh viên liên hệ trực tiếp kiến thức String, List của Buổi 4 với dữ liệu lưu trữ.

3. Nội dung lý thuyết – 1 tiết
3.1. Tệp dữ liệu và vai trò trong kỹ thuật
Giảng viên giới thiệu tình huống:

Một hệ thống đo nhiệt độ sử dụng cảm biến để thu thập dữ liệu. Chương trình cần lưu các kết quả đo vào máy tính để có thể:
- Xem lại kết quả đo.
- Xử lý nhiều lần đo.
- So sánh dữ liệu giữa các lần thu thập.
- Tính giá trị trung bình.
- Phát hiện dữ liệu bất thường.
- Lưu báo cáo sau khi xử lý.
Từ đó, đặt vấn đề: nếu mỗi lần chạy chương trình đều phải nhập lại toàn bộ dữ liệu, chương trình có phù hợp với yêu cầu xử lý dữ liệu đo hay không?

Giới thiệu hai dạng tệp cơ bản:

Tệp văn bản TXT

Ví dụ measurement.txt:
Temperature measurement
ST01: 25.6
ST02: 27.4
ST03: 29.1


Tệp dữ liệu CSV

Ví dụ sensor_log.csv:
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,29.1,1800


Giảng viên nhấn mạnh:
- CSV là dạng văn bản có cấu trúc trường dữ liệu.
- Mỗi dòng thường tương ứng với một bản ghi.
- Các trường trong một dòng được phân tách bằng dấu phẩy trong quy ước dữ liệu của học phần.
- Khi đọc bằng các phương thức tệp cơ bản, nội dung vẫn được nhận dưới dạng chuỗi.
3.2. Mở tệp bằng open()
Cú pháp:
file = open("sensor_log.csv", "r", encoding="utf-8")



Giải thích từng thành phần:
Thành phần	Ý nghĩa
"sensor_log.csv"	Tên tệp cần mở
"r"	Chế độ đọc
encoding="utf-8"	Mã hóa ký tự
file	Đối tượng tệp được tạo ra

Giới thiệu ba chế độ chính:
Chế độ	Chức năng	Lưu ý
r	Đọc tệp	Tệp phải tồn tại
w	Ghi tệp	Có thể tạo tệp mới; nếu tệp đã tồn tại thì nội dung cũ bị xóa
a	Ghi nối tiếp	Ghi thêm vào cuối tệp, không xóa nội dung cũ

Đặc biệt phải nhấn mạnh sự khác biệt giữa w và a, vì đây là lỗi có thể làm mất dữ liệu của sinh viên khi thực hành.
3.3. Đóng tệp và sử dụng with open()
Cách mở và đóng tệp trực tiếp:
file = open("sensor_log.csv", "r", encoding="utf-8")content = file.read()file.close()



Giải thích: sau khi sử dụng, cần đóng tệp để giải phóng tài nguyên.

Cách được khuyến nghị:
with open("sensor_log.csv", "r", encoding="utf-8") as file:    content = file.read()



Giảng viên cần giải thích:
- with quản lý phạm vi sử dụng tệp.
- Khi thoát khỏi khối with, tệp được đóng tự động.
- Đây là cách nên sử dụng trong các bài tập của học phần.
3.4. Các phương thức đọc tệp
a. read() – đọc toàn bộ nội dung
with open("sensor_log.csv", "r", encoding="utf-8") as file:    content = file.read()print(content)



Kết quả: toàn bộ nội dung tệp được đọc thành một chuỗi.

b. readline() – đọc một dòng
with open("sensor_log.csv", "r", encoding="utf-8") as file:    line1 = file.readline()    line2 = file.readline()print(line1)print(line2)



Giải thích: mỗi lần gọi, phương thức đọc dòng tiếp theo. Nếu gọi lại, chương trình tiếp tục từ vị trí đọc hiện tại.

c. readlines() – đọc các dòng thành List
with open("sensor_log.csv", "r", encoding="utf-8") as file:    lines = file.readlines()print(lines)



Kết quả có dạng:
[    "sensor_id,temperature_c,adc_value\n",    "ST01,25.6,2500\n",    "ST02,27.4,3120\n"]



Giải thích: mỗi phần tử của List là một dòng, thường có ký tự xuống dòng \n ở cuối.

d. Đọc từng dòng bằng vòng lặp
with open("sensor_log.csv", "r", encoding="utf-8") as file:    for line in file:        print(line.strip())



Đây là cách cần ưu tiên trong các bài tập xử lý nhiều bản ghi.

Giảng viên cần giúp sinh viên hiểu sự khác biệt:
- read() đọc toàn bộ nội dung thành một chuỗi.
- readline() đọc từng dòng theo thứ tự.
- readlines() tạo một List chứa các dòng.
- for line in file lần lượt đọc và xử lý từng dòng.
3.5. Kết hợp đọc tệp với xử lý String
Đây là nội dung kết nối trực tiếp với Buổi 4.

Giả sử một dòng dữ liệu:
line = "ST01,25.6,2500\n"



Loại bỏ ký tự xuống dòng và khoảng trắng ở hai đầu:
line = line.strip()



Tách trường:
fields = line.split(",")



Kết quả:
["ST01", "25.6", "2500"]



Truy xuất và chuyển kiểu:
sensor_id = fields[0]temperature = float(fields[1])adc_value = int(fields[2])



Giảng viên nhấn mạnh: dữ liệu đọc từ tệp ban đầu là chuỗi, kể cả trường biểu diễn số. Muốn tính toán phải chuyển đổi kiểu phù hợp.
3.6. Ghi dữ liệu vào tệp
a. Ghi bằng write()
with open("summary.txt", "w", encoding="utf-8") as file:    file.write("Sensor measurement report\n")    file.write("Number of samples: 10\n")



Lưu ý: write() không tự động xuống dòng. Muốn xuống dòng phải thêm \n.

b. Ghi nhiều dòng bằng writelines()
results = [    "ST01,25.6,2500\n",    "ST02,27.4,3120\n",    "ST03,29.1,1800\n"]with open("valid_data.csv", "w", encoding="utf-8") as file:    file.writelines(results)



Giải thích: writelines() ghi các chuỗi trong danh sách. Phương thức này không tự chèn ký tự xuống dòng.

c. Ghi nối tiếp bằng chế độ a
with open("summary.txt", "a", encoding="utf-8") as file:    file.write("Processing completed\n")



Phân tích tình huống: lần chạy thứ hai có thể bổ sung thông tin vào cuối báo cáo mà không xóa nội dung cũ.
3.7. Xử lý lỗi cơ bản khi mở tệp
Giới thiệu tình huống tệp không tồn tại khi mở bằng chế độ r.
try:    with open("sensor_log.csv", "r", encoding="utf-8") as file:        content = file.read()    print(content)except FileNotFoundError:    print("Error: input file not found.")



Mức độ yêu cầu: sinh viên hiểu và biết áp dụng mẫu xử lý lỗi cơ bản. Không yêu cầu xây dựng hệ thống xử lý ngoại lệ phức tạp.
3.8. Tổng kết lý thuyết
Cuối tiết, giảng viên yêu cầu sinh viên trả lời được năm câu hỏi:
1. Vì sao dữ liệu đo cần được lưu trong tệp?
2. Khác biệt giữa chế độ r, w, a là gì?
3. Vì sao nên sử dụng with open()?
4. Khi đọc dữ liệu CSV bằng cách thông thường, dữ liệu nhận được có kiểu gì?
5. Vì sao cần kết hợp strip(), split() và chuyển kiểu trước khi tính toán?

4. Ví dụ minh họa của giảng viên
Nên chuẩn bị 5 ví dụ. Các ví dụ phải ngắn, tập trung vào từng kỹ thuật mới, sau đó kết hợp dần thành quy trình xử lý dữ liệu hoàn chỉnh.
VD5.1 – Đọc toàn bộ nội dung tệp văn bản
Mục tiêu: Làm quen với thao tác mở và đọc tệp.

Bối cảnh: Một tệp lưu kết quả đo nhiệt độ của hệ thống.

Tệp đầu vào: temperature.txt
Temperature measurement
ST01: 25.6
ST02: 27.4
ST03: 29.1
ST04: 31.2


Yêu cầu:
1. Mở tệp ở chế độ đọc.
2. Đọc toàn bộ nội dung.
3. Hiển thị nội dung ra màn hình.
4. Đóng tệp sau khi sử dụng.
Mã nguồn tham khảo:
with open("temperature.txt", "r", encoding="utf-8") as file:    content = file.read()print("TEMPERATURE MEASUREMENT")print(content)



Kết quả dự kiến:
TEMPERATURE MEASUREMENT
Temperature measurement
ST01: 25.6
ST02: 27.4
ST03: 29.1
ST04: 31.2


Phân tích giảng dạy:
- file.read() trả về một chuỗi.
- Ký tự xuống dòng trong tệp được giữ lại trong chuỗi.
- print() hiển thị chuỗi theo đúng cấu trúc xuống dòng.
- Chưa thực hiện phân tích giá trị nhiệt độ trong ví dụ này.
Câu hỏi kiểm tra:
- Nếu tệp không tồn tại thì điều gì xảy ra?
- Nếu thay read() bằng readline() thì nội dung nhận được thay đổi thế nào?
- Nếu bỏ with thì cần thực hiện thao tác gì sau khi đọc?
VD5.2 – Đọc từng dòng và đếm số bản ghi
Mục tiêu: Hiểu cách duyệt nội dung tệp bằng vòng lặp.

Tệp đầu vào: temperature.txt
25.6
27.4
29.1
31.2
28.5


Yêu cầu:
1. Đọc từng dòng trong tệp.
2. Loại bỏ ký tự xuống dòng.
3. Hiển thị từng giá trị.
4. Đếm số dòng dữ liệu.
Mã nguồn tham khảo:
count = 0with open("temperature.txt", "r", encoding="utf-8") as file:    for line in file:        value = line.strip()        if value != "":            count += 1            print(value)print("Number of measurements:", count)



Kết quả:
25.6
27.4
29.1
31.2
28.5
Number of measurements: 5


Phân tích:
- Vòng lặp for line in file đọc lần lượt từng dòng.
- strip() loại bỏ ký tự xuống dòng ở cuối dòng và khoảng trắng ở hai đầu.
- Điều kiện value != "" giúp bỏ qua dòng trống.
- Biến count được dùng để đếm số dòng dữ liệu.
Điểm cần nhấn mạnh: Không phải dòng nào trong tệp cũng chắc chắn chứa dữ liệu hợp lệ. Sinh viên cần hình thành thói quen kiểm tra dòng trước khi xử lý.
VD5.3 – Đọc và phân tích một tệp CSV
Mục tiêu: Kết hợp đọc tệp với kiến thức String, List và chuyển đổi kiểu.

Tệp đầu vào: sensor_log.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,29.1,1800
ST04,31.2,3500


Yêu cầu:
1. Đọc tệp.
2. Bỏ qua dòng tiêu đề.
3. Đọc từng dòng dữ liệu.
4. Tách ba trường bằng dấu phẩy.
5. Chuyển đổi nhiệt độ sang float.
6. Chuyển đổi ADC sang int.
7. Hiển thị thông tin từng cảm biến.
Mã nguồn tham khảo:
with open("sensor_log.csv", "r", encoding="utf-8") as file:    header = file.readline()    for line in file:        line = line.strip()        if line == "":            continue        fields = line.split(",")        sensor_id = fields[0]        temperature = float(fields[1])        adc_value = int(fields[2])        print("Sensor:", sensor_id)        print("Temperature:", temperature, "°C")        print("ADC:", adc_value)        print("--------------------")



Kết quả dự kiến:
Sensor: ST01
Temperature: 25.6 °C
ADC: 2500
--------------------
Sensor: ST02
Temperature: 27.4 °C
ADC: 3120
--------------------
Sensor: ST03
Temperature: 29.1 °C
ADC: 1800
--------------------
Sensor: ST04
Temperature: 31.2 °C
ADC: 3500
--------------------


Phân tích giảng dạy:

Ví dụ này là cầu nối trực tiếp giữa Buổi 4 và Buổi 5:
- Buổi 4: xử lý một chuỗi đại diện cho một bản ghi.
- Buổi 5: đọc nhiều chuỗi từ tệp và áp dụng quy trình xử lý cho từng bản ghi.
Lưu ý: ví dụ này giả định dữ liệu đúng cấu trúc và hợp lệ. Chưa xử lý các trường hợp dữ liệu lỗi; nội dung đó sẽ được thực hiện ở ví dụ tiếp theo.
VD5.4 – Kiểm tra dữ liệu không hợp lệ khi đọc tệp
Mục tiêu: Biết kết hợp quy trình đọc tệp với kiểm tra cấu trúc và miền giá trị.

Tệp đầu vào: sensor_log.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,31.2,0


Quy định dữ liệu:
Trường	Kiểu dữ liệu	Miền hợp lệ
sensor_id	str	Không được rỗng
temperature_c	float	0 đến 60 °C
adc_value	int	0 đến 4095

Giới hạn nhiệt độ 0–60 °C ở đây là giới hạn hợp lệ quy ước cho bài thực hành, không phải giới hạn chung của mọi cảm biến nhiệt độ.

Yêu cầu:
- Bỏ qua dòng tiêu đề.
- Đọc từng bản ghi.
- Kiểm tra số trường phải bằng 3.
- Kiểm tra trường cảm biến không rỗng.
- Chuyển đổi nhiệt độ và ADC sang kiểu số.
- Kiểm tra miền giá trị.
- Đếm số bản ghi hợp lệ và không hợp lệ.
- Hiển thị nguyên nhân lỗi.
Mã nguồn tham khảo:
valid_count = 0error_count = 0with open("sensor_log.csv", "r", encoding="utf-8") as file:    file.readline()    for line in file:        line = line.strip()        if line == "":            continue        fields = line.split(",")        if len(fields) != 3:            print("Invalid structure:", line)            error_count += 1            continue        sensor_id = fields[0].strip()        temperature_text = fields[1].strip()        adc_text = fields[2].strip()        if sensor_id == "" or temperature_text == "" or adc_text == "":            print("Empty field:", line)            error_count += 1            continue        try:            temperature = float(temperature_text)            adc_value = int(adc_text)        except ValueError:            print("Invalid data type:", line)            error_count += 1            continue



Kết quả mong đợi:
Bản ghi	Đánh giá	Nguyên nhân
ST01	Hợp lệ	Đủ trường, đúng kiểu, đúng miền
ST02	Không hợp lệ	Thiếu trường
ST03	Không hợp lệ	Nhiệt độ không chuyển được sang float
ST04	Không hợp lệ	ADC vượt miền 0–4095
ST05	Hợp lệ	Dữ liệu đúng
ST06	Hợp lệ	ADC bằng 0 là hợp lệ

Kết quả kiểm tra
 3 bản ghi hợp lệ, 3 bản ghi không hợp lệ.

Lưu ý quan trọng cho giảng viên:

Thứ tự kiểm tra phải nhất quán:
1. Cấu trúc dòng.
2. Trường rỗng.
3. Chuyển đổi kiểu.
4. Miền giá trị.
Không chuyển đổi kiểu trước khi xác định dòng có đủ trường. Không xem ADC bằng 0 là dữ liệu lỗi.

Ví dụ này cũng giúp sinh viên hiểu rằng lỗi dữ liệu có thể xuất hiện ngay trong một tệp tưởng như đã được chuẩn bị sẵn.
VD5.5 – Ghi báo cáo thống kê ra tệp
Mục tiêu: Kết hợp đọc tệp, xử lý dữ liệu, thống kê và ghi kết quả.

Tệp đầu vào: temperature.txt
26.1
28.4
30.5
29.8
31.2
27.6
30.0
32.4


Yêu cầu:
1. Đọc dữ liệu nhiệt độ từ tệp.
2. Chuyển từng giá trị sang float.
3. Lưu các giá trị vào List.
4. Tính số lượng, tổng, trung bình, nhỏ nhất và lớn nhất.
5. Đếm số lần đo có nhiệt độ lớn hơn 30 °C.
6. Ghi báo cáo vào temperature_report.txt.
Mã nguồn tham khảo:
temperatures = []with open("temperature.txt", "r", encoding="utf-8") as file:    for line in file:        line = line.strip()        if line != "":            temperatures.append(float(line))count = len(temperatures)if count > 0:    total = 0    warning_count = 0    maximum = temperatures[0]    minimum = temperatures[0]    for value in temperatures:        total += value        if value > maximum:            maximum = value        if value < minimum:            minimum = value        if value > 30:            warning_count += 1    average = total / count    with open("temperature_report.txt", "w", encoding="utf-8") as file:        file.write("TEMPERATURE REPORT\n")        file.write(f"Number of samples: {count}\n")        file.write(f"Average: {average:.2f} C\n")



Nội dung tệp báo cáo dự kiến:
TEMPERATURE REPORT
Number of samples: 8
Average: 29.50 C
Minimum: 26.10 C
Maximum: 32.40 C
Warning count: 3


Phân tích giảng dạy:

Đây là ví dụ tổng hợp, thể hiện một chương trình xử lý dữ liệu có đầu vào và đầu ra độc lập.

Giảng viên cần phân tích rõ ba phần:
- Đọc dữ liệu từ tệp.
- Xử lý và tổng hợp dữ liệu trong bộ nhớ.
- Ghi kết quả ra tệp mới.
Không nên yêu cầu sinh viên tự xây dựng toàn bộ chương trình ngay từ đầu. Nên cho sinh viên quan sát luồng xử lý, xác định dữ liệu đi qua từng bước và dự đoán nội dung tệp đầu ra.

5. Bài tập thực hành trên lớp
Thiết kế 5 bài theo hướng tăng dần mức độ. Ba bài đầu hình thành kỹ năng cơ bản, bài thứ tư yêu cầu kiểm tra dữ liệu, bài thứ năm tổng hợp thành một chương trình xử lý dữ liệu hoàn chỉnh.
BT5.1 – Đọc và hiển thị dữ liệu từ tệp
Cơ bản
Mục tiêu: Sử dụng open(), with open() và read().

Bối cảnh: Hệ thống lưu các giá trị điện áp đo được vào tệp văn bản.

Tệp đầu vào: voltage.txt
0.5
1.2
2.8
3.0
3.3


Yêu cầu thực hiện:
1. Tạo tệp voltage.txt theo nội dung đã cho.
2. Mở tệp ở chế độ đọc.
3. Đọc toàn bộ nội dung bằng read().
4. Hiển thị nội dung ra màn hình.
5. Thử thay read() bằng readline() và nhận xét sự khác biệt.
Kết quả mong đợi:
0.5
1.2
2.8
3.0
3.3


Câu hỏi kiểm tra:
- Tại sao read() trả về chuỗi?
- Nếu gọi read() hai lần liên tiếp trên cùng một đối tượng tệp thì kết quả lần thứ hai thế nào?
- Nếu tệp không tồn tại thì chương trình sẽ gặp lỗi gì?
Tiêu chí đánh giá:
Tiêu chí	Điểm
Mở tệp đúng chế độ	2
Đọc đúng nội dung	3
Hiển thị đúng	2
Sử dụng with open()	2
Giải thích được kết quả	1
Tổng	10

BT5.2 – Đọc từng dòng và thống kê số phép đo
Cơ bản – trung bình
Mục tiêu: Kết hợp đọc tệp với vòng lặp và biến đếm.

Tệp đầu vào: temperature.txt
24.5
25.0
31.2
28.5
35.0
29.0
32.5
26.0
38.0
27.5


Yêu cầu:
1. Đọc từng dòng bằng vòng lặp for.
2. Loại bỏ ký tự xuống dòng và khoảng trắng.
3. Chuyển giá trị sang float.
4. Đếm số phép đo.
5. Tính tổng và giá trị trung bình.
6. Đếm số phép đo có nhiệt độ lớn hơn 30 °C.
7. Hiển thị kết quả.
Kết quả chuẩn:
Số phép đo

10

Tổng nhiệt độ

297.2 °C

Nhiệt độ trung bình

29.72 °C

Số phép đo trên 30 °C

4


Yêu cầu mở rộng:
- Đếm số dòng trống trong tệp.
- So sánh kết quả khi bỏ qua và không bỏ qua dòng trống.
- Giải thích vì sao phải chuyển chuỗi sang float trước khi tính trung bình.
Lưu ý: Trong bài bắt buộc, dữ liệu được giả định là số hợp lệ. Kiểm tra dữ liệu lỗi sẽ được thực hiện ở BT5.4.
BT5.3 – Đọc tệp CSV và tính điện áp từ ADC
Trung bình
Mục tiêu: Kết hợp thao tác đọc tệp với String, List, chuyển kiểu và công thức kỹ thuật.

Bối cảnh: Một hệ thống đo sử dụng ADC 12-bit, điện áp tham chiếu 3.3 V.

Tệp đầu vào: adc_measurements.csv
sensor_id,adc_value
ST01,1250
ST02,2100
ST03,3050
ST04,4095
ST05,0
ST06,2750
ST07,3300
ST08,1800


Thông số kỹ thuật:
- ADC 12-bit.
- Giá trị số nguyên hợp lệ: 0–4095.
- Điện áp tham chiếu: 3.3 V.
Công thức:
\[
V = \frac{ADC}{4095}\times 3.3
\]

Yêu cầu thực hiện:
1. Mở tệp và bỏ qua dòng tiêu đề.
2. Đọc từng dòng dữ liệu.
3. Tách sensor_id và adc_value.
4. Chuyển ADC sang int.
5. Tính điện áp tương ứng.
6. Hiển thị mã ADC và điện áp của từng cảm biến.
7. Lưu các điện áp tính được vào một List.
8. Tính điện áp trung bình của các cảm biến.
Kết quả tham khảo:
Sensor	ADC	Điện áp (V)
ST01	1250	1.007
ST02	2100	1.692
ST03	3050	2.458
ST04	4095	3.300
ST05	0	0.000
ST06	2750	2.216
ST07	3300	2.659
ST08	1800	1.451

Các giá trị điện áp được làm tròn đến ba chữ số thập phân.

Kết quả trung bình:
\[
V_{\text{avg}} \approx 1.848\text{ V}
\]

Câu hỏi kỹ thuật:
- Vì sao phải dùng 4095 thay vì 4096 trong công thức chuyển đổi theo hai đầu mút ADC?
- Vì sao ADC = 0 là giá trị hợp lệ?
- Nếu tệp chứa ADC = 5000 thì chương trình cần xử lý như thế nào?
Lưu ý: Bài này sử dụng mô hình ADC lý tưởng để luyện xử lý dữ liệu. Không đưa vào sai số lượng tử, sai số tham chiếu hay đặc tính phi tuyến của ADC.
BT5.4 – Đọc tệp và lọc các bản ghi không hợp lệ
Trung bình – nâng cao
Mục tiêu: Xây dựng quy trình đọc, kiểm tra và phân loại dữ liệu.

Tệp đầu vào: sensor_log.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,31.2,0
ST07,,2200
ST08,28.5,3000


Quy định:
Trường	Kiểu	Miền hợp lệ
sensor_id	str	Không rỗng
temperature_c	float	0–60 °C
adc_value	int	0–4095

Yêu cầu:
1. Đọc tệp và bỏ qua tiêu đề.
2. Đọc từng dòng dữ liệu.
3. Kiểm tra số lượng trường.
4. Kiểm tra trường rỗng.
5. Chuyển đổi kiểu dữ liệu.
6. Kiểm tra miền giá trị.
7. Lưu các bản ghi hợp lệ vào ba List tương ứng:
   - sensor_ids
   - temperatures
   - adc_values
8. Đếm số bản ghi hợp lệ và không hợp lệ.
9. Hiển thị nguyên nhân của từng bản ghi không hợp lệ.
Kết quả kiểm thử:
Bản ghi	Kết quả	Nguyên nhân
ST01	Hợp lệ	Đúng cấu trúc và miền
ST02	Không hợp lệ	Thiếu trường
ST03	Không hợp lệ	Sai kiểu nhiệt độ
ST04	Không hợp lệ	ADC ngoài miền
ST05	Hợp lệ	Đúng cấu trúc và miền
ST06	Hợp lệ	ADC bằng 0
ST07	Không hợp lệ	Nhiệt độ rỗng
ST08	Hợp lệ	Đúng cấu trúc và miền

Kết quả tổng hợp
Bản ghi hợp lệ

4

Bản ghi không hợp lệ

4


Yêu cầu mở rộng:

Tính nhiệt độ trung bình của các bản ghi hợp lệ.
\[
T_{\text{avg}}=\frac{25.6+24.8+31.2+28.5}{4}
=27.525^\circ C
\]

Điểm cần kiểm soát:
- Không lưu bản ghi lỗi vào các List dữ liệu hợp lệ.
- Không dừng toàn bộ chương trình chỉ vì gặp một dòng lỗi.
- Không xem ADC = 0 là lỗi.
- Không dùng except: tổng quát để bỏ qua tất cả lỗi.
- Phải duy trì quan hệ giữa các phần tử cùng vị trí trong ba List.
BT5.5 – Xây dựng chương trình đọc dữ liệu và tạo báo cáo
Vận dụng tổng hợp
Mục tiêu: Hình thành chương trình có đầu vào, xử lý và đầu ra độc lập.

Bối cảnh: Một hệ thống đo nhiệt độ và ADC thu thập dữ liệu từ nhiều cảm biến. Sinh viên cần xây dựng chương trình đọc dữ liệu, kiểm tra tính hợp lệ và tạo báo cáo.

Tệp đầu vào: sensor_log.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,31.2,0
ST07,28.5,3000
ST08,32.4,4095


Yêu cầu chức năng:

Phần A – Đọc dữ liệu
- Mở tệp ở chế độ đọc.
- Bỏ qua dòng tiêu đề.
- Đọc từng dòng dữ liệu.
- Bỏ qua dòng trống.
Phần B – Kiểm tra dữ liệu
- Kiểm tra số trường.
- Kiểm tra trường rỗng.
- Chuyển đổi kiểu.
- Kiểm tra miền nhiệt độ và ADC.
- Phân loại dữ liệu hợp lệ và không hợp lệ.
Phần C – Xử lý dữ liệu hợp lệ
- Đếm số bản ghi hợp lệ.
- Tính nhiệt độ trung bình.
- Tìm nhiệt độ lớn nhất và nhỏ nhất.
- Đếm số cảm biến có nhiệt độ lớn hơn 30 °C.
- Tính điện áp trung bình từ các giá trị ADC hợp lệ.
Phần D – Ghi báo cáo

Ghi kết quả vào tệp sensor_report.txt, gồm:
1. Tiêu đề báo cáo.
2. Tổng số dòng dữ liệu đọc được.
3. Số bản ghi hợp lệ.
4. Số bản ghi không hợp lệ.
5. Nhiệt độ trung bình.
6. Nhiệt độ lớn nhất.
7. Nhiệt độ nhỏ nhất.
8. Số phép đo vượt ngưỡng 30 °C.
9. Điện áp trung bình tính từ ADC.
Kết quả chuẩn:
Chỉ tiêu	Giá trị
Tổng bản ghi dữ liệu	8
Bản ghi hợp lệ	6
Bản ghi không hợp lệ	2
Nhiệt độ trung bình	28.3167 °C
Nhiệt độ lớn nhất	32.4 °C
Nhiệt độ nhỏ nhất	24.8 °C
Số phép đo trên 30 °C	2
ADC trung bình	2752.5
Điện áp trung bình	2.218 V

Các giá trị thống kê chỉ tính trên 6 bản ghi hợp lệ: ST01, ST02, ST05, ST06, ST07 và ST08.

Nội dung báo cáo dự kiến:
SENSOR DATA PROCESSING REPORT
--------------------------------
Total records: 8
Valid records: 6
Invalid records: 2

Temperature statistics:
Average: 28.32 C
Minimum: 24.80 C
Maximum: 32.40 C
Warning count (>30 C): 2

ADC statistics:
Average ADC: 2752.50
Average voltage: 2.218 V

Processing completed.


Yêu cầu mở rộng:
- Ghi riêng các bản ghi hợp lệ vào valid_data.csv.
- Ghi các bản ghi không hợp lệ vào invalid_data.txt.
- Bổ sung nguyên nhân lỗi tương ứng.
- Chạy lại chương trình với chế độ w và a để nhận xét sự khác biệt.
Đánh giá: Bài này là bài tổng hợp chính của Buổi 5. Sinh viên phải thể hiện được khả năng tổ chức luồng xử lý dữ liệu, không chỉ viết được từng câu lệnh đọc và ghi tệp.

6. Bài tập về nhà
Bài tập về nhà cần phục vụ ba mục tiêu: củng cố thao tác tệp, mở rộng kỹ năng xử lý dữ liệu và tạo cầu nối với nội dung Buổi 6.
HW5.1 – Đọc và phân tích dữ liệu ADC từ tệp
Mục tiêu: Củng cố đọc tệp, chuyển kiểu và tính toán.

Tệp đầu vào: adc_data.txt
1250
2100
3050
4095
0
2750
3300
1800


Yêu cầu:
1. Đọc các giá trị ADC từ tệp.
2. Chuyển sang kiểu int.
3. Lưu vào List.
4. Tính tổng và trung bình.
5. Tìm giá trị ADC nhỏ nhất và lớn nhất.
6. Đếm số giá trị lớn hơn 3000.
7. Đếm số giá trị bằng 0.
8. Ghi báo cáo vào adc_report.txt.
Kết quả chuẩn:
Chỉ tiêu	Giá trị
Số mẫu	8
Tổng ADC	18345
ADC trung bình	2293.125
ADC nhỏ nhất	0
ADC lớn nhất	4095
Số mẫu lớn hơn 3000	3
Số mẫu bằng 0	1

Câu hỏi mở rộng:

Nếu số lượng phép đo tăng từ 8 lên 10.000 thì chương trình có cần thay đổi cấu trúc xử lý hay không? Giải thích.
HW5.2 – Tách dữ liệu hợp lệ và không hợp lệ thành các tệp riêng
Mục tiêu: Vận dụng đọc tệp, kiểm tra dữ liệu và ghi tệp.

Tệp đầu vào: sensor_data.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,,2500
ST07,31.2,0


Yêu cầu:
1. Đọc tệp.
2. Kiểm tra dữ liệu theo quy định.
3. Ghi các bản ghi hợp lệ vào valid_data.csv.
4. Ghi các bản ghi không hợp lệ vào invalid_data.txt.
5. Ghi nguyên nhân lỗi tương ứng.
6. Hiển thị tổng số bản ghi hợp lệ và không hợp lệ.
Kết quả chuẩn:
- Hợp lệ: ST01, ST02, ST05, ST07.
- Không hợp lệ: ST03, ST04, ST06.
- Số bản ghi hợp lệ: 4.
- Số bản ghi không hợp lệ: 3.
Yêu cầu quan trọng: Khi ghi dữ liệu ra tệp, sinh viên cần giữ nguyên định dạng bản ghi ban đầu để có thể đọc và xử lý lại ở lần tiếp theo.
HW5.3 – Chuẩn bị dữ liệu cho Buổi 6: tổ chức chương trình thành các chức năng
Mục tiêu: Hình thành tư duy phân chia chương trình thành các nhiệm vụ độc lập trước khi học hàm.

Cho một chương trình xử lý dữ liệu cảm biến có các nhiệm vụ:
1. Đọc dữ liệu từ tệp.
2. Kiểm tra cấu trúc bản ghi.
3. Chuyển đổi kiểu dữ liệu.
4. Tính nhiệt độ trung bình.
5. Tìm giá trị lớn nhất và nhỏ nhất.
6. Ghi báo cáo ra tệp.
Yêu cầu:
- Phân chia chương trình thành các nhóm nhiệm vụ.
- Đặt tên dự kiến cho từng chức năng.
- Xác định dữ liệu đầu vào và kết quả đầu ra của mỗi chức năng.
- Vẽ sơ đồ luồng xử lý.
- Không yêu cầu sử dụng def, return hoặc viết hàm Python.
Kết quả cần nộp: Một sơ đồ và bảng mô tả các nhiệm vụ, không phải một chương trình hoàn chỉnh.

Đây là bài cầu nối có chủ đích: sinh viên bắt đầu nhận ra một chương trình có nhiều nhiệm vụ khác nhau và cần được tổ chức hợp lý. Buổi 6 sẽ chính thức giới thiệu hàm.

7. Chuẩn dữ liệu sử dụng trong Buổi 5
Phần này cần được thống nhất trong toàn bộ tài liệu giảng dạy để tránh mỗi ví dụ sử dụng một định dạng khác nhau mà không có lý do.
7.1. Quy ước tên tệp
Tên tệp	Chức năng
temperature.txt	Lưu dữ liệu nhiệt độ
voltage.txt	Lưu dữ liệu điện áp
adc_data.txt	Lưu dữ liệu ADC
adc_measurements.csv	Lưu mã ADC theo từng cảm biến
sensor_log.csv	Lưu dữ liệu cảm biến tổng hợp
valid_data.csv	Lưu các bản ghi hợp lệ
invalid_data.txt	Lưu các bản ghi không hợp lệ
sensor_report.txt	Báo cáo tổng hợp dữ liệu

Tên tệp cần ngắn, dễ hiểu và thể hiện đúng mục đích sử dụng.
7.2. Quy ước bản ghi CSV
Đối với dữ liệu cảm biến tổng hợp:
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,29.1,1800


Trường	Kiểu dữ liệu sau chuyển đổi	Đơn vị	Quy định
sensor_id	str	Không có	Không rỗng
temperature_c	float	°C	0–60
adc_value	int	ADC count	0–4095

Các giá trị miền trên là quy định dành cho bài thực hành. Không nên trình bày chúng như giới hạn vật lý bắt buộc của mọi cảm biến.
7.3. Quy ước xử lý bản ghi
Một dòng dữ liệu được xem là hợp lệ khi đáp ứng đầy đủ:
1. Có đúng ba trường.
2. Không có trường nào rỗng.
3. sensor_id là chuỗi không rỗng.
4. temperature_c chuyển được sang float.
5. adc_value chuyển được sang int.
6. Nhiệt độ thuộc miền 0–60 °C.
7. ADC thuộc miền 0–4095.
Thứ tự xử lý:
1. Đọc một dòng từ tệp.
2. Dùng strip() để loại bỏ khoảng trắng và ký tự xuống dòng ở hai đầu.
3. Nếu dòng rỗng thì bỏ qua.
4. Dùng split(",") để tách trường.
5. Kiểm tra số lượng trường.
6. Kiểm tra trường rỗng.
7. Chuyển đổi kiểu dữ liệu.
8. Kiểm tra miền giá trị.
9. Nếu hợp lệ thì đưa vào vùng dữ liệu xử lý; nếu không hợp lệ thì ghi nhận lỗi.
7.4. Quy ước dữ liệu điện áp từ ADC
Trong các bài tập sử dụng ADC:
- ADC 12-bit.
- \(V_{ref}=3.3V\).
- Giá trị ADC từ 0 đến 4095.
- Điện áp được tính theo:
\[
V=\frac{ADC}{4095}\times3.3
\]

Không lưu voltage_v như một trường đo độc lập trong tệp nếu giá trị đó được tính trực tiếp từ ADC. Khi cần sử dụng, chương trình tính toán từ adc_value.
7.5. Quy ước xử lý tệp
- Dùng encoding="utf-8" khi mở tệp.
- Ưu tiên with open() thay vì tự quản lý việc đóng tệp.
- Dùng r để đọc, w để tạo mới hoặc ghi đè, a để ghi nối tiếp.
- Không sử dụng w khi mục đích là bổ sung dữ liệu vào tệp cũ.
- Khi ghi dữ liệu CSV thủ công, phải chủ động thêm \n giữa các dòng.
- Dữ liệu đầu ra cần giữ nguyên thứ tự trường và định dạng đã quy định.

8. Đáp án tham khảo và kiểm tra tính chính xác
Phần này là cơ sở để giảng viên xây dựng Notebook đáp án. Không nhất thiết phải đưa toàn bộ đáp án vào tài liệu phát cho sinh viên.
8.1. Đáp án BT5.1
with open("voltage.txt", "r", encoding="utf-8") as file:    content = file.read()print(content)



Kết quả: đọc và hiển thị đúng năm dòng điện áp.

Điểm cần kiểm tra: tệp phải được đặt ở thư mục làm việc mà chương trình đang sử dụng, hoặc sinh viên phải cung cấp đường dẫn phù hợp.
8.2. Đáp án BT5.2
count = 0total = 0warning_count = 0with open("temperature.txt", "r", encoding="utf-8") as file:    for line in file:        line = line.strip()        if line == "":            continue        value = float(line)        count += 1        total += value        if value > 30:            warning_count += 1if count > 0:    average = total / count    print("Count:", count)    print("Total:", total)    print("Average:", average)    print("Warning:", warning_count)



Kết quả:
- Count = 10.
- Total = 297.2.
- Average = 29.72.
- Warning = 4.
8.3. Đáp án BT5.3
voltages = []with open("adc_measurements.csv", "r", encoding="utf-8") as file:    file.readline()    for line in file:        line = line.strip()        if line == "":            continue        fields = line.split(",")        sensor_id = fields[0]        adc_value = int(fields[1])        voltage = adc_value / 4095 * 3.3        voltages.append(voltage)        print(            sensor_id,            adc_value,            f"{voltage:.3f} V"        )total = 0for voltage in voltages:    total += voltageaverage = total / len(voltages)print("Average voltage:", f"{average:.3f} V")



Giá trị trung bình chính xác theo công thức:
\[
V_{\text{avg}}
=\frac{1250+2100+3050+4095+0+2750+3300+1800}{8\times4095}\times3.3
\]

\[
V_{\text{avg}}\approx1.848V
\]

8.4. Đáp án BT5.4
sensor_ids = []temperatures = []adc_values = []valid_count = 0error_count = 0with open("sensor_log.csv", "r", encoding="utf-8") as file:    file.readline()    for line in file:        line = line.strip()        if line == "":            continue        fields = line.split(",")        if len(fields) != 3:            print("Invalid structure:", line)            error_count += 1            continue        sensor_id = fields[0].strip()        temperature_text = fields[1].strip()        adc_text = fields[2].strip()        if (            sensor_id == ""            or temperature_text == ""            or adc_text == ""        ):            print("Empty field:", line)            error_count += 1            continue



Kết quả:
Valid records: 4
Invalid records: 4
Sensor IDs: ['ST01', 'ST05', 'ST06', 'ST08']


Nhiệt độ trung bình:
\[
T_{\text{avg}}=\frac{25.6+24.8+31.2+28.5}{4}
=27.525^\circ C
\]

8.5. Đáp án BT5.5
Đối với BT5.5, có thể chấp nhận nhiều cách tổ chức mã nguồn. Tuy nhiên, kết quả kiểm thử phải giống nhau.

Dữ liệu hợp lệ:
Sensor	Temperature	ADC
ST01	25.6	2500
ST02	27.4	3120
ST05	24.8	1800
ST06	31.2	0
ST07	28.5	3000
ST08	32.4	4095

Hai bản ghi lỗi:
- ST03: nhiệt độ abc không chuyển được sang float.
- ST04: ADC = 4200 vượt miền cho phép.
Kiểm tra nhiệt độ:
\[
T_{\text{avg}}=
\frac{25.6+27.4+24.8+31.2+28.5+32.4}{6}
\]

\[
T_{\text{avg}}\approx28.3167^\circ C
\]

Kiểm tra ADC:
\[
ADC_{\text{avg}}=
\frac{2500+3120+1800+0+3000+4095}{6}
=2419.1667
\]

Do đó, điện áp trung bình:
\[
V_{\text{avg}}=
\frac{2419.1667}{4095}\times3.3
\approx1.949V
\]

Điều chỉnh quan trọng: Kết quả điện áp trung bình trong bảng kết quả BT5.5 cần là 1.949 V, không phải 2.218 V. Giá trị 2.218 V là kết quả tính sai. Đây là một điểm cần sửa thống nhất trong đáp án, bộ kiểm thử và báo cáo mẫu.

Kiểm tra các chỉ tiêu còn lại:
- Số bản ghi hợp lệ: 6.
- Số bản ghi không hợp lệ: 2.
- Nhiệt độ nhỏ nhất: 24.8 °C.
- Nhiệt độ lớn nhất: 32.4 °C.
- Số phép đo trên 30 °C: 2.
- ADC trung bình: 2419.1667.
- Điện áp trung bình: khoảng 1.949 V.
8.6. Đáp án HW5.1
adc_values = []with open("adc_data.txt", "r", encoding="utf-8") as file:    for line in file:        line = line.strip()        if line != "":            adc_values.append(int(line))count = len(adc_values)total = 0zero_count = 0high_count = 0minimum = adc_values[0]maximum = adc_values[0]for value in adc_values:    total += value    if value < minimum:        minimum = value    if value > maximum:        maximum = value    if value == 0:        zero_count += 1    if value > 3000:        high_count += 1average = total / countwith open("adc_report.txt", "w", encoding="utf-8") as file:



8.7. Đáp án HW5.2
Phân loại:
Bản ghi	Trạng thái
ST01	Hợp lệ
ST02	Hợp lệ
ST03	Sai kiểu nhiệt độ
ST04	ADC ngoài miền
ST05	Hợp lệ
ST06	Nhiệt độ rỗng
ST07	Hợp lệ

Kết quả:
- 4 bản ghi hợp lệ.
- 3 bản ghi không hợp lệ.
Một cách ghi tệp hợp lệ:
valid_lines = []invalid_lines = []valid_lines.append(    "sensor_id,temperature_c,adc_value\n")for line in valid_data:    valid_lines.append(line + "\n")with open("valid_data.csv", "w", encoding="utf-8") as file:    file.writelines(valid_lines)



Đây là đoạn mã minh họa cách ghi các dòng đã được phân loại. Sinh viên cần tự hoàn thiện phần đọc và kiểm tra dữ liệu.

9. Bộ kiểm thử dành cho giảng viên
Bộ kiểm thử cần được xây dựng độc lập với các ví dụ minh họa. Mục đích là phát hiện lỗi ở các trường hợp thông thường và các trường hợp biên.
9.1. Kiểm thử thao tác đọc tệp
Mã	Tình huống	Kết quả mong đợi
TC5.01	Tệp tồn tại, có dữ liệu	Đọc thành công
TC5.02	Tệp không tồn tại	Nhận diện FileNotFoundError
TC5.03	Tệp rỗng	Không có dữ liệu để xử lý
TC5.04	Tệp có một dòng	Đọc được một dòng
TC5.05	Tệp có nhiều dòng	Đọc đủ số dòng
TC5.06	Tệp có dòng trống	Bỏ qua dòng trống theo quy định

9.2. Kiểm thử cấu trúc dữ liệu
Mã	Dòng dữ liệu	Kết quả
TC5.07	ST01,25.6,2500	Hợp lệ
TC5.08	ST02,27.4	Thiếu trường
TC5.09	ST03,25.6,2500,100	Thừa trường
TC5.10	ST04,,2500	Nhiệt độ rỗng
TC5.11	,25.6,2500	Sensor ID rỗng
TC5.12	ST05,abc,2500	Sai kiểu nhiệt độ
TC5.13	ST06,25.6,abc	Sai kiểu ADC
TC5.14	ST07,-1,2500	Nhiệt độ ngoài miền
TC5.15	ST08,25.6,4096	ADC ngoài miền
TC5.16	ST09,25.6,0	Hợp lệ

9.3. Kiểm thử thao tác ghi tệp
Mã	Tình huống	Kết quả mong đợi
TC5.17	Ghi bằng w vào tệp mới	Tạo tệp
TC5.18	Ghi bằng w vào tệp đã tồn tại	Nội dung cũ bị thay thế
TC5.19	Ghi bằng a	Nội dung mới được nối thêm
TC5.20	Ghi nhiều dòng bằng writelines()	Phải có \n nếu muốn xuống dòng
TC5.21	Ghi chuỗi có ký tự tiếng Việt	Nội dung đọc lại đúng với UTF-8

9.4. Kiểm thử tính toán
Mã	Dữ liệu	Kết quả
TC5.22	[25.6, 27.4, 24.8, 31.2]	Trung bình 27.25
TC5.23	[0, 1250, 4095]	ADC min = 0, max = 4095
TC5.24	[0, 4095]	Điện áp tương ứng 0 V và 3.3 V
TC5.25	Không có dữ liệu hợp lệ	Không thực hiện phép chia cho 0

9.5. Tiêu chí chấp nhận bài thực hành
Một chương trình được xem là đạt yêu cầu khi:
- Đọc đúng tệp đầu vào.
- Không bỏ sót dòng dữ liệu hợp lệ.
- Không đưa dòng lỗi vào vùng dữ liệu hợp lệ.
- Không dừng chương trình khi gặp một bản ghi sai nếu yêu cầu là tiếp tục xử lý.
- Tính đúng các chỉ tiêu thống kê.
- Ghi đúng tệp đầu ra.
- Không ghi đè dữ liệu ngoài ý muốn.
- Kết quả báo cáo có thể đọc và kiểm tra được.

10. Kế hoạch tổ chức ba tiết bài tập
Tiết thực hành 1 – Làm quen đọc và ghi tệp
Trọng tâm: thao tác tệp và đọc từng dòng
Thời gian	Hoạt động
10 phút	Ôn String, List, vòng lặp và chuyển kiểu
15 phút	Thực hiện BT5.1
20 phút	Thực hiện BT5.2
10 phút	Thử nghiệm read(), readline(), readlines()
5 phút	Kiểm tra và nhận xét

Kết quả cần đạt: Sinh viên đọc được tệp và xử lý được nhiều dòng dữ liệu.
Tiết thực hành 2 – Phân tích dữ liệu và kiểm tra lỗi
Trọng tâm: đọc CSV và xác thực dữ liệu
Thời gian	Hoạt động
10 phút	Ôn cấu trúc dòng CSV
15 phút	Thực hiện BT5.3
25 phút	Thực hiện BT5.4
10 phút	Kiểm thử dữ liệu lỗi và trường hợp biên

Kết quả cần đạt: Sinh viên biết phân tích một dòng dữ liệu, kiểm tra dữ liệu và lưu các bản ghi hợp lệ.
Tiết thực hành 3 – Tổng hợp và tạo báo cáo
Trọng tâm: chương trình xử lý dữ liệu đầu vào – đầu ra
Thời gian	Hoạt động
10 phút	Phân tích yêu cầu BT5.5
30 phút	Sinh viên xây dựng chương trình
10 phút	Kiểm thử với dữ liệu chuẩn
10 phút	Kiểm tra nội dung tệp báo cáo và đánh giá

Kết quả cần đạt: Sinh viên hoàn thành chương trình đọc dữ liệu, xử lý và tạo báo cáo.

11. Định hướng đánh giá và chấm điểm
Nên sử dụng cùng một thang điểm 10 cho các bài thực hành, nhưng mức độ yêu cầu tăng dần.
11.1. Rubric đánh giá BT5.5
Tiêu chí	Điểm	Yêu cầu
Đọc tệp	1.5	Mở đúng tệp, bỏ qua tiêu đề, đọc đủ dòng
Phân tích dữ liệu	1.5	Tách trường, chuyển kiểu đúng
Kiểm tra dữ liệu	2.0	Phát hiện đúng lỗi cấu trúc, kiểu và miền
Xử lý dữ liệu	2.0	Thống kê đúng trên dữ liệu hợp lệ
Ghi báo cáo	1.5	Ghi đúng nội dung và định dạng
Tổ chức chương trình	1.0	Luồng xử lý rõ ràng, không lặp mã không cần thiết
Kiểm thử và giải thích	0.5	Kiểm tra được kết quả và giải thích
Tổng	10.0	

11.2. Các lỗi cần trừ điểm
Lỗi	Mức độ
Dùng w thay cho a làm mất dữ liệu cũ ngoài yêu cầu	Nghiêm trọng
Không bỏ qua dòng tiêu đề	Sai quy trình
Không loại bỏ \n trước khi tách dữ liệu	Lỗi xử lý chuỗi
Không chuyển đổi kiểu trước khi tính toán	Lỗi kiểu dữ liệu
Không kiểm tra số trường	Lỗi kiểm soát dữ liệu
Chấp nhận ADC ngoài miền	Lỗi kiểm tra kỹ thuật
Xem ADC = 0 là lỗi	Lỗi hiểu miền giá trị
Tính thống kê cả dữ liệu không hợp lệ	Lỗi logic
Chia cho 0 khi tệp không có dữ liệu hợp lệ	Lỗi xử lý trường hợp biên
Ghi kết quả không có ký tự xuống dòng	Lỗi định dạng đầu ra

11.3. Phân biệt mức độ hoàn thành
- Mức đạt: Đọc được tệp, xử lý dữ liệu đúng định dạng và tính toán được kết quả cơ bản.
- Mức khá: Kiểm tra được dữ liệu lỗi, phân loại đúng và ghi kết quả ra tệp.
- Mức tốt: Xử lý được các trường hợp biên, tổ chức chương trình rõ ràng và tạo báo cáo có cấu trúc.
- Mức mở rộng: Biết tách dữ liệu hợp lệ và không hợp lệ thành các tệp riêng, đồng thời giải thích được cách lựa chọn chế độ đọc/ghi.

12. Hướng dẫn giảng viên và những điểm cần lưu ý
12.1. Những kiến thức cần ôn trước khi vào bài
Trước khi thực hành, giảng viên nên kiểm tra nhanh sinh viên có thể:
- Duyệt một List bằng for.
- Dùng split() để tách một chuỗi.
- Dùng strip() để loại bỏ ký tự thừa.
- Chuyển chuỗi thành int hoặc float.
- Kiểm tra điều kiện bằng if.
- Sử dụng try-except ValueError ở mức cơ bản.
Nếu sinh viên chưa thành thạo các thao tác trên, nên dành khoảng 10 phút ôn tập thay vì tiếp tục đưa thêm kiến thức mới.
12.2. Những vấn đề dễ gây nhầm lẫn
Vấn đề 1 – Đường dẫn tệp

Sinh viên thường tạo tệp ở một thư mục nhưng chạy chương trình ở thư mục khác.

Giảng viên cần hướng dẫn cách tổ chức thư mục bài thực hành, ví dụ:
Buoi_5/
│
├── main.py
│
├── data/
│   ├── sensor_log.csv
│   └── temperature.txt
│
└── output/
    └── sensor_report.txt


Ở mức cơ bản, có thể yêu cầu sinh viên đặt tệp đầu vào cùng thư mục với chương trình để giảm lỗi đường dẫn. Sau đó mới giới thiệu cách dùng đường dẫn tương đối như data/sensor_log.csv.

Vấn đề 2 – Dòng tiêu đề

Nếu sinh viên không bỏ qua dòng tiêu đề:
sensor_id,temperature_c,adc_value


thì chương trình có thể không chuyển đổi được temperature_c thành float.

Cần giải thích rõ vì sao phải đọc và bỏ qua dòng đầu tiên đối với định dạng tệp có tiêu đề.

Vấn đề 3 – Ký tự xuống dòng

Một dòng đọc được có thể chứa:
"ST01,25.6,2500\n"



Nếu không loại bỏ \n, kết quả tách chuỗi vẫn có thể chứa ký tự xuống dòng ở trường cuối. Cần hình thành thói quen:
line = line.strip()



Vấn đề 4 – Khác biệt giữa w và a

Đây là nội dung phải nhấn mạnh bằng thử nghiệm thực tế:
1. Ghi một báo cáo bằng w.
2. Ghi một báo cáo khác bằng w.
3. Quan sát nội dung cũ đã bị thay thế.
4. Thử ghi bằng a.
5. Quan sát dữ liệu được bổ sung vào cuối tệp.
Không nên chỉ giải thích bằng lời vì đây là thao tác sinh viên cần hiểu rõ trước khi xử lý dữ liệu thật.

Vấn đề 5 – Đọc tệp không đồng nghĩa với dữ liệu hợp lệ

Một tệp có thể mở thành công nhưng vẫn chứa dữ liệu lỗi. Vì vậy cần phân biệt:
- Lỗi truy cập tệp.
- Lỗi cấu trúc dòng.
- Lỗi kiểu dữ liệu.
- Lỗi miền giá trị.
Sinh viên không nên dùng một câu lệnh try-except tổng quát để bỏ qua tất cả lỗi. Cần nhận diện và phân loại lỗi để có thể giải thích nguyên nhân.
12.3. Câu hỏi vấn đáp cuối buổi
1. Khi nào sử dụng read() và khi nào nên dùng for line in file?
2. Vì sao dữ liệu đọc từ tệp CSV ban đầu là chuỗi?
3. Điều gì xảy ra nếu mở một tệp đã có dữ liệu bằng chế độ w?
4. Vì sao cần kiểm tra số lượng trường trước khi truy cập fields[2]?
5. Nếu tệp có 1.000 dòng nhưng 100 dòng không hợp lệ, chương trình nên xử lý thế nào?
6. Vì sao phải tính thống kê trên dữ liệu hợp lệ thay vì tất cả dữ liệu đọc được?
7. Nếu muốn lưu kết quả xử lý để dùng lại ở lần chạy sau, cần chọn chế độ ghi nào?

13. Tám tài liệu cần xây dựng cho Buổi 5
Tám tài liệu cần thống nhất nội dung và mã bài tập. Không được để đề bài trong tài liệu bài tập khác với dữ liệu trong Notebook đáp án hoặc bộ kiểm thử.
STT	Tên tài liệu	Nội dung bắt buộc
1	01_Theory.docx	Lý thuyết tệp, đọc, ghi, chế độ mở, ví dụ và lỗi thường gặp
2	02_Lecture_Examples.ipynb	VD5.1–VD5.5, mã nguồn, kết quả và phân tích
3	03_Class_Exercises.docx	BT5.1–BT5.5, dữ liệu, yêu cầu, đầu ra và tiêu chí đánh giá
4	04_Homework.docx	HW5.1–HW5.3, mục tiêu, dữ liệu và yêu cầu nộp bài
5	05_Data_Standard.docx	Quy ước tệp, cấu trúc CSV, kiểu dữ liệu, miền giá trị
6	06_Answer_Key.ipynb	Đáp án đầy đủ, kết quả thực thi và phân tích
7	07_Test_Cases.xlsx	Kiểm thử đọc/ghi, cấu trúc, kiểu, miền và tính toán
8	08_Teaching_Guide.docx	Tiến trình 1 tiết lý thuyết, 3 tiết thực hành, rubric và câu hỏi vấn đáp

Yêu cầu cụ thể đối với từng tài liệu
01_Theory.docx

Không chỉ liệt kê cú pháp. Phải giải thích:
- Tệp dữ liệu là gì và vai trò trong kỹ thuật.
- Phân biệt TXT và CSV.
- Cơ chế mở và đóng tệp.
- Ý nghĩa các chế độ r, w, a.
- Sự khác nhau giữa các phương thức đọc.
- Cách ghi một dòng và nhiều dòng.
- Cách xử lý lỗi khi tệp không tồn tại.
- Quy trình đọc và xử lý dữ liệu cảm biến.
02_Lecture_Examples.ipynb

Mỗi ví dụ cần có:
1. Tên ví dụ.
2. Mục tiêu.
3. Bối cảnh kỹ thuật.
4. Dữ liệu đầu vào.
5. Yêu cầu.
6. Mã nguồn đầy đủ.
7. Kết quả dự kiến.
8. Phân tích kết quả.
9. Câu hỏi kiểm tra hiểu bài.
03_Class_Exercises.docx

Mỗi bài phải thể hiện đầy đủ đề bài, tệp đầu vào, quy định dữ liệu, yêu cầu chức năng, đầu ra dự kiến, các trường hợp cần kiểm tra và tiêu chí chấm.

04_Homework.docx

Cần làm rõ ba mục tiêu khác nhau:
- HW5.1: củng cố đọc và xử lý dữ liệu.
- HW5.2: mở rộng phân loại và ghi dữ liệu.
- HW5.3: chuẩn bị tư duy tổ chức chương trình thành các chức năng.
05_Data_Standard.docx

Phải là tài liệu quy chuẩn để sử dụng thống nhất, không chỉ là một bảng tên trường. Cần có ví dụ dữ liệu đúng, dữ liệu sai, miền hợp lệ và cách phân loại lỗi.

06_Answer_Key.ipynb

Phải có mã nguồn hoàn chỉnh cho tất cả bài tập. Mỗi bài cần chạy được độc lập sau khi chuẩn bị đúng tệp đầu vào. Đối với BT5.5, phải kiểm tra lại toàn bộ số liệu thống kê, đặc biệt điện áp trung bình.

07_Test_Cases.xlsx

Nên có các Sheet:
- File_Read
- File_Write
- Data_Validation
- Calculation
- Expected_Results
Mỗi dòng kiểm thử cần có mã, dữ liệu đầu vào, thao tác kiểm tra và kết quả mong đợi.

08_Teaching_Guide.docx

Phải giúp giảng viên khác có thể tổ chức buổi học mà không phải tự suy luận lại mục tiêu và cách triển khai. Tài liệu cần có thời lượng, hoạt động, câu hỏi gợi mở, lỗi dự kiến, cách hỗ trợ sinh viên và tiêu chí đánh giá.

14. Kiểm tra tính liên kết với Buổi 6
Buổi 5: Đọc, ghi và xử lý dữ liệu từ tệp

Sinh viên có thể viết chương trình gồm nhiều bước: đọc tệp, kiểm tra dữ liệu, tính toán và ghi báo cáo. Tuy nhiên, khi chương trình dài hơn, mã nguồn có thể bị lặp lại và khó chỉnh sửa.

Vấn đề cần giải quyết

Làm thế nào để tách chương trình thành các nhiệm vụ độc lập, tái sử dụng được?

Buổi 6
Hàm trong Python – tổ chức và tái sử dụng chương trình

Sinh viên sẽ học def, tham số, đối số, return, phạm vi biến và cách phân chia chương trình thành các hàm.

Ví dụ về cách tổ chức dự kiến ở Buổi 6:
def read_data(filename):    # Read data from file    passdef validate_record(record):    # Check record validity    passdef calculate_average(values):    # Calculate average    passdef write_report(filename, content):    # Write report to file    pass



Ở Buổi 5, sinh viên chỉ cần nhận diện được các nhiệm vụ trên. Không yêu cầu viết hàm.

15. Danh sách kiểm tra trước khi chốt Buổi 5
Tiến độ rà soát Buổi 5
0/15



[ ] Đã có mục tiêu kiến thức, kỹ năng và tư duy kỹ thuật.
[ ] Đã phân biệt TXT và CSV.
[ ] Đã giải thích open(), with open() và close().
[ ] Đã giải thích read(), readline(), readlines() và duyệt từng dòng.
[ ] Đã giải thích chế độ r, w, a và nguy cơ ghi đè.
[ ] Đã kết nối strip(), split(), chuyển kiểu với kiến thức Buổi 4.
[ ] Đã có 5 ví dụ giảng viên với mã nguồn và kết quả.
[ ] Đã có 5 bài tập trên lớp tăng dần độ khó.
[ ] Đã có 3 bài tập về nhà gồm củng cố, mở rộng và cầu nối.
[ ] Đã chuẩn hóa tên tệp và cấu trúc dữ liệu.
[ ] Đã có đáp án và kết quả tính toán được kiểm tra.
[ ] Đã có bộ kiểm thử dữ liệu đúng, sai và trường hợp biên.
[ ] Đã có rubric và kế hoạch 3 tiết thực hành.
[ ] Đã xác định rõ nội dung chưa được phép yêu cầu ở Buổi 5.
[ ] Đã kiểm tra sự liên kết với Buổi 6.


16. Nhận xét chuyên môn và quyết định thiết kế
Mình đánh giá Buổi 5 có vai trò rất quan trọng trong học phần, vì đây là lần đầu sinh viên xây dựng được một quy trình xử lý dữ liệu có đầu vào và đầu ra lưu trữ độc lập.

Có ba điểm cần giữ vững:

Thứ nhất, không dạy tệp như một nhóm câu lệnh rời rạc. Sinh viên cần hiểu luồng dữ liệu từ tệp vào chương trình, qua các bước kiểm tra và xử lý, rồi trở lại tệp dưới dạng kết quả.

Thứ hai, không đưa quá nhiều kỹ thuật vào cùng một buổi. Chỉ sử dụng thao tác tệp cơ bản, String, List, vòng lặp, điều kiện và chuyển kiểu đã học. Chưa cần csv, Pandas hay hàm.

Thứ ba, cần có bài tập tổng hợp thực sự. BT5.5 là nhiệm vụ quan trọng nhất, giúp sinh viên thấy được giá trị của các kiến thức đã học trong bốn buổi trước.

Có một điểm mình đã chủ động rà soát và hiệu chỉnh trong phần đáp án: điện áp trung bình của BT5.5 là 1.949 V, không phải 2.218 V. Khi hoàn thiện tám tài liệu, giá trị này phải được cập nhật đồng nhất ở đề bài, đáp án, báo cáo mẫu và bộ kiểm thử.

Kết luận: Buổi 5 có thể được dùng làm bản thiết kế cơ sở để tiếp tục phát triển. Buổi 6 nên chuyển sang hàm, lấy chính chương trình xử lý dữ liệu cảm biến của BT5.5 làm tình huống để sinh viên nhận ra nhu cầu chia nhỏ và tái sử dụng chương trình.