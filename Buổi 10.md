BUỔI 10 – MATPLOTLIB: TRỰC QUAN HÓA DỮ LIỆU ĐO LƯỜNG
1 tiết lý thuyết
3 tiết thực hành
4–5 bài tập trên lớp

1. Mục tiêu của buổi học
Sau buổi học, sinh viên có thể:
1. Hiểu vai trò của trực quan hóa trong quá trình xử lý và phân tích dữ liệu kỹ thuật.
2. Sử dụng Matplotlib để xây dựng biểu đồ đường, biểu đồ phân tán và biểu đồ cột.
3. Biết cách thiết lập tiêu đề, nhãn trục, đơn vị, chú thích và lưới.
4. Biểu diễn dữ liệu đo lường theo thời gian, so sánh các nhóm dữ liệu và thể hiện ngưỡng cảnh báo.
5. Kết hợp NumPy với Matplotlib để trực quan hóa dữ liệu đã được lọc và phân tích.
Sản phẩm cuối buổi: Một chương trình Python đọc dữ liệu đo lường, xử lý dữ liệu cơ bản và tạo các biểu đồ thể hiện kết quả phân tích.

2. Nội dung lý thuyết (45 phút)
2.1. Vai trò của trực quan hóa dữ liệu (5 phút)
Trong các hệ thống điện – điện tử, dữ liệu đo lường thường được thu thập liên tục từ cảm biến hoặc thiết bị đo.

Ví dụ:
- Nhiệt độ theo thời gian.
- Điện áp đầu ra của cảm biến.
- Giá trị ADC thu được từ vi điều khiển.
- Dòng điện tiêu thụ của tải.
- Độ ẩm hoặc cường độ ánh sáng.
Khi dữ liệu chỉ được thể hiện bằng các con số, việc quan sát xu hướng hoặc so sánh các giá trị có thể khó khăn. Biểu đồ giúp người sử dụng nhận biết:
- Đại lượng đang tăng hay giảm.
- Dữ liệu có ổn định hay dao động.
- Các nhóm dữ liệu có khác biệt hay không.
- Những mẫu nào vượt ngưỡng cảnh báo.
Cần nhấn mạnh: biểu đồ hỗ trợ quan sát và đánh giá, không thay thế bước kiểm tra và xử lý dữ liệu.
2.2. Làm quen với Matplotlib (5 phút)
Thư viện sử dụng:
import numpy as npimport matplotlib.pyplot as plt



Cấu trúc cơ bản:
x = np.array([1, 2, 3, 4, 5])y = np.array([22, 24, 25, 23, 27])plt.plot(x, y)plt.show()



Giải thích:
Lệnh	Chức năng
plt.plot(x, y)	Vẽ biểu đồ đường
plt.scatter(x, y)	Vẽ biểu đồ phân tán
plt.bar(x, y)	Vẽ biểu đồ cột
plt.title()	Đặt tiêu đề
plt.xlabel()	Đặt tên trục X
plt.ylabel()	Đặt tên trục Y
plt.grid()	Hiển thị lưới
plt.legend()	Hiển thị chú thích
plt.show()	Hiển thị biểu đồ

Ở buổi này, chỉ cần sinh viên nắm được ba loại biểu đồ chính: đường, phân tán và cột.
2.3. Biểu đồ đường – Line Chart (8 phút)








halvorsen.blog


Biểu đồ đường thích hợp khi cần quan sát sự thay đổi của một đại lượng theo thời gian hoặc theo thứ tự mẫu.

Ví dụ: nhiệt độ đo được trong 10 lần lấy mẫu.
time = np.arange(1, 11)temperature = np.array([    24.5, 25.0, 25.5, 26.2, 27.0,    28.5, 29.0, 28.2, 27.5, 26.8])plt.plot(time, temperature, marker='o')plt.title("Temperature Measurement")plt.xlabel("Sample")plt.ylabel("Temperature (°C)")plt.grid(True)plt.show()



Cần giải thích cho sinh viên:
- Trục X biểu diễn thời điểm hoặc thứ tự lấy mẫu.
- Trục Y biểu diễn giá trị nhiệt độ.
- Các điểm dữ liệu được nối với nhau để thể hiện xu hướng.
- marker='o' giúp nhận biết vị trí từng mẫu.
Lưu ý: nếu trục X là số thứ tự mẫu thì không nên tự gọi đó là thời gian thực nếu chưa có thông tin về chu kỳ lấy mẫu.
2.4. Biểu đồ phân tán – Scatter Plot (7 phút)








makersportal.com


Biểu đồ phân tán biểu diễn từng mẫu dữ liệu dưới dạng một điểm, không nối các điểm với nhau.

Ví dụ:
sample = np.arange(1, 13)voltage = np.array([    1.02, 1.05, 1.08, 1.04,    1.07, 1.03, 2.95, 1.06,    1.01, 1.09, 0.15, 1.05])plt.scatter(sample, voltage)plt.title("Voltage Measurement")plt.xlabel("Sample")plt.ylabel("Voltage (V)")plt.grid(True)plt.show()



Biểu đồ giúp quan sát các mẫu có giá trị khác biệt so với phần lớn dữ liệu.

Liên hệ Buổi 9: sinh viên đã sử dụng Boolean Mask để phát hiện mẫu bất thường. Ở buổi này, các mẫu đó có thể được thể hiện bằng màu hoặc ký hiệu khác trên biểu đồ.
2.5. Biểu đồ cột – Bar Chart (7 phút)








coderoom.de


Biểu đồ cột thích hợp để so sánh các giá trị giữa những nhóm dữ liệu.

Ví dụ: so sánh nhiệt độ trung bình của ba cảm biến.
sensor = ["S01", "S02", "S03"]mean_temp = [27.5, 29.2, 26.8]plt.bar(sensor, mean_temp)plt.title("Average Temperature by Sensor")plt.xlabel("Sensor")plt.ylabel("Temperature (°C)")plt.grid(axis='y')plt.show()



Cần phân biệt:
- Biểu đồ đường: quan sát xu hướng biến đổi.
- Biểu đồ phân tán: quan sát phân bố các mẫu.
- Biểu đồ cột: so sánh giữa các nhóm.
2.6. Kết hợp nhiều thành phần trên biểu đồ (8 phút)
Ví dụ: biểu diễn nhiệt độ đo được và ngưỡng cảnh báo 35 °C.
sample = np.arange(1, 11)temperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])plt.plot(    sample,    temperature,    marker='o',    label='Measured temperature')plt.axhline(    y=35,    linestyle='--',    label='Warning threshold')plt.title("Temperature Monitoring")plt.xlabel("Sample")plt.ylabel("Temperature (°C)")plt.legend()plt.grid(True)plt.show()



Các lệnh bổ sung:
Lệnh	Chức năng
plt.axhline()	Vẽ đường ngang
plt.axvline()	Vẽ đường đứng
plt.xlim()	Thiết lập giới hạn trục X
plt.ylim()	Thiết lập giới hạn trục Y
plt.savefig()	Lưu biểu đồ thành tệp ảnh

Đây là phần quan trọng để kết nối với bài toán giám sát cảm biến.
2.7. Tổng kết lý thuyết (5 phút)
Sinh viên cần ghi nhớ quy trình:
Dữ liệu đo lường

ADC, nhiệt độ, điện áp, dòng điện...


NumPy – Xử lý dữ liệu

Lọc, tính toán, thống kê, phân loại


Matplotlib – Trực quan hóa

Line, Scatter, Bar, ngưỡng cảnh báo


Nhận xét và đánh giá

Xu hướng, phân bố, nhóm dữ liệu cần chú ý



3. Bài tập thực hành trên lớp
Tôi đề xuất 5 bài tập, tăng dần từ sử dụng lệnh vẽ cơ bản đến kết hợp NumPy và Matplotlib. Dữ liệu được kế thừa từ Buổi 9 để sinh viên không phải làm quen với một bài toán mới.
BT10.1 – Vẽ biểu đồ đường biểu diễn nhiệt độ
Mục tiêu: Làm quen với cách sử dụng plt.plot() và thiết lập các thành phần cơ bản của biểu đồ.

Dữ liệu:
import numpy as npimport matplotlib.pyplot as pltsample = np.arange(1, 13)temperature = np.array([    24.5, 25.0, 31.2, 28.5,    35.0, 29.0, 32.5, 26.0,    38.0, 27.5, 30.5, 33.0])



Yêu cầu:
1. Vẽ biểu đồ đường biểu diễn nhiệt độ theo thứ tự mẫu.
2. Sử dụng ký hiệu điểm dữ liệu.
3. Đặt tiêu đề biểu đồ.
4. Đặt tên và đơn vị cho hai trục.
5. Hiển thị lưới và biểu đồ.
Kết quả mong đợi:
- Biểu đồ có 12 điểm dữ liệu.
- Có thể quan sát được sự thay đổi nhiệt độ giữa các lần lấy mẫu.
- Các điểm dữ liệu được nối bằng đường thẳng.
Câu hỏi nhận xét:
- Nhiệt độ có tăng liên tục hay không?
- Mẫu nào có nhiệt độ lớn nhất?
- Có thể kết luận nhiệt độ biến đổi theo thời gian hay không nếu chỉ biết thứ tự mẫu?
Thời gian: 20 phút.

BT10.2 – So sánh biểu đồ đường và biểu đồ phân tán
Mục tiêu: Hiểu sự khác biệt giữa hai loại biểu đồ và lựa chọn loại biểu đồ phù hợp.

Sử dụng dữ liệu điện áp từ BT9.4:
sample = np.arange(1, 13)voltage = np.array([    1.02, 1.05, 1.08, 1.04,    1.07, 1.03, 2.95, 1.06,    1.01, 1.09, 0.15, 1.05])



Yêu cầu:
1. Vẽ biểu đồ đường biểu diễn điện áp theo mẫu.
2. Vẽ biểu đồ phân tán cho cùng dữ liệu.
3. Đặt tiêu đề, nhãn trục, đơn vị và lưới.
4. Quan sát sự khác biệt giữa hai biểu đồ.
5. Xác định các mẫu có giá trị khác biệt rõ rệt so với phần còn lại.
Câu hỏi nhận xét:
- Điểm nào có điện áp cao bất thường so với các mẫu còn lại?
- Điểm nào có điện áp thấp?
- Trong bài toán quan sát từng mẫu đo, biểu đồ nào thể hiện rõ vị trí các mẫu hơn?
Định hướng: Không yêu cầu sinh viên kết luận cảm biến bị lỗi chỉ từ hình dạng biểu đồ.

Thời gian: 20 phút.

BT10.3 – Biểu diễn ngưỡng cảnh báo trên biểu đồ
Mục tiêu: Kết hợp kết quả phân tích dữ liệu của Buổi 9 với Matplotlib.

Dữ liệu:
sample = np.arange(1, 13)temperature = np.array([    24.8, 25.1, 26.0, 25.5,    39.8, 26.2, -5.0, 25.9,    52.0, 26.1, 25.7, 40.5])



Quy định kỹ thuật:
- Khoảng nhiệt độ hợp lệ: 0–50 °C.
- Ngưỡng cảnh báo: lớn hơn 35 °C.
- Giá trị ngoài khoảng kỹ thuật cần được đánh dấu riêng.
- Không tự động xóa dữ liệu.
Yêu cầu:
1. Sử dụng Boolean Mask để xác định dữ liệu hợp lệ.
2. Xác định các mẫu vượt ngưỡng cảnh báo trong tập dữ liệu hợp lệ.
3. Vẽ biểu đồ đường cho dữ liệu ban đầu.
4. Thêm đường ngang biểu diễn ngưỡng cảnh báo 35 °C.
5. Đánh dấu riêng các mẫu vượt ngưỡng và các mẫu ngoài khoảng kỹ thuật.
6. Có chú thích phân biệt các nhóm dữ liệu.
Gợi ý:
valid_mask = (temperature >= 0) & (temperature <= 50)warning_mask = valid_mask & (temperature > 35)invalid_mask = ~valid_mask



Sinh viên có thể sử dụng plt.scatter() để vẽ các nhóm mẫu lên biểu đồ đường ban đầu.

Kết quả mong đợi:
Nhóm dữ liệu	Giá trị	Vị trí mẫu
Hợp lệ, bình thường	10 mẫu trừ các mẫu cảnh báo	Các vị trí còn lại
Cảnh báo	39.8; 40.5 °C	5; 12
Ngoài khoảng kỹ thuật	-5; 52 °C	7; 9

Lưu ý: nhóm hợp lệ, bình thường có 8 mẫu; nhóm cảnh báo có 2 mẫu. Hai mẫu ngoài khoảng kỹ thuật vẫn được giữ lại trên biểu đồ để thể hiện dữ liệu ban đầu.

Câu hỏi nhận xét:
- Tại sao phải phân biệt dữ liệu ngoài khoảng kỹ thuật và dữ liệu cảnh báo?
- Nếu chỉ vẽ các mẫu hợp lệ thì thông tin nào sẽ bị mất?
- Vì sao nên giữ lại dữ liệu gốc khi trực quan hóa?
Thời gian: 30 phút.

BT10.4 – So sánh nhiệt độ trung bình giữa các cảm biến
Mục tiêu: Sử dụng biểu đồ cột để so sánh dữ liệu giữa các nhóm cảm biến.

Dữ liệu:
sensor_id = np.array([    "S01", "S02", "S01", "S03",    "S02", "S01", "S03", "S02",    "S01", "S03", "S02", "S01"])temperature = np.array([    25.1, 28.2, 31.5, 26.0,    35.2, 29.0, 33.5, 27.8,    38.0, 25.5, 30.1, 26.4])



Yêu cầu:
1. Xác định các cảm biến có trong dữ liệu.
2. Tính nhiệt độ trung bình của từng cảm biến.
3. Tính số lượng mẫu của từng cảm biến.
4. Vẽ biểu đồ cột so sánh nhiệt độ trung bình.
5. Ghi nhận xét về sự khác biệt giữa các cảm biến.
Gợi ý xử lý:
sensors = np.unique(sensor_id)mean_values = []for sid in sensors:    mask = sensor_id == sid    mean_values.append(np.mean(temperature[mask]))



Sau đó sử dụng:
plt.bar(sensors, mean_values)



Kết quả kiểm tra:
Cảm biến	Số mẫu	Nhiệt độ trung bình (°C)
S01	5	30.00
S02	4	30.325
S03	3	28.333

Câu hỏi nhận xét:
- Cảm biến nào có nhiệt độ trung bình cao nhất?
- Số lượng mẫu của các cảm biến có bằng nhau không?
- Khi số lượng mẫu khác nhau, cần lưu ý gì khi so sánh giá trị trung bình?
Thời gian: 30 phút.

BT10.5 – Xây dựng chương trình giám sát dữ liệu cảm biến
Bài tập tổng hợp
Mục tiêu: Kết hợp kiến thức Python, NumPy và Matplotlib để tạo một chương trình xử lý và trực quan hóa dữ liệu.

Dữ liệu:
import numpy as npimport matplotlib.pyplot as pltsample = np.arange(1, 16)temperature = np.array([    24.5, 25.0, 25.8, 26.2, 27.0,    28.5, 29.0, 35.5, 30.2, 31.0,    32.5, 26.8, 27.5, 38.0, 28.2])



Yêu cầu:

Chương trình cần thực hiện:
1. Tính nhiệt độ trung bình, nhỏ nhất và lớn nhất.
2. Xác định các mẫu vượt ngưỡng cảnh báo 35 °C.
3. Tính số lượng và tỷ lệ mẫu vượt ngưỡng.
4. Vẽ biểu đồ đường thể hiện toàn bộ dữ liệu.
5. Vẽ đường ngang biểu diễn nhiệt độ trung bình và ngưỡng cảnh báo.
6. Đánh dấu các mẫu vượt ngưỡng.
7. Hiển thị đầy đủ tiêu đề, nhãn trục, đơn vị và chú thích.
Kết quả kiểm tra:
- Số mẫu: 15.
- Nhiệt độ trung bình: khoảng 29.05 °C.
- Nhiệt độ nhỏ nhất: 24.5 °C.
- Nhiệt độ lớn nhất: 38.0 °C.
- Số mẫu vượt ngưỡng: 2.
- Vị trí mẫu vượt ngưỡng: 8 và 14.
- Tỷ lệ mẫu vượt ngưỡng: 13.33%.
Sản phẩm cần nộp:
- Mã nguồn Python.
- Biểu đồ kết quả.
- Phần nhận xét ngắn về tình trạng dữ liệu.
Thời gian: 35–40 phút.

4. Bài tập về nhà
Tôi đề xuất 3 bài tập. Trong đó, HW10.1 củng cố kỹ năng, HW10.2 mở rộng cách biểu diễn dữ liệu, còn HW10.3 đóng vai trò cầu nối đến Pandas ở Buổi 11.
HW10.1 – Trực quan hóa dữ liệu điện áp
Mục tiêu: Củng cố kỹ năng vẽ biểu đồ đường và phân tán.

Dữ liệu:
sample = np.arange(1, 16)voltage = np.array([    1.20, 1.45, 2.10, 2.85, 3.10,    2.50, 0.95, 3.25, 1.75, 2.95,    3.40, 1.05, 2.30, 2.70, 1.60])



Yêu cầu:
1. Vẽ biểu đồ đường biểu diễn điện áp.
2. Vẽ biểu đồ phân tán cho cùng dữ liệu.
3. Thêm đường ngang biểu diễn điện áp trung bình.
4. Thêm hai đường ngang biểu diễn giới hạn 1.0 V và 3.0 V.
5. Xác định các mẫu nằm ngoài khoảng 1.0–3.0 V.
6. Viết nhận xét về phân bố điện áp.
Mục đích: Giúp sinh viên hiểu cách kết hợp thống kê, phân loại dữ liệu và trực quan hóa.
HW10.2 – So sánh dữ liệu đo giữa các cảm biến
Mục tiêu: Mở rộng từ biểu đồ cột sang so sánh nhiều nhóm dữ liệu.

Dữ liệu:
sensor_id = np.array([    "S01", "S02", "S03", "S01", "S02",    "S03", "S01", "S02", "S03", "S01",    "S02", "S03", "S01", "S02", "S03"])voltage = np.array([    1.20, 1.45, 1.35, 1.25, 1.50,    1.40, 1.30, 1.55, 1.45, 1.28,    1.48, 1.38, 1.22, 1.52, 1.42])



Yêu cầu:
1. Tính điện áp trung bình của từng cảm biến.
2. Tính điện áp lớn nhất và nhỏ nhất của từng cảm biến.
3. Vẽ biểu đồ cột so sánh điện áp trung bình.
4. Nhận xét cảm biến nào có giá trị trung bình lớn nhất.
5. Nhận xét sự khác biệt giữa các cảm biến.
Mục đích: Sinh viên nhận ra rằng dữ liệu đo có thể được phân nhóm trước khi trực quan hóa.
HW10.3 – Tổ chức dữ liệu đo lường thành bảng
Cầu nối Buổi 11 – Pandas
Mục tiêu: Chuẩn bị cho việc chuyển từ các mảng NumPy sang bảng dữ liệu DataFrame.

Dữ liệu:
sensor_id = np.array([    "S01", "S02", "S01", "S03",    "S02", "S01", "S03", "S02"])temperature = np.array([    25.1, 28.2, 31.5, 26.0,    35.2, 29.0, 33.5, 27.8])voltage = np.array([    1.20, 1.45, 1.30, 1.25,    1.55, 1.28, 1.40, 1.50])



Yêu cầu:
1. Tạo một cấu trúc dữ liệu thể hiện mỗi lần đo gồm mã cảm biến, nhiệt độ và điện áp.
2. Đảm bảo các đại lượng ở cùng vị trí thuộc cùng một lần đo.
3. In dữ liệu theo dạng bảng có tiêu đề cột.
4. Thực hiện lọc các mẫu có nhiệt độ lớn hơn 30 °C.
5. Tính nhiệt độ trung bình của các mẫu được chọn.
Sinh viên có thể sử dụng danh sách các từ điển hoặc cấu trúc phù hợp đã học. Chưa yêu cầu sử dụng Pandas.

Ý nghĩa của bài tập: Sinh viên bắt đầu nhận ra hạn chế của việc quản lý nhiều mảng song song. Khi số lượng thuộc tính tăng lên, việc quản lý và lọc dữ liệu sẽ phức tạp hơn. Đây chính là vấn đề được giải quyết ở Buổi 11 bằng DataFrame.

5. Phân bổ thời gian thực hành
Tiết	Nội dung	Thời gian dự kiến
Tiết 1	BT10.1 – Biểu đồ đường	20 phút
	BT10.2 – Đường và phân tán	20 phút
	Chữa bài, củng cố	5 phút
Tiết 2	BT10.3 – Ngưỡng cảnh báo	30 phút
	Hoàn thiện, kiểm tra và nhận xét	15 phút
Tiết 3	BT10.4 – So sánh cảm biến	30 phút
	BT10.5 – Chương trình giám sát	15 phút khởi tạo
	Hoàn thiện và đánh giá	

Ở tiết 3, nên dành phần lớn thời gian cho BT10.5. Sinh viên có thể hoàn thiện chương trình trong phần còn lại của buổi hoặc tiếp tục ở nhà. Không nên ép hoàn thành một sản phẩm tích hợp trong 15 phút cuối.

6. Đánh giá kết quả học tập
Đề xuất thang điểm 10 cho sản phẩm thực hành:
Tiêu chí	Điểm
Sử dụng đúng loại biểu đồ	2.0
Thiết lập tiêu đề, trục, đơn vị, chú thích	1.5
Kết hợp NumPy để lọc và xử lý dữ liệu	2.0
Biểu diễn ngưỡng và đánh dấu mẫu cần chú ý	2.0
Biểu đồ thể hiện đúng dữ liệu, không gây hiểu nhầm	1.0
Nhận xét và giải thích kết quả	1.5
Tổng	10.0

Các lỗi cần kiểm tra khi chấm:
- Trục X và Y bị đảo.
- Dữ liệu và nhãn cảm biến không cùng thứ tự.
- Thiếu đơn vị đo.
- Vẽ biểu đồ nhưng không có tiêu đề hoặc chú thích.
- Tính trung bình trên dữ liệu chưa được lọc đúng.
- Đánh dấu mẫu bất thường nhưng không giải thích tiêu chí.
- Chỉ vẽ dữ liệu hợp lệ khiến các mẫu ngoài khoảng kỹ thuật biến mất mà không có ghi nhận.

7. Liên kết với Buổi 11
Sau Buổi 10, sinh viên đã có thể thực hiện một quy trình cơ bản:
1. Nhập dữ liệu đo lường.
2. Chuyển dữ liệu thành mảng NumPy.
3. Lọc và tính toán thống kê.
4. Trực quan hóa bằng Matplotlib.
5. Đưa ra nhận xét về dữ liệu.
Tuy nhiên, sinh viên vẫn đang quản lý dữ liệu bằng nhiều mảng song song. Khi dữ liệu có thêm mã cảm biến, thời gian đo, nhiệt độ, độ ẩm, điện áp và dòng điện, việc quản lý sẽ trở nên phức tạp.

Vì vậy, Buổi 11 – Pandas: Quản lý và xử lý dữ liệu dạng bảng sẽ giải quyết vấn đề này.
Buổi 10 – Matplotlib	Buổi 11 – Pandas
Trực quan hóa dữ liệu	Tổ chức dữ liệu dạng bảng
Biểu đồ đường, phân tán, cột	DataFrame và Series
Quan sát xu hướng	Đọc dữ liệu CSV
So sánh nhóm bằng biểu đồ	Lọc, sắp xếp, groupby
Vẽ từ mảng NumPy	Xử lý dữ liệu nhiều cột


8. Nhận xét về thiết kế Buổi 10
Theo tôi, cần giữ ba giới hạn để buổi học không bị quá tải:
- Không mở rộng quá nhiều loại biểu đồ: chỉ tập trung vào Line, Scatter và Bar. Chưa cần Histogram, Pie Chart, Subplot hay biểu đồ 3D.
- Không dạy lại NumPy: sinh viên chỉ sử dụng những kiến thức đã học ở Buổi 8 và Buổi 9 để chuẩn bị dữ liệu cho biểu đồ.
- Không yêu cầu trang trí biểu đồ phức tạp: trọng tâm là biểu diễn đúng, có đơn vị, có chú thích và giúp người đọc hiểu dữ liệu.
Một điểm tôi muốn nhấn mạnh: BT10.3 và BT10.5 là hai bài quan trọng nhất về mặt tư duy. BT10.3 giúp sinh viên chuyển kết quả lọc bằng Boolean Mask thành hình ảnh trực quan; BT10.5 giúp sinh viên kết hợp toàn bộ kiến thức đã học để tạo một sản phẩm giám sát dữ liệu đơn giản.

Như vậy, Buổi 10 không chỉ dạy sinh viên cách vẽ biểu đồ, mà còn giúp họ chuyển từ tư duy xử lý các con số sang tư duy quan sát và đánh giá một hệ thống đo lường.