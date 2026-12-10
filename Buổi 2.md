HỒ SƠ BIÊN SOẠN -- BUỔI 2
Cấu trúc điều khiển và kiểm tra dữ liệu trong Python
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành
Đối tượng: Sinh viên ngành Điện tử/Điện -- Điện tử
Ngữ cảnh xuyên suốt: Dữ liệu cảm biến, nhiệt độ, điện áp, ADC và
chuỗi phép đo.
1. THÔNG TIN VÀ ĐỊNH HƯỚNG BIÊN SOẠN
1.1. Mục tiêu
Sau buổi học, sinh viên có thể: 1. Hiểu vai trò của cấu trúc điều khiển.
2. Sử dụng if, elif, else. 3. Sử dụng toán tử so sánh và and,
or, not. 4. Sử dụng for với range() để lặp số lần xác định. 5.
Sử dụng while để lặp theo điều kiện. 6. Sử dụng biến đếm và biến tích
lũy. 7. Sử dụng break để kết thúc vòng lặp. 8. Nhận biết continue để
bỏ qua một lượt xử lý. 9. Sử dụng try-except cơ bản để xử lý
ValueError. 10. Kiểm tra dữ liệu trước khi thống kê.
1.2. Kiến thức đầu vào
Sinh viên đã học biến, kiểu dữ liệu, input(), print(), chuyển đổi
int()/`float()`, phép toán và f-string ở Buổi 1.
1.3. Giới hạn kiến thức
  Nội dung                            Trạng thái
  Biến, kiểu dữ liệu, nhập/xuất       Ôn tập
Toán tử so sánh                     Dạy mới
if, elif, else                Dạy mới
and, or, not                  Dạy mới
for, range()                    Dạy mới
Biến đếm, tích lũy                  Dạy mới
while                             Dạy mới
break, continue                 Giới thiệu và vận dụng cơ bản
try-except, ValueError          Giới thiệu cơ bản
List, Dictionary, def, file I/O   Chưa học, không yêu cầu

Không sử dụng List, Dictionary, hàm do người dùng định nghĩa hoặc
đọc/ghi tệp trong đáp án bắt buộc. Không yêu cầu split().
1.4. Định hướng sư phạm
Tiến trình: 1. Phân loại một giá trị đo. 2. Kiểm tra miền kỹ thuật. 3.
Xử lý số lượng phép đo xác định. 4. Xử lý số lượng phép đo chưa biết
trước. 5. Kết hợp kiểm tra kiểu, miền và thống kê.

Buổi 2 chuyển chương trình từ chuỗi lệnh tuần tự sang chương trình có
khả năng ra quyết định và lặp lại quy trình xử lý.
1.5. Phân bổ 45 phút lý thuyết
  Thời gian   Nội dung
  5 phút      Ôn tập, dẫn nhập
10 phút     So sánh, logic, if
10 phút     for, range, biến đếm/tích lũy
10 phút     while, điều kiện dừng, break
5 phút      try-except với ValueError
5 phút      Tổng kết, hướng dẫn thực hành

Trọng tâm là điều kiện, vòng lặp, biến đếm/tích lũy và kiểm tra dữ liệu.
Không giảng sâu các biến thể break, continue, ngoại lệ.
2. SẢN PHẨM 01 -- TÀI LIỆU LÝ THUYẾT
Tên file: 01_Theory.docx
2.1. Giới thiệu cấu trúc điều khiển
Giải thích chương trình tuần tự ở Buổi 1 và nhu cầu ra quyết định/lặp
lại khi xử lý dữ liệu cảm biến.
2.2. Toán tử so sánh
  Toán tử   Ý nghĩa             Ví dụ
  ==      Bằng                adc == 4095
!=      Khác                adc != 0
>       Lớn hơn             temperature > 30
<       Nhỏ hơn             temperature < 20
>=      Lớn hơn hoặc bằng   adc >= 0
<=      Nhỏ hơn hoặc bằng   adc <= 4095

Giải thích kết quả so sánh là True hoặc False; phân biệt = và
==.
2.3. Toán tử logic
- and: cả hai điều kiện đúng.
- or: ít nhất một điều kiện đúng.
- not: phủ định điều kiện.
Ví dụ:
adc_value = 2500
if adc_value >= 0 and adc_value <= 4095:
    print("Valid ADC")
Có thể giới thiệu cách viết 0 <= adc_value <= 4095 sau khi đã giải
thích dạng đầy đủ.
2.4. Cấu trúc if
if condition:
    statement
Giải thích điều kiện, khối lệnh, thụt lề và trường hợp điều kiện sai.
2.5. Cấu trúc if-elif-else
if condition_1:
    statement_1
elif condition_2:
    statement_2
else:
    statement_3
Ví dụ phân loại nhiệt độ:
temperature = 32.5

if temperature < 20:
    status = "LOW"
elif temperature <= 30:
    status = "NORMAL"
elif temperature <= 40:
    status = "WARNING"
else:
    status = "HIGH"

print(status)
Quy ước: | Khoảng | Phân loại | |---|---| | T < 20 | LOW | |
20 <= T <= 30 | NORMAL | | 30 < T <= 40 | WARNING | | T > 40
| HIGH |

Phải giải thích thứ tự kiểm tra, nhánh đầu tiên đúng và các giá trị
biên.
2.6. Vòng lặp for
Giải thích dùng khi biết trước số lần lặp.
for i in range(5):
    print("Measurement", i + 1)
Không đưa List vào ví dụ bắt buộc.
2.7. Hàm range()
- range(stop).
- range(start, stop).
- Giá trị kết thúc không thuộc dãy.
- range(5) tạo 0,1,2,3,4.
- range(1,6) tạo 1,2,3,4,5.
2.8. Biến đếm và biến tích lũy
Biến đếm:
count = 0
for i in range(5):
    count = count + 1
print(count)
Biến tích lũy:
total = 0
for i in range(5):
    value = float(input("Enter value: "))
    total = total + value

average = total / 5
print(f"Average: {average:.2f}")
Nhấn mạnh khởi tạo trước vòng lặp, cập nhật trong vòng lặp và sử dụng
sau vòng lặp.
2.9. Vòng lặp while
count = 1
while count <= 5:
    print(count)
    count = count + 1
Giải thích điều kiện tiếp tục và nguy cơ vòng lặp vô hạn nếu không cập
nhật điều kiện.

So sánh: - for: số lần lặp xác định. - while: lặp đến khi điều kiện
không còn đúng.
2.10. break và continue
break kết thúc vòng lặp:
while True:
    value = int(input("Enter value (-1 to stop): "))
    if value == -1:
        break
    print(value)
continue bỏ qua phần còn lại của lượt hiện tại:
for i in range(5):
    if i == 2:
        continue
    print(i)
Chỉ giới thiệu ngắn, không yêu cầu phối hợp nhiều lệnh phức tạp.
2.11. try-except cơ bản
try:
    adc_value = int(input("Enter ADC: "))
    print(adc_value)
except ValueError:
    print("Invalid input. Please enter an integer.")
Giải thích lỗi chuyển đổi kiểu và cách chương trình tiếp tục xử lý.
Không dạy ngoại lệ nâng cao.
2.12. Quy trình kiểm tra dữ liệu
  Loại vấn đề   Ví dụ    Ý nghĩa
  Sai kiểu      abc    Không chuyển được thành số nguyên
Sai miền      5000   Là số nhưng vượt miền ADC
Sentinel      -1     Tín hiệu kết thúc theo quy ước

Với bài dùng -1 làm sentinel, phải kiểm tra sentinel trước miền và trước
cập nhật tổng/đếm.
2.13. Lỗi thường gặp
- Dùng = thay cho ==.
- Thiếu dấu :.
- Thụt lề sai.
- Đặt biến tích lũy bên trong vòng lặp.
- Không cập nhật biến điều khiển while.
- Kiểm tra miền trước sentinel.
- Cộng dữ liệu không hợp lệ.
- Chia cho 0 khi không có mẫu hợp lệ.
- Dùng continue sai vị trí.
- Không phân biệt lỗi kiểu và lỗi miền.
3. SẢN PHẨM 02 -- VÍ DỤ MINH HỌA CHO GIẢNG VIÊN
Tên file: 02_Lecture_Examples.ipynb

Mỗi ví dụ phải có mục đích, bối cảnh, đầu vào, yêu cầu, mã nguồn, kết
quả, phân tích và câu hỏi.
VD2.1 -- Phân loại nhiệt độ cảm biến
Đầu vào: temperature = 32.5.
temperature = 32.5

if temperature < 20:
    status = "LOW"
elif temperature <= 30:
    status = "NORMAL"
elif temperature <= 40:
    status = "WARNING"
else:
    status = "HIGH"

print(f"Temperature: {temperature:.2f} C")
print(f"Status: {status}")
Kết quả: WARNING.

Phân tích thứ tự điều kiện và các biên 20, 30, 40 °C.
VD2.2 -- Kiểm tra miền giá trị ADC
Quy ước: ADC 12 bit, miền 0--4095.
adc_value = int(input("Enter ADC value: "))

if adc_value >= 0 and adc_value <= 4095:
    print("Valid ADC value")
else:
    print("Invalid ADC value")

print(f"ADC: {adc_value}")
Dữ liệu minh họa 4200 cho kết quả không hợp lệ. Nêu rõ chương trình này
chưa xử lý lỗi nhập chữ; đó là nội dung VD2.5.
VD2.3 -- Tính trung bình và đếm mẫu nhiệt độ
Dữ liệu: 24.5, 25.0, 31.2, 28.5, 35.0.
n = int(input("Enter number of measurements: "))

total = 0
count_high = 0

for i in range(n):
    temperature = float(input(f"Temperature {i + 1}: "))
    total = total + temperature

    if temperature > 30:
        count_high = count_high + 1

average = total / n

print(f"Average temperature: {average:.2f} C")
print(f"Number of samples above 30 C: {count_high}")
Giả định: N là số nguyên dương.
Kết quả: Trung bình 28.84 °C; có 2 mẫu lớn hơn 30 °C.
VD2.4 -- Nhập ADC đến khi có tín hiệu kết thúc
total = 0
count = 0

while True:
    adc_value = int(input("Enter ADC (-1 to stop): "))

    if adc_value == -1:
        break

    if adc_value >= 0 and adc_value <= 4095:
        total = total + adc_value
        count = count + 1
    else:
        print("Invalid ADC range")

if count > 0:
    average = total / count
    print(f"Valid samples: {count}")
    print(f"Average ADC: {average:.2f}")
else:
    print("No valid measurements")
Dữ liệu: 1000, 2000, 5000, 3000, -1.
Kết quả: 3 mẫu hợp lệ; trung bình 2000.00.
Phải kiểm tra sentinel trước miền.
VD2.5 -- Thống kê ADC hợp lệ và xử lý lỗi nhập
total = 0
count = 0
count_high = 0

while True:
    try:
        adc_value = int(input("Enter ADC (-1 to stop): "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        continue

    if adc_value == -1:
        break

    if adc_value < 0 or adc_value > 4095:
        print("ADC value is out of range.")
        continue

    total = total + adc_value
    count = count + 1

    if adc_value > 3000:
        count_high = count_high + 1

if count > 0:
    average = total / count
    print(f"Valid samples: {count}")
    print(f"Average ADC: {average:.2f}")
    print(f"Samples above 3000: {count_high}")
else:
    print("No valid measurements")
Dữ liệu: 1000, abc, 2000, 5000, 3500, 3000, -1.
Kết quả: 4 mẫu hợp lệ; trung bình 2375.00; 1 mẫu lớn hơn 3000.

Phân tích riêng: - abc: lỗi chuyển đổi. - 5000: lỗi miền. - -1:
sentinel. - 3000: hợp lệ nhưng không lớn hơn 3000.
4. SẢN PHẨM 03 -- BÀI TẬP THỰC HÀNH TRÊN LỚP
Tên file: 03_Class_Exercises.docx
BT2.1 -- Phân loại nhiệt độ cảm biến
Mục tiêu: if-elif-else, so sánh và xử lý biên.
Đầu vào: Một nhiệt độ kiểu float.
Quy ước: - T < 20: LOW. - 20 <= T <= 30: NORMAL. -
30 < T <= 40: WARNING. - T > 40: HIGH.

Yêu cầu: Nhập nhiệt độ; phân loại; hiển thị nhiệt độ đến hai chữ số
thập phân và trạng thái.

Dữ liệu thử: | T | Kết quả | |---:|---| | 19.9 | LOW | |
20.0 | NORMAL | | 25.0 | NORMAL | | 30.0 | NORMAL | | 30.1 |
WARNING | | 40.0 | WARNING | | 40.1 | HIGH |

Không thêm vòng lặp hoặc try-except.
BT2.2 -- Kiểm tra giá trị ADC
Mục tiêu: Toán tử so sánh, and, kiểm tra miền.
Quy ước: ADC 12 bit, 0--4095.
Yêu cầu: Nhập ADC; kiểm tra miền; nếu hợp lệ tính
(V=ADC/4095`\times3.3`{=tex}); nếu không hợp lệ không tính điện áp.

Kết quả tham chiếu: | ADC | Kết quả | |---:|---| | 0 | 0.000
V | | 1000 | 0.806 V | | 2500 | 2.015 V | | 4095 | 3.300 V |
| -1, 4096, 5000 | Không hợp lệ |

Chưa yêu cầu bắt lỗi nhập chữ.
BT2.3 -- Thống kê N phép đo nhiệt độ
Mục tiêu: for, range(), biến đếm và tích lũy.
Giả định: N là số nguyên dương.
Dữ liệu: 24.5, 25.0, 31.2, 28.5, 35.0.
Yêu cầu: Nhập N; nhập N mẫu; tính tổng, trung bình và đếm số mẫu lớn
hơn 30 °C.

Kết quả: Tổng 144.2; trung bình 28.84 °C; 2 mẫu lớn hơn 30 °C.

Không dùng List; không yêu cầu min/max.
BT2.4 -- Nhập ADC đến khi kết thúc
Mục tiêu: while, sentinel, break, kiểm tra miền.
Quy ước: ADC hợp lệ 0--4095; -1 là sentinel; giá trị ngoài miền bị
bỏ qua.
Yêu cầu: Nhập liên tục; kiểm tra -1 trước miền; chỉ cập nhật
tổng/đếm với mẫu hợp lệ; tính trung bình nếu có mẫu.

Dữ liệu: 1000, 2000, 5000, 3000, -1.
Kết quả: 3 mẫu hợp lệ; tổng 6000; trung bình 2000.00.
BT2.5 -- Thống kê ADC hợp lệ và xử lý dữ liệu nhập sai
Mục tiêu: Tích hợp while, try-except, ValueError, continue,
break, kiểm tra miền và thống kê.

Quy ước: - ADC hợp lệ: 0--4095. - -1: kết thúc. - Sai chuyển đổi:
báo lỗi và nhập lại. - Ngoài miền: bỏ qua. - Đếm mẫu hợp lệ lớn hơn
3000.

Dữ liệu: 1000, abc, 2000, 5000, 3500, 3000, -1.

Kết quả: 4 mẫu hợp lệ; tổng 9500; trung bình 2375.00; 1 mẫu lớn hơn
3000.

Luồng bắt buộc: nhập → thử chuyển kiểu → nếu lỗi thì thông báo và
tiếp tục → kiểm tra sentinel → kiểm tra miền → cập nhật tổng/đếm → lặp
lại.
4.2. Phân bổ 150 phút thực hành
  Thời gian   Nội dung
  15 phút     Ôn tập, BT2.1
25 phút     BT2.2
35 phút     BT2.3
30 phút     BT2.4
35 phút     BT2.5
10 phút     Kiểm tra và tổng kết

BT2.5 có thể được hướng dẫn từng bước; không cắt bỏ phần phân tích luồng
xử lý để chạy theo tiến độ.
5. SẢN PHẨM 04 -- BÀI TẬP VỀ NHÀ
Tên file: 04_Homework.docx
HW2.1 -- Thống kê điện áp từ nhiều phép đo
Bối cảnh: Nhập điện áp liên tục đến khi nhập -1.
Miền hợp lệ: 0--3.3 V.
Yêu cầu: Tính số mẫu hợp lệ, tổng, trung bình và số mẫu lớn hơn 2.5
V.

Dữ liệu: 0.5, 1.2, 2.8, 3.0, 3.5, -0.2, 2.0, -1.

Kết quả: - Số mẫu hợp lệ: 5. - Tổng: 9.5 V. - Trung bình: 1.90 V. -
Số mẫu lớn hơn 2.5 V: 2.

Sentinel phải được kiểm tra trước miền; -1 không phải mẫu đo.
HW2.2 -- Phân loại và thống kê 10 phép đo nhiệt độ
Dữ liệu: 24.5, 25.0, 31.2, 28.5, 35.0, 29.0, 32.5, 26.0, 38.0, 27.5.

Quy ước riêng của bài: - T < 20: LOW. - 20 <= T <= 30: NORMAL. -
T > 30: HIGH.

Yêu cầu: Dùng for xử lý 10 mẫu; phân loại từng mẫu; đếm ba nhóm;
tính trung bình.

Kết quả: LOW = 0; NORMAL = 6; HIGH = 4; trung bình = 29.72 °C.

Không dùng List. Đây là quy ước ba nhóm riêng của bài, không thay thế
quy tắc bốn mức BT2.1.
HW2.3 -- Nhận diện và phân tích lỗi trong bản ghi cảm biến
Bản ghi có cấu trúc sensor_id,temperature,adc, ví dụ ST01,25.6,2500.

  Bản ghi            Vấn đề
  ST01,25.6,2500   Đủ trường, dữ liệu số phù hợp
ST02,27.1        Thiếu trường ADC
ST03,abc,2500    Nhiệt độ không phải số
ST04,25.0,5000   ADC vượt miền
ST05,,2500       Trường nhiệt độ rỗng
ST06,24.5,2500   Hợp lệ

Yêu cầu: Xác định số trường; nhận diện thiếu trường, trường rỗng,
sai kiểu và sai miền; đề xuất trình tự kiểm tra.

Giới hạn: Chỉ phân tích, lập bảng hoặc mô tả/mã giả. Không yêu cầu
split() hoặc List. Đây là cầu nối sang Buổi 3.
6. SẢN PHẨM 05 -- QUY ĐỊNH DỮ LIỆU
Tên file: 05_Data_Standard.docx
6.1. Thông số kỹ thuật dùng chung
  Thông số                            Giá trị
  ADC                                  12 bit
Miền ADC                            0--4095
Vref                                  3.3 V
Công thức     (V=ADC/4095`\times3.3`{=tex})

Mô hình lý tưởng, chưa xét sai số lượng tử, sai số Vref và mạch đầu vào.
voltage_v tính từ ADC là giá trị suy ra.
6.2. Sentinel
Trong BT2.4, BT2.5 và HW2.1, -1 là tín hiệu kết thúc theo quy ước: -
Không phải mẫu đo. - Không cộng vào tổng. - Không tăng biến đếm. - Phải
kiểm tra trước miền và trước cập nhật thống kê. Không mặc định -1 là
sentinel ở mọi bài; chỉ dùng khi đề quy định.
6.3. Phân biệt lỗi
  Trường hợp   Ví dụ    Xử lý
  Sai kiểu     abc    Bắt ValueError
Sai miền     5000   Thông báo, loại khỏi thống kê
Sentinel     -1     Kết thúc nhập
6.4. Dữ liệu chuẩn
  Bài            Dữ liệu
  VD2.1, BT2.1   19.9; 20; 25; 30; 30.1; 40; 40.1
VD2.2, BT2.2   0; 1000; 2500; 4095; -1; 4096; 5000
VD2.3, BT2.3   24.5; 25.0; 31.2; 28.5; 35.0
VD2.4, BT2.4   1000; 2000; 5000; 3000; -1
VD2.5, BT2.5   1000; abc; 2000; 5000; 3500; 3000; -1
HW2.1          0.5; 1.2; 2.8; 3.0; 3.5; -0.2; 2.0; -1
HW2.2          10 giá trị nhiệt độ theo đề
HW2.3          6 bản ghi chuỗi

Không tự ý đổi miền, sentinel hoặc ngưỡng nếu chưa cập nhật mọi đề, đáp
án và kiểm thử.
7. SẢN PHẨM 06 -- ĐÁP ÁN, MÃ NGUỒN VÀ KIỂM THỬ
Tên file: 06_Answer_Key.ipynb
7.1. Đáp án BT2.1
temperature = float(input("Enter temperature (C): "))

if temperature < 20:
    status = "LOW"
elif temperature <= 30:
    status = "NORMAL"
elif temperature <= 40:
    status = "WARNING"
else:
    status = "HIGH"

print(f"Temperature: {temperature:.2f} C")
print(f"Status: {status}")
7.2. Đáp án BT2.2
adc_value = int(input("Enter ADC value: "))

if adc_value >= 0 and adc_value <= 4095:
    voltage = adc_value / 4095 * 3.3
    print("Valid ADC")
    print(f"ADC: {adc_value}")
    print(f"Voltage: {voltage:.3f} V")
else:
    print("Invalid ADC")
7.3. Đáp án BT2.3
n = int(input("Enter number of measurements: "))

total = 0
count_high = 0

for i in range(n):
    temperature = float(input(f"Temperature {i + 1}: "))
    total = total + temperature

    if temperature > 30:
        count_high = count_high + 1

average = total / n

print(f"Total: {total:.2f} C")
print(f"Average: {average:.2f} C")
print(f"Samples above 30 C: {count_high}")
Giả định N là số nguyên dương.
7.4. Đáp án BT2.4
total = 0
count = 0

while True:
    adc_value = int(input("Enter ADC (-1 to stop): "))

    if adc_value == -1:
        break

    if adc_value >= 0 and adc_value <= 4095:
        total = total + adc_value
        count = count + 1
    else:
        print("Invalid ADC range")

if count > 0:
    average = total / count
    print(f"Valid samples: {count}")
    print(f"Total ADC: {total}")
    print(f"Average ADC: {average:.2f}")
else:
    print("No valid measurements")
7.5. Đáp án BT2.5
total = 0
count = 0
count_high = 0

while True:
    try:
        adc_value = int(input("Enter ADC (-1 to stop): "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        continue

    if adc_value == -1:
        break

    if adc_value < 0 or adc_value > 4095:
        print("ADC value is out of range.")
        continue

    total = total + adc_value
    count = count + 1

    if adc_value > 3000:
        count_high = count_high + 1

if count > 0:
    average = total / count
    print(f"Valid samples: {count}")
    print(f"Total ADC: {total}")
    print(f"Average ADC: {average:.2f}")
    print(f"Samples above 3000: {count_high}")
else:
    print("No valid measurements")
7.6. Đáp án HW2.1
total = 0
count = 0
count_high = 0

while True:
    voltage = float(input("Enter voltage (-1 to stop): "))

    if voltage == -1:
        break

    if voltage < 0 or voltage > 3.3:
        print("Invalid voltage")
        continue

    total = total + voltage
    count = count + 1

    if voltage > 2.5:
        count_high = count_high + 1

if count > 0:
    average = total / count
    print(f"Valid samples: {count}")
    print(f"Average voltage: {average:.2f} V")
    print(f"Samples above 2.5 V: {count_high}")
else:
    print("No valid measurements")
Kết quả: 5 mẫu hợp lệ; tổng 9.5 V; trung bình 1.90 V; 2 mẫu lớn hơn 2.5
V.
7.7. Đáp án HW2.2
total = 0
count_low = 0
count_normal = 0
count_high = 0

for i in range(10):
    temperature = float(input(f"Temperature {i + 1}: "))
    total = total + temperature

    if temperature < 20:
        count_low = count_low + 1
    elif temperature <= 30:
        count_normal = count_normal + 1
    else:
        count_high = count_high + 1

average = total / 10

print(f"Average: {average:.2f} C")
print(f"LOW: {count_low}")
print(f"NORMAL: {count_normal}")
print(f"HIGH: {count_high}")
Kết quả: LOW 0; NORMAL 6; HIGH 4; trung bình 29.72 °C.
7.8. Đáp án HW2.3
  Bản ghi            Nhận xét
  ST01,25.6,2500   Đủ trường, phù hợp
ST02,27.1        Thiếu trường ADC
ST03,abc,2500    Nhiệt độ sai kiểu
ST04,25.0,5000   ADC ngoài miền
ST05,,2500       Trường nhiệt độ rỗng
ST06,24.5,2500   Hợp lệ
7.9. Bộ kiểm thử tối thiểu
  Bài     Đầu vào                  Kết quả mong đợi
  BT2.1   19.9                     LOW
BT2.1   20                       NORMAL
BT2.1   30                       NORMAL
BT2.1   30.1                     WARNING
BT2.1   40                       WARNING
BT2.1   40.1                     HIGH
BT2.2   0                        Hợp lệ
BT2.2   4095                     Hợp lệ
BT2.2   -1                       Không hợp lệ
BT2.2   4096                     Không hợp lệ
BT2.3   5 mẫu quy định           TB 28.84; 2 mẫu >30
BT2.4   1000,2000,5000,3000,-1   3 mẫu; TB 2000
BT2.4   chỉ -1                   Không có mẫu hợp lệ
BT2.5   abc                    Bắt ValueError, tiếp tục
BT2.5   5000                     Loại do ngoài miền
BT2.5   3500                     Chấp nhận, tăng đếm >3000
BT2.5   3000                     Chấp nhận, không tăng đếm >3000
BT2.5   -1                       Kết thúc, không tính
7.10. Lỗi cần rà soát
1. Dùng = thay cho ==.
2. Thiếu dấu :.
3. Thụt lề sai.
4. Khởi tạo tổng bên trong vòng lặp.
5. Không cập nhật biến điều khiển while.
6. Kiểm tra miền trước sentinel.
7. Cộng dữ liệu ngoài miền.
8. Đếm dữ liệu không hợp lệ.
9. Chia cho 0.
10. Dùng continue sai vị trí.
11. Không bắt ValueError khi được yêu cầu.
12. Dùng >= thay vì > khi đề yêu cầu lớn hơn.
7.11. Rubric tham khảo 10 điểm
  Tiêu chí                                    Điểm
  Nhập và sử dụng dữ liệu đúng                 1.5
Cấu trúc điều kiện                           2.0
Vòng lặp                                     2.0
Biến đếm và tích lũy                         2.0
Kiểm tra dữ liệu, trường hợp đặc biệt        1.5
Hiển thị kết quả                             1.0
Tổng                                  10
8. SẢN PHẨM 07 -- BẢNG KIỂM THỬ
Tên file: 07_Test_Cases.xlsx

Các cột: - Test ID. - Bài tập. - Mục tiêu kiểm thử. - Dữ liệu đầu vào. -
Kết quả mong đợi. - Kết quả thực tế. - PASS/FAIL. - Ghi chú.

Nhóm kiểm thử: 1. Điều kiện: dưới ngưỡng, đúng ngưỡng, trên ngưỡng. 2.
Miền: giá trị nhỏ nhất, lớn nhất, dưới miền, trên miền. 3. Vòng lặp: đủ
mẫu, kết thúc sớm, không có mẫu hợp lệ. 4. Lỗi nhập: số nguyên, chữ, số
ngoài miền, sentinel.

Tất cả mã nguồn trong notebook đáp án phải được chạy thử. Không chỉ ghi
kết quả dự kiến bằng tính toán thủ công.
9. SẢN PHẨM 08 -- HƯỚNG DẪN TỔ CHỨC GIẢNG DẠY
Tên file: 08_Teaching_Guide.docx
9.1. Tổ chức lý thuyết
  Thời gian   Hoạt động
  5 phút      Dẫn nhập: nhu cầu kiểm tra dữ liệu
10 phút     So sánh, logic, if
10 phút     for, range, biến đếm/tích lũy
10 phút     while, break
5 phút      try-except, ValueError
5 phút      Tổng kết
9.2. Tổ chức thực hành
Tiết 1: Ôn tập, BT2.1, BT2.2, kiểm tra biên.
Tiết 2: BT2.3, phân tích tích lũy/đếm, BT2.4 và sentinel.
Tiết 3: Hướng dẫn try-except, BT2.5, kiểm thử dữ liệu đúng/sai
kiểu/sai miền/sentinel.
9.3. Điểm giảng viên cần nhấn mạnh
1. = là gán; == là so sánh.
2. if ra quyết định, không lặp.
3. for phù hợp số lần xác định.
4. while lặp theo điều kiện.
5. Biến tích lũy khởi tạo trước vòng lặp.
6. Biến đếm chỉ tăng khi điều kiện thỏa mãn.
7. Sentinel kiểm tra trước miền.
8. Lỗi sai kiểu khác lỗi sai miền.
9. Chỉ mẫu hợp lệ được thống kê.
10. Kiểm tra số mẫu trước khi tính trung bình.
9.4. Câu hỏi cuối buổi
1. Khác nhau giữa = và ==?
2. Khi nào dùng for, khi nào dùng while?
3. Vì sao khởi tạo total = 0 trước vòng lặp?
4. break và continue khác nhau thế nào?
5. abc và 5000 là hai loại lỗi nào?
6. Vì sao kiểm tra sentinel trước miền?
7. Không có mẫu hợp lệ có được tính trung bình không?
9.5. Checklist nghiệm thu
- [ ] Lý thuyết phù hợp 45 phút.
- [ ] Có ví dụ đủ và mã nguồn chạy được.
- [ ] Có 5 bài tập lớp tăng dần.
- [ ] Có 3 bài tập về nhà.
- [ ] Dữ liệu, miền, đơn vị và sentinel thống nhất.
- [ ] Có đáp án và kết quả tham chiếu.
- [ ] Có kiểm thử bình thường, biên và không hợp lệ.
- [ ] Không yêu cầu kiến thức chưa học.
- [ ] Có thể tổ chức trong 1 tiết lý thuyết + 3 tiết thực hành.
10. DANH MỤC FILE BÀN GIAO BUỔI 2
1. 01_Theory.docx
2. 02_Lecture_Examples.ipynb
3. 03_Class_Exercises.docx
4. 04_Homework.docx
5. 05_Data_Standard.docx
6. 06_Answer_Key.ipynb
7. 07_Test_Cases.xlsx
8. 08_Teaching_Guide.docx
Tiêu chuẩn nghiệm thu: Không tự ý rút gọn phần giải thích, dữ liệu,
kết quả, đáp án, kiểm thử hoặc hướng dẫn sư phạm. Nếu phát hiện vấn đề
chuyên môn hoặc thời lượng, ghi chú và trình giảng viên duyệt trước khi
thay đổi.
11. LIÊN KẾT SANG BUỔI 3
Buổi 2 tạo nền tảng cho xử lý chuỗi và List: - Biến/kiểu dữ liệu: lưu
các trường. - Điều kiện: kiểm tra dữ liệu sau khi tách. - Vòng lặp:
duyệt nhiều phần tử. - Biến đếm/tích lũy: thống kê. - try-except: xử
lý lỗi chuyển đổi. - Kiểm tra miền: đánh giá dữ liệu.

Tình huống gợi mở:
ST01,25.6,2500
ST02,27.1,2800
ST03,24.8,2300
Sinh viên chỉ cần nhận thấy dữ liệu có nhiều trường và việc nhập từng
giá trị riêng không thuận tiện. Việc tách chuỗi bằng split() và lưu
nhiều phần tử sẽ được học ở Buổi 3; không yêu cầu giải quyết trước.
12. KẾT LUẬN VÀ ĐỀ NGHỊ GIẢNG VIÊN DUYỆT
Trước khi triển khai chính thức, giảng viên cần duyệt: 1. Phạm vi lý
thuyết có phù hợp 45 phút không. 2. BT2.5 có cần hướng dẫn từng bước
không. 3. HW2.3 có tạo cầu nối hợp lý sang Buổi 3 mà không đòi hỏi cú
pháp chưa học không.

Nguyên tắc: Giữ đầy đủ cấu trúc và yêu cầu; không tự ý cắt ngắn giải
thích, dữ liệu, kết quả, đáp án, kiểm thử hoặc hướng dẫn