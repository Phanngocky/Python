BUỔI 7 – DICTIONARY VÀ NESTED DICTIONARY: TỔ CHỨC, TRUY XUẤT VÀ XỬ LÝ DỮ LIỆU NHIỀU CẢM BIẾN
Trục nội dung đề xuất
 1 tiết lý thuyết + 3 tiết thực hành

1. Vị trí của Buổi 7 trong tiến trình học phần
Buổi 7 cần được thiết kế như một bước phát triển tự nhiên từ Buổi 6, không phải một bài học độc lập về cú pháp Dictionary.

Ở các buổi trước, sinh viên đã lần lượt tiếp cận:
Buổi	Nội dung	Năng lực hình thành
1	Biến, kiểu dữ liệu, phép toán, nhập/xuất	Xử lý giá trị đo đơn giản
2	Cấu trúc điều kiện	Kiểm tra và phân loại dữ liệu
3	Vòng lặp	Xử lý nhiều phép đo
4	String và List	Tách, chuyển đổi, lọc và sắp xếp dữ liệu
5	Đọc, ghi tệp TXT/CSV ở mức cơ bản	Đưa dữ liệu từ tệp vào chương trình và lưu kết quả
6	Hàm	Phân rã chương trình thành các công việc có đầu vào và đầu ra
7	Dictionary và Nested Dictionary	Tổ chức dữ liệu có cấu trúc theo cảm biến và nhóm thông tin

1.1. Vấn đề cần giải quyết sau Buổi 6
Giả sử hệ thống có ba cảm biến ST01, ST02 và ST03. Mỗi cảm biến có nhiều thông tin:
- Mã cảm biến.
- Nhiệt độ.
- Độ ẩm.
- Giá trị ADC.
- Điện áp tương ứng.
- Trạng thái hoạt động.
Nếu chỉ dùng List, sinh viên có thể tổ chức dữ liệu như sau:
sensor_ids = ["ST01", "ST02", "ST03"]temperatures = [25.6, 27.4, 29.1]humidities = [65.2, 68.5, 70.1]adc_values = [2500, 3120, 1800]



Cách tổ chức này có thể sử dụng được, nhưng có một hạn chế: dữ liệu của cùng một cảm biến nằm ở nhiều List khác nhau. Khi muốn truy xuất thông tin của ST02, sinh viên phải nhớ vị trí tương ứng trong tất cả các List.

Ví dụ:
index = 1sensor_id = sensor_ids[index]temperature = temperatures[index]humidity = humidities[index]adc = adc_values[index]



Nếu chương trình có thêm nhiều đại lượng, việc quản lý các List song song sẽ ngày càng phức tạp. Một lỗi thường gặp là cập nhật hoặc sắp xếp một List nhưng quên cập nhật List còn lại, làm sai lệch quan hệ giữa các dữ liệu.
1.2. Ý tưởng chuyển sang Dictionary
Thay vì quản lý dữ liệu bằng nhiều List riêng biệt, có thể tổ chức thông tin theo cặp khóa – giá trị:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "humidity_pct": 65.2,    "adc_value": 2500}



Lúc này, dữ liệu được truy xuất thông qua tên trường:
print(sensor["sensor_id"])print(sensor["temperature_c"])print(sensor["humidity_pct"])print(sensor["adc_value"])



Khi có nhiều cảm biến, có thể sử dụng Dictionary lồng nhau:
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    }}



Cấu trúc này cho phép truy xuất trực tiếp dữ liệu của từng cảm biến.

Ví dụ:
print(sensors["ST02"]["temperature_c"])



Kết quả:
27.4


1.3. Mục tiêu cốt lõi của Buổi 7
Sau buổi học, sinh viên cần hiểu và thực hiện được ba cấp độ:
1. Dictionary đơn: lưu trữ thông tin của một đối tượng hoặc một bản ghi đo.
2. List chứa Dictionary: lưu trữ nhiều bản ghi có cùng cấu trúc.
3. Nested Dictionary: quản lý nhiều cảm biến, trong đó mỗi cảm biến có nhiều trường dữ liệu.
Không nên dạy Dictionary như một tập hợp cú pháp rời rạc. Toàn bộ buổi học cần xoay quanh câu hỏi:
Làm thế nào tổ chức dữ liệu của một hệ thống đo lường nhiều cảm biến để việc truy xuất, cập nhật, kiểm tra và thống kê trở nên rõ ràng hơn?


2. Mục tiêu học tập
2.1. Về kiến thức
Sinh viên hiểu được:
- Khái niệm Dictionary và cấu trúc khóa – giá trị.
- Sự khác biệt giữa List và Dictionary.
- Vai trò của khóa trong việc truy xuất dữ liệu.
- Cách tạo, truy xuất, cập nhật và xóa phần tử.
- Cách duyệt các phần tử bằng for.
- Các phương thức keys(), values(), items(), get(), update(), pop().
- Khái niệm Dictionary lồng nhau.
- Cách truy xuất dữ liệu trong Nested Dictionary.
- Cách tổ chức nhiều bản ghi bằng List of Dictionaries.
- Mối quan hệ giữa cấu trúc dữ liệu và bài toán quản lý nhiều cảm biến.
2.2. Về kỹ năng
Sinh viên có thể:
- Tạo Dictionary từ dữ liệu đã biết.
- Truy xuất thông tin thông qua khóa.
- Thêm, cập nhật và xóa trường dữ liệu.
- Duyệt toàn bộ Dictionary.
- Kiểm tra sự tồn tại của khóa.
- Sử dụng get() để truy xuất dữ liệu an toàn hơn.
- Xây dựng List chứa nhiều Dictionary.
- Xây dựng Nested Dictionary theo mã cảm biến.
- Viết hàm xử lý dữ liệu Dictionary.
- Tính toán và tổng hợp dữ liệu từ nhiều cảm biến.
2.3. Về năng lực vận dụng
Sinh viên có thể xây dựng chương trình quản lý dữ liệu của một nhóm cảm biến, trong đó:
- Mỗi cảm biến có mã định danh.
- Mỗi cảm biến có nhiều thông số đo.
- Dữ liệu có thể được truy xuất theo mã cảm biến.
- Có thể cập nhật thông số của một cảm biến.
- Có thể tìm cảm biến theo điều kiện.
- Có thể tính toán và tổng hợp dữ liệu của toàn hệ thống.
2.4. Sản phẩm cuối buổi
Một chương trình Python có khả năng:
1. Lưu trữ dữ liệu của nhiều cảm biến.
2. Truy xuất thông tin theo mã cảm biến.
3. Cập nhật thông tin.
4. Kiểm tra dữ liệu.
5. Lọc cảm biến theo điều kiện.
6. Tính thống kê chung.
7. Hiển thị báo cáo tổng hợp.

3. Phạm vi kiến thức và giới hạn nội dung
Để bảo đảm tiến độ, cần phân biệt nội dung bắt buộc và nội dung chỉ giới thiệu.
Nội dung	Mức độ yêu cầu
Tạo Dictionary	Thành thạo
Truy xuất bằng khóa	Thành thạo
Thêm và cập nhật phần tử	Thành thạo
Xóa phần tử	Vận dụng
Kiểm tra khóa bằng in	Thành thạo
get()	Thành thạo
keys(), values(), items()	Thành thạo
Duyệt Dictionary bằng for	Thành thạo
List of Dictionaries	Vận dụng
Nested Dictionary	Vận dụng
Duyệt Dictionary lồng nhau	Vận dụng
Kết hợp hàm với Dictionary	Vận dụng
Đọc dữ liệu từ TXT rồi chuyển thành Dictionary	Giới thiệu/vận dụng có hướng dẫn
csv.DictReader()	Chưa yêu cầu
Dictionary comprehension	Chưa yêu cầu
Set	Chưa yêu cầu
Class và lập trình hướng đối tượng	Không yêu cầu
JSON và API	Không yêu cầu
Pandas DataFrame	Không yêu cầu

Định hướng: Buổi 7 tập trung vào Dictionary, List of Dictionaries và Nested Dictionary. Không nên đưa thêm csv.DictReader(), JSON hoặc Pandas vào phần bắt buộc, vì sẽ làm tăng số kiến thức mới và khiến sinh viên khó phân biệt mục tiêu của buổi học.

4. Chuẩn dữ liệu sử dụng trong Buổi 7
Để bảo đảm tính liên tục, tiếp tục sử dụng dữ liệu cảm biến đã xuất hiện trong các buổi trước.
4.1. Các trường dữ liệu
Tên trường	Kiểu dữ liệu	Đơn vị	Ý nghĩa
sensor_id	str	–	Mã cảm biến
temperature_c	float	°C	Nhiệt độ
humidity_pct	float	%	Độ ẩm tương đối
adc_value	int	ADC count	Giá trị ADC 12 bit
voltage_v	float	V	Điện áp tính từ ADC
light_lux	float	lux	Cường độ ánh sáng

Không nhất thiết mọi bài tập đều phải sử dụng tất cả các trường. Giảng viên chỉ đưa thêm trường khi bài tập cần đến.
4.2. Miền giá trị
Để phục vụ kiểm thử trong bài học, thống nhất quy ước:
Trường	Miền giá trị sử dụng
sensor_id	Chuỗi không rỗng
temperature_c	0–60 °C
humidity_pct	0–100 %
adc_value	0–4095
voltage_v	0–3.3 V
light_lux	Không âm; giới hạn cụ thể tùy cảm biến

Đây là miền hợp lệ của bộ dữ liệu mô phỏng dùng trong bài tập, không phải thông số bảo đảm cho mọi loại cảm biến thực tế.
4.3. Quy tắc tính điện áp
ADC sử dụng độ phân giải 12 bit và điện áp tham chiếu 3.3 V:
\[
V=\frac{ADC}{4095}\times 3.3
\]

voltage_v là giá trị được tính từ adc_value, không phải một phép đo độc lập.

Ví dụ:
adc_value = 2500voltage_v = adc_value / 4095 * 3.3



Kết quả xấp xỉ:
2.015 V


4.4. Bộ dữ liệu chuẩn cho các ví dụ
Sử dụng bộ dữ liệu sau làm dữ liệu xuyên suốt:
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    },    "ST04": {        "temperature_c": 31.2,        "humidity_pct": 72.0,        "adc_value": 4095    },    "ST05": {        "temperature_c": 24.8,        "humidity_pct": 63.5,        "adc_value": 0    }}



Dữ liệu trên được xem là dữ liệu mô phỏng phục vụ giảng dạy. Sinh viên cần hiểu rằng giá trị ADC bằng 0 vẫn hợp lệ theo miền ADC 12 bit.

5. Nội dung lý thuyết chi tiết
5.1. Dictionary là gì?
Dictionary là một kiểu dữ liệu trong Python dùng để lưu trữ dữ liệu dưới dạng các cặp:
key : value


Trong đó:
- key: khóa dùng để nhận diện và truy xuất dữ liệu.
- value: giá trị tương ứng với khóa.
Ví dụ:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "adc_value": 2500}



Trong Dictionary này:
Key	Value
"sensor_id"	"ST01"
"temperature_c"	25.6
"adc_value"	2500

Cần nhấn mạnh rằng Dictionary không truy xuất phần tử bằng vị trí như List, mà thông qua khóa.

So sánh:
temperatures = [25.6, 27.4, 29.1]print(temperatures[0])



Với Dictionary:
sensor = {    "temperature_c": 25.6,    "humidity_pct": 65.2}print(sensor["temperature_c"])



Đặc điểm cần nắm
- Mỗi khóa trong cùng một Dictionary phải là duy nhất.
- Giá trị có thể là số, chuỗi, List hoặc một Dictionary khác.
- Dictionary có thể thay đổi sau khi tạo.
- Trong Python hiện đại, Dictionary giữ thứ tự thêm phần tử, nhưng không nên sử dụng chỉ số vị trí để truy xuất như List.
5.2. Khởi tạo Dictionary
Có thể tạo Dictionary bằng dấu ngoặc nhọn:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "adc_value": 2500}



Hoặc tạo Dictionary rỗng:
sensor = {}



Sau đó thêm phần tử:
sensor["sensor_id"] = "ST01"sensor["temperature_c"] = 25.6sensor["adc_value"] = 2500



Cần giải thích hai cách tạo này có ý nghĩa tương đương về kết quả, nhưng cách thứ nhất phù hợp khi dữ liệu đã biết trước; cách thứ hai phù hợp khi dữ liệu được bổ sung dần.
5.3. Truy xuất dữ liệu bằng khóa
Cú pháp:
dictionary[key]



Ví dụ:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "humidity_pct": 65.2}temperature = sensor["temperature_c"]print(temperature)



Kết quả:
25.6


Nếu truy xuất khóa không tồn tại:
print(sensor["light_lux"])



Python phát sinh KeyError.

Đây là điểm cần dạy kỹ vì sinh viên có thể gặp lỗi khi dữ liệu đầu vào không đầy đủ.
5.4. Kiểm tra sự tồn tại của khóa
Sử dụng toán tử in:
if "light_lux" in sensor:    print(sensor["light_lux"])else:    print("Light data is not available")



Kết quả:
Light data is not available


Có thể sử dụng:
if "temperature_c" in sensor:    print("Temperature data exists")



Cần phân biệt:
- key in dictionary: kiểm tra khóa có tồn tại hay không.
- value in dictionary: cũng kiểm tra khóa, không phải kiểm tra giá trị.
Nếu muốn kiểm tra giá trị, cần sử dụng:
if 25.6 in sensor.values():    print("Value found")



5.5. Sử dụng get()
Cú pháp:
dictionary.get(key)



Hoặc:
dictionary.get(key, default_value)



Ví dụ:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6}light = sensor.get("light_lux", None)print(light)



Kết quả:
None


Nếu có giá trị mặc định:
light = sensor.get("light_lux", 0)



Kết quả:
0


Cần phân biệt ý nghĩa của hai trường hợp:
- get("light_lux", 0) trả về 0 khi khóa không tồn tại.
- Nhưng điều này không chứng minh giá trị thực đo bằng 0.
Đối với dữ liệu đo lường, không nên tùy tiện thay dữ liệu thiếu bằng 0 vì có thể làm sai kết quả thống kê. Nên sử dụng None hoặc một trạng thái thiếu dữ liệu rõ ràng nếu mục tiêu là phân biệt dữ liệu không có với dữ liệu đo bằng 0.
5.6. Thêm và cập nhật phần tử
Cú pháp:
dictionary[key] = value



Nếu khóa chưa tồn tại, Python thêm phần tử mới.

Nếu khóa đã tồn tại, Python cập nhật giá trị.

Ví dụ:
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "adc_value": 2500}sensor["humidity_pct"] = 65.2sensor["temperature_c"] = 26.1print(sensor)



Kết quả:
{
    'sensor_id': 'ST01',
    'temperature_c': 26.1,
    'adc_value': 2500,
    'humidity_pct': 65.2
}


Sử dụng update()
sensor.update({    "temperature_c": 26.5,    "humidity_pct": 66.0})



Phương thức này cập nhật nhiều trường cùng lúc.
5.7. Xóa phần tử
Có thể sử dụng del:
del sensor["humidity_pct"]



Hoặc pop():
adc_value = sensor.pop("adc_value")



pop() vừa xóa phần tử vừa trả về giá trị đã xóa.

Nếu khóa không tồn tại, pop() có thể phát sinh KeyError. Có thể cung cấp giá trị mặc định:
value = sensor.pop("light_lux", None)



Trong phạm vi Buổi 7, chỉ cần sinh viên hiểu cách thêm, cập nhật và xóa một trường.
5.8. Duyệt Dictionary
Duyệt khóa
for key in sensor:    print(key)



Tương đương:
for key in sensor.keys():    print(key)



Duyệt giá trị
for value in sensor.values():    print(value)



Duyệt khóa và giá trị
for key, value in sensor.items():    print(key, value)



Đối với dữ liệu cảm biến, items() thường hữu ích khi cần hiển thị cả tên thông số và giá trị tương ứng.

Ví dụ:
sensor = {    "temperature_c": 25.6,    "humidity_pct": 65.2,    "adc_value": 2500}for key, value in sensor.items():    print(key, ":", value)



5.9. So sánh List và Dictionary
Tiêu chí	List	Dictionary
Cách lưu trữ	Các phần tử theo vị trí	Các cặp khóa – giá trị
Truy xuất	Chỉ số	Khóa
Cấu trúc	[25.6, 27.4]	{"temperature_c": 25.6}
Phù hợp	Dãy phép đo cùng loại	Một đối tượng có nhiều thuộc tính
Thêm phần tử	append()	Gán khóa mới
Cập nhật	Theo chỉ số	Theo khóa
Duyệt	Theo phần tử hoặc chỉ số	Theo khóa, giá trị hoặc cặp

Không nên kết luận Dictionary luôn tốt hơn List. Mỗi cấu trúc phù hợp với một dạng bài toán khác nhau:
- List phù hợp với chuỗi các phép đo cùng loại.
- Dictionary phù hợp với một đối tượng có nhiều thuộc tính được định danh.
- List of Dictionaries phù hợp với nhiều bản ghi có cùng cấu trúc.
- Nested Dictionary phù hợp với dữ liệu được phân nhóm theo mã định danh.
5.10. List of Dictionaries
Đây là cấu trúc rất hữu ích khi quản lý nhiều bản ghi có cùng các trường dữ liệu.

Ví dụ:
measurements = [    {        "sensor_id": "ST01",        "temperature_c": 25.6,        "adc_value": 2500    },    {        "sensor_id": "ST02",        "temperature_c": 27.4,        "adc_value": 3120    },    {        "sensor_id": "ST03",        "temperature_c": 29.1,        "adc_value": 1800    }]



Truy xuất phần tử đầu tiên:
print(measurements[0])



Truy xuất nhiệt độ của phần tử đầu tiên:
print(measurements[0]["temperature_c"])



Duyệt toàn bộ bản ghi:
for measurement in measurements:    print(        measurement["sensor_id"],        measurement["temperature_c"]    )



Cần làm rõ:
- Lớp ngoài là List, vì có nhiều bản ghi.
- Mỗi phần tử của List là một Dictionary.
- Các bản ghi có cùng cấu trúc trường.
Đây là cách tổ chức phù hợp với dữ liệu được đọc từ các tệp CSV có nhiều dòng.
5.11. Nested Dictionary
Nested Dictionary là Dictionary có giá trị là một Dictionary khác.

Ví dụ:
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    }}



Truy xuất:
temperature = sensors["ST01"]["temperature_c"]



Có thể hiểu quá trình truy xuất gồm hai bước:
1. sensors["ST01"]: lấy Dictionary của cảm biến ST01.
2. ["temperature_c"]: lấy trường nhiệt độ trong Dictionary đó.
Thêm một cảm biến mới
sensors["ST03"] = {    "temperature_c": 29.1,    "humidity_pct": 70.1,    "adc_value": 1800}



Cập nhật thông tin một cảm biến
sensors["ST01"]["temperature_c"] = 26.0



Thêm trường dữ liệu
sensors["ST01"]["light_lux"] = 450.0



Duyệt toàn bộ cảm biến
for sensor_id, data in sensors.items():    print(sensor_id)    print(data)



Duyệt từng trường của từng cảm biến
for sensor_id, data in sensors.items():    print("Sensor:", sensor_id)    for key, value in data.items():        print(key, ":", value)



Đây là ví dụ quan trọng để giảng viên phân tích hai vòng lặp lồng nhau và cấu trúc dữ liệu lồng nhau.
5.12. Kết hợp Dictionary với hàm
Sinh viên đã học hàm ở Buổi 6. Buổi 7 cần tận dụng kiến thức đó, không dạy lại cú pháp def từ đầu.

Ví dụ:
def calculate_average_temperature(sensors):    total = 0    count = 0    for sensor_id, data in sensors.items():        temperature = data["temperature_c"]        total += temperature        count += 1    if count == 0:        return None    return total / count



Gọi hàm:
average = calculate_average_temperature(sensors)if average is not None:    print(f"Average temperature = {average:.2f} °C")else:    print("No temperature data")



Điểm cần nhấn mạnh:
- Hàm nhận toàn bộ Dictionary thông qua tham số.
- Hàm duyệt dữ liệu bên trong.
- Hàm trả về kết quả bằng return.
- Chương trình chính chịu trách nhiệm hiển thị kết quả.

6. Ví dụ minh họa của giảng viên
Nên sử dụng 5 ví dụ theo thứ tự tăng dần. Mỗi ví dụ cần làm rõ một vấn đề cụ thể, không nên đưa ngay chương trình quản lý nhiều cảm biến hoàn chỉnh ở đầu buổi.
VD7.1 – Tạo và truy xuất Dictionary của một cảm biến
Mục tiêu
- Hiểu cấu trúc khóa – giá trị.
- Khởi tạo Dictionary.
- Truy xuất dữ liệu bằng khóa.
- Phân biệt Dictionary với List.
Bối cảnh

Một cảm biến nhiệt độ có mã ST01, nhiệt độ đo được là 25.6 °C, độ ẩm 65.2 % và ADC bằng 2500.

Mã nguồn
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "humidity_pct": 65.2,    "adc_value": 2500}print("Sensor ID:", sensor["sensor_id"])print("Temperature:", sensor["temperature_c"], "°C")print("Humidity:", sensor["humidity_pct"], "%")print("ADC:", sensor["adc_value"])



Kết quả
Sensor ID: ST01
Temperature: 25.6 °C
Humidity: 65.2 %
ADC: 2500


Phân tích giảng dạy
1. sensor là một Dictionary.
2. "sensor_id" là khóa, "ST01" là giá trị.
3. sensor["temperature_c"] truy xuất nhiệt độ.
4. Không cần nhớ vị trí của nhiệt độ như khi sử dụng List.
Câu hỏi kiểm tra
- Nếu đổi thứ tự khai báo các trường, cách truy xuất có thay đổi không?
- Nếu sử dụng sensor[0], kết quả thế nào?
- Nếu truy xuất khóa "light_lux" chưa tồn tại thì điều gì xảy ra?
VD7.2 – Thêm, cập nhật và kiểm tra trường dữ liệu
Mục tiêu
- Thêm trường mới.
- Cập nhật giá trị.
- Kiểm tra sự tồn tại của khóa.
- Sử dụng get().
Mã nguồn
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "humidity_pct": 65.2,    "adc_value": 2500}# Update temperaturesensor["temperature_c"] = 26.1# Add new fieldsensor["light_lux"] = 450.0# Calculate voltageadc_value = sensor["adc_value"]sensor["voltage_v"] = adc_value / 4095 * 3.3# Check optional fieldif "light_lux" in sensor:    print("Light:", sensor["light_lux"], "lux")print("Sensor information:")for key, value in sensor.items():    print(key, ":", value)



Kết quả dự kiến
Light: 450.0 lux
Sensor information:
sensor_id : ST01
temperature_c : 26.1
humidity_pct : 65.2
adc_value : 2500
light_lux : 450.0
voltage_v : 2.014652...


Phân tích
- Câu lệnh gán vào khóa đã tồn tại thực hiện cập nhật.
- Câu lệnh gán vào khóa chưa tồn tại thực hiện thêm mới.
- in kiểm tra khóa.
- items() trả về các cặp khóa – giá trị.
Điểm cần nhấn mạnh

voltage_v là giá trị tính từ adc_value. Khi ADC thay đổi, điện áp cũng phải được tính lại. Không nên cập nhật ADC mà giữ nguyên điện áp cũ.
VD7.3 – Quản lý nhiều bản ghi bằng List of Dictionaries
Mục tiêu
- Kết hợp List và Dictionary.
- Truy xuất dữ liệu theo vị trí và khóa.
- Duyệt nhiều bản ghi có cùng cấu trúc.
Mã nguồn
measurements = [    {        "sensor_id": "ST01",        "temperature_c": 25.6,        "adc_value": 2500    },    {        "sensor_id": "ST02",        "temperature_c": 27.4,        "adc_value": 3120    },    {        "sensor_id": "ST03",        "temperature_c": 29.1,        "adc_value": 1800    },    {        "sensor_id": "ST04",        "temperature_c": 31.2,        "adc_value": 4095    }]for measurement in measurements:    sensor_id = measurement["sensor_id"]    temperature = measurement["temperature_c"]    adc = measurement["adc_value"]    print(        f"{sensor_id}: "        f"{temperature:.1f} °C, "        f"ADC = {adc}"    )



Kết quả
ST01: 25.6 °C, ADC = 2500
ST02: 27.4 °C, ADC = 3120
ST03: 29.1 °C, ADC = 1800
ST04: 31.2 °C, ADC = 4095


Phân tích

Cấu trúc này có hai tầng:
List
 ├── Dictionary của ST01
 ├── Dictionary của ST02
 ├── Dictionary của ST03
 └── Dictionary của ST04


List quản lý nhiều bản ghi. Mỗi Dictionary quản lý thông tin của một bản ghi.

Câu hỏi kiểm tra
- measurements[1] trả về kiểu dữ liệu gì?
- measurements[1]["temperature_c"] trả về kiểu dữ liệu gì?
- Nếu thêm ST05, cần thay đổi cấu trúc chương trình hay chỉ thêm một Dictionary vào List?
VD7.4 – Nested Dictionary quản lý nhiều cảm biến
Mục tiêu
- Hiểu Dictionary lồng nhau.
- Truy xuất theo mã cảm biến.
- Cập nhật dữ liệu theo mã định danh.
- Duyệt nhiều cảm biến.
Mã nguồn
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    }}# Access ST02print("ST02 temperature:",      sensors["ST02"]["temperature_c"])# Update ST01sensors["ST01"]["temperature_c"] = 26.0# Add a new sensorsensors["ST04"] = {    "temperature_c": 31.2,    "humidity_pct": 72.0,    "adc_value": 4095}# Display all sensorsfor sensor_id, data in sensors.items():    print(        sensor_id,



Kết quả
ST02 temperature: 27.4
ST01 26.0 65.2 2500
ST02 27.4 68.5 3120
ST03 29.1 70.1 1800
ST04 31.2 72.0 4095


Phân tích

Cấu trúc dữ liệu:
sensors
 ├── ST01
 │    ├── temperature_c
 │    ├── humidity_pct
 │    └── adc_value
 ├── ST02
 │    ├── temperature_c
 │    ├── humidity_pct
 │    └── adc_value
 ├── ST03
 │    ├── temperature_c
 │    ├── humidity_pct
 │    └── adc_value
 └── ST04
      ├── temperature_c
      ├── humidity_pct
      └── adc_value


Điểm khác biệt với List of Dictionaries:
- List of Dictionaries truy xuất bản ghi bằng vị trí.
- Nested Dictionary truy xuất đối tượng bằng khóa định danh.
Cả hai cấu trúc đều có giá trị sử dụng. Sinh viên cần hiểu cách lựa chọn theo yêu cầu bài toán.
VD7.5 – Kết hợp hàm và Nested Dictionary để thống kê hệ thống
Mục tiêu
- Sử dụng kiến thức hàm từ Buổi 6.
- Duyệt Nested Dictionary.
- Tính trung bình.
- Lọc cảm biến theo ngưỡng.
- Trả kết quả từ hàm.
Dữ liệu
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    },    "ST04": {        "temperature_c": 31.2,        "humidity_pct": 72.0,        "adc_value": 4095    },    "ST05": {        "temperature_c": 24.8,        "humidity_pct": 63.5,        "adc_value": 0    }}



Mã nguồn
def calculate_average_temperature(sensors):    if len(sensors) == 0:        return None    total = 0    for data in sensors.values():        total += data["temperature_c"]    return total / len(sensors)def find_warning_sensors(sensors, threshold):    warning_sensors = []    for sensor_id, data in sensors.items():        if data["temperature_c"] > threshold:            warning_sensors.append(sensor_id)    return warning_sensorsdef calculate_average_voltage(sensors):    if len(sensors) == 0:        return None    total_voltage = 0    for data in sensors.values():        adc = data["adc_value"]        voltage = adc / 4095 * 3.3        total_voltage += voltage    return total_voltage / len(sensors)



Kết quả dự kiến
Average temperature: 27.62 °C
Warning sensors: ['ST04']
Average voltage: 2.014 V


Phân tích

Đây là ví dụ tổng hợp quan trọng nhất:
- Dữ liệu được tổ chức bằng Nested Dictionary.
- Hàm tính toán không cần biết dữ liệu được khai báo ở đâu.
- Các hàm nhận Dictionary qua tham số.
- Hàm trả kết quả về chương trình chính.
- Chương trình chính đảm nhiệm việc điều phối và hiển thị.
Lưu ý kỹ thuật: Giá trị điện áp trung bình phải được tính từ từng giá trị ADC. Không lấy trung bình ADC rồi làm tròn trước khi đổi sang điện áp. Với công thức tuyến tính đang sử dụng, hai cách tính không làm thay đổi kết quả toán học nếu không có bước làm tròn trung gian, nhưng nên giữ quy trình tính toán rõ ràng và nhất quán.

7. Bài tập thực hành trên lớp
7.1. Cấu trúc bài tập
Đề xuất 5 bài tập, trong đó:
- BT7.1, BT7.2, BT7.3: ba bài bắt buộc.
- BT7.4: bài vận dụng.
- BT7.5: bài tổng hợp mở rộng.
Bài	Nội dung	Năng lực chính
BT7.1	Tạo và truy xuất Dictionary	Nắm cấu trúc khóa – giá trị
BT7.2	Cập nhật và duyệt Dictionary	Thao tác trên dữ liệu
BT7.3	Quản lý nhiều bản ghi bằng List of Dictionaries	Kết hợp List và Dictionary
BT7.4	Quản lý nhiều cảm biến bằng Nested Dictionary	Truy xuất và lọc dữ liệu
BT7.5	Xây dựng chương trình thống kê nhiều cảm biến	Kết hợp hàm và cấu trúc dữ liệu

BT7.1 – Tạo Dictionary mô tả một cảm biến
Bắt buộc A
Mục tiêu
- Tạo Dictionary.
- Sử dụng khóa để truy xuất.
- Hiểu kiểu dữ liệu của các giá trị.
- Hiển thị thông tin cảm biến.
Bối cảnh
Một cảm biến đo nhiệt độ, độ ẩm và tín hiệu ADC. Sinh viên cần tổ chức thông tin thành một Dictionary thay vì sử dụng các biến rời rạc.
Dữ liệu đầu vào
sensor_id = ST01
temperature_c = 25.6
humidity_pct = 65.2
adc_value = 2500


Yêu cầu
1. Khởi tạo Dictionary sensor.
2. Lưu đủ bốn trường dữ liệu.
3. Truy xuất từng trường bằng khóa.
4. Tính điện áp từ ADC.
5. Bổ sung trường voltage_v.
6. Hiển thị toàn bộ thông tin cảm biến.
Kết quả dự kiến
Sensor ID: ST01
Temperature: 25.6 °C
Humidity: 65.2 %
ADC: 2500
Voltage: 2.015 V


Ràng buộc
- Không sử dụng các biến toàn cục riêng lẻ để thay thế Dictionary.
- Phải truy xuất dữ liệu bằng khóa.
- Không nhập voltage_v như một giá trị độc lập; phải tính từ ADC.
- Không sử dụng vị trí chỉ số để truy xuất các trường.
Tiêu chí đánh giá
Tiêu chí	Điểm
Khởi tạo đúng Dictionary	2
Đúng tên khóa và kiểu dữ liệu	2
Truy xuất đúng trường	2
Tính điện áp chính xác	2
Hiển thị rõ ràng	2
Tổng	10

Câu hỏi vấn đáp
- Vì sao dùng Dictionary phù hợp hơn các biến rời rạc?
- Khóa có thể trùng nhau trong cùng Dictionary không?
- Điều gì xảy ra khi truy xuất khóa không tồn tại?
BT7.2 – Cập nhật và tổng hợp thông tin cảm biến
Bắt buộc B
Mục tiêu
- Cập nhật giá trị.
- Thêm trường dữ liệu.
- Xóa trường dữ liệu.
- Duyệt Dictionary bằng items().
- Kiểm tra sự tồn tại của khóa.
Dữ liệu ban đầu
sensor = {    "sensor_id": "ST02",    "temperature_c": 27.4,    "humidity_pct": 68.5,    "adc_value": 3120}



Yêu cầu
1. Cập nhật nhiệt độ thành 28.0 °C.
2. Cập nhật độ ẩm thành 69.2 %.
3. Thêm trường light_lux có giá trị 520.0.
4. Tính và thêm trường voltage_v.
5. Kiểm tra xem trường light_lux có tồn tại không.
6. Duyệt và hiển thị toàn bộ thông tin.
7. Xóa trường humidity_pct bằng pop() hoặc del.
8. Hiển thị Dictionary sau khi xóa.
Kết quả dự kiến trước khi xóa độ ẩm
sensor_id: ST02
temperature_c: 28.0
humidity_pct: 69.2
adc_value: 3120
light_lux: 520.0
voltage_v: 2.514...


Kết quả dự kiến sau khi xóa
Dictionary không còn khóa humidity_pct, các trường còn lại được giữ nguyên.
Yêu cầu giải thích
Sinh viên phải phân biệt:
- Thêm trường mới.
- Cập nhật trường đã tồn tại.
- Xóa trường.
- Truy xuất trường.
- Kiểm tra sự tồn tại của trường.
BT7.3 – Quản lý nhiều bản ghi đo bằng List of Dictionaries
Bắt buộc C
Mục tiêu
- Tổ chức nhiều bản ghi có cùng cấu trúc.
- Kết hợp List và Dictionary.
- Duyệt và lọc dữ liệu.
- Tính thống kê trên nhiều bản ghi.
Dữ liệu
measurements = [    {        "sensor_id": "ST01",        "temperature_c": 25.6,        "adc_value": 2500    },    {        "sensor_id": "ST02",        "temperature_c": 27.4,        "adc_value": 3120    },    {        "sensor_id": "ST03",        "temperature_c": 29.1,        "adc_value": 1800    },    {        "sensor_id": "ST04",        "temperature_c": 31.2,        "adc_value": 4095    },    {        "sensor_id": "ST05",        "temperature_c": 24.8,        "adc_value": 0    },    {        "sensor_id": "ST06",        "temperature_c": 32.4,        "adc_value": 3300    }]



Yêu cầu
Phần A – Truy xuất
1. Hiển thị toàn bộ mã cảm biến.
2. Hiển thị nhiệt độ của từng cảm biến.
3. Hiển thị ADC của từng cảm biến.
Phần B – Lọc dữ liệu
1. Tạo List chứa mã cảm biến có nhiệt độ lớn hơn 30 °C.
2. Đếm số cảm biến vượt ngưỡng.
3. Tạo List chứa ADC bằng 0.
Phần C – Thống kê
1. Tính nhiệt độ trung bình.
2. Tìm nhiệt độ nhỏ nhất.
3. Tìm nhiệt độ lớn nhất.
4. Tính số lượng bản ghi.
Kết quả dự kiến
KẾT QUẢ THAM KHẢO
Đại lượng	Kết quả
Số cảm biến	6
Nhiệt độ trung bình	28.42 °C
Nhiệt độ nhỏ nhất	24.8 °C
Nhiệt độ lớn nhất	32.4 °C
Số cảm biến trên 30 °C	2
Mã cảm biến cảnh báo	ST04, ST06
Số ADC bằng 0	1

Ràng buộc
- Không tách dữ liệu thành các List song song.
- Phải truy xuất dữ liệu từ từng Dictionary.
- Sử dụng vòng lặp để tính toán.
- Chưa yêu cầu viết hàm riêng cho từng phép tính; sinh viên có thể viết tuần tự trước, sau đó giảng viên hướng dẫn tái cấu trúc.
BT7.4 – Quản lý hệ thống nhiều cảm biến bằng Nested Dictionary
Vận dụng
Mục tiêu
- Tổ chức dữ liệu theo mã cảm biến.
- Truy xuất dữ liệu qua hai cấp khóa.
- Thêm và cập nhật cảm biến.
- Lọc cảm biến theo điều kiện.
Dữ liệu ban đầu
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    },    "ST04": {        "temperature_c": 31.2,        "humidity_pct": 72.0,        "adc_value": 4095    },    "ST05": {        "temperature_c": 24.8,        "humidity_pct": 63.5,        "adc_value": 0    }}



Yêu cầu
Phần A – Truy xuất
1. Truy xuất nhiệt độ ST02.
2. Truy xuất độ ẩm ST04.
3. Truy xuất ADC ST05.
4. Kiểm tra ST06 có tồn tại không.
Phần B – Cập nhật
1. Cập nhật nhiệt độ ST01 thành 26.0 °C.
2. Cập nhật ADC ST03 thành 2000.
3. Thêm cảm biến ST06 với dữ liệu:
   - Nhiệt độ: 32.4 °C.
   - Độ ẩm: 75.0 %.
   - ADC: 3300.
Phần C – Lọc
1. Tìm các cảm biến có nhiệt độ lớn hơn 30 °C.
2. Tìm các cảm biến có độ ẩm lớn hơn 70 %.
3. Tìm các cảm biến có ADC bằng 0.
Phần D – Hiển thị

Hiển thị bảng tổng hợp gồm mã cảm biến, nhiệt độ, độ ẩm và ADC.
Kết quả dự kiến sau cập nhật
Sensor	Temperature (°C)	Humidity (%)	ADC
ST01	26.0	65.2	2500
ST02	27.4	68.5	3120
ST03	29.1	70.1	2000
ST04	31.2	72.0	4095
ST05	24.8	63.5	0
ST06	32.4	75.0	3300

Kết quả lọc:
- Nhiệt độ lớn hơn 30 °C: ST04, ST06.
- Độ ẩm lớn hơn 70 %: ST03, ST04, ST06.
- ADC bằng 0: ST05.
Điểm cần đánh giá
Sinh viên phải truy xuất đúng:
sensors["ST04"]["temperature_c"]



Không được nhầm với:
sensors["temperature_c"]["ST04"]



Cần giải thích vì sao cấu trúc khóa ngoài là mã cảm biến, còn khóa trong là tên đại lượng đo.
BT7.5 – Xây dựng chương trình thống kê hệ thống cảm biến
Vận dụng mở rộng
Mục tiêu
- Kết hợp Dictionary, Nested Dictionary và hàm.
- Tổ chức chương trình thành các nhiệm vụ.
- Tổng hợp dữ liệu nhiều cảm biến.
- Xây dựng báo cáo hệ thống.
Bối cảnh
Một khu vực chữ nhật được bố trí 5 cảm biến. Mỗi cảm biến cung cấp nhiệt độ, độ ẩm và ADC. Chương trình cần tổng hợp dữ liệu để đánh giá trạng thái chung.
Dữ liệu
Sử dụng bộ dữ liệu của BT7.4 trước khi cập nhật ST06.
Yêu cầu thiết kế hàm
Hàm	Nhiệm vụ	Đầu vào	Đầu ra
get_sensor_data()	Lấy dữ liệu một cảm biến	Dictionary, mã cảm biến	Dictionary hoặc None
calculate_average()	Tính trung bình một trường	Dictionary, tên trường	Giá trị trung bình hoặc None
find_warning_sensors()	Tìm cảm biến vượt ngưỡng	Dictionary, trường, ngưỡng	List mã cảm biến
convert_adc_to_voltage()	Chuyển ADC sang điện áp	ADC	Điện áp
show_summary()	Hiển thị báo cáo	Dictionary	Không bắt buộc trả về

Yêu cầu xử lý
1. Truy xuất dữ liệu ST03.
2. Tính nhiệt độ trung bình của hệ thống.
3. Tính độ ẩm trung bình.
4. Tìm cảm biến có nhiệt độ lớn hơn 30 °C.
5. Tìm cảm biến có độ ẩm lớn hơn 70 %.
6. Tính điện áp cho từng cảm biến.
7. Tính điện áp trung bình.
8. Hiển thị báo cáo tổng hợp.
Kết quả tham khảo
Với 5 cảm biến ban đầu:
Đại lượng	Kết quả
Số cảm biến	5
Nhiệt độ trung bình	27.62 °C
Độ ẩm trung bình	67.86 %
Cảm biến vượt 30 °C	ST04
Cảm biến vượt 70 % RH	ST03, ST04
Điện áp trung bình	2.014 V

Ràng buộc
- Mỗi hàm chỉ thực hiện một nhiệm vụ chính.
- Hàm tính toán phải trả kết quả bằng return.
- Hàm tìm cảm biến cảnh báo trả về một List mã cảm biến.
- Không sử dụng biến toàn cục để trao đổi dữ liệu.
- Có xử lý trường hợp Dictionary rỗng.
- Không sử dụng Pandas hoặc NumPy.
Sản phẩm
Một chương trình có thể chạy lại với một bộ dữ liệu cảm biến khác mà không phải sửa các hàm tính toán.

8. Đáp án tham khảo và phân tích
8.1. Đáp án BT7.1
sensor = {    "sensor_id": "ST01",    "temperature_c": 25.6,    "humidity_pct": 65.2,    "adc_value": 2500}voltage = sensor["adc_value"] / 4095 * 3.3sensor["voltage_v"] = voltageprint("Sensor ID:", sensor["sensor_id"])print("Temperature:", sensor["temperature_c"], "°C")print("Humidity:", sensor["humidity_pct"], "%")print("ADC:", sensor["adc_value"])print(f"Voltage: {sensor['voltage_v']:.3f} V")



Điểm cần chấm: Sinh viên phải tạo được Dictionary và truy xuất thông tin bằng khóa. Không bắt buộc cách đặt tên biến giống đáp án.
8.2. Đáp án BT7.2
sensor = {    "sensor_id": "ST02",    "temperature_c": 27.4,    "humidity_pct": 68.5,    "adc_value": 3120}sensor["temperature_c"] = 28.0sensor["humidity_pct"] = 69.2sensor["light_lux"] = 520.0sensor["voltage_v"] = (    sensor["adc_value"] / 4095 * 3.3)if "light_lux" in sensor:    print("Light:", sensor["light_lux"], "lux")for key, value in sensor.items():    print(key, ":", value)removed_humidity = sensor.pop("humidity_pct", None)print("After removing humidity:")for key, value in sensor.items():    print(key, ":", value)



Lưu ý: Sau khi xóa humidity_pct, chương trình không được tiếp tục giả định rằng trường này vẫn tồn tại. Nếu cần sử dụng, phải kiểm tra khóa trước.
8.3. Đáp án BT7.3
measurements = [    {        "sensor_id": "ST01",        "temperature_c": 25.6,        "adc_value": 2500    },    {        "sensor_id": "ST02",        "temperature_c": 27.4,        "adc_value": 3120    },    {        "sensor_id": "ST03",        "temperature_c": 29.1,        "adc_value": 1800    },    {        "sensor_id": "ST04",        "temperature_c": 31.2,        "adc_value": 4095    },    {        "sensor_id": "ST05",        "temperature_c": 24.8,        "adc_value": 0    },    {        "sensor_id": "ST06",        "temperature_c": 32.4,        "adc_value": 3300    }]total = 0minimum = measurements[0]["temperature_c"]maximum = measurements[0]["temperature_c"]



Kết quả:
Number of sensors: 6
Average: 28.42 °C
Minimum: 24.8 °C
Maximum: 32.4 °C
Warning sensors: ['ST04', 'ST06']
Zero ADC sensors: ['ST05']


8.4. Đáp án BT7.4
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    },    "ST04": {        "temperature_c": 31.2,        "humidity_pct": 72.0,        "adc_value": 4095    },    "ST05": {        "temperature_c": 24.8,        "humidity_pct": 63.5,        "adc_value": 0    }}# Update datasensors["ST01"]["temperature_c"] = 26.0sensors["ST03"]["adc_value"] = 2000# Add ST06sensors["ST06"] = {    "temperature_c": 32.4,    "humidity_pct": 75.0,



8.5. Đáp án BT7.5
def get_sensor_data(sensors, sensor_id):    return sensors.get(sensor_id)def calculate_average(sensors, field):    if len(sensors) == 0:        return None    total = 0    count = 0    for data in sensors.values():        if field in data:            value = data[field]            total += value            count += 1    if count == 0:        return None    return total / countdef find_warning_sensors(sensors, field, threshold):    warning_sensors = []    for sensor_id, data in sensors.items():        if field in data:            if data[field] > threshold:                warning_sensors.append(sensor_id)    return warning_sensorsdef convert_adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3



Lưu ý về cấu trúc đáp án: Trong ví dụ này, show_summary() gọi các hàm tính toán khác. Hàm calculate_average_voltage() được tách riêng để tránh trộn việc tính toán điện áp vào hàm hiển thị. Sinh viên có thể khai báo các hàm theo thứ tự khác nhau trong tệp Python, miễn là các hàm đã được định nghĩa trước khi chương trình chính gọi chúng.


9. Bài tập về nhà
Bài tập về nhà cần thực hiện ba mục tiêu:
1. Củng cố khả năng sử dụng Dictionary.
2. Vận dụng Dictionary để giải quyết một bài toán dữ liệu cảm biến.
3. Chuẩn bị cho bước xử lý dữ liệu nhiều bản ghi, nhiều đại lượng và phân tích dữ liệu ở Buổi 8.
Không nên giao lại nguyên xi các bài tập trên lớp. Bài về nhà cần mở rộng yêu cầu nhưng không đòi hỏi sinh viên sử dụng những kiến thức chưa được học.
HW7.1 – Quản lý và thống kê dữ liệu một nhóm cảm biến
Bắt buộc
Mục tiêu
- Củng cố Nested Dictionary.
- Truy xuất và cập nhật dữ liệu.
- Lọc theo nhiều điều kiện.
- Tính toán thống kê.
Dữ liệu
sensors = {    "ST01": {        "temperature_c": 25.6,        "humidity_pct": 65.2,        "adc_value": 2500    },    "ST02": {        "temperature_c": 27.4,        "humidity_pct": 68.5,        "adc_value": 3120    },    "ST03": {        "temperature_c": 29.1,        "humidity_pct": 70.1,        "adc_value": 1800    },    "ST04": {        "temperature_c": 31.2,        "humidity_pct": 72.0,        "adc_value": 4095    },    "ST05": {        "temperature_c": 24.8,        "humidity_pct": 63.5,        "adc_value": 0    },    "ST06": {        "temperature_c": 32.4,        "humidity_pct": 75.0,        "adc_value": 3300    },    "ST07": {        "temperature_c": 28.5,        "humidity_pct": 67.0,        "adc_value": 3000    }



Yêu cầu
Phần A – Quản lý dữ liệu
1. Hiển thị thông tin tất cả cảm biến.
2. Truy xuất dữ liệu cảm biến ST04.
3. Cập nhật nhiệt độ ST02 thành 28.0 °C.
4. Thêm trường voltage_v cho từng cảm biến bằng công thức chuyển đổi ADC.
5. Thêm cảm biến ST08 với dữ liệu:
   - Nhiệt độ: 26.5 °C.
   - Độ ẩm: 66.0 %.
   - ADC: 2200.
Phần B – Thống kê
1. Tính nhiệt độ trung bình.
2. Tính độ ẩm trung bình.
3. Tìm nhiệt độ lớn nhất và nhỏ nhất.
4. Đếm số cảm biến có nhiệt độ lớn hơn 30 °C.
5. Đếm số cảm biến có độ ẩm lớn hơn 70 %.
6. Đếm số cảm biến có ADC bằng 0.
Phần C – Phân loại

Tạo các List chứa mã cảm biến theo điều kiện:
- Nhiệt độ lớn hơn 30 °C.
- Độ ẩm lớn hơn 70 %.
- ADC bằng 0.
Yêu cầu lập trình
- Dùng Nested Dictionary.
- Sử dụng vòng lặp để duyệt dữ liệu.
- Có thể sử dụng hàm đã học ở Buổi 6.
- Không dùng Pandas hoặc NumPy.
- Không sử dụng các List song song để thay thế cấu trúc Dictionary.
Kết quả tham khảo trước khi cập nhật ST02 và thêm ST08
Đại lượng	Kết quả
Số cảm biến	7
Nhiệt độ trung bình	28.43 °C
Độ ẩm trung bình	68.76 %
Nhiệt độ nhỏ nhất	24.8 °C
Nhiệt độ lớn nhất	32.4 °C
Nhiệt độ lớn hơn 30 °C	2 cảm biến
Độ ẩm lớn hơn 70 %	3 cảm biến
ADC bằng 0	1 cảm biến

Lưu ý: bảng kết quả trên là kết quả của dữ liệu ban đầu, trước khi thực hiện yêu cầu cập nhật và thêm ST08. Sinh viên phải tính lại báo cáo sau khi thay đổi dữ liệu.
Sản phẩm nộp
- Tệp Python.
- Ảnh hoặc kết quả chạy chương trình.
- Bảng mô tả cấu trúc Dictionary và ý nghĩa các trường.
HW7.2 – Chuyển đổi dữ liệu bản ghi thành cấu trúc Dictionary
Bắt buộc
Mục tiêu
- Kết nối kiến thức String, List, TXT và Dictionary.
- Chuyển dữ liệu dạng chuỗi thành dữ liệu có cấu trúc.
- Kiểm tra dữ liệu trước khi lưu.
- Chuẩn bị cho việc xử lý CSV có nhiều trường.
Dữ liệu đầu vào
Giả sử dữ liệu được đọc từ tệp sensor_log.txt:
ST01,25.6,2500
ST02,27.4,3120
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,31.2,0
ST07,,2200


Mỗi dòng có định dạng:
sensor_id,temperature_c,adc_value


Yêu cầu
1. Đọc dữ liệu từ tệp bằng kiến thức Buổi 5.
2. Tách từng dòng bằng split(",").
3. Kiểm tra số lượng trường.
4. Kiểm tra trường rỗng.
5. Chuyển đổi kiểu dữ liệu.
6. Kiểm tra miền giá trị.
7. Với bản ghi hợp lệ, tạo Dictionary.
8. Đưa các Dictionary hợp lệ vào một List.
9. Đưa các bản ghi không hợp lệ vào một List khác.
10. Hiển thị danh sách hợp lệ và thống kê số bản ghi lỗi.
Cấu trúc dữ liệu mong muốn
Ví dụ một bản ghi hợp lệ:
{    "sensor_id": "ST01",    "temperature_c": 25.6,    "adc_value": 2500}



List chứa nhiều bản ghi:
valid_records = [    {        "sensor_id": "ST01",        "temperature_c": 25.6,        "adc_value": 2500    },    {        "sensor_id": "ST02",        "temperature_c": 27.4,        "adc_value": 3120    }]



Kết quả kiểm thử
Bản ghi	Trạng thái	Nguyên nhân
ST01	Hợp lệ	–
ST02	Hợp lệ	–
ST03	Không hợp lệ	Sai kiểu nhiệt độ
ST04	Không hợp lệ	ADC ngoài miền
ST05	Hợp lệ	–
ST06	Hợp lệ	ADC bằng 0
ST07	Không hợp lệ	Nhiệt độ rỗng

Kết quả:
- 4 bản ghi hợp lệ.
- 3 bản ghi không hợp lệ.
Lưu ý: Bài tập này sử dụng lại cách kiểm tra dữ liệu đã học ở Buổi 5 và hàm đã học ở Buổi 6. Nội dung mới cần tập trung vào việc chuyển bản ghi hợp lệ thành Dictionary và quản lý nhiều Dictionary bằng List.
HW7.3 – Bài tập cầu nối cho Buổi 8: Phân tích dữ liệu nhiều cảm biến
Mở rộng và chuẩn bị
Bối cảnh
Một hệ thống có 4 cảm biến, mỗi cảm biến ghi nhận 10 lần đo nhiệt độ. Dữ liệu được tổ chức như sau:
measurements = {    "ST01": [25.2, 25.5, 26.1, 26.4, 26.8,             27.0, 27.2, 27.5, 27.8, 28.0],    "ST02": [26.0, 26.2, 26.4, 26.5, 26.7,             26.9, 27.1, 27.4, 27.6, 27.8],    "ST03": [24.8, 25.0, 25.3, 25.5, 25.7,             26.0, 26.2, 26.5, 26.8, 27.0],    "ST04": [27.0, 27.2, 27.5, 27.8, 28.0,             28.2, 28.5, 28.8, 29.0, 29.3]}



Yêu cầu
1. Giải thích cấu trúc dữ liệu trên.
2. Xác định kiểu dữ liệu của measurements.
3. Xác định kiểu dữ liệu của measurements["ST01"].
4. Tính trung bình nhiệt độ của từng cảm biến.
5. Tìm cảm biến có nhiệt độ trung bình lớn nhất.
6. Tìm cảm biến có nhiệt độ trung bình nhỏ nhất.
7. Vẽ sơ đồ hoặc viết giả mã mô tả quá trình phân tích.
Câu hỏi định hướng
- Khi mỗi cảm biến có nhiều lần đo, vì sao giá trị của một khóa lại có thể là List?
- Có thể dùng cùng một hàm tính trung bình đã viết ở Buổi 6 cho từng cảm biến không?
- Nếu có thêm cảm biến ST05, chương trình có cần viết thêm một đoạn tính toán riêng không?
- Nếu số lần đo tăng từ 10 lên 1.000, cách tổ chức dữ liệu có còn phù hợp không?
Giới hạn
Bài tập này chưa yêu cầu sinh viên dùng NumPy, Matplotlib hoặc các thuật toán học máy. Mục tiêu là giúp sinh viên nhận ra dữ liệu cảm biến thường có cấu trúc nhiều tầng và nhiều phép đo, tạo tiền đề cho bước xử lý dữ liệu có quy mô lớn hơn.

10. Bộ kiểm thử và tiêu chí nghiệm thu
Không nên chỉ kiểm tra chương trình bằng cách chạy đúng một bộ dữ liệu mẫu. Với Dictionary, sinh viên cần được kiểm tra cả trường hợp khóa không tồn tại, Dictionary rỗng, thiếu trường và giá trị biên.
10.1. Kiểm thử Dictionary đơn
Test ID	Dữ liệu	Thao tác	Kết quả mong đợi
T01	Dictionary có sensor_id	Truy xuất sensor_id	Trả về mã cảm biến
T02	Có temperature_c	Truy xuất nhiệt độ	Trả về giá trị số
T03	Không có light_lux	Kiểm tra bằng in	False
T04	Không có light_lux	get("light_lux")	None
T05	Có temperature_c	Cập nhật nhiệt độ	Giá trị mới được lưu
T06	Chưa có light_lux	Thêm trường	Khóa mới xuất hiện
T07	Có humidity_pct	Xóa bằng pop()	Khóa bị xóa, giá trị được trả về

10.2. Kiểm thử List of Dictionaries
Test ID	Dữ liệu	Thao tác	Kết quả mong đợi
T08	List có 3 bản ghi	Đếm phần tử	3
T09	3 Dictionary cùng cấu trúc	Duyệt và hiển thị	Đủ 3 bản ghi
T10	Nhiệt độ [25.6, 27.4, 31.2]	Lọc lớn hơn 30	Một bản ghi
T11	ADC [2500, 3120, 0]	Lọc ADC bằng 0	Một bản ghi
T12	List rỗng	Tính trung bình	None theo quy ước bài học

10.3. Kiểm thử Nested Dictionary
Test ID	Dữ liệu	Thao tác	Kết quả mong đợi
T13	Có ST01	Truy xuất ST01	Thành công
T14	Không có ST06	Kiểm tra khóa	False
T15	Có ST01	Cập nhật nhiệt độ	Giá trị mới
T16	Chưa có ST06	Thêm ST06	Dictionary có ST06
T17	ADC ST05 bằng 0	Kiểm tra ADC	Được xem là hợp lệ
T18	Dictionary cảm biến rỗng	Tính trung bình	None
T19	Có nhiều cảm biến	Lọc nhiệt độ lớn hơn 30	Trả đúng List mã cảm biến

10.4. Tiêu chí nghiệm thu
Một bài làm được xem là đạt yêu cầu khi:
- Dictionary có cấu trúc đúng.
- Tên khóa nhất quán.
- Truy xuất dữ liệu bằng khóa.
- Không nhầm List với Dictionary.
- Không nhầm Dictionary ngoài và Dictionary bên trong.
- Thao tác cập nhật không làm mất các trường không liên quan.
- Xử lý được trường hợp khóa không tồn tại.
- Xử lý được Dictionary rỗng.
- Kết quả tính toán chính xác.
- Giải thích được vì sao chọn cấu trúc dữ liệu đó.

11. Kế hoạch tổ chức giảng dạy
11.1. Tiết lý thuyết – 45 phút
Thời gian	Nội dung	Cách triển khai
5 phút	Đặt vấn đề: hạn chế của List song song	Dùng ví dụ ba cảm biến
8 phút	Dictionary, khóa và giá trị	Tạo Dictionary một cảm biến
7 phút	Truy xuất, thêm, cập nhật và xóa	Thực hiện trực tiếp trên mã nguồn
6 phút	get(), keys(), values(), items()	Minh họa truy xuất và duyệt
7 phút	List of Dictionaries	Quản lý nhiều bản ghi
8 phút	Nested Dictionary	Quản lý nhiều cảm biến
4 phút	Kết hợp hàm và Dictionary	Phân tích VD7.5, tổng kết

Trọng tâm cần nhấn mạnh trong lý thuyết
Có ba nội dung sinh viên cần thực sự hiểu:
1. Dictionary đơn: một đối tượng có nhiều trường thông tin.
2. List of Dictionaries: nhiều bản ghi có cùng cấu trúc.
3. Nested Dictionary: quản lý nhiều đối tượng theo khóa định danh.
Không nên dành quá nhiều thời gian cho các phương thức ít sử dụng. Cần ưu tiên truy xuất, cập nhật, duyệt và tổ chức dữ liệu lồng nhau.
11.2. Tiết bài tập 1 – Dictionary cơ bản
Thời gian	Nội dung
5 phút	Ôn tập cấu trúc Dictionary
15 phút	BT7.1
15 phút	BT7.2
10 phút	Kiểm tra kết quả, giải thích lỗi

Sản phẩm: Một Dictionary mô tả cảm biến, thực hiện được truy xuất, cập nhật, thêm và xóa trường dữ liệu.
11.3. Tiết bài tập 2 – List of Dictionaries và Nested Dictionary
Thời gian	Nội dung
5 phút	Ôn tập List và Dictionary
20 phút	BT7.3
15 phút	BT7.4 – phần truy xuất và cập nhật
5 phút	So sánh hai cấu trúc dữ liệu

Sản phẩm: Một chương trình quản lý nhiều bản ghi và một cấu trúc quản lý nhiều cảm biến.
11.4. Tiết bài tập 3 – Phân tích dữ liệu và phối hợp hàm
Thời gian	Nội dung
5 phút	Phân tích bài toán tổng hợp
20 phút	BT7.4 – phần lọc và hiển thị
15 phút	BT7.5
5 phút	Vấn đáp, đánh giá và giao bài về nhà

Sản phẩm: Chương trình thống kê dữ liệu của nhiều cảm biến bằng Nested Dictionary.

12. Rubric đánh giá Buổi 7
Nên đánh giá cả khả năng sử dụng cấu trúc dữ liệu và tư duy lựa chọn cấu trúc phù hợp, không chỉ đánh giá việc chương trình chạy đúng.
12.1. Rubric thực hành
Thang điểm đề xuất: 10 điểm.
Tiêu chí	Điểm	Yêu cầu
Tạo và khai báo Dictionary	1.5	Đúng cấu trúc, đúng khóa và kiểu dữ liệu
Truy xuất, thêm, cập nhật, xóa	1.5	Sử dụng đúng thao tác
Duyệt và xử lý Dictionary	1.5	Duyệt đúng khóa, giá trị và cặp khóa – giá trị
Sử dụng List of Dictionaries	1.5	Tổ chức và truy xuất đúng nhiều bản ghi
Sử dụng Nested Dictionary	2.0	Truy xuất và cập nhật đúng hai cấp
Kết hợp hàm và xử lý dữ liệu	1.0	Phân chia nhiệm vụ hợp lý
Kiểm thử và giải thích	1.0	Kiểm tra trường hợp biên, giải thích được cách làm
Tổng	10.0	

12.2. Mức độ đạt được
Mức	Biểu hiện
Chưa đạt	Chưa phân biệt được List và Dictionary; truy xuất sai khóa
Đạt cơ bản	Tạo, truy xuất, cập nhật và duyệt Dictionary đơn
Đạt yêu cầu	Sử dụng được List of Dictionaries và Nested Dictionary
Khá	Viết được chương trình lọc và thống kê dữ liệu nhiều cảm biến
Tốt	Biết phân rã bài toán thành hàm, kiểm tra dữ liệu và lựa chọn cấu trúc phù hợp

12.3. Câu hỏi vấn đáp
Nên chọn một số câu hỏi sau để đánh giá khả năng hiểu bản chất:
1. Dictionary khác List ở điểm nào?
2. Khi nào nên sử dụng List? Khi nào nên sử dụng Dictionary?
3. Vì sao một cảm biến có thể được mô tả bằng một Dictionary?
4. Vì sao nhiều cảm biến có thể được quản lý bằng Nested Dictionary?
5. Sự khác nhau giữa sensor["temperature_c"] và sensor.get("temperature_c") là gì?
6. Khi nào cần sử dụng items()?
7. Nếu một cảm biến không có trường humidity_pct, chương trình nên xử lý thế nào?
8. Nếu một Dictionary chứa 100 cảm biến, cách duyệt dữ liệu có thay đổi không?
9. Có thể sử dụng hàm tính trung bình đã viết ở Buổi 6 để xử lý dữ liệu trong Nested Dictionary không?
10. Trong bài toán có nhiều lần đo của một cảm biến, nên sử dụng List hay một giá trị đơn cho trường nhiệt độ? Vì sao?

13. Các lỗi sinh viên thường gặp và cách hướng dẫn
Lỗi	Ví dụ	Nguyên nhân	Hướng khắc phục
Truy xuất bằng chỉ số	sensor[0]	Nhầm Dictionary với List	Nhấn mạnh truy xuất bằng khóa
Truy xuất khóa không tồn tại	sensor["light_lux"]	Không kiểm tra dữ liệu	Dùng in hoặc get()
Nhầm khóa và giá trị	25.6 in sensor	Chưa hiểu cấu trúc Dictionary	Phân tích keys() và values()
Ghi đè dữ liệu	sensor["temperature_c"] = 0	Không hiểu phép gán cập nhật	Phân biệt thêm và cập nhật
Nhầm hai cấp khóa	sensors["temperature_c"]["ST01"]	Chưa hiểu Nested Dictionary	Vẽ sơ đồ cấu trúc
Thiếu khóa trong một bản ghi	data["humidity_pct"]	Các bản ghi không đồng nhất	Kiểm tra sự tồn tại của khóa
Nhầm get() với giá trị mặc định	get("adc_value", 0)	Coi dữ liệu thiếu là phép đo bằng 0	Phân biệt thiếu dữ liệu và giá trị đo 0
Duyệt sai cấu trúc	for x in sensors.values(): print(x["ST01"])	Không hiểu giá trị của khóa ngoài	Phân tích kiểu dữ liệu từng cấp
Sửa Dictionary trong khi duyệt	Xóa khóa ngay trong vòng lặp duyệt	Chưa hiểu ảnh hưởng của thay đổi cấu trúc	Tạo danh sách khóa cần xóa trước
Dùng List song song không nhất quán	Sửa một List nhưng quên List khác	Quản lý dữ liệu theo vị trí	Chuyển sang List of Dictionaries hoặc Nested Dictionary

Một số lưu ý kỹ thuật cần giảng viên chủ động nhấn mạnh
1. Không phải cứ dữ liệu nhiều là phải dùng Nested Dictionary.

Nếu bài toán chỉ cần xử lý một chuỗi nhiệt độ, List vẫn phù hợp hơn.

2. Không được xem dữ liệu thiếu là dữ liệu bằng 0.

Đặc biệt trong đo lường, ADC bằng 0 là một giá trị hợp lệ. Nếu cảm biến chưa có dữ liệu ADC, phải biểu diễn trạng thái thiếu dữ liệu riêng.

3. Các bản ghi cùng loại nên có cấu trúc nhất quán.

Ví dụ, nếu các cảm biến đều có temperature_c, humidity_pct, adc_value, cần thống nhất cách đặt tên. Không nên cảm biến này dùng temp, cảm biến khác dùng temperature.

4. Không nên thêm quá nhiều tầng lồng nhau.

Buổi 7 chỉ yêu cầu tối đa hai cấp Dictionary. Chưa cần xây dựng các cấu trúc phức tạp hơn.

14. Kết nối Buổi 7 với Buổi 8
Đây là phần cần cân nhắc kỹ vì nó quyết định tiến độ của giai đoạn tiếp theo.
14.1. Sinh viên đã có những gì sau Buổi 7?
Sau Buổi 7, sinh viên đã biết:
- Đọc dữ liệu từ tệp TXT/CSV ở mức cơ bản.
- Tách chuỗi thành các trường dữ liệu.
- Chuyển đổi kiểu dữ liệu.
- Kiểm tra và loại bỏ bản ghi không hợp lệ.
- Sử dụng List để lưu dãy số liệu.
- Sử dụng Dictionary để lưu thông tin có cấu trúc.
- Sử dụng List of Dictionaries để quản lý nhiều bản ghi.
- Sử dụng Nested Dictionary để quản lý nhiều cảm biến.
- Sử dụng hàm để tổ chức chương trình.
Như vậy, sinh viên đã có nền tảng để chuyển từ xử lý dữ liệu theo từng bản ghi sang xử lý tập dữ liệu có nhiều hàng và nhiều cột.
14.2. Vấn đề cần giải quyết tiếp theo
Ví dụ, hệ thống có dữ liệu của 12 cảm biến, mỗi cảm biến đo 4 đại lượng trong 30 ngày.

Khi đó, số lượng giá trị cần xử lý tăng lên đáng kể. Việc dùng vòng lặp và List vẫn có thể giải quyết được nhiều bài toán, nhưng khi cần xử lý dữ liệu dạng ma trận, tính toán đồng thời trên nhiều cột, hoặc phân tích tập dữ liệu lớn hơn, cách viết chương trình sẽ trở nên dài và khó quản lý.

Đây là cơ sở để chuyển sang các công cụ xử lý dữ liệu số.
14.3. Định hướng Buổi 8
Tôi đề xuất Buổi 8 tập trung vào:

NumPy cơ bản và biểu diễn dữ liệu cảm biến dưới dạng mảng số.

Các nội dung có thể triển khai:
1. Giới thiệu nhu cầu xử lý mảng số.
2. So sánh List và NumPy Array.
3. Tạo mảng một chiều và hai chiều.
4. Truy xuất phần tử, hàng và cột.
5. Các phép toán trên mảng.
6. Tính trung bình, lớn nhất, nhỏ nhất theo dữ liệu.
7. Lọc dữ liệu theo điều kiện.
8. Chuyển dữ liệu từ List sang NumPy Array.
Sau đó, Buổi 9 có thể phát triển sang trực quan hóa dữ liệu đo bằng Matplotlib, tiếp theo là xử lý và chuẩn bị dữ liệu cho bài toán hồi quy tuyến tính đơn giản.

Định hướng này phù hợp với mục tiêu giảm nội dung thị giác máy tính, giữ phần trực quan hóa ở mức phục vụ phân tích dữ liệu và dành thời gian cho xử lý dữ liệu, tiền xử lý và học máy cơ bản.

15. Tám sản phẩm cần biên soạn cho Buổi 7
Tương tự các buổi trước, Buổi 7 cần được phát triển thành tám sản phẩm độc lập.
STT	Tên tệp	Nội dung chính
1	01_Theory.docx	Lý thuyết Dictionary, List of Dictionaries và Nested Dictionary
2	02_Lecture_Examples.ipynb	VD7.1–VD7.5
3	03_Class_Exercises.docx	BT7.1–BT7.5
4	04_Homework.docx	HW7.1–HW7.3
5	05_Data_Standard.docx	Chuẩn dữ liệu cảm biến và cấu trúc Dictionary
6	06_Answer_Key.ipynb	Đáp án và phân tích lời giải
7	07_Test_Cases.xlsx	Bộ kiểm thử T01–T19
8	08_Teaching_Guide.docx	Kế hoạch giảng dạy, rubric và hướng dẫn đánh giá

15.1. Yêu cầu đối với 01_Theory.docx
Nội dung phải có:
- Giới thiệu nhu cầu sử dụng Dictionary.
- So sánh List và Dictionary.
- Giải thích khóa và giá trị.
- Cú pháp khởi tạo, truy xuất, thêm, sửa, xóa.
- Các phương thức quan trọng.
- List of Dictionaries.
- Nested Dictionary.
- Kết hợp Dictionary với hàm.
- Các lỗi thường gặp.
- Bài tập tự kiểm tra cuối phần.
Cần có sơ đồ minh họa ba cấu trúc:
Cấu trúc 1 – Dictionary đơn
sensor
 ├── sensor_id
 ├── temperature_c
 └── adc_value



Cấu trúc 2 – List of Dictionaries
measurements
 ├── [0] → Dictionary ST01
 ├── [1] → Dictionary ST02
 └── [2] → Dictionary ST03



Cấu trúc 3 – Nested Dictionary
sensors
 ├── ST01 → Dictionary
 ├── ST02 → Dictionary
 └── ST03 → Dictionary



15.2. Yêu cầu đối với 02_Lecture_Examples.ipynb
Mỗi ví dụ cần có:
1. Tên ví dụ.
2. Mục tiêu.
3. Bối cảnh kỹ thuật.
4. Dữ liệu đầu vào.
5. Mã nguồn.
6. Kết quả chạy.
7. Phân tích từng phần.
8. Câu hỏi kiểm tra.
Không nên gom cả năm ví dụ vào một cell dài. Mỗi ví dụ nên có các cell riêng để giảng viên có thể chạy từng bước và thay đổi dữ liệu ngay trong giờ học.
15.3. Yêu cầu đối với 03_Class_Exercises.docx
Mỗi bài tập cần có:
- Mã bài tập.
- Mục tiêu.
- Bối cảnh.
- Dữ liệu.
- Đề bài chi tiết.
- Yêu cầu lập trình.
- Ràng buộc.
- Kết quả mong đợi.
- Câu hỏi giải thích.
- Tiêu chí đánh giá.
Phải phân biệt rõ ba bài bắt buộc và hai bài vận dụng.
15.4. Yêu cầu đối với 04_Homework.docx
Cần thể hiện rõ:
- HW7.1: củng cố Nested Dictionary.
- HW7.2: chuyển dữ liệu bản ghi thành cấu trúc Dictionary.
- HW7.3: chuẩn bị tư duy phân tích dữ liệu nhiều cảm biến.
Không nên yêu cầu sinh viên làm lại BT7.4 và BT7.5 với dữ liệu khác mà không có yêu cầu mở rộng.
15.5. Yêu cầu đối với 05_Data_Standard.docx
Cần thống nhất:
- Tên trường.
- Kiểu dữ liệu.
- Đơn vị.
- Miền giá trị.
- Cách biểu diễn dữ liệu thiếu.
- Công thức chuyển đổi ADC.
- Cấu trúc Dictionary chuẩn.
- Cấu trúc List of Dictionaries.
- Cấu trúc Nested Dictionary.
Đặc biệt phải thống nhất rằng sensor_id là khóa định danh ở cấu trúc Nested Dictionary; các trường đo được đặt bên trong Dictionary của từng cảm biến.
15.6. Yêu cầu đối với 06_Answer_Key.ipynb
Phải bao gồm:
- Lời giải BT7.1–BT7.5.
- Giải thích cách tổ chức dữ liệu.
- Kết quả chạy.
- Các trường hợp kiểm thử.
- Một số cách giải khác được chấp nhận.
- Phân tích lỗi phổ biến.
Đối với BT7.5, nên trình bày quá trình xây dựng chương trình theo từng bước:
1. Khai báo dữ liệu.
2. Viết hàm truy xuất.
3. Viết hàm thống kê.
4. Viết hàm lọc.
5. Viết hàm chuyển ADC.
6. Viết hàm hiển thị.
7. Chạy chương trình chính.
15.7. Yêu cầu đối với 07_Test_Cases.xlsx
Nên có các cột:
Test ID	Nội dung kiểm thử	Input	Expected Result	Actual Result	Pass/Fail	Ghi chú

Cần có các nhóm kiểm thử:
- Dictionary đơn.
- List of Dictionaries.
- Nested Dictionary.
- Dữ liệu thiếu.
- Khóa không tồn tại.
- Dictionary rỗng.
- Giá trị biên.
- Kết quả thống kê.
15.8. Yêu cầu đối với 08_Teaching_Guide.docx
Cần có:
- Mục tiêu và vị trí của buổi học.
- Phân bổ thời gian.
- Kịch bản giảng dạy.
- Hướng dẫn từng bài tập.
- Lỗi sinh viên thường gặp.
- Câu hỏi vấn đáp.
- Rubric.
- Sản phẩm cần nghiệm thu.
- Hướng dẫn giao bài về nhà.

16. Những điểm cần hiệu chỉnh trước khi chốt Buổi 7
Có một số điểm chuyên môn cần thống nhất để tránh sai lệch khi chuyển hồ sơ này thành tám tài liệu giảng dạy.
16.1. Phân biệt List of Dictionaries và Nested Dictionary
Đây là nội dung quan trọng nhất của Buổi 7.
Tiêu chí	List of Dictionaries	Nested Dictionary
Cấu trúc ngoài	List	Dictionary
Định danh bản ghi	Thường truy xuất bằng vị trí hoặc tìm kiếm trường	Truy xuất trực tiếp bằng khóa
Truy xuất	measurements[0]["temperature_c"]	sensors["ST01"]["temperature_c"]
Phù hợp	Danh sách các phép đo hoặc bản ghi	Quản lý đối tượng theo mã
Thêm bản ghi	append()	Gán khóa mới

Sinh viên cần được thực hành cả hai, không nên chỉ dạy Nested Dictionary vì đây là phần dễ gây nhầm lẫn.
16.2. Không đưa DictReader() vào nội dung bắt buộc
Ở buổi này, sinh viên đã biết đọc tệp và tách chuỗi bằng split(). Có thể dùng kiến thức đó để tạo Dictionary.

Chưa nên đồng thời đưa csv.DictReader() vào bài bắt buộc, vì sinh viên cần hiểu cách hình thành Dictionary từ dữ liệu trước khi học công cụ tự động ánh xạ tiêu đề CSV thành khóa.
16.3. Không đưa NumPy vào Buổi 7
Dù dữ liệu cảm biến có thể được tổ chức thành mảng, chưa nên đưa NumPy vào đây. Cần để sinh viên hiểu cấu trúc dữ liệu Python thuần trước, rồi mới so sánh với NumPy ở Buổi 8.
16.4. Hiệu chỉnh kết quả điện áp trung bình
Trong VD7.5 và BT7.5, với năm ADC ban đầu:
adc_values = [2500, 3120, 1800, 4095, 0]



Điện áp trung bình là:
\[
V_{\text{avg}}
=
\frac{2500+3120+1800+4095+0}{5\times4095}
\times3.3
\]

\[
V_{\text{avg}}\approx1.856\text{ V}
\]

Do đó, kết quả 2.014 V xuất hiện ở một số phần tính toán trước đó là chưa chính xác; 2.014 V là điện áp tương ứng với riêng ADC = 2500, không phải điện áp trung bình của năm cảm biến.

17. Kết luận đánh giá Buổi 7
Theo tôi, Buổi 7 nên được xem là buổi chuyển đổi từ xử lý dữ liệu bằng các biến và List đơn giản sang tổ chức dữ liệu có cấu trúc.

Điểm quan trọng không phải sinh viên nhớ được bao nhiêu phương thức Dictionary, mà là các em phải trả lời được ba câu hỏi:
1. Một đối tượng có nhiều thuộc tính thì tổ chức dữ liệu như thế nào?
2. Nhiều đối tượng có cùng cấu trúc thì tổ chức dữ liệu như thế nào?
3. Khi mỗi đối tượng có nhiều phép đo hoặc nhiều nhóm thông tin thì tổ chức dữ liệu ra sao?
Ba câu hỏi này tương ứng với:
- Dictionary.
- List of Dictionaries.
- Nested Dictionary.
Nếu sinh viên nắm được ba cấu trúc trên và biết kết hợp với hàm, các em đã có nền tảng tốt để bước sang xử lý dữ liệu nhiều chiều bằng NumPy và trực quan hóa dữ liệu bằng Matplotlib.

Tôi đề xuất chốt Buổi 7 với 3 bài bắt buộc BT7.1–BT7.3, 2 bài vận dụng BT7.4–BT7.5 và 3 bài về nhà HW7.1–HW7.3. Trong đó, BT7.5 là bài đánh giá tổng hợp quan trọng nhất vì kiểm tra đồng thời tư duy cấu trúc dữ liệu, khả năng sử dụng hàm và năng lực phân tích dữ liệu cảm biến.