Tôi ghi nhận góp ý về Buổi 10. Khi xây dựng Buổi 11, tôi sẽ rút kinh nghiệm ở ba điểm:
1. Không chỉ giới thiệu cú pháp: mỗi nội dung phải giải thích vấn đề kỹ thuật mà sinh viên cần giải quyết, vì sao cần thao tác đó và kết quả được sử dụng như thế nào.
2. Bài tập phải có sự phát triển rõ ràng: từ thao tác trên bảng dữ liệu nhỏ, đến đọc dữ liệu CSV, lọc, xử lý dữ liệu thiếu, thống kê theo nhóm và cuối cùng là xây dựng chương trình hoàn chỉnh.
3. Phải có tính kế thừa và kiểm chứng: sử dụng dữ liệu cảm biến xuyên suốt, có kết quả mong đợi để sinh viên tự kiểm tra, không chỉ yêu cầu viết chương trình rồi vẽ hoặc in kết quả.
Với định hướng đó, Buổi 11 nên là một buổi học quan trọng: chuyển từ cách quản lý nhiều mảng NumPy song song sang cách quản lý dữ liệu có cấu trúc bằng Pandas DataFrame.
BUỔI 11 – PANDAS: QUẢN LÝ, LỌC VÀ PHÂN TÍCH DỮ LIỆU DẠNG BẢNG
1 tiết lý thuyết
3 tiết thực hành
5 bài tập trên lớp

1. Vị trí và mục tiêu của Buổi 11
1.1. Vấn đề xuất phát
Ở Buổi 8, sinh viên đã biết sử dụng NumPy để tính toán trên mảng dữ liệu. Ở Buổi 9, sinh viên đã biết lọc dữ liệu bằng Boolean Mask. Ở Buổi 10, sinh viên đã sử dụng Matplotlib để trực quan hóa kết quả.

Tuy nhiên, khi một hệ thống đo lường có nhiều cảm biến và nhiều đại lượng, việc quản lý dữ liệu bằng các mảng riêng biệt bắt đầu xuất hiện hạn chế.

Ví dụ:
sensor_id = ["S01", "S02", "S03", "S01"]temperature = [25.1, 28.2, 26.0, 31.5]voltage = [1.20, 1.45, 1.35, 1.30]



Ba mảng trên có quan hệ với nhau theo vị trí:
- sensor_id[0] thuộc về temperature[0] và voltage[0].
- sensor_id[1] thuộc về temperature[1] và voltage[1].
Nếu thêm nhiều đại lượng như độ ẩm, dòng điện, thời gian đo, trạng thái cảm biến, sinh viên phải quản lý nhiều mảng song song. Điều này dễ gây nhầm lẫn khi lọc, sắp xếp hoặc cập nhật dữ liệu.

Pandas giải quyết vấn đề đó bằng cách tổ chức dữ liệu thành bảng.
Cách quản lý bằng các mảng riêng biệt
Sensor_ID

S01

S02

S03

Temperature

25.1

28.2

26.0

Voltage

1.20

1.45

1.35


Tổ chức thành DataFrame
Sensor_ID	Temperature	Voltage
S01	25.1	1.20
S02	28.2	1.45
S03	26.0	1.35


Mỗi hàng biểu diễn một lần đo; mỗi cột biểu diễn một thuộc tính của lần đo đó.
1.2. Mục tiêu đầu ra
Sau buổi học, sinh viên có thể:
1. Hiểu cấu trúc Series và DataFrame.
2. Tạo DataFrame từ dữ liệu Python và đọc dữ liệu từ tệp CSV.
3. Truy cập, chọn cột, chọn hàng và lọc dữ liệu theo điều kiện.
4. Sắp xếp và thống kê dữ liệu theo từng nhóm cảm biến.
5. Phát hiện, kiểm tra và xử lý dữ liệu thiếu theo nguyên tắc phù hợp.
6. Xuất kết quả xử lý ra tệp CSV để sử dụng ở các bước tiếp theo.
Sản phẩm cuối buổi: Chương trình đọc tệp CSV chứa dữ liệu đo lường, kiểm tra dữ liệu, lọc theo điều kiện, thống kê theo cảm biến và xuất một báo cáo kết quả.

2. Nội dung lý thuyết (45 phút)
Tôi đề xuất không dạy Pandas theo kiểu liệt kê nhiều hàm. Nên tổ chức lý thuyết theo một quy trình: tạo bảng → đọc bảng → khai thác bảng → lọc dữ liệu → thống kê nhóm → kiểm tra dữ liệu thiếu.
2.1. Series và DataFrame (7 phút)
Pandas có hai cấu trúc dữ liệu chính:
- Series: cấu trúc dữ liệu một chiều, có chỉ mục.
- DataFrame: cấu trúc dữ liệu hai chiều, gồm các hàng và cột.
Series
Index	Temperature
0	25.1
1	28.2
2	26.0
3	31.5

Một cột dữ liệu có chỉ mục.

DataFrame
Index	Sensor	Temp
0	S01	25.1
1	S02	28.2
2	S03	26.0
3	S01	31.5

Nhiều cột có cùng hệ thống hàng.


Ví dụ:
import pandas as pdtemperature = pd.Series([25.1, 28.2, 26.0, 31.5])data = {    "Sensor_ID": ["S01", "S02", "S03", "S01"],    "Temperature": [25.1, 28.2, 26.0, 31.5],    "Voltage": [1.20, 1.45, 1.35, 1.30]}df = pd.DataFrame(data)print(temperature)print(df)



Cần làm rõ với sinh viên: DataFrame không đơn thuần là một danh sách nhiều cột. Nó quản lý các thuộc tính của cùng một tập bản ghi, nhờ đó việc chọn và lọc dữ liệu được thực hiện đồng bộ.
2.2. Tạo DataFrame và quan sát dữ liệu (7 phút)
Các thuộc tính và phương thức cần học:
Lệnh	Ý nghĩa
df.shape	Số hàng và số cột
df.columns	Tên các cột
df.dtypes	Kiểu dữ liệu của các cột
df.head()	Xem một số hàng đầu
df.tail()	Xem một số hàng cuối
df.info()	Thông tin tổng quát
df.describe()	Thống kê mô tả các cột số

Ví dụ:
print(df.shape)print(df.columns)print(df.dtypes)print(df.head())print(df.info())print(df.describe())



Điểm cần nhấn mạnh:
- shape giúp kiểm tra quy mô dữ liệu.
- dtypes giúp phát hiện cột có kiểu dữ liệu không phù hợp.
- info() cho biết số giá trị không bị thiếu ở mỗi cột.
- describe() hỗ trợ quan sát nhanh phân bố các đại lượng đo.
Không cần dạy tất cả tham số của describe() ở buổi này.
2.3. Đọc và ghi dữ liệu CSV (6 phút)
Đây là nội dung quan trọng vì dữ liệu thực tế thường được lưu trữ dưới dạng tệp.

Đọc dữ liệu:
df = pd.read_csv("measurements.csv")



Ghi dữ liệu:
df.to_csv("processed_data.csv", index=False)



Giải thích:
- read_csv() chuyển dữ liệu từ tệp CSV thành DataFrame.
- to_csv() lưu DataFrame thành tệp CSV.
- index=False không ghi thêm cột chỉ mục của DataFrame vào tệp kết quả.
Một số vấn đề cần lưu ý:
- Tên tệp và đường dẫn phải đúng.
- Các cột trong CSV cần có tiêu đề rõ ràng.
- Cần kiểm tra kiểu dữ liệu sau khi đọc.
- Giá trị trống trong CSV có thể được Pandas nhận diện là dữ liệu thiếu (NaN).
2.4. Chọn cột, chọn hàng và lọc dữ liệu (10 phút)
a. Chọn cột
temperature = df["Temperature_C"]selected = df[["Sensor_ID", "Temperature_C"]]



Phân biệt:
- df["Temperature_C"] trả về một Series.
- df[["Temperature_C"]] trả về một DataFrame chỉ có một cột.
- df[["Sensor_ID", "Temperature_C"]] trả về DataFrame gồm hai cột.
b. Chọn hàng bằng loc và iloc
print(df.loc[0])print(df.iloc[0])



Ở mức nhập môn, cần hiểu:
- loc chọn theo nhãn chỉ mục.
- iloc chọn theo vị trí hàng/cột.
Ví dụ chọn một số hàng:
print(df.iloc[0:5])



c. Lọc dữ liệu bằng điều kiện
high_temp = df[df["Temperature_C"] > 30]



Lọc kết hợp:
result = df[    (df["Temperature_C"] > 30) &    (df["Voltage_V"] > 1.3)]



Đây là điểm kế thừa trực tiếp từ Boolean Mask của NumPy ở Buổi 9. Tuy nhiên, ở Pandas, điều kiện được đặt trên các cột của DataFrame.

Cần tiếp tục nhắc sinh viên dùng &, | và đặt từng điều kiện trong dấu ngoặc.
2.5. Sắp xếp và thống kê theo nhóm (8 phút)
a. Sắp xếp
sorted_data = df.sort_values(    by="Temperature_C",    ascending=False)



b. Thống kê toàn bộ dữ liệu
print(df["Temperature_C"].mean())print(df["Temperature_C"].max())print(df["Temperature_C"].min())



c. Thống kê theo cảm biến bằng groupby()
result = df.groupby("Sensor_ID")["Temperature_C"].mean()print(result)



Khi cần nhiều chỉ tiêu:
result = df.groupby("Sensor_ID").agg(    mean_temp=("Temperature_C", "mean"),    min_temp=("Temperature_C", "min"),    max_temp=("Temperature_C", "max"),    sample_count=("Temperature_C", "count"))



Giải thích bản chất:
1. groupby("Sensor_ID") chia dữ liệu thành các nhóm theo mã cảm biến.
2. Mỗi nhóm được xử lý độc lập.
3. agg() tính nhiều chỉ tiêu cho từng nhóm.
4. Kết quả là một bảng thống kê mới.
Đây là kiến thức quan trọng để sinh viên phân tích dữ liệu nhiều cảm biến, thay vì phải tự viết vòng lặp và lọc từng mảng như trước.
2.6. Kiểm tra và xử lý dữ liệu thiếu (7 phút)
Trong thực tế, dữ liệu có thể bị thiếu do mất kết nối, lỗi truyền thông hoặc cảm biến không gửi được kết quả.

Kiểm tra:
print(df.isna())print(df.isna().sum())



Loại bỏ hàng thiếu trong một cột cụ thể:
valid_temp = df.dropna(    subset=["Temperature_C"])



Không nên tự động thay dữ liệu thiếu bằng 0:
# Không nên áp dụng tùy tiệndf = df.fillna(0)



Bởi vì 0 °C hoặc 0 V có thể là giá trị đo thực tế, không đồng nghĩa với dữ liệu bị thiếu.

Trong buổi này, thống nhất ba nguyên tắc:
- Phát hiện và đếm số lượng dữ liệu thiếu.
- Chỉ loại khỏi phép tính những bản ghi thiếu đại lượng đang cần phân tích.
- Không tự ý thay thế dữ liệu thiếu nếu chưa có cơ sở kỹ thuật.
Các kỹ thuật nội suy, ước lượng và xử lý dữ liệu thiếu nâng cao chưa cần dạy ở đây.

3. Bộ dữ liệu thống nhất cho Buổi 11
Để tránh mỗi bài tập lại sử dụng một bộ dữ liệu khác nhau, tôi đề xuất dùng một bộ dữ liệu xuyên suốt. Sinh viên có thể tự tạo tệp measurements.csv từ bảng dưới đây.

Mỗi hàng là một lần đo; dữ liệu gồm mã cảm biến, nhiệt độ và điện áp.
Sample,Sensor_ID,Temperature_C,Voltage_V
1,S01,25.1,1.20
2,S02,28.2,1.45
3,S03,26.0,1.35
4,S01,31.5,1.30
5,S02,35.2,1.55
6,S03,33.5,1.40
7,S01,29.0,1.28
8,S02,27.8,1.50
9,S03,,1.42
10,S01,38.0,1.22
11,S02,30.1,
12,S03,25.5,1.38
13,S01,26.4,1.25
14,S02,29.5,1.52
15,S03,27.0,1.42


Có hai giá trị thiếu được cố ý đưa vào:
- Nhiệt độ của mẫu 9.
- Điện áp của mẫu 11.
Mục đích là để sinh viên có cơ hội kiểm tra và xử lý dữ liệu thiếu, không phải để gây khó khăn cho việc nhập liệu.

4. Bài tập thực hành trên lớp
Năm bài tập được thiết kế theo một tiến trình thống nhất. Mỗi bài tạo ra một kết quả có thể sử dụng trực tiếp ở bài tiếp theo.
BT11.1 – Tạo và khai thác DataFrame
Mức độ 1 – Làm quen
Mục tiêu: Hiểu cách chuyển dữ liệu từ các danh sách Python thành DataFrame và khai thác cấu trúc bảng.

Dữ liệu:
import pandas as pdsensor_id = ["S01", "S02", "S03", "S01", "S02"]temperature = [25.1, 28.2, 26.0, 31.5, 35.2]voltage = [1.20, 1.45, 1.35, 1.30, 1.55]



Yêu cầu:
1. Tạo DataFrame gồm ba cột: Sensor_ID, Temperature_C, Voltage_V.
2. In toàn bộ DataFrame.
3. In số hàng và số cột.
4. In tên các cột và kiểu dữ liệu.
5. In riêng cột nhiệt độ.
6. Tạo một DataFrame mới chỉ gồm mã cảm biến và điện áp.
Gợi ý:
data = {    "Sensor_ID": sensor_id,    "Temperature_C": temperature,    "Voltage_V": voltage}df = pd.DataFrame(data)



Kết quả cần đạt:
Thuộc tính	Kết quả
Số hàng	5
Số cột	3
Tên cột	Sensor_ID, Temperature_C, Voltage_V
Kiểu Sensor_ID	object
Kiểu Temperature_C	int/float hoặc float
Kiểu Voltage_V	float

Lưu ý: Kiểu dữ liệu số có thể khác nhau tùy cách tạo dữ liệu đầu vào; sinh viên cần hiểu ý nghĩa của kiểu dữ liệu chứ không chỉ ghi nhớ kết quả.

Câu hỏi củng cố:
- Tại sao DataFrame phù hợp hơn việc quản lý ba danh sách riêng biệt?
- Nếu thêm cột Humidity, cần thay đổi cấu trúc dữ liệu như thế nào?
- Vì sao số phần tử của các cột phải tương ứng với cùng số bản ghi?
Thời gian: 15 phút.

BT11.2 – Đọc và khảo sát dữ liệu từ CSV
Mức độ 2 – Làm việc với tệp
Mục tiêu: Biết đưa dữ liệu từ tệp CSV vào chương trình và đánh giá sơ bộ chất lượng dữ liệu.

Sinh viên sử dụng tệp measurements.csv ở mục 3.

Yêu cầu:
1. Đọc dữ liệu bằng pd.read_csv().
2. In 5 hàng đầu và 5 hàng cuối.
3. Kiểm tra số hàng, số cột.
4. Kiểm tra tên cột và kiểu dữ liệu.
5. Sử dụng info() để xem thông tin tổng quát.
6. Sử dụng describe() để khảo sát các đại lượng số.
7. Đếm số giá trị thiếu của từng cột.
Gợi ý:
df = pd.read_csv("measurements.csv")print(df.head())print(df.shape)print(df.info())print(df.describe())print(df.isna().sum())



Kết quả kiểm tra:
Thông tin tổng quát
Nội dung	Kết quả
Số bản ghi	15
Số cột	4
Giá trị thiếu Temperature_C	1
Giá trị thiếu Voltage_V	1
Giá trị thiếu Sensor_ID	0
Giá trị thiếu Sample	0


Câu hỏi củng cố:
- Vì sao số hàng của DataFrame không giảm khi có giá trị thiếu?
- info() và describe() cung cấp những thông tin khác nhau nào?
- Khi đọc dữ liệu từ CSV, tại sao cần kiểm tra kiểu dữ liệu trước khi tính toán?
Thời gian: 20 phút.

BT11.3 – Lọc, chọn và sắp xếp dữ liệu đo
Mức độ 3 – Khai thác dữ liệu
Mục tiêu: Kết hợp thao tác chọn cột, lọc theo điều kiện và sắp xếp để khai thác thông tin từ DataFrame.

Tiếp tục sử dụng measurements.csv.

Yêu cầu:
1. Chọn hai cột Sensor_ID và Temperature_C.
2. Lọc các mẫu có nhiệt độ lớn hơn 30 °C.
3. Lọc các mẫu có nhiệt độ trong khoảng từ 25 °C đến 32 °C.
4. Lọc các mẫu thuộc cảm biến S01.
5. Lọc các mẫu có nhiệt độ lớn hơn 30 °C và điện áp lớn hơn 1.3 V.
6. Sắp xếp dữ liệu theo nhiệt độ giảm dần.
7. In 5 mẫu có nhiệt độ cao nhất.
Gợi ý:
high_temp = df[df["Temperature_C"] > 30]normal_temp = df[    (df["Temperature_C"] >= 25) &    (df["Temperature_C"] <= 32)]sensor_s01 = df[df["Sensor_ID"] == "S01"]combined = df[    (df["Temperature_C"] > 30) &    (df["Voltage_V"] > 1.3)]sorted_data = df.sort_values(    by="Temperature_C",    ascending=False)



Kết quả kiểm tra:
Nội dung	Kết quả
Số mẫu có nhiệt độ lớn hơn 30 °C	5
Số mẫu trong khoảng 25–32 °C	9
Số mẫu thuộc S01	5
Số mẫu đồng thời có nhiệt độ >30 °C và điện áp >1.3 V	2

Các mẫu có nhiệt độ lớn hơn 30 °C:
Sample	Sensor_ID	Temperature_C
4	S01	31.5
5	S02	35.2
6	S03	33.5
10	S01	38.0
11	S02	30.1

Giá trị thiếu ở điện áp mẫu 11 không thỏa mãn điều kiện điện áp lớn hơn 1.3 V.

Câu hỏi củng cố:
- Khác nhau giữa df["Temperature_C"] và df[["Temperature_C"]]?
- Vì sao khi kết hợp nhiều điều kiện phải sử dụng dấu ngoặc?
- Khi sắp xếp, dữ liệu các cột có bị tách rời nhau không? Vì sao?
Thời gian: 25 phút.

BT11.4 – Xử lý dữ liệu thiếu và thống kê theo cảm biến
Mức độ 4 – Phân tích dữ liệu
Mục tiêu: Biết đánh giá dữ liệu thiếu và thống kê dữ liệu theo nhóm.

Đây là bài tập quan trọng vì sinh viên bắt đầu xử lý dữ liệu ở mức gần với một hệ thống giám sát thực tế.
Phần A – Kiểm tra dữ liệu thiếu
Yêu cầu:
1. Xác định số lượng dữ liệu thiếu của từng cột.
2. Liệt kê các bản ghi bị thiếu nhiệt độ.
3. Liệt kê các bản ghi bị thiếu điện áp.
4. Tạo một DataFrame chỉ gồm các bản ghi có nhiệt độ hợp lệ.
5. Tính nhiệt độ trung bình của các bản ghi hợp lệ.
Gợi ý:
missing_count = df.isna().sum()missing_temp = df[df["Temperature_C"].isna()]valid_temp = df.dropna(    subset=["Temperature_C"])mean_temp = valid_temp["Temperature_C"].mean()



Kết quả:
- Có 1 mẫu thiếu nhiệt độ: Sample 9.
- Có 1 mẫu thiếu điện áp: Sample 11.
- Số mẫu có nhiệt độ hợp lệ: 14.
- Nhiệt độ trung bình của 14 mẫu hợp lệ: khoảng 29.486 °C.
Lưu ý: khi chỉ tính nhiệt độ trung bình, không cần loại bỏ mẫu 11 vì nhiệt độ của mẫu này vẫn hợp lệ.
Phần B – Thống kê theo cảm biến
Yêu cầu:
1. Phân nhóm dữ liệu theo Sensor_ID.
2. Tính số lượng mẫu nhiệt độ hợp lệ của từng cảm biến.
3. Tính nhiệt độ trung bình, nhỏ nhất và lớn nhất của từng cảm biến.
4. Tính điện áp trung bình của từng cảm biến.
5. So sánh kết quả giữa ba cảm biến.
Gợi ý:
result = df.groupby("Sensor_ID").agg(    sample_count=("Temperature_C", "count"),    mean_temp=("Temperature_C", "mean"),    min_temp=("Temperature_C", "min"),    max_temp=("Temperature_C", "max"),    mean_voltage=("Voltage_V", "mean"))print(result)



Kết quả kiểm tra:
Sensor_ID	Số mẫu nhiệt độ hợp lệ	Nhiệt độ TB (°C)	Min (°C)	Max (°C)	Điện áp TB (V)
S01	5	30.00	25.1	38.0	1.250
S02	5	30.16	27.8	35.2	1.505
S03	4	28.00	25.5	33.5	1.394

Câu hỏi nhận xét:
- Cảm biến nào có nhiệt độ trung bình cao nhất?
- Cảm biến nào có nhiệt độ lớn nhất?
- Tại sao số mẫu nhiệt độ hợp lệ của S03 chỉ có 4?
- Khi thống kê nhiệt độ, vì sao không nên tự động thay giá trị thiếu bằng 0?
Thời gian: 30 phút.

BT11.5 – Xây dựng chương trình phân tích dữ liệu cảm biến
Bài tập tổng hợp
Mục tiêu: Tích hợp các kỹ năng đã học để xây dựng một chương trình xử lý dữ liệu dạng bảng.

Sinh viên tiếp tục sử dụng measurements.csv.

Chương trình cần thực hiện các công việc theo thứ tự sau:

Bước 1 – Đọc dữ liệu
- Đọc tệp CSV.
- Kiểm tra kích thước DataFrame.
- Hiển thị thông tin các cột.
Bước 2 – Kiểm tra dữ liệu
- Đếm số giá trị thiếu.
- Xác định số bản ghi có nhiệt độ hợp lệ.
- Xác định số bản ghi có điện áp hợp lệ.
- Không tự ý thay thế giá trị thiếu bằng 0.
Bước 3 – Phân tích nhiệt độ
- Tính nhiệt độ trung bình của toàn bộ mẫu hợp lệ.
- Tìm nhiệt độ lớn nhất và nhỏ nhất.
- Lọc các mẫu có nhiệt độ lớn hơn 30 °C.
- Sắp xếp các mẫu theo nhiệt độ giảm dần.
Bước 4 – Phân tích theo cảm biến
- Tính số mẫu hợp lệ của từng cảm biến.
- Tính nhiệt độ trung bình từng cảm biến.
- Tính nhiệt độ lớn nhất và nhỏ nhất từng cảm biến.
Bước 5 – Xuất báo cáo

Tạo hai tệp:
temperature_warning.csv
sensor_summary.csv


Trong đó:
- temperature_warning.csv: các bản ghi có nhiệt độ lớn hơn 30 °C.
- sensor_summary.csv: bảng thống kê nhiệt độ theo cảm biến.
Gợi ý:
warning_data = df[    df["Temperature_C"] > 30]warning_data.to_csv(    "temperature_warning.csv",    index=False)result.to_csv(    "sensor_summary.csv",    index=True)



Kết quả mong đợi:
- 15 bản ghi đầu vào.
- 1 giá trị nhiệt độ thiếu.
- 1 giá trị điện áp thiếu.
- 14 bản ghi có nhiệt độ hợp lệ.
- Nhiệt độ trung bình khoảng 29.486 °C.
- 5 bản ghi có nhiệt độ lớn hơn 30 °C.
- Bảng thống kê gồm 3 cảm biến.
- Hai tệp CSV đầu ra được tạo thành công.
Sản phẩm cần nộp:
1. Mã nguồn Python.
2. Tệp temperature_warning.csv.
3. Tệp sensor_summary.csv.
4. Nhận xét ngắn về kết quả phân tích.
Thời gian: 35–40 phút.

5. Bài tập về nhà
Tôi đề xuất 3 bài tập. Mỗi bài có một mục đích riêng: củng cố thao tác, mở rộng khả năng phân tích và chuẩn bị dữ liệu cho Buổi 12.
HW11.1 – Lọc và thống kê dữ liệu đo điện áp
Mục tiêu: Củng cố khả năng đọc CSV, lọc và thống kê dữ liệu bằng Pandas.

Sinh viên tự tạo tệp voltage_measurements.csv với dữ liệu:
Sample,Sensor_ID,Voltage_V
1,S01,1.20
2,S02,1.45
3,S01,2.10
4,S03,2.85
5,S02,3.10
6,S01,2.50
7,S03,0.95
8,S02,3.25
9,S01,1.75
10,S03,2.95
11,S02,3.40
12,S01,1.05
13,S03,2.30
14,S02,2.70


Quy định phân loại:
- Điện áp thấp: nhỏ hơn 1.0 V.
- Điện áp bình thường: từ 1.0 V đến 3.0 V, kể cả hai giới hạn.
- Điện áp cao: lớn hơn 3.0 V.
Yêu cầu:
1. Đọc tệp CSV và kiểm tra cấu trúc dữ liệu.
2. Lọc các mẫu điện áp thấp, bình thường và cao.
3. Đếm số lượng mẫu trong từng nhóm.
4. Tính điện áp trung bình của từng nhóm.
5. Sắp xếp dữ liệu theo điện áp giảm dần.
6. Xuất các mẫu điện áp cao thành tệp CSV riêng.
Mục đích: Sinh viên vận dụng kiến thức phân loại bằng Boolean Mask ở Buổi 9 và thao tác DataFrame ở Buổi 11.
HW11.2 – Phân tích và so sánh các cảm biến
Mục tiêu: Mở rộng khả năng thống kê theo nhóm và kết hợp nhiều điều kiện lọc.

Sử dụng lại dữ liệu measurements.csv.

Yêu cầu:
1. Thống kê nhiệt độ trung bình, lớn nhất, nhỏ nhất của từng cảm biến.
2. Đếm số mẫu nhiệt độ lớn hơn 30 °C của từng cảm biến.
3. Tính tỷ lệ mẫu vượt ngưỡng 30 °C trên tổng số mẫu nhiệt độ hợp lệ của từng cảm biến.
4. Sắp xếp bảng kết quả theo nhiệt độ trung bình giảm dần.
5. Xuất bảng thống kê thành sensor_analysis.csv.
Mục đích: Sinh viên không chỉ tính toán từng đại lượng mà còn biết xây dựng bảng báo cáo có ý nghĩa kỹ thuật.

Lưu ý: khi tính tỷ lệ, mẫu thiếu nhiệt độ không được tính vào tổng số mẫu hợp lệ.
HW11.3 – Chuẩn bị dữ liệu cho bài toán học máy
Cầu nối Buổi 12
Mục tiêu: Làm quen với cách tổ chức dữ liệu đầu vào và nhãn đầu ra trong một bài toán học máy.

Sử dụng dữ liệu đo lường ở measurements.csv.

Giả sử cần xây dựng một chương trình phân loại trạng thái nhiệt độ theo quy tắc:
- Normal: nhiệt độ nhỏ hơn hoặc bằng 30 °C.
- Warning: nhiệt độ lớn hơn 30 °C.
Yêu cầu:
1. Chọn hai thuộc tính đầu vào:
   - Temperature_C
   - Voltage_V
2. Loại các bản ghi thiếu một trong hai thuộc tính đầu vào.
3. Tạo cột Status theo quy tắc phân loại trên.
4. Tạo DataFrame mới gồm hai cột đầu vào và một cột nhãn.
5. Đếm số mẫu thuộc từng nhãn.
6. Lưu kết quả thành sensor_dataset.csv.
Ví dụ về cấu trúc kết quả:
Temperature_C	Voltage_V	Status
25.1	1.20	Normal
28.2	1.45	Normal
31.5	1.30	Warning
35.2	1.55	Warning

Chưa yêu cầu huấn luyện mô hình. Sinh viên chỉ cần hiểu:
- Features (X): các thuộc tính đầu vào dùng để mô tả mẫu dữ liệu.
- Label (y): kết quả phân loại mà chương trình cần dự đoán.
Đây là bước chuẩn bị quan trọng trước khi tiếp cận các mô hình học máy và học sâu cơ bản.

6. Phân bổ thời gian giảng dạy
Buổi 11 có 3 tiết thực hành, mỗi tiết 45 phút. Tôi đề xuất phân bổ như sau:
Tiết	Nội dung	Thời gian
1	BT11.1 – Tạo DataFrame	15 phút
	BT11.2 – Đọc và khảo sát CSV	20 phút
	Củng cố và kiểm tra	10 phút
2	BT11.3 – Lọc và sắp xếp	25 phút
	BT11.4 – Kiểm tra dữ liệu thiếu	20 phút
3	BT11.4 – Thống kê theo nhóm	10 phút
	BT11.5 – Chương trình tổng hợp	30 phút
	Kiểm tra, nhận xét và giao bài tập	5 phút

Lưu ý về tiến độ: BT11.5 không nên trở thành bài tập viết mã theo mẫu. Sinh viên cần tự tổ chức chương trình theo từng bước, giảng viên kiểm tra kết quả trung gian trước khi yêu cầu xuất báo cáo.

7. Đánh giá kết quả thực hành
Đề xuất thang điểm 10 cho sản phẩm tổng hợp BT11.5:
Tiêu chí	Điểm
Đọc CSV và kiểm tra cấu trúc DataFrame	1.5
Phát hiện và xử lý dữ liệu thiếu đúng nguyên tắc	1.5
Lọc và sắp xếp dữ liệu chính xác	2.0
Thống kê theo nhóm cảm biến	2.0
Xuất các tệp CSV đúng yêu cầu	1.5
Nhận xét và giải thích kết quả	1.5
Tổng	10.0

Các trường hợp cần kiểm tra khi chấm
- Tệp CSV không tồn tại hoặc sai đường dẫn.
- Cột số bị đọc thành kiểu chuỗi do dữ liệu đầu vào không đồng nhất.
- Chọn nhầm cột hoặc nhầm chỉ mục.
- Dùng điều kiện lọc không có dấu ngoặc khi kết hợp nhiều điều kiện.
- Tự động thay dữ liệu thiếu bằng 0.
- Tính trung bình trên nhóm dữ liệu không hợp lệ.
- Sử dụng count() và size mà không hiểu sự khác nhau: count() đếm giá trị không thiếu, còn size đếm tổng số bản ghi của nhóm.
- Xuất CSV nhưng vô tình ghi thêm cột chỉ mục không cần thiết.

8. Liên kết Buổi 10, 11 và 12
Ba buổi cuối nên được xem như một chuỗi kiến thức có quan hệ chặt chẽ, thay vì ba chủ đề độc lập.
Buổi 10 – Matplotlib
Quan sát

Trực quan hóa dữ liệu đo lường, biểu diễn xu hướng, so sánh và đánh dấu các mẫu cần chú ý.

Buổi 11 – Pandas
Quản lý và phân tích

Đọc dữ liệu CSV, tổ chức DataFrame, lọc, xử lý dữ liệu thiếu, thống kê theo nhóm và xuất báo cáo.

Buổi 12 – Tích hợp và nhập môn ML/DL
Ứng dụng

Xây dựng quy trình xử lý dữ liệu hoàn chỉnh, chuẩn bị đặc trưng và nhãn, tìm hiểu nguyên lý cơ bản của mô hình học máy/học sâu.

9. Những nội dung chưa nên đưa vào Buổi 11
Để đảm bảo sinh viên nắm chắc Pandas, tôi đề nghị chưa mở rộng sang:
- Kết hợp nhiều DataFrame bằng merge() và join().
- Pivot Table và xử lý dữ liệu nhiều cấp.
- Xử lý dữ liệu thời gian chuyên sâu.
- Nội suy và dự đoán giá trị thiếu.
- Xử lý dữ liệu lớn hoặc tối ưu hiệu năng.
- Kết hợp Pandas với các mô hình Machine Learning.
Các nội dung này có thể làm sinh viên mất trọng tâm. Ở Buổi 11, điều quan trọng nhất là hiểu và sử dụng thành thạo DataFrame, CSV, lọc, nhóm và thống kê.

10. Nhận xét về thiết kế Buổi 11
Theo tôi, cần đặc biệt chú trọng ba nội dung:

Thứ nhất, DataFrame phải được hiểu như một cách tổ chức dữ liệu kỹ thuật. Sinh viên cần hiểu mỗi hàng là một lần đo, mỗi cột là một thuộc tính, và các thuộc tính phải gắn với đúng bản ghi.

Thứ hai, groupby() là nội dung cần đầu tư thời gian. Đây là bước chuyển quan trọng từ việc tính toán trên một mảng sang phân tích một tập dữ liệu có nhiều đối tượng đo. Bài toán so sánh các cảm biến là ví dụ phù hợp với sinh viên điện – điện tử.

Thứ ba, xử lý dữ liệu thiếu cần gắn với ý nghĩa vật lý. Không phải mọi giá trị thiếu đều được thay bằng 0 hoặc loại bỏ toàn bộ bản ghi. Sinh viên phải xác định đại lượng nào đang cần phân tích và dữ liệu nào thực sự không sử dụng được cho phép tính đó.

Tôi cũng muốn giữ một nguyên tắc xuyên suốt: không dạy Pandas chỉ để sinh viên biết thêm một thư viện Python, mà để họ có thể quản lý dữ liệu đo lường có nhiều thuộc tính, nhiều cảm biến và nhiều bản ghi một cách có hệ thống.

Sau Buổi 11, Buổi 12 có thể tập trung vào một quy trình tích hợp: đọc dữ liệu → kiểm tra và xử lý → phân tích → chuẩn bị X và y → tìm hiểu mô hình học máy/học sâu cơ bản. Như vậy, sinh viên sẽ thấy rõ vai trò của Python trong một quy trình xử lý dữ liệu kỹ thuật hoàn chỉnh.