Điểm quan trọng nhất là Buổi 6 phải tạo được bước chuyển về tư duy lập trình: ở Buổi 5, sinh viên đã biết viết chương trình đọc tệp, kiểm tra dữ liệu, tính toán và ghi báo cáo; nhưng các thao tác vẫn có thể nằm trong một khối lệnh dài. Sang Buổi 6, sinh viên phải biết phân rã chương trình thành các hàm, xác định đầu vào – nhiệm vụ – đầu ra của từng hàm, sau đó phối hợp chúng thành một chương trình hoàn chỉnh.

Tôi đề xuất hồ sơ Buổi 6 như sau.
BUỔI 6 – HÀM TRONG PYTHON VÀ TỔ CHỨC CHƯƠNG TRÌNH XỬ LÝ DỮ LIỆU ĐO
Hướng biên soạn đề xuất
 1 tiết lý thuyết + 3 tiết bài tập

1. Vị trí và vai trò của Buổi 6
1.1. Kiến thức sinh viên đã tích lũy
Đến hết Buổi 5, sinh viên đã được trang bị các kiến thức cơ bản để xây dựng một chương trình xử lý dữ liệu đo:
Buổi	Kiến thức đã học	Năng lực đạt được
Buổi 1	Biến, kiểu dữ liệu, phép toán, nhập/xuất	Nhập và xử lý các giá trị đo đơn giản
Buổi 2	Cấu trúc điều kiện	Phân loại và kiểm tra giá trị đo
Buổi 3	Vòng lặp	Xử lý nhiều phép đo và tính thống kê
Buổi 4	String, List	Tách, chuyển đổi, lọc và sắp xếp dữ liệu
Buổi 5	Đọc và ghi tệp	Xử lý dữ liệu đo được lưu trong TXT/CSV

Như vậy, sinh viên đã có đủ các thành phần cơ bản để giải quyết một bài toán xử lý dữ liệu. Tuy nhiên, nếu tiếp tục viết toàn bộ chương trình theo trình tự từ trên xuống dưới, sẽ xuất hiện một số hạn chế:
- Các đoạn lệnh thực hiện cùng một công việc có thể bị lặp lại.
- Khi thay đổi công thức hoặc điều kiện kiểm tra, phải tìm và sửa nhiều vị trí.
- Khó kiểm tra riêng từng công việc.
- Chương trình dài dần, khó đọc và khó bảo trì.
- Khó sử dụng lại những đoạn xử lý đã viết cho bài toán khác.
1.2. Mục đích của Buổi 6
Buổi 6 giới thiệu hàm như một phương pháp tổ chức chương trình.

Sinh viên cần chuyển từ cách suy nghĩ:
Viết các câu lệnh liên tiếp để giải quyết toàn bộ bài toán.

Sang cách suy nghĩ:
Phân chia bài toán thành những công việc nhỏ, mỗi công việc được thực hiện bởi một hàm có nhiệm vụ và đầu vào, đầu ra xác định.

Ví dụ, một chương trình xử lý dữ liệu cảm biến có thể được phân chia thành:
1. Đọc dữ liệu từ tệp.
2. Kiểm tra một bản ghi.
3. Chuyển đổi ADC sang điện áp.
4. Tính toán các đại lượng thống kê.
5. Phân loại các giá trị cảnh báo.
6. Ghi báo cáo kết quả.
Mỗi công việc có thể được tổ chức thành một hàm riêng.
1.3. Đầu ra mong đợi
Sau Buổi 6, sinh viên không chỉ biết viết một hàm đơn lẻ mà phải có khả năng:
- Xác định một công việc có thể tách thành hàm.
- Thiết kế tên hàm phù hợp với nhiệm vụ.
- Xác định tham số đầu vào.
- Xác định kết quả cần trả về.
- Viết và kiểm tra hàm độc lập.
- Kết hợp nhiều hàm thành chương trình xử lý dữ liệu đo.
Đây là yêu cầu quan trọng hơn việc ghi nhớ cú pháp def.

2. Mục tiêu học tập
2.1. Kiến thức
Sinh viên hiểu được:
- Khái niệm hàm và vai trò của hàm trong chương trình.
- Cấu trúc định nghĩa và lời gọi hàm.
- Tham số và đối số.
- Giá trị trả về bằng return.
- Sự khác nhau giữa print() và return.
- Hàm có tham số và không có tham số.
- Hàm có giá trị trả về và không có giá trị trả về.
- Phạm vi biến ở mức cơ bản.
- Cách phân chia chương trình thành các hàm.
2.2. Kỹ năng
Sinh viên có thể:
- Định nghĩa hàm bằng def.
- Truyền dữ liệu vào hàm thông qua tham số.
- Trả kết quả từ hàm bằng return.
- Gọi hàm và sử dụng kết quả trong chương trình.
- Viết hàm xử lý số liệu, chuỗi và List.
- Viết hàm kiểm tra dữ liệu đo.
- Tái cấu trúc chương trình tuần tự thành chương trình có nhiều hàm.
2.3. Năng lực vận dụng
Sinh viên có thể xây dựng một chương trình xử lý dữ liệu cảm biến có cấu trúc rõ ràng, trong đó các công việc đọc dữ liệu, kiểm tra, tính toán và lập báo cáo được phân chia thành các hàm có thể kiểm thử và tái sử dụng.

3. Phạm vi kiến thức và mức độ yêu cầu
Đây là phần cần xác định rõ để tránh Buổi 6 quá tải.
Nội dung	Mức độ yêu cầu
Định nghĩa hàm bằng def	Thành thạo
Gọi hàm	Thành thạo
Tham số và đối số	Thành thạo
return	Thành thạo
Phân biệt print() và return	Thành thạo
Hàm có nhiều tham số	Thành thạo
Hàm trả về một giá trị	Thành thạo
Hàm trả về nhiều giá trị	Hiểu và vận dụng cơ bản
Biến cục bộ	Hiểu
Biến bên ngoài hàm	Nhận biết
Hàm gọi hàm khác	Vận dụng
Tổ chức chương trình thành nhiều hàm	Vận dụng
Kiểm thử hàm	Vận dụng
Tham số mặc định	Giới thiệu
Đệ quy, lambda, *args, **kwargs	Không yêu cầu
Class và lập trình hướng đối tượng	Không yêu cầu

Lưu ý về tiến độ: Không nên đưa quá nhiều biến thể cú pháp của hàm vào buổi đầu. Trọng tâm cần dành cho tham số, return, kiểm thử và phân rã bài toán.

4. Nội dung lý thuyết chi tiết
4.1. Khái niệm hàm và nhu cầu sử dụng hàm
Xét bài toán: hệ thống thu thập 100 giá trị ADC. Với mỗi giá trị, chương trình cần chuyển đổi sang điện áp theo công thức:
\[
V=\frac{ADC}{4095}\times3.3
\]

Nếu chương trình phải chuyển đổi dữ liệu ở nhiều vị trí khác nhau, sinh viên có thể phải viết lại cùng một công thức nhiều lần.

Ví dụ chưa sử dụng hàm:
adc_1 = 1250voltage_1 = adc_1 / 4095 * 3.3adc_2 = 2500voltage_2 = adc_2 / 4095 * 3.3adc_3 = 4095voltage_3 = adc_3 / 4095 * 3.3print(voltage_1)print(voltage_2)print(voltage_3)



Đoạn chương trình trên không sai, nhưng công thức chuyển đổi được lặp lại. Nếu thay đổi cách tính, sinh viên phải sửa nhiều vị trí.

Sử dụng hàm:
def adc_to_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltagevoltage_1 = adc_to_voltage(1250)voltage_2 = adc_to_voltage(2500)voltage_3 = adc_to_voltage(4095)print(voltage_1)print(voltage_2)print(voltage_3)



Ở đây, công thức chuyển đổi được định nghĩa một lần và có thể sử dụng cho nhiều giá trị ADC.
Ý nghĩa cần nhấn mạnh
Hàm giúp:
- Tái sử dụng mã nguồn.
- Hạn chế lặp lệnh.
- Tách các nhiệm vụ độc lập.
- Kiểm tra từng phần dễ dàng.
- Làm cho chương trình dễ đọc và mở rộng.
4.2. Cấu trúc định nghĩa hàm
Cú pháp:
def function_name(parameters):    statements    return result



Giải thích:
Thành phần	Ý nghĩa
def	Từ khóa định nghĩa hàm
function_name	Tên hàm
parameters	Danh sách tham số
statements	Các câu lệnh trong thân hàm
return	Trả kết quả về nơi gọi hàm

Ví dụ:
def show_message():    print("Sensor data processing")



Ở ví dụ này, hàm được định nghĩa nhưng chưa được thực hiện. Muốn thực thi cần gọi:
show_message()



Kết quả:
Sensor data processing


Cần làm rõ ba khái niệm:
- Định nghĩa hàm: khai báo công việc mà hàm thực hiện.
- Gọi hàm: yêu cầu Python thực hiện công việc đó.
- Thân hàm: tập hợp câu lệnh được thực hiện khi hàm được gọi.
4.3. Hàm không có tham số
Ví dụ:
def show_report_title():    print("SENSOR MEASUREMENT REPORT")    print("-------------------------")show_report_title()



Hàm này không nhận dữ liệu từ bên ngoài. Nó thực hiện một nhiệm vụ cố định là hiển thị tiêu đề báo cáo.

Sinh viên cần hiểu rằng không phải hàm nào cũng cần tham số.

Tuy nhiên, trong các bài toán xử lý dữ liệu, phần lớn hàm tính toán sẽ cần tham số để nhận dữ liệu đầu vào.
4.4. Hàm có một tham số
Ví dụ:
def adc_to_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltagevoltage = adc_to_voltage(2500)print(f"Voltage = {voltage:.3f} V")



Kết quả:
Voltage = 2.015 V


Giải thích:
- adc_value là tham số trong định nghĩa hàm.
- 2500 là đối số khi gọi hàm.
- voltage là biến cục bộ bên trong hàm.
- return voltage trả kết quả về nơi gọi.
Nên yêu cầu sinh viên thử:
adc_to_voltage(0)adc_to_voltage(1250)adc_to_voltage(4095)



Qua đó, các em nhận ra cùng một hàm có thể xử lý nhiều giá trị đầu vào khác nhau.
4.5. Hàm có nhiều tham số
Trong thực tế, một phép tính có thể cần nhiều dữ liệu đầu vào.

Ví dụ, tính công suất điện một chiều:
\[
P=U\times I
\]

Mã nguồn:
def calculate_power(voltage, current):    power = voltage * current    return powerpower = calculate_power(5.0, 0.25)print(f"Power = {power:.2f} W")



Kết quả:
Power = 1.25 W


Ở đây:
- voltage là tham số thứ nhất.
- current là tham số thứ hai.
- Khi gọi hàm, các đối số được truyền theo thứ tự tương ứng.
Có thể mở rộng bằng ví dụ tính công suất cho nhiều phép đo, nhưng không cần đưa các kỹ thuật truyền tham số nâng cao vào buổi này.
4.6. Giá trị trả về – return
Đây là nội dung trọng tâm nhất của Buổi 6.

Ví dụ:
def calculate_average(values):    total = 0    for value in values:        total += value    average = total / len(values)    return average



Khi gọi:
temperatures = [25.6, 27.4, 29.1, 30.5]average = calculate_average(temperatures)print(f"Average = {average:.2f} °C")



Hàm trả về một giá trị có thể được sử dụng trong các phép toán tiếp theo.
Phân biệt print() và return
Đây là lỗi rất phổ biến ở sinh viên mới học hàm.
def calculate_average_1(values):    total = 0    for value in values:        total += value    average = total / len(values)    print(average)



So sánh với:
def calculate_average_2(values):    total = 0    for value in values:        total += value    average = total / len(values)    return average



Tiêu chí	print()	return
Mục đích	Hiển thị thông tin	Trả dữ liệu
Hiển thị lên màn hình	Có	Không tự động
Có thể gán kết quả cho biến	Không	Có
Có thể dùng tiếp trong phép tính	Không trực tiếp	Có
Kết thúc thực thi hàm	Không	Có

Ví dụ:
result = calculate_average_2([25.0, 27.0, 29.0])print(result + 1)



Trong khi nếu hàm chỉ dùng print(), biến nhận kết quả sẽ có giá trị None.

Nguyên tắc giảng dạy: Hàm thực hiện tính toán nên ưu tiên return; hàm hiển thị có thể dùng print().
4.7. Hàm không có giá trị trả về
Ví dụ:
def show_warning():    print("WARNING: High temperature")show_warning()



Hàm trên chỉ hiển thị thông báo.

Nếu không có return trả về giá trị cụ thể, Python trả về None.

Không cần đi sâu vào kiểu dữ liệu None ở buổi này; chỉ cần sinh viên hiểu rằng không thể sử dụng kết quả của một hàm chỉ hiển thị như kết quả của phép tính.
4.8. Hàm trả về nhiều kết quả
Ví dụ:
def calculate_statistics(values):    total = 0    minimum = values[0]    maximum = values[0]    for value in values:        total += value        if value < minimum:            minimum = value        if value > maximum:            maximum = value    average = total / len(values)    return total, average, minimum, maximum



Sử dụng:
temperatures = [25.6, 27.4, 30.2, 28.5]total, average, minimum, maximum = calculate_statistics(temperatures)print("Total:", total)print("Average:", average)print("Minimum:", minimum)print("Maximum:", maximum)



Sinh viên cần hiểu rằng Python cho phép trả về nhiều giá trị và nhận chúng vào nhiều biến.

Lưu ý: hàm trên giả định List không rỗng. Trong bài tập cần bổ sung kiểm tra List rỗng để tránh lỗi khi truy cập values[0] hoặc chia cho 0.
4.9. Phạm vi biến trong hàm
Ví dụ:
def calculate_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltage



Trong ví dụ này:
- adc_value là tham số.
- voltage là biến được tạo bên trong hàm.
- Các biến này thuộc phạm vi hoạt động của hàm.
Ví dụ về biến bên ngoài hàm:
threshold = 30.0def count_warning(values):    count = 0    for value in values:        if value > threshold:            count += 1    return count



Cách viết trên có thể chạy, nhưng làm cho hàm phụ thuộc vào biến bên ngoài.

Nên thiết kế:
def count_warning(values, threshold):    count = 0    for value in values:        if value > threshold:            count += 1    return count



Cách này tốt hơn vì các dữ liệu cần thiết đều được truyền vào hàm.

Kết luận cần đạt: Nên truyền dữ liệu qua tham số thay vì phụ thuộc vào biến bên ngoài khi thiết kế các hàm xử lý.
4.10. Hàm gọi hàm khác
Đây là bước quan trọng để sinh viên bắt đầu tổ chức chương trình.

Ví dụ:
def adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3def convert_adc_list(adc_values):    voltages = []    for value in adc_values:        voltage = adc_to_voltage(value)        voltages.append(voltage)    return voltages



Trong đó:
- adc_to_voltage() xử lý một giá trị ADC.
- convert_adc_list() xử lý một List và sử dụng lại hàm trên.
Như vậy, một hàm có thể sử dụng kết quả của hàm khác.
4.11. Phân rã chương trình xử lý dữ liệu đo
Xét một chương trình xử lý dữ liệu cảm biến gồm các bước:
Đọc dữ liệu
    ↓
Kiểm tra bản ghi
    ↓
Chuyển đổi dữ liệu
    ↓
Tính toán thống kê
    ↓
Phân loại cảnh báo
    ↓
Ghi báo cáo


Có thể phân rã thành:
Hàm	Nhiệm vụ	Đầu vào	Đầu ra
read_records()	Đọc dữ liệu	Tên tệp	Danh sách dòng
validate_record()	Kiểm tra bản ghi	Một dòng	Trạng thái, thông báo
adc_to_voltage()	Đổi ADC sang điện áp	ADC	Điện áp
calculate_average()	Tính trung bình	List số	Giá trị trung bình
count_warning()	Đếm cảnh báo	List, ngưỡng	Số lượng
write_report()	Ghi báo cáo	Tên tệp, nội dung	Không bắt buộc trả dữ liệu

Đây là bước chuyển từ việc viết câu lệnh sang tư duy thiết kế chương trình.

Trong Buổi 6, sinh viên chỉ cần viết các hàm trong một tệp Python. Chưa cần chia thành nhiều module.

5. Ví dụ giảng viên
Nên sử dụng 5 ví dụ, mỗi ví dụ tập trung làm rõ một khía cạnh của hàm.
VD6.1 – Hàm không tham số
Mục tiêu: Hiểu định nghĩa và lời gọi hàm.
def show_title():    print("SENSOR DATA ANALYSIS")    print("====================")show_title()



Kết quả:
SENSOR DATA ANALYSIS
====================


Câu hỏi:
1. Điều gì xảy ra nếu bỏ lệnh gọi show_title()?
2. Hàm có nhận dữ liệu đầu vào không?
3. Hàm thực hiện nhiệm vụ gì?
VD6.2 – Hàm có tham số và trả về kết quả
Mục tiêu: Hiểu tham số, đối số và return.
def adc_to_voltage(adc_value):    voltage = adc_value / 4095 * 3.3    return voltageadc = 2500voltage = adc_to_voltage(adc)print(f"ADC = {adc}")print(f"Voltage = {voltage:.3f} V")



Kết quả:
ADC = 2500
Voltage = 2.015 V


Yêu cầu sinh viên thay ADC bằng 0 và 4095 để kiểm tra hai giá trị biên.
VD6.3 – Hàm kiểm tra dữ liệu
Mục tiêu: Trả về giá trị Boolean.
def is_valid_adc(adc_value):    if adc_value >= 0 and adc_value <= 4095:        return True    else:        return Falseadc_values = [0, 1250, 4095, -1, 4200]for value in adc_values:    if is_valid_adc(value):        print(value, "Valid")    else:        print(value, "Invalid")



Kết quả:
0 Valid
1250 Valid
4095 Valid
-1 Invalid
4200 Invalid


Phân tích:
- ADC = 0 hợp lệ.
- ADC = 4095 hợp lệ.
- ADC = -1 không hợp lệ.
- ADC = 4200 không hợp lệ.
VD6.4 – Hàm thống kê List
Mục tiêu: Đưa các phép tính đã học ở Buổi 3 vào hàm.
def calculate_average(values):    if len(values) == 0:        return None    total = 0    for value in values:        total += value    return total / len(values)def count_warning(values, threshold):    count = 0    for value in values:        if value > threshold:            count += 1    return counttemperatures = [26.1, 28.4, 30.5, 29.8, 31.2, 27.6, 30.0, 32.4]average = calculate_average(temperatures)warning_count = count_warning(temperatures, 30.0)print(f"Average = {average:.2f} °C")print("Warning count =", warning_count)



Kết quả:
Average = 29.50 °C
Warning count = 3


Phân tích:
- Hàm tính trung bình xử lý được List bất kỳ có số phần tử lớn hơn 0.
- Hàm đếm cảnh báo nhận ngưỡng qua tham số.
- Điều kiện cảnh báo là > 30, vì vậy giá trị đúng bằng 30 không được tính là cảnh báo.
VD6.5 – Phối hợp các hàm trong chương trình
Mục tiêu: Hiểu cách một hàm sử dụng kết quả của hàm khác.
def adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3def convert_adc_list(adc_values):    voltages = []    for value in adc_values:        voltages.append(adc_to_voltage(value))    return voltagesdef calculate_average(values):    if len(values) == 0:        return None    total = 0    for value in values:        total += value    return total / len(values)adc_values = [1250, 2100, 3050, 4095, 0]voltages = convert_adc_list(adc_values)average_voltage = calculate_average(voltages)print("Voltage values:")for voltage in voltages:    print(f"{voltage:.3f} V")print(f"Average voltage = {average_voltage:.3f} V")



Kết quả:
Voltage values:
1.007 V
1.692 V
2.458 V
3.300 V
0.000 V
Average voltage = 1.691 V


Phân tích:
- Hàm thứ nhất xử lý một giá trị.
- Hàm thứ hai xử lý một danh sách.
- Hàm thứ ba tính trung bình.
- Chương trình chính chỉ thực hiện việc gọi các hàm và hiển thị kết quả.

6. Bài tập trên lớp
Tôi đề xuất giữ cấu trúc 5 bài, trong đó BT6.1, BT6.2, BT6.3 là ba bài bắt buộc, BT6.4 và BT6.5 là vận dụng.

Các bài được sắp xếp từ hàm đơn giản đến chương trình nhiều hàm.
BT6.1 – Xây dựng hàm chuyển đổi ADC sang điện áp
Bắt buộc A
Mục tiêu
- Định nghĩa hàm.
- Sử dụng tham số.
- Sử dụng return.
- Gọi hàm với nhiều giá trị khác nhau.
Đề bài

Viết hàm:
adc_to_voltage(adc_value)



để chuyển đổi ADC 12 bit sang điện áp theo công thức:
\[
V=\frac{ADC}{4095}\times3.3
\]

Chương trình chính cần gọi hàm với các giá trị:
adc_values = [0, 1250, 2500, 4095]



Yêu cầu
1. Hàm nhận một giá trị ADC.
2. Hàm trả về điện áp.
3. Không sử dụng print() để thay thế return trong hàm tính toán.
4. Chương trình chính hiển thị ADC và điện áp.
5. Điện áp hiển thị ba chữ số thập phân.
Kết quả tham khảo
ADC	Voltage
0	0.000 V
1250	1.007 V
2500	2.015 V
4095	3.300 V

Kiểm tra
- Hàm có đúng một tham số.
- Kết quả trả về đúng.
- ADC = 0 không bị loại bỏ.
- Không cố định giá trị ADC trong thân hàm.
BT6.2 – Xây dựng hàm kiểm tra dữ liệu ADC
Bắt buộc B
Mục tiêu
- Kết hợp hàm với điều kiện.
- Trả về Boolean.
- Kiểm tra miền giá trị.
Dữ liệu
adc_values = [0, 1200, 4095, -5, 4200, 2500]



Đề bài

Viết hàm:
is_valid_adc(adc_value)



Quy ước:
- Trả về True nếu ADC từ 0 đến 4095.
- Trả về False nếu ADC ngoài miền.
Chương trình chính cần duyệt danh sách, hiển thị trạng thái từng giá trị và đếm số lượng hợp lệ, không hợp lệ.

Kết quả dự kiến
ADC	Trạng thái
0	Valid
1200	Valid
4095	Valid
-5	Invalid
4200	Invalid
2500	Valid

Tổng hợp:
- Hợp lệ: 4.
- Không hợp lệ: 2.
Yêu cầu

Phần kiểm tra miền giá trị phải được đặt trong hàm. Phần duyệt danh sách và đếm kết quả đặt trong chương trình chính.
BT6.3 – Xây dựng các hàm thống kê nhiệt độ
Bắt buộc C
Mục tiêu
- Hàm nhận List.
- Sử dụng vòng lặp bên trong hàm.
- Trả kết quả tính toán.
- Kiểm tra trường hợp List rỗng.
Dữ liệu
temperatures = [26.1, 28.4, 30.5, 29.8, 31.2, 27.6, 30.0, 32.4]



Đề bài

Viết các hàm:
Tên hàm	Nhiệm vụ
calculate_average(values)	Tính trung bình
find_minimum(values)	Tìm giá trị nhỏ nhất
find_maximum(values)	Tìm giá trị lớn nhất
count_warning(values, threshold)	Đếm số giá trị lớn hơn ngưỡng

Chương trình chính gọi các hàm và hiển thị báo cáo.

Kết quả dự kiến
Đại lượng	Kết quả
Số phép đo	8
Trung bình	29.50 °C
Nhỏ nhất	26.1 °C
Lớn nhất	32.4 °C
Số lần vượt 30 °C	3

Ràng buộc
- Không sử dụng sum(), min(), max() trong lời giải bắt buộc.
- Các hàm phải nhận List qua tham số.
- Không được chia cho 0.
- Với List rỗng, quy định hàm trả về None đối với các hàm cần một giá trị thống kê.
BT6.4 – Xây dựng hàm kiểm tra bản ghi dữ liệu đo
Mức độ: Vận dụng.

Mục tiêu
- Kết hợp String, List, điều kiện và hàm.
- Kiểm tra một bản ghi theo trình tự.
- Trả về trạng thái và thông tin lỗi.
Dữ liệu
records = [    "ST01,25.6,2500",    "ST02,27.4,3120",    "ST03,abc,3100",    "ST04,29.1,4200",    "ST05,24.8,1800",    "ST06,31.2",    "ST07,,2200"]



Đề bài

Viết hàm:
validate_record(record)



Một bản ghi có định dạng:
sensor_id,temperature_c,adc_value


Hàm cần kiểm tra:
1. Đúng ba trường.
2. Mã cảm biến không rỗng.
3. Nhiệt độ không rỗng.
4. ADC không rỗng.
5. Chuyển đổi được nhiệt độ sang float.
6. Chuyển đổi được ADC sang int.
7. Nhiệt độ trong khoảng 0–60 °C.
8. ADC trong khoảng 0–4095.
Thứ tự kiểm tra bắt buộc: cấu trúc → trường rỗng → kiểu dữ liệu → miền giá trị.

Thiết kế kết quả trả về

Để phân biệt lỗi, khuyến nghị hàm trả về hai giá trị:
return True, "Valid"



hoặc:
return False, "ADC out of range"



Kết quả dự kiến
Bản ghi	Trạng thái	Nguyên nhân
ST01	Hợp lệ	–
ST02	Hợp lệ	–
ST03	Không hợp lệ	Sai kiểu nhiệt độ
ST04	Không hợp lệ	ADC ngoài miền
ST05	Hợp lệ	–
ST06	Không hợp lệ	Thiếu trường
ST07	Không hợp lệ	Nhiệt độ rỗng

Tổng cộng: 3 hợp lệ, 4 không hợp lệ.

Điểm cần chú ý

Không nên viết toàn bộ quá trình xử lý danh sách vào trong validate_record(). Hàm này chỉ nên chịu trách nhiệm kiểm tra một bản ghi. Chương trình chính hoặc một hàm khác sẽ chịu trách nhiệm duyệt toàn bộ danh sách.
BT6.5 – Tổ chức chương trình xử lý dữ liệu ADC thành nhiều hàm
Mức độ: Vận dụng mở rộng.

Mục tiêu
- Phân rã một chương trình thành nhiều hàm.
- Kết hợp hàm gọi hàm.
- Phân biệt xử lý dữ liệu với hiển thị kết quả.
Dữ liệu
adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]



Đề bài

Xây dựng chương trình gồm các hàm:
Hàm	Nhiệm vụ
is_valid_adc()	Kiểm tra ADC
adc_to_voltage()	Chuyển ADC sang điện áp
convert_adc_list()	Chuyển đổi một List ADC
calculate_average()	Tính điện áp trung bình
show_report()	Hiển thị báo cáo

Yêu cầu xử lý
1. Kiểm tra các giá trị ADC.
2. Phân loại giá trị hợp lệ và không hợp lệ.
3. Chuyển các giá trị hợp lệ sang điện áp.
4. Tính điện áp trung bình.
5. Hiển thị số lượng mẫu và kết quả.
Kết quả dự kiến
- Tổng số mẫu: 8.
- Số ADC hợp lệ: 8.
- Số ADC không hợp lệ: 0.
- Điện áp trung bình: xấp xỉ 1.848 V.
Yêu cầu thiết kế
- Mỗi hàm thực hiện một nhiệm vụ.
- Các hàm tính toán trả kết quả bằng return.
- Hàm hiển thị có thể dùng print().
- Không sử dụng biến toàn cục để trao đổi kết quả.
- Không cần đọc hoặc ghi tệp trong bài này vì sinh viên đã học nội dung đó ở Buổi 5.

7. Bài tập về nhà
Bài tập về nhà cần có ba mục đích khác nhau: củng cố, vận dụng và chuẩn bị cho buổi tiếp theo. Không nên chỉ giao lại các bài tương tự trên lớp.
HW6.1 – Củng cố bộ hàm xử lý ADC
Mục tiêu: Củng cố tham số, return, vòng lặp và List.

Dữ liệu
adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]



Yêu cầu

Viết các hàm:
1. Kiểm tra ADC hợp lệ.
2. Chuyển ADC sang điện áp.
3. Tính trung bình của một List.
4. Đếm số ADC lớn hơn 3000.
5. Đếm số ADC bằng 0.
Chương trình chính gọi các hàm và hiển thị báo cáo.

Kết quả kiểm tra
Đại lượng	Kết quả
Số mẫu	8
ADC hợp lệ	8
ADC lớn hơn 3000	3
ADC bằng 0	1
ADC trung bình	2293.125
Điện áp trung bình	1.848 V

HW6.2 – Vận dụng: Tái cấu trúc chương trình đọc tệp
Mục tiêu: Sử dụng hàm để tổ chức lại chương trình đã làm ở Buổi 5.

Dữ liệu tệp sensor_data.csv
sensor_id,temperature_c,adc_value
ST01,25.6,2500
ST02,27.4,3120
ST03,abc,3100
ST04,29.1,4200
ST05,24.8,1800
ST06,,2500
ST07,31.2,0


Yêu cầu

Tổ chức chương trình thành các hàm:
- read_file(filename): đọc dữ liệu.
- validate_record(record): kiểm tra một bản ghi.
- adc_to_voltage(adc_value): chuyển ADC sang điện áp.
- calculate_average(values): tính trung bình.
- write_report(filename, report_lines): ghi báo cáo.
Chương trình phải:
1. Đọc tệp.
2. Kiểm tra từng bản ghi.
3. Phân loại dữ liệu hợp lệ và không hợp lệ.
4. Tính điện áp cho các bản ghi hợp lệ.
5. Tính thống kê nhiệt độ và điện áp.
6. Ghi báo cáo ra tệp.
Kết quả mong đợi
- 4 bản ghi hợp lệ.
- 3 bản ghi không hợp lệ.
- ST03: sai kiểu nhiệt độ.
- ST04: ADC ngoài miền.
- ST06: trường nhiệt độ rỗng.
Sản phẩm nộp
- Mã nguồn chương trình.
- Tệp báo cáo đầu ra.
- Bảng mô tả các hàm: tên, nhiệm vụ, tham số, giá trị trả về.
HW6.3 – Bài tập cầu nối cho Buổi 7
Mục tiêu: Chuẩn bị tư duy tổ chức dữ liệu của nhiều cảm biến.

Một hệ thống gồm ba cảm biến ST01, ST02, ST03. Mỗi cảm biến có nhiều lần đo nhiệt độ và ADC.

Yêu cầu:
1. Xác định các công việc cần thực hiện để xử lý dữ liệu.
2. Đề xuất tên hàm cho từng công việc.
3. Xác định tham số đầu vào và kết quả trả về.
4. Phân biệt dữ liệu thuộc một cảm biến với dữ liệu tổng hợp của toàn hệ thống.
5. Vẽ sơ đồ luồng xử lý hoặc viết giả mã.
Bài này chưa yêu cầu sinh viên sử dụng Dictionary, List lồng nhau hoặc Class. Mục tiêu chỉ là hình thành cách phân tích và tổ chức chương trình.

8. Đáp án tham khảo
8.1. BT6.1
def adc_to_voltage(adc_value):    return adc_value / 4095 * 3.3adc_values = [0, 1250, 2500, 4095]for adc in adc_values:    voltage = adc_to_voltage(adc)    print(f"ADC = {adc:4d} -> {voltage:.3f} V")



8.2. BT6.2
def is_valid_adc(adc_value):    return 0 <= adc_value <= 4095adc_values = [0, 1200, 4095, -5, 4200, 2500]valid_count = 0invalid_count = 0for value in adc_values:    if is_valid_adc(value):        valid_count += 1        print(value, "Valid")    else:        invalid_count += 1        print(value, "Invalid")print("Valid:", valid_count)print("Invalid:", invalid_count)



8.3. BT6.3
def calculate_average(values):def find_minimum(values):    if len(values) == 0:        return None    minimum = values[0]    for value in values:        if value < minimum:            minimum = value    return minimumdef find_maximum(values):    if len(values) == 0:        return None    maximum = values[0]    for value in values:        if value > maximum:            maximum = value    return maximumdef count_warning(values, threshold):    count = 0    for value in values:        if value > threshold:            count += 1    return counttemperatures = [26.1, 28.4, 30.5, 29.8, 31.2, 27.6, 30.0, 32.4]average = calculate_average(temperatures)minimum = find_minimum(temperatures)maximum = find_maximum(temperatures)warning_count = count_warning(temperatures, 30.0)print("Number of measurements:", len(temperatures))print(f"Average: {average:.2f} °C")print(f"Minimum: {minimum:.1f} °C")print(f"Maximum: {maximum:.1f} °C")print("Warning count:", warning_count)



8.4. BT6.4
def validate_record(record):    fields = record.strip().split(",")    if len(fields) != 3:        return False, "Wrong number of fields"    sensor_id = fields[0].strip()    temperature_text = fields[1].strip()    adc_text = fields[2].strip()    if sensor_id == "" or temperature_text == "" or adc_text == "":        return False, "Empty field"    try:        temperature = float(temperature_text)        adc_value = int(adc_text)    except ValueError:        return False, "Wrong data type"    if temperature < 0 or temperature > 60:        return False, "Temperature out of range"    if adc_value < 0 or adc_value > 4095:        return False, "ADC out of range"    return True, "Valid"records = [    "ST01,25.6,2500",    "ST02,27.4,3120",    "ST03,abc,3100",    "ST04,29.1,4200",    "ST05,24.8,1800",    "ST06,31.2",    "ST07,,2200"



8.5. BT6.5
def is_valid_adc(adc_value):def convert_adc_list(adc_values):    voltages = []    for value in adc_values:        if is_valid_adc(value):            voltage = adc_to_voltage(value)            voltages.append(voltage)    return voltagesdef calculate_average(values):    if len(values) == 0:        return None    total = 0    for value in values:        total += value    return total / len(values)def show_report(adc_values, voltages):    valid_count = len(voltages)    invalid_count = len(adc_values) - valid_count    print("Total samples:", len(adc_values))    print("Valid samples:", valid_count)    print("Invalid samples:", invalid_count)    average_voltage = calculate_average(voltages)    if average_voltage is None:        print("No valid voltage data")    else:        print(f"Average voltage: {average_voltage:.3f} V")adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]voltages = convert_adc_list(adc_values)show_report(adc_values, voltages)



Lưu ý chuyên môn khi sử dụng đáp án BT6.5: Trong bộ dữ liệu đã cho, tất cả ADC đều hợp lệ nên số lượng mẫu hợp lệ có thể suy ra từ số điện áp. Tuy nhiên, khi áp dụng với dữ liệu không hợp lệ, không nên mặc định suy ra số mẫu lỗi theo cách này nếu hàm chuyển đổi có thể loại bỏ dữ liệu. Một phương án tốt hơn là viết hàm phân loại trả về đồng thời danh sách hợp lệ và danh sách không hợp lệ.

9. Bộ kiểm thử
Phần này cần được xây dựng đầy đủ để sinh viên không chỉ chạy chương trình với một bộ dữ liệu duy nhất.
9.1. Kiểm thử adc_to_voltage()
Test	ADC	Kết quả
T01	0	0.000 V
T02	4095	3.300 V
T03	1250	1.007 V
T04	2500	2.015 V

9.2. Kiểm thử is_valid_adc()
Test	ADC	Kết quả
T05	0	True
T06	4095	True
T07	-1	False
T08	4096	False

9.3. Kiểm thử hàm thống kê
Test	Dữ liệu	Kết quả
T09	[10, 20, 30]	Trung bình 20
T10	[5]	Trung bình 5
T11	[]	Trả về None
T12	[30, 31, 29], ngưỡng 30	Cảnh báo 1

9.4. Kiểm thử validate_record()
Test	Bản ghi	Kết quả
T13	ST01,25.6,2500	Hợp lệ
T14	ST02,27.4	Thiếu trường
T15	ST03,abc,3100	Sai kiểu
T16	ST04,29.1,4200	ADC ngoài miền
T17	ST05,,1800	Trường rỗng
T18	ST06,31.2,0	Hợp lệ
T19	ST07,61.0,2000	Nhiệt độ ngoài miền

Yêu cầu nghiệm thu: Tất cả hàm cần được kiểm thử với ít nhất một trường hợp thông thường, một trường hợp biên và một trường hợp không hợp lệ nếu phù hợp với nhiệm vụ của hàm.

10. Tổ chức giảng dạy
10.1. Tiết lý thuyết – 45 phút
Thời gian	Nội dung
5 phút	Đặt vấn đề: hạn chế của chương trình dài
8 phút	Khái niệm hàm, định nghĩa và gọi hàm
8 phút	Tham số, đối số và return
7 phút	Phân biệt print() và return
7 phút	Hàm trả nhiều kết quả, biến cục bộ
7 phút	Hàm gọi hàm và phân rã chương trình
3 phút	Tổng kết và hướng dẫn thực hành

10.2. Tiết bài tập 1 – Hàm cơ bản
Thời gian	Nội dung
5 phút	Ôn tập cú pháp
10 phút	Giảng viên minh họa BT6.1
15 phút	Sinh viên thực hiện BT6.1
10 phút	Sinh viên thực hiện BT6.2
5 phút	Kiểm tra kết quả và sửa lỗi

Sản phẩm: hàm chuyển đổi ADC và hàm kiểm tra ADC.
10.3. Tiết bài tập 2 – Hàm xử lý List
Thời gian	Nội dung
5 phút	Ôn tập tham số và return
20 phút	Sinh viên thực hiện BT6.3
15 phút	Bắt đầu BT6.4
5 phút	Trao đổi về List rỗng và lỗi dữ liệu

Sản phẩm: bộ hàm thống kê nhiệt độ và hàm kiểm tra bản ghi.
10.4. Tiết bài tập 3 – Phối hợp nhiều hàm
Thời gian	Nội dung
5 phút	Phân tích nhiệm vụ và thiết kế hàm
20 phút	Hoàn thiện BT6.4
15 phút	Thực hiện BT6.5
5 phút	Đánh giá và vấn đáp

Sản phẩm: chương trình có nhiều hàm phối hợp.

11. Rubric đánh giá
Thang điểm đề xuất: 10 điểm.
Tiêu chí	Điểm	Yêu cầu
Định nghĩa và gọi hàm	2.0	Cú pháp đúng, gọi đúng
Tham số và đối số	1.5	Truyền dữ liệu hợp lý
Giá trị trả về	1.5	Sử dụng return đúng
Logic xử lý	2.0	Tính toán, kiểm tra chính xác
Tổ chức chương trình	2.0	Phân chia nhiệm vụ hợp lý
Kiểm thử và giải thích	1.0	Có kiểm thử và giải thích được

Không nên chỉ chấm việc chương trình chạy được. Cần yêu cầu sinh viên giải thích:
- Hàm này giải quyết công việc gì?
- Dữ liệu đầu vào là gì?
- Kết quả trả về là gì?
- Hàm được gọi ở đâu?
- Đã kiểm tra trường hợp biên nào?

12. Các lỗi cần chủ động hướng dẫn sinh viên
Lỗi	Nguyên nhân	Cách khắc phục
Quên dấu :	Chưa nắm cú pháp def	Kiểm tra dòng khai báo
Sai thụt lề	Chưa hiểu thân hàm	Nhấn mạnh khối lệnh
Chỉ định nghĩa mà không gọi	Nhầm định nghĩa với thực thi	Thực hành gọi hàm
Nhầm tham số và đối số	Chưa hiểu truyền dữ liệu	Minh họa bằng nhiều lần gọi
Dùng print() thay return	Chưa phân biệt hiển thị và trả kết quả	Cho ví dụ gán kết quả
Quên return	Chưa xác định đầu ra của hàm	Xác định đầu vào – đầu ra trước khi viết
Dùng biến bên ngoài tùy tiện	Chưa hiểu phạm vi biến	Ưu tiên tham số
Truy cập phần tử List rỗng	Không kiểm tra dữ liệu đầu vào	Kiểm tra len(values)
Hàm quá dài	Chưa biết phân rã nhiệm vụ	Tách theo công việc
Hàm làm quá nhiều nhiệm vụ	Chưa xác định trách nhiệm	Mỗi hàm tập trung một nhiệm vụ


13. Tám sản phẩm giảng dạy cần phát triển
STT	Tên sản phẩm	Nội dung
1	01_Theory.docx	Lý thuyết về hàm, tham số, return và tổ chức chương trình
2	02_Lecture_Examples.ipynb	5 ví dụ giảng viên VD6.1–VD6.5
3	03_Class_Exercises.docx	BT6.1–BT6.5, đầy đủ yêu cầu và kết quả
4	04_Homework.docx	HW6.1–HW6.3
5	05_Data_Standard.docx	Chuẩn dữ liệu, đơn vị, miền giá trị và quy tắc kiểm tra
6	06_Answer_Key.ipynb	Lời giải chi tiết và phân tích
7	07_Test_Cases.xlsx	Bộ kiểm thử T01–T19
8	08_Teaching_Guide.docx	Kế hoạch giảng dạy, hướng dẫn, lỗi và rubric

Yêu cầu đối với từng sản phẩm
01_Theory.docx

Không chỉ liệt kê cú pháp. Cần giải thích bằng ví dụ cụ thể, có so sánh chương trình trước và sau khi sử dụng hàm.

02_Lecture_Examples.ipynb

Mỗi ví dụ cần có:
- Mục tiêu.
- Bối cảnh kỹ thuật.
- Mã nguồn.
- Kết quả chạy.
- Phân tích.
- Câu hỏi kiểm tra.
03_Class_Exercises.docx

Mỗi bài tập cần có:
- Đề bài hoàn chỉnh.
- Dữ liệu đầu vào.
- Yêu cầu xử lý.
- Ràng buộc kỹ thuật.
- Kết quả mong đợi.
- Tiêu chí hoàn thành.
04_Homework.docx

Phải nêu rõ mục đích của từng bài và sản phẩm cần nộp.

05_Data_Standard.docx

Phải thống nhất với các buổi trước về:
- sensor_id.
- temperature_c.
- adc_value.
- Miền giá trị.
- Công thức chuyển ADC sang điện áp.
- Cách xử lý dữ liệu sai.
06_Answer_Key.ipynb

Không chỉ có mã nguồn đáp án. Cần có kết quả chạy, giải thích và kiểm thử.

07_Test_Cases.xlsx

Cần có các cột:
Test ID	Hàm	Input	Expected Result	Actual Result	Pass/Fail	Ghi chú

08_Teaching_Guide.docx

Phải có kế hoạch 1 tiết lý thuyết và 3 tiết thực hành, các điểm cần nhấn mạnh, lỗi dự kiến và rubric.

14. Đánh giá tính liên kết và tiến độ của Buổi 6
Đây là phần quan trọng để bảo đảm Buổi 6 không trở thành một buổi học cú pháp rời rạc.
Kiến thức cũ	Cách sử dụng trong Buổi 6	Kiến thức mới
Điều kiện	Kiểm tra ADC, nhiệt độ	Hàm trả về Boolean
Vòng lặp	Duyệt List trong hàm	Hàm nhận List
String	Phân tích bản ghi	Hàm kiểm tra bản ghi
List	Tính toán thống kê	Hàm xử lý dữ liệu tập hợp
Đọc/ghi tệp	Đóng gói công việc đọc/ghi	Hàm tổ chức chương trình
Công thức ADC	Tính điện áp	Hàm chuyển đổi dữ liệu

Điểm cần giữ là sinh viên không phải học lại các nội dung cũ. Các kiến thức này được sử dụng làm nền để tiếp thu kiến thức mới là hàm.
Đánh giá mức độ tải
Tôi cho rằng cấu trúc này phù hợp với 1 tiết lý thuyết và 3 tiết thực hành nếu giảng viên giới hạn nội dung ở các kiến thức bắt buộc.

Không nên yêu cầu sinh viên hoàn thành cả năm bài tập ở mức độ hoàn thiện như một dự án. Cần xác định:
- BT6.1: bắt buộc hoàn thành.
- BT6.2: bắt buộc hoàn thành.
- BT6.3: bắt buộc hoàn thành ở mức cơ bản.
- BT6.4: bài vận dụng, có thể hoàn thành phần chính tại lớp.
- BT6.5: bài mở rộng, ưu tiên sinh viên khá hoặc nhóm hoàn thành sớm.

15. Kết luận và định hướng cho Buổi 7
Buổi 6 cần được xem là một bước chuyển quan trọng trong học phần Python.

Trước Buổi 6, sinh viên chủ yếu tập trung vào việc viết câu lệnh để giải quyết một yêu cầu cụ thể. Sau Buổi 6, sinh viên phải biết phân chia chương trình thành các hàm nhỏ, có nhiệm vụ rõ ràng, có đầu vào và đầu ra xác định.

Tôi đề xuất lấy bài toán tái cấu trúc chương trình xử lý dữ liệu đo đã làm ở Buổi 5 làm trục xuyên suốt cho Buổi 6. Như vậy, sinh viên nhìn thấy trực tiếp giá trị của hàm thay vì học cú pháp một cách độc lập.

Về Buổi 7, bài tập cầu nối HW6.3 gợi mở một vấn đề mới: khi hệ thống có nhiều cảm biến, mỗi cảm biến có nhiều lần đo, việc tổ chức dữ liệu bằng các List riêng lẻ sẽ bắt đầu trở nên khó quản lý. Đây là cơ sở để chuyển sang nội dung cấu trúc dữ liệu có tổ chức hơn ở buổi tiếp theo, sau khi xác định chính xác thứ tự của bộ 9 Lab ban đầu.

Một điểm tôi muốn chốt trước khi chuyển sang Buổi 7: Buổi 6 không nên đưa thêm Dictionary hoặc Class. Nếu đưa vào, sinh viên sẽ phải đồng thời học cách tổ chức hàm và một cấu trúc dữ liệu mới, làm loãng mục tiêu chính. Cần để sinh viên thực sự hiểu hàm trước khi mở rộng cách tổ chức dữ liệu.