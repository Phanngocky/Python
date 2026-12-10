HỒ SƠ BIÊN SOẠN -- BUỔI 1
Python cơ bản và các đại lượng kỹ thuật
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành
Đối tượng: Sinh viên ngành Điện tử/Điện -- Điện tử
Ngữ cảnh xuyên suốt: Cảm biến, phép đo, ADC, điện áp và các đại
lượng điện.
1. THÔNG TIN VÀ ĐỊNH HƯỚNG BIÊN SOẠN
1.1. Mục tiêu
Sau buổi học, sinh viên có thể: 1. Nhận biết và sử dụng biến trong
Python. 2. Phân biệt các kiểu int, float, str, bool. 3. Nhập dữ
liệu bằng input() và hiển thị bằng print(). 4. Chuyển đổi dữ liệu
bằng int() và float(). 5. Sử dụng các phép toán số học cơ bản. 6.
Trình bày kết quả bằng f-string và định dạng số. 7. Viết chương trình
tuần tự để tính toán các đại lượng kỹ thuật đơn giản.
1.2. Kiến thức đầu vào
Không yêu cầu kiến thức Python trước đó. Sinh viên cần có kiến thức toán
học cơ bản, đại lượng điện và phép tính số học.
1.3. Giới hạn kiến thức
Được sử dụng: biến, kiểu dữ liệu cơ bản, input(), print(),
int(), float(), toán tử số học, f-string.

Không sử dụng trong yêu cầu bắt buộc: if, for, while, List,
Dictionary, hàm def, try-except, đọc/ghi tệp.

Mọi bài tập Buổi 1 phải là chương trình tuần tự. Không đưa vòng lặp vào
bài tính trung bình; nhập từng giá trị riêng. Bài tích hợp ba cảm biến
phải viết tường minh, không dùng List hoặc vòng lặp.
1.4. Định hướng sư phạm
Tiến trình nhận thức: - Nhập và hiển thị một đại lượng. - Thực hiện phép
tính trên dữ liệu nhập. - Chuyển đổi ADC thành điện áp. - Tính toán từ
nhiều phép đo được nhập riêng. - Trình bày kết quả theo dạng dễ đọc.

Mục tiêu không phải viết chương trình dài mà là hiểu mối liên hệ giữa dữ
liệu đầu vào, kiểu dữ liệu, phép tính và kết quả.
1.5. Phân bổ 45 phút lý thuyết
  Thời gian   Nội dung
  5 phút      Giới thiệu Python và tình huống kỹ thuật
10 phút     Biến, kiểu dữ liệu, phép gán
10 phút     input(), print(), chuyển kiểu
10 phút     Toán tử số học và biểu thức
5 phút      f-string, định dạng số
5 phút      Tổng kết, hướng dẫn thực hành
2. SẢN PHẨM 01 -- TÀI LIỆU LÝ THUYẾT
Tên file: 01_Theory.docx

Tài liệu cần có các nội dung sau:
2.1. Giới thiệu Python trong kỹ thuật
- Python là ngôn ngữ lập trình bậc cao, dễ đọc, phù hợp cho tính toán
  và xử lý dữ liệu.
- Liên hệ các ứng dụng: tính toán đại lượng điện, đọc dữ liệu cảm
  biến, xử lý chuỗi phép đo, phân tích dữ liệu.
- Giới thiệu cấu trúc chương trình tuần tự.
2.2. Biến và phép gán
- Khái niệm biến, tên biến, quy tắc đặt tên.
- Phép gán =.
- Phân biệt tên biến có ý nghĩa với tên biến khó hiểu.
- Ví dụ: temperature_c, adc_value, voltage_v.
2.3. Kiểu dữ liệu cơ bản
  Kiểu      Ý nghĩa       Ví dụ
  int     Số nguyên     2500
float   Số thực       3.3, 25.6
str     Chuỗi ký tự   "ST01"
bool    Đúng/sai      True, False

Giải thích cách xác định kiểu bằng type(); chỉ sử dụng để minh họa,
không mở rộng sang cấu trúc dữ liệu.
2.4. Nhập dữ liệu với input()
- Cú pháp input("Thông báo").
- Giá trị nhận từ input() là chuỗi.
- Muốn tính toán phải chuyển sang kiểu số phù hợp.
- Ví dụ nhập nhiệt độ, ADC, điện áp.
2.5. Chuyển đổi kiểu dữ liệu
- int() chuyển sang số nguyên.
- float() chuyển sang số thực.
- Minh họa chuyển đổi chuỗi số.
- Giải thích sự khác nhau giữa dữ liệu dạng "2500" và số 2500.
- Chưa dạy xử lý lỗi chuyển đổi; trường hợp nhập sai kiểu chỉ được
  nhận diện ở bài về nhà HW1.3.
2.6. Toán tử số học
  Toán tử   Ý nghĩa
  +       Cộng
-       Trừ
*       Nhân
/       Chia
//      Chia lấy phần nguyên
%       Chia lấy dư
**      Lũy thừa

Tập trung vào +, -, *, /; các toán tử còn lại giới thiệu ngắn.
2.7. Biểu thức và thứ tự thực hiện
- Biểu thức số học.
- Thứ tự ưu tiên phép toán.
- Sử dụng ngoặc để biểu thức rõ ràng.
- Ví dụ tính điện áp, dòng điện và giá trị trung bình.
2.8. Hiển thị dữ liệu bằng print()
- In chuỗi, số và nhiều giá trị.
- Kết hợp nội dung và kết quả.
- Sử dụng thông báo rõ nghĩa, kèm đơn vị.
2.9. Định dạng kết quả bằng f-string
- Cú pháp f"...".
- Chèn biến bằng {variable}.
- Định dạng số thực: {value:.2f}, {value:.3f}.
- Trình bày kết quả đo kèm đơn vị.
2.10. Quy trình xây dựng chương trình tuần tự
1. Xác định dữ liệu đầu vào.
2. Xác định kiểu dữ liệu.
3. Xác định công thức.
4. Viết các phép tính.
5. Hiển thị kết quả.
6. Đối chiếu kết quả với phép tính dự kiến.
2.11. Lỗi thường gặp
- Quên chuyển kiểu sau input().
- Dùng chuỗi trong phép tính số học.
- Đặt tên biến không rõ nghĩa.
- Nhầm = với phép so sánh (chỉ nhắc nhận diện, chưa dạy điều kiện).
- Thiếu đơn vị.
- Định dạng số không phù hợp.
- Dùng công thức sai hoặc nhầm thứ tự phép tính.
3. SẢN PHẨM 02 -- VÍ DỤ MINH HỌA CHO GIẢNG VIÊN
Tên file: 02_Lecture_Examples.ipynb

Mỗi ví dụ phải có: mã ví dụ, tên, mục đích, bối cảnh, dữ liệu đầu vào,
yêu cầu, mã nguồn đầy đủ, kết quả chạy, phân tích và câu hỏi kiểm tra.
VD1.1 -- Nhập và hiển thị thông tin cảm biến
Mục đích: Làm quen với biến, kiểu chuỗi/số, input() và print().

Bối cảnh: Nhập mã cảm biến và giá trị nhiệt độ đo được.

Đầu vào: Mã cảm biến, nhiệt độ.

Mã tham khảo:
sensor_id = input("Enter sensor ID: ")
temperature_c = float(input("Enter temperature (C): "))

print("Sensor:", sensor_id)
print(f"Temperature: {temperature_c:.2f} C")
Phân tích: sensor_id là chuỗi; nhiệt độ được chuyển thành float;
kết quả được định dạng hai chữ số thập phân.

Câu hỏi: Vì sao không cần chuyển sensor_id sang số?
VD1.2 -- Chuyển đổi giá trị ADC thành điện áp
Mục đích: Kết hợp nhập số nguyên, phép toán và định dạng số.

Thông số: ADC 12 bit, (V_{ref}=3.3,V).

\(V=`\frac{ADC}{4095}`{=tex}`\times3.3`{=tex}\)

Mã tham khảo:
adc_value = int(input("Enter ADC value: "))
v_ref = 3.3

voltage_v = adc_value / 4095 * v_ref

print(f"ADC value: {adc_value}")
print(f"Voltage: {voltage_v:.3f} V")
Lưu ý: Mô hình lý tưởng, chưa xét sai số ADC, sai số điện áp tham
chiếu và mạch đầu vào. Ở ví dụ này chưa yêu cầu kiểm tra miền ADC.

Câu hỏi: Vì sao mẫu số là 4095 thay vì 4096?
VD1.3 -- Tính dòng điện theo định luật Ohm
Mục đích: Vận dụng phép chia và biểu thức kỹ thuật.

Bối cảnh: Biết điện áp trên điện trở và giá trị điện trở, tính dòng
điện.

\(I=`\frac{V}{R}`{=tex}\)

Mã tham khảo:
voltage_v = float(input("Enter voltage (V): "))
resistance_ohm = float(input("Enter resistance (ohm): "))

current_a = voltage_v / resistance_ohm

print(f"Current: {current_a:.4f} A")
print(f"Current: {current_a * 1000:.2f} mA")
Giả định: Điện trở (R>0). Không yêu cầu xử lý chia cho 0 ở Buổi 1.

Câu hỏi: Vì sao có thể hiển thị dòng điện theo A hoặc mA?
VD1.4 -- Tính trung bình năm phép đo
Mục đích: Tính toán nhiều dữ liệu mà chưa sử dụng vòng lặp hoặc
List.

Dữ liệu: Năm giá trị đo được nhập riêng.

Mã tham khảo:
m1 = float(input("Measurement 1: "))
m2 = float(input("Measurement 2: "))
m3 = float(input("Measurement 3: "))
m4 = float(input("Measurement 4: "))
m5 = float(input("Measurement 5: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print(f"Total: {total:.2f}")
print(f"Average: {average:.2f}")
Phân tích: Chương trình tính tổng và trung bình bằng các biến tường
minh. Vòng lặp sẽ được học ở Buổi 2.
VD1.5 -- Hiển thị bảng thông tin ba cảm biến
Mục đích: Tích hợp nhập, lưu biến và trình bày dữ liệu.

Yêu cầu: Nhập mã cảm biến và giá trị đo của ba cảm biến; hiển thị
thành bảng đơn giản.

Giới hạn: Viết tường minh từng cảm biến; không dùng List, Dictionary
hoặc vòng lặp.

Mã tham khảo:
id1 = input("Sensor 1 ID: ")
t1 = float(input("Sensor 1 temperature (C): "))

id2 = input("Sensor 2 ID: ")
t2 = float(input("Sensor 2 temperature (C): "))

id3 = input("Sensor 3 ID: ")
t3 = float(input("Sensor 3 temperature (C): "))

print("SENSOR MEASUREMENT")
print("------------------------------")
print(f"{id1}: {t1:.2f} C")
print(f"{id2}: {t2:.2f} C")
print(f"{id3}: {t3:.2f} C")
Câu hỏi: Khi số cảm biến tăng lên 20, cách viết tường minh có còn
thuận tiện không? Đây là câu hỏi gợi mở cho vòng lặp và List ở các buổi
sau.
4. SẢN PHẨM 03 -- BÀI TẬP THỰC HÀNH TRÊN LỚP
Tên file: 03_Class_Exercises.docx

Mỗi bài phải có mục tiêu, bối cảnh, đầu vào, yêu cầu, đầu ra, kiến thức
sử dụng, mức độ, tiêu chí đánh giá và hướng dẫn thư ký.
BT1.1 -- Nhập và hiển thị thông tin phép đo
- Mục tiêu: Dùng biến, kiểu dữ liệu, input(), print().
- Bối cảnh: Nhập mã cảm biến và nhiệt độ.
- Đầu vào: sensor_id, temperature_c.
- Yêu cầu: Nhập dữ liệu; hiển thị mã, nhiệt độ và đơn vị.
- Đầu ra: Thông tin cảm biến rõ ràng.
- Kiến thức: str, float, f-string.
- Tiêu chí: Đúng kiểu, đúng nội dung, định dạng hợp lý.
- Giới hạn: Không điều kiện, vòng lặp, List hoặc hàm.
BT1.2 -- Chuyển đổi ADC thành điện áp
- Mục tiêu: Dùng số nguyên, số thực và công thức.
- Bối cảnh: ADC 12 bit, Vref 3.3 V.
- Đầu vào: Một giá trị ADC.
- Yêu cầu: Nhập ADC; tính (V=ADC/4095`\times3.3`{=tex}); hiển thị
  ADC và điện áp đến ba chữ số thập phân.
- Dữ liệu thử: ADC = 0, 1000, 2500, 4095.
- Kết quả tham chiếu: 0 → 0.000 V; 1000 → khoảng 0.806 V; 2500 →
  khoảng 2.015 V; 4095 → 3.300 V.
- Giới hạn: Chưa yêu cầu kiểm tra miền ADC.
BT1.3 -- Tính dòng điện theo định luật Ohm
- Mục tiêu: Xây dựng biểu thức từ đại lượng kỹ thuật.
- Đầu vào: Điện áp V và điện trở R.
- Yêu cầu: Tính (I=V/R); hiển thị A và mA.
- Giả định: (R>0), không yêu cầu xử lý chia cho 0.
- Tiêu chí: Công thức, phép đổi đơn vị và định dạng đúng.
BT1.4 -- Tính tổng và trung bình năm phép đo
- Mục tiêu: Tính toán nhiều giá trị nhập riêng.
- Đầu vào: Năm phép đo nhiệt độ.
- Yêu cầu: Nhập từng giá trị; tính tổng, trung bình và hiển thị.
- Giới hạn: Không dùng vòng lặp, List hoặc hàm.
- Tiêu chí: Nhập đủ năm giá trị; tính đúng; hiển thị đơn vị.
BT1.5 -- Tổng hợp thông tin ba cảm biến
- Mục tiêu: Tích hợp biến, nhập/xuất và tính toán.
- Đầu vào: Mã và nhiệt độ của ba cảm biến.
- Yêu cầu: Nhập dữ liệu ba cảm biến; tính nhiệt độ trung bình;
  hiển thị từng cảm biến và giá trị trung bình.
- Giới hạn: Viết tường minh ba cảm biến; không dùng List/vòng lặp.
- Tiêu chí: Đủ dữ liệu, tính đúng, trình bày dễ đọc.
5. SẢN PHẨM 04 -- BÀI TẬP VỀ NHÀ
Tên file: 04_Homework.docx

Bài tập về nhà gồm ba mục tiêu: củng cố, vận dụng và nhận diện vấn đề
chuẩn bị buổi sau.
HW1.1 -- Tính điện áp từ năm giá trị ADC
- Nhập riêng năm giá trị ADC.
- Tính điện áp tương ứng cho từng giá trị theo công thức ADC 12 bit,
  Vref 3.3 V.
- Tính điện áp trung bình.
- Hiển thị các giá trị đến ba chữ số thập phân.
- Không dùng vòng lặp hoặc List.
- Phải nêu rõ có đúng 5 mẫu ADC.
HW1.2 -- Phân tích chuỗi nhiệt độ
Dữ liệu: 23.8, 24.2, 24.5, 25.1, 24.9 °C.

Yêu cầu: 1. Tính tổng. 2. Tính trung bình. 3. Tính độ chênh lệch
giữa mẫu cuối và mẫu đầu. 4. Hiển thị kết quả.

Kết quả tham chiếu: - Tổng = 122.5 °C. - Trung bình = 24.5 °C. -
(t_5-t_1=1.1,°C).

Giới hạn: Nhập từng giá trị riêng, không dùng List/vòng lặp.
HW1.3 -- Nhận diện dữ liệu nhập không phù hợp
Phân tích các giá trị: 2500, abc, -10, 5000, 2500.5.

Yêu cầu: - Phân biệt giá trị có thể chuyển thành số nguyên và không thể
chuyển thành số nguyên. - Nhận diện giá trị ngoài miền ADC 0--4095. -
Phân biệt lỗi kiểu dữ liệu và lỗi miền giá trị. - Đề xuất cách kiểm tra
trước khi tính toán.

Không yêu cầu viết chương trình kiểm tra lỗi. Đây là bài nhận diện
và mô tả, chuẩn bị cho if và try-except ở Buổi 2.
6. SẢN PHẨM 05 -- QUY ĐỊNH DỮ LIỆU
Tên file: 05_Data_Standard.docx
6.1. Thông số ADC
  Thông số                                       Giá trị
  Độ phân giải                                    12 bit
Giá trị ADC nhỏ nhất                                 0
Giá trị ADC lớn nhất                              4095
Điện áp tham chiếu                               3.3 V
Công thức                (V=ADC/4095`\times3.3`{=tex})
6.2. Nguồn gốc và giả định
- Dữ liệu dùng trong bài là dữ liệu giả lập phục vụ giảng dạy, trừ khi
  đề bài nêu rõ đo thực tế.
- Công thức ADC là mô hình lý tưởng.
- Điện áp tính từ ADC là giá trị suy ra, không phải phép đo độc lập.
- Chưa xét sai số lượng tử, sai số Vref, nhiễu và sai số mạch đầu vào.
6.3. Quy định đơn vị và kiểu
  Đại lượng     Kiểu      Đơn vị
  Mã cảm biến   str     Không có
ADC           int     Count
Điện áp       float   V
Dòng điện     float   A hoặc mA
Nhiệt độ      float   °C
6.4. Quy định chất lượng dữ liệu
Ở Buổi 1 sinh viên chưa viết chương trình kiểm tra dữ liệu. Tuy nhiên,
cần nhận diện: - Sai kiểu: ví dụ abc không chuyển được thành số. - Sai
miền: ví dụ ADC -10 hoặc 5000 nằm ngoài miền 0--4095. - Dữ liệu số thực
như 2500.5 không phải số nguyên ADC theo giả định bài.
7. SẢN PHẨM 06 -- ĐÁP ÁN VÀ MÃ NGUỒN
Tên file: 06_Answer_Key.ipynb

Yêu cầu: - Có đáp án cho VD1.1--VD1.5, BT1.1--BT1.5 và HW1.1--HW1.3. -
Mỗi đáp án có mã nguồn chạy được, dữ liệu thử, kết quả và giải thích. -
Không sử dụng cú pháp chưa học. - Các phép tính phải được kiểm tra độc
lập. - Không dùng vòng lặp/List để rút gọn những bài yêu cầu nhập tường
minh.

Mã tham khảo BT1.2:
adc_value = int(input("Enter ADC value: "))
voltage_v = adc_value / 4095 * 3.3
print(f"ADC: {adc_value}")
print(f"Voltage: {voltage_v:.3f} V")
Mã tham khảo BT1.3:
voltage_v = float(input("Enter voltage (V): "))
resistance_ohm = float(input("Enter resistance (ohm): "))
current_a = voltage_v / resistance_ohm
print(f"Current: {current_a:.4f} A")
print(f"Current: {current_a * 1000:.2f} mA")
Giả định điện trở lớn hơn 0.

Mã tham khảo BT1.4:
m1 = float(input("Measurement 1: "))
m2 = float(input("Measurement 2: "))
m3 = float(input("Measurement 3: "))
m4 = float(input("Measurement 4: "))
m5 = float(input("Measurement 5: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print(f"Total: {total:.2f}")
print(f"Average: {average:.2f}")
Kiểm tra đáp án HW1.2: - Tổng: 122.5. - Trung bình: 24.5. - Chênh
lệch mẫu cuối -- mẫu đầu: 1.1 °C.
8. SẢN PHẨM 07 -- BẢNG KIỂM THỬ
Tên file: 07_Test_Cases.xlsx

Các cột bắt buộc: - Test ID. - Mã bài. - Mục tiêu kiểm thử. - Dữ liệu
đầu vào. - Kết quả mong đợi. - Kết quả thực tế. - PASS/FAIL. - Ghi chú.

Các trường hợp cần kiểm tra: 1. ADC = 0. 2. ADC = 1000. 3. ADC = 2500.
4. ADC = 4095. 5. Nhiệt độ có phần thập phân. 6. Dòng điện với điện áp
và điện trở dương. 7. Năm phép đo có tổng và trung bình xác định. 8.
Chuỗi đầu vào không chuyển được thành số. 9. ADC âm hoặc vượt 4095 được
nhận diện là ngoài miền (ở mức phân tích, không yêu cầu chương trình
Buổi 1 xử lý).

Mọi kết quả tham chiếu phải được tính lại và đối chiếu với mã nguồn.
9. SẢN PHẨM 08 -- HƯỚNG DẪN GIẢNG DẠY
Tên file: 08_Teaching_Guide.docx
9.1. Tổ chức lý thuyết
- Dẫn nhập bằng tình huống nhập dữ liệu cảm biến.
- Giải thích biến và kiểu dữ liệu.
- Minh họa nhập và chuyển đổi kiểu.
- Dẫn dắt từ công thức kỹ thuật sang biểu thức Python.
- Kết thúc bằng f-string và định dạng kết quả.
9.2. Tổ chức thực hành
Gợi ý phân bổ 150 phút: | Thời gian | Nội dung | |---|---| | 15
phút | Làm quen môi trường, BT1.1 | | 25 phút | BT1.2 | | 25 phút
| BT1.3 | | 35 phút | BT1.4 | | 35 phút | BT1.5 | | 15 phút |
Kiểm tra, sửa lỗi, tổng kết |
9.3. Câu hỏi kiểm tra nhanh
1. input() trả về kiểu dữ liệu gì?
2. Vì sao cần float() khi nhập nhiệt độ?
3. Khác nhau giữa int và float?
4. Công thức chuyển ADC 12 bit thành điện áp?
5. Vì sao kết quả điện áp được định dạng ba chữ số thập phân?
6. Vì sao ở Buổi 1 chưa dùng vòng lặp để tính trung bình?
9.4. Checklist nghiệm thu Buổi 1
- [ ] Đúng phạm vi kiến thức Buổi 1.
- [ ] Không đưa if, vòng lặp, List, hàm hoặc file I/O vào bài bắt
  buộc.
- [ ] Có đủ 5 ví dụ minh họa.
- [ ] Có đủ 5 bài tập trên lớp.
- [ ] Có đủ 3 bài tập về nhà.
- [ ] Công thức ADC và thông số được thống nhất.
- [ ] Đáp án chạy đúng.
- [ ] Kết quả tham chiếu chính xác.
- [ ] Có bộ kiểm thử.
- [ ] Có hướng dẫn tổ chức 1 tiết lý thuyết + 3 tiết thực hành.
10. DANH MỤC FILE BÀN GIAO BUỔI 1
1. 01_Theory.docx
2. 02_Lecture_Examples.ipynb
3. 03_Class_Exercises.docx
4. 04_Homework.docx
5. 05_Data_Standard.docx
6. 06_Answer_Key.ipynb
7. 07_Test_Cases.xlsx
8. 08_Teaching_Guide.docx
Nguyên tắc: Thư ký không tự ý cắt ngắn yêu cầu, thay đổi dữ liệu, bỏ
đáp án hoặc bỏ kiểm thử. Nếu phát hiện vấn đề chuyên môn, phải ghi chú
và trình giảng viên duyệt.