Tiếp theo Buổi 11, tôi đề xuất Buổi 12 là buổi tích hợp và nhập môn học máy, học sâu cơ bản. Đây là buổi tổng kết quá trình học Python, đồng thời giúp sinh viên nhìn thấy hướng phát triển tiếp theo của kiến thức đã học.

Tuy nhiên, cần xác định rõ phạm vi: với thời lượng chỉ có 1 tiết lý thuyết và 3 tiết thực hành, không nên biến Buổi 12 thành một học phần Machine Learning hoặc Deep Learning thu nhỏ. Sinh viên cần hiểu được quy trình, nắm những khái niệm cốt lõi và thực hiện được một ví dụ đơn giản trên dữ liệu cảm biến.

Tôi đề xuất chọn một bài toán xuyên suốt:

Sử dụng dữ liệu đo lường từ cảm biến để phân loại trạng thái hoạt động thành Normal và Warning.

Qua bài toán này, sinh viên sẽ đi qua quy trình:
1. Đọc và khảo sát dữ liệu bằng Pandas.
2. Kiểm tra, xử lý dữ liệu thiếu và dữ liệu không hợp lệ.
3. Chọn các đặc trưng đầu vào và nhãn đầu ra.
4. Chia dữ liệu huấn luyện và kiểm tra.
5. Tìm hiểu mạng nơ-ron truyền thẳng nhiều lớp (MLP).
6. Huấn luyện mô hình, dự đoán và đánh giá kết quả.
Điểm quan trọng là sinh viên phải phân biệt được chương trình phân loại theo quy tắc lập trình với mô hình học từ dữ liệu. Đây là nền tảng tư duy cần có trước khi tiếp cận học sâu.
BUỔI 12 – TÍCH HỢP XỬ LÝ DỮ LIỆU VÀ NHẬP MÔN HỌC MÁY, HỌC SÂU
1 tiết lý thuyết
3 tiết thực hành
5 bài tập trên lớp

1. Mục tiêu của buổi học
Sau buổi học, sinh viên có thể:
1. Xây dựng quy trình xử lý dữ liệu từ tệp CSV đến dữ liệu sẵn sàng cho phân tích.
2. Phân biệt dữ liệu đầu vào (Features) và nhãn đầu ra (Labels).
3. Hiểu khái niệm học có giám sát (Supervised Learning).
4. Hiểu cấu trúc cơ bản của mạng nơ-ron nhân tạo và mạng MLP.
5. Biết chia dữ liệu thành tập huấn luyện và tập kiểm tra.
6. Sử dụng một thư viện Python để huấn luyện mô hình phân loại đơn giản.
7. Đánh giá kết quả dự đoán và nhận biết giới hạn của mô hình.
Sản phẩm cuối buổi: Một chương trình Python đọc dữ liệu cảm biến, chuẩn bị dữ liệu, huấn luyện mô hình MLP đơn giản và đánh giá khả năng phân loại trạng thái cảm biến.

2. Nội dung lý thuyết (45 phút)
2.1. Từ xử lý dữ liệu đến học máy (5 phút)
Trong các buổi trước, sinh viên đã thực hiện những công việc như:
- Buổi 8: sử dụng NumPy để tính toán trên dữ liệu.
- Buổi 9: lọc dữ liệu và phát hiện giá trị cần chú ý.
- Buổi 10: trực quan hóa dữ liệu bằng Matplotlib.
- Buổi 11: quản lý, lọc và thống kê dữ liệu bằng Pandas.
Các thao tác trên chủ yếu do người lập trình xác định trước. Ví dụ:
if temperature > 30:    status = "Warning"else:    status = "Normal"



Đây là phân loại dựa trên quy tắc do người lập trình đặt ra.

Trong học máy, thay vì viết trực tiếp tất cả quy tắc phân loại, chúng ta cung cấp dữ liệu đã có kết quả tương ứng để mô hình tìm ra mối quan hệ giữa dữ liệu đầu vào và kết quả.
Lập trình theo quy tắc
Dữ liệu đầu vào

Quy tắc do người lập trình xây dựng

Kết quả phân loại

Học máy
Dữ liệu đầu vào và kết quả đã biết

Thuật toán học từ dữ liệu

Mô hình dự đoán kết quả cho dữ liệu mới

Ví dụ trong hệ thống cảm biến:
- Đầu vào: nhiệt độ, điện áp, độ ẩm.
- Đầu ra: trạng thái Normal hoặc Warning.
- Dữ liệu huấn luyện: các mẫu đo đã được gán nhãn.
- Mô hình: học mối quan hệ giữa các đại lượng đầu vào và trạng thái.
2.2. Các khái niệm cơ bản trong học máy (7 phút)
Ở mức nhập môn, sinh viên cần hiểu bốn khái niệm.

a. Dataset – Tập dữ liệu

Tập hợp các bản ghi được sử dụng để phân tích hoặc huấn luyện mô hình.

Ví dụ:
Temperature_C	Voltage_V	Humidity_%	Status
25.1	1.20	60	Normal
28.2	1.45	65	Normal
35.2	1.55	72	Warning
38.0	1.22	80	Warning

b. Features – Đặc trưng đầu vào

Là các thuộc tính được sử dụng để mô tả một mẫu dữ liệu.

Trong ví dụ trên:
\[
X = [Temperature,\ Voltage,\ Humidity]
\]

c. Label – Nhãn đầu ra

Là kết quả mà mô hình cần học cách dự đoán.
\[
y = Status
\]

d. Model – Mô hình

Là cấu trúc toán học được huấn luyện từ dữ liệu để dự đoán kết quả cho các mẫu mới.
2.3. Học có giám sát và bài toán phân loại (5 phút)
Học có giám sát sử dụng dữ liệu đã có nhãn.

Hai dạng bài toán phổ biến:
Dạng bài toán	Mục tiêu	Ví dụ
Classification	Dự đoán nhóm hoặc lớp	Normal/Warning
Regression	Dự đoán giá trị số	Dự đoán nhiệt độ

Trong Buổi 12, chỉ tập trung vào Classification để giới hạn phạm vi và có thể hoàn thành một quy trình huấn luyện trong thời gian thực hành.

Chưa cần đi sâu vào các thuật toán như SVM, Random Forest, KNN hoặc hồi quy tuyến tính.
2.4. Chia dữ liệu huấn luyện và kiểm tra (7 phút)
Một sai lầm thường gặp của người mới học là dùng toàn bộ dữ liệu để huấn luyện rồi đánh giá mô hình trên chính dữ liệu đó.

Cách làm này không cho biết mô hình có dự đoán tốt trên dữ liệu chưa từng gặp hay không.

Vì vậy, cần chia dữ liệu thành:
- Training set: dùng để huấn luyện mô hình.
- Testing set: dùng để đánh giá mô hình sau huấn luyện.
Ví dụ chia theo tỷ lệ 80% và 20%.
Tập dữ liệu ban đầu
100%
Toàn bộ dữ liệu đã được kiểm tra và chuẩn bị
80%
Training
Dữ liệu huấn luyện
20%
Testing
Dữ liệu kiểm tra


Cú pháp:
from sklearn.model_selection import train_test_splitX_train, X_test, y_train, y_test = train_test_split(    X, y,    test_size=0.2,    random_state=42,    stratify=y)



Giải thích:
- test_size=0.2: dành 20% dữ liệu cho kiểm tra.
- random_state=42: giúp tái lập cách chia dữ liệu.
- stratify=y: giữ tỷ lệ các lớp gần với tập dữ liệu ban đầu.
Cần lưu ý: việc chia dữ liệu phải thực hiện trước khi huấn luyện. Không sử dụng tập kiểm tra để điều chỉnh mô hình trong quá trình học.
2.5. Mạng nơ-ron nhân tạo và MLP (10 phút)
Đây là phần giới thiệu học sâu, cần giúp sinh viên hiểu cấu trúc trước khi tiếp cận mã nguồn.

Mạng nơ-ron nhân tạo (Artificial Neural Network – ANN) là mô hình tính toán gồm các nút xử lý (neuron) liên kết với nhau qua các trọng số.

Một mạng MLP cơ bản gồm:
1. Input layer – lớp đầu vào.
2. Hidden layer – lớp ẩn.
3. Output layer – lớp đầu ra.








hannoreuvers.github.io


Với bài toán cảm biến:
- Lớp đầu vào nhận ba đặc trưng: nhiệt độ, điện áp và độ ẩm.
- Các lớp ẩn thực hiện các phép tính kết hợp trọng số và hàm kích hoạt.
- Lớp đầu ra đưa ra kết quả phân loại.
Một neuron có thể được biểu diễn bằng:
\[
z = w_1x_1+w_2x_2+\cdots+w_nx_n+b
\]

Sau đó đi qua hàm kích hoạt:
\[
a=f(z)
\]

Trong đó:
- \(x_i\): các đầu vào.
- \(w_i\): trọng số.
- \(b\): hệ số bias.
- \(f\): hàm kích hoạt.
- \(a\): đầu ra của neuron.
Nguyên lý huấn luyện ở mức khái quát:
1. Đưa dữ liệu đầu vào qua mạng.
2. Tính kết quả dự đoán.
3. So sánh dự đoán với nhãn thực tế để tính hàm mất mát.
4. Sử dụng lan truyền ngược (Backpropagation) để tính ảnh hưởng của sai số lên các trọng số.
5. Cập nhật trọng số để giảm sai số.
6. Lặp lại quá trình qua nhiều vòng huấn luyện (epochs).
Chỉ cần giải thích trực quan các bước. Chưa cần yêu cầu sinh viên tự tính đạo hàm hoặc lập trình Backpropagation.

Phân biệt Machine Learning và Deep Learning:
- Machine Learning là lĩnh vực rộng, gồm nhiều phương pháp để mô hình học từ dữ liệu.
- Deep Learning là một nhánh của Machine Learning sử dụng mạng nơ-ron có nhiều lớp xử lý.
Trong buổi này, sinh viên làm quen với MLP có hai lớp ẩn. Đây là ví dụ phù hợp để bước đầu tiếp cận mạng nơ-ron nhiều lớp.
2.6. Đánh giá mô hình phân loại (6 phút)
Chỉ số cơ bản cần học:

Accuracy – Độ chính xác tổng thể
\[
Accuracy=\frac{\text{Số dự đoán đúng}}{\text{Tổng số mẫu kiểm tra}}
\]

Ví dụ: mô hình dự đoán đúng 18 trên 20 mẫu:
\[
Accuracy=\frac{18}{20}=90\%
\]

Confusion Matrix – Ma trận nhầm lẫn

Ma trận này giúp quan sát mô hình dự đoán đúng hoặc nhầm giữa các lớp như thế nào.
Thực tế / Dự đoán	Normal	Warning
Normal	8	2
Warning	1	9

Trong đó:
- 8 mẫu Normal được dự đoán đúng.
- 9 mẫu Warning được dự đoán đúng.
- 3 mẫu bị phân loại nhầm.
Đối với hệ thống giám sát, không nên chỉ nhìn Accuracy. Cần quan tâm cả trường hợp mẫu Warning bị dự đoán thành Normal, vì có thể bỏ sót trạng thái cần chú ý.

3. Chuẩn bị môi trường và dữ liệu thực hành
3.1. Thư viện cần sử dụng
Ở Buổi 12, chỉ bổ sung một thư viện chính là Scikit-learn.
import numpy as npimport pandas as pdimport matplotlib.pyplot as pltfrom sklearn.model_selection import train_test_splitfrom sklearn.preprocessing import StandardScalerfrom sklearn.neural_network import MLPClassifierfrom sklearn.metrics import accuracy_scorefrom sklearn.metrics import confusion_matrixfrom sklearn.metrics import classification_report



Cài đặt nếu máy chưa có:
pip install numpy pandas matplotlib scikit-learn


Không cần cài TensorFlow hoặc PyTorch trong buổi này. Việc đưa thêm framework học sâu sẽ làm tăng đáng kể thời gian cài đặt và độ phức tạp, trong khi mục tiêu hiện tại là hiểu quy trình và nguyên lý MLP.
3.2. Bộ dữ liệu thực hành
Tôi đề xuất sử dụng một bộ dữ liệu cảm biến có ba đặc trưng:
Thuộc tính	Ý nghĩa	Đơn vị
Temperature_C	Nhiệt độ	°C
Voltage_V	Điện áp	V
Humidity_pct	Độ ẩm	%
Status	Trạng thái	Normal/Warning

Để thực hành huấn luyện, nên có khoảng 100–200 mẫu thay vì chỉ sử dụng 15 mẫu của Buổi 11.

Lưu ý về dữ liệu: các mẫu thực hành có thể được tạo từ dữ liệu mô phỏng hoặc do sinh viên xây dựng trong khoảng giá trị được quy định. Nhãn trong bài học cần được tạo theo một quy tắc mô phỏng đã công bố, nhằm giúp sinh viên kiểm tra được kết quả. Đây là dữ liệu phục vụ học thuật, không phải nhãn lỗi thực tế của một cảm biến.

Ví dụ tạo một bộ dữ liệu mô phỏng:
import numpy as npimport pandas as pdrng = np.random.default_rng(42)n = 160temperature = rng.uniform(20, 42, n)voltage = rng.uniform(0.8, 3.2, n)humidity = rng.uniform(35, 90, n)status = np.where(    (temperature > 32) | (voltage > 2.8),    "Warning",    "Normal")df = pd.DataFrame({    "Temperature_C": temperature,    "Voltage_V": voltage,    "Humidity_pct": humidity,    "Status": status})df.to_csv("sensor_ml.csv", index=False)



Ở ví dụ này, nhãn được tạo theo quy tắc nhiệt độ hoặc điện áp vượt ngưỡng. Sinh viên cần hiểu rằng mô hình đang học cách tái tạo quy tắc trên dữ liệu mô phỏng, chứ chưa học được một quy luật hư hỏng vật lý thực sự.

4. Bài tập thực hành trên lớp
Tôi đề xuất 5 bài tập. Sinh viên không nên bắt đầu ngay bằng việc gọi MLPClassifier. Trước tiên phải hiểu dữ liệu, xác định X và y, sau đó mới chia tập, chuẩn hóa, huấn luyện và đánh giá.
BT12.1 – Khảo sát và trực quan hóa tập dữ liệu
Mức độ 1 – Khảo sát dữ liệu
Mục tiêu: Kế thừa Pandas và Matplotlib, xác định cấu trúc dữ liệu trước khi đưa vào mô hình học máy.

Sử dụng tệp sensor_ml.csv đã tạo ở mục 3.

Yêu cầu:
1. Đọc tệp CSV bằng Pandas.
2. Hiển thị 5 bản ghi đầu tiên.
3. Kiểm tra số hàng, số cột và kiểu dữ liệu.
4. Kiểm tra dữ liệu thiếu.
5. Đếm số mẫu Normal và Warning.
6. Tính giá trị trung bình, nhỏ nhất và lớn nhất của từng đặc trưng số.
7. Vẽ biểu đồ phân tán nhiệt độ và điện áp, phân biệt hai trạng thái bằng màu sắc.
Gợi ý:
df = pd.read_csv("sensor_ml.csv")print(df.head())print(df.shape)print(df.dtypes)print(df.isna().sum())print(df["Status"].value_counts())print(df.describe())



Vẽ biểu đồ:
for status in df["Status"].unique():    group = df[df["Status"] == status]    plt.scatter(        group["Temperature_C"],        group["Voltage_V"],        label=status    )plt.xlabel("Temperature (°C)")plt.ylabel("Voltage (V)")plt.title("Sensor Data Classification")plt.legend()plt.grid(True)plt.show()



Câu hỏi nhận xét:
- Có bao nhiêu mẫu thuộc mỗi trạng thái?
- Hai trạng thái có phân bố giống nhau không?
- Có thể nhìn biểu đồ để phân loại chính xác mọi mẫu hay không?
- Vì sao cần kiểm tra dữ liệu trước khi huấn luyện?
Thời gian: 15 phút.

BT12.2 – Xác định Features và Labels
Mức độ 2 – Chuẩn bị dữ liệu
Mục tiêu: Hiểu cách tách dữ liệu đầu vào và nhãn đầu ra.

Trong bài toán này:
- Features gồm nhiệt độ, điện áp và độ ẩm.
- Label là trạng thái Normal hoặc Warning.
Yêu cầu:
1. Tạo biến X gồm ba cột đặc trưng.
2. Tạo biến y chứa cột Status.
3. Kiểm tra kích thước của X và y.
4. Kiểm tra một số hàng đầu tiên của X và y.
5. Kiểm tra số lượng nhãn của từng lớp.
6. Giải thích vì sao không đưa cột Status vào X.
Gợi ý:
feature_columns = [    "Temperature_C",    "Voltage_V",    "Humidity_pct"]X = df[feature_columns]y = df["Status"]print(X.head())print(y.head())print(X.shape)print(y.shape)



Kết quả mong đợi:
- X có kích thước 160 × 3.
- y có 160 phần tử.
- X chứa ba thuộc tính đầu vào.
- y chứa nhãn cần dự đoán.
Câu hỏi tư duy:

Nếu đưa cột Status vào X, mô hình sẽ gặp vấn đề gì?

Đáp án mong đợi: mô hình được cung cấp trực tiếp kết quả cần dự đoán trong dữ liệu đầu vào. Đây là hiện tượng rò rỉ thông tin nhãn (Label Leakage), khiến kết quả đánh giá không còn phản ánh khả năng dự đoán thực tế.

Thời gian: 15 phút.

BT12.3 – Chia dữ liệu và chuẩn hóa đặc trưng
Mức độ 3 – Chuẩn bị huấn luyện
Mục tiêu: Hiểu hai thao tác quan trọng trước khi huấn luyện mạng nơ-ron: chia dữ liệu và chuẩn hóa dữ liệu.
Phần A – Chia tập dữ liệu
Yêu cầu:
1. Chia dữ liệu thành tập huấn luyện và tập kiểm tra.
2. Sử dụng tỷ lệ 80% và 20%.
3. Sử dụng random_state=42.
4. Sử dụng stratify=y.
5. In kích thước của bốn tập dữ liệu sau khi chia.
X_train, X_test, y_train, y_test = train_test_split(    X,    y,    test_size=0.2,    random_state=42,    stratify=y)print(X_train.shape)print(X_test.shape)print(y_train.shape)print(y_test.shape)



Kết quả mong đợi:
Tập dữ liệu	Số mẫu
X_train	128
X_test	32
y_train	128
y_test	32

Phần B – Chuẩn hóa dữ liệu
Các đặc trưng có đơn vị và khoảng giá trị khác nhau:
- Nhiệt độ: khoảng 20–42 °C.
- Điện áp: khoảng 0.8–3.2 V.
- Độ ẩm: khoảng 35–90%.
Nếu đưa trực tiếp các giá trị này vào mạng nơ-ron, các đặc trưng có thang đo lớn có thể ảnh hưởng đến quá trình tối ưu.

Sử dụng StandardScaler:
scaler = StandardScaler()X_train_scaled = scaler.fit_transform(X_train)X_test_scaled = scaler.transform(X_test)



Cần giải thích rõ:
- fit_transform() tính tham số chuẩn hóa từ tập huấn luyện và biến đổi tập này.
- transform() sử dụng chính tham số đã học để biến đổi tập kiểm tra.
- Không được fit_transform() riêng trên tập kiểm tra, vì như vậy thông tin từ tập kiểm tra đã tham gia vào quá trình chuẩn bị mô hình.
Câu hỏi tư duy:

Tại sao phải chuẩn hóa dữ liệu trước khi huấn luyện MLP? Tại sao không tính tham số chuẩn hóa trên toàn bộ dữ liệu trước khi chia tập?

Thời gian: 20 phút.

BT12.4 – Huấn luyện mạng nơ-ron MLP
Mức độ 4 – Xây dựng mô hình
Mục tiêu: Làm quen với một mô hình mạng nơ-ron nhiều lớp và quá trình huấn luyện.

Sử dụng dữ liệu đã chuẩn hóa từ BT12.3.

Yêu cầu:
1. Khởi tạo mô hình MLPClassifier.
2. Thiết lập hai lớp ẩn, lần lượt có 16 và 8 neuron.
3. Thiết lập số vòng huấn luyện tối đa.
4. Huấn luyện mô hình bằng tập huấn luyện.
5. In thông tin mô hình và kiểm tra số vòng lặp thực tế.
Gợi ý:
model = MLPClassifier(    hidden_layer_sizes=(16, 8),    activation="relu",    solver="adam",    max_iter=1000,    random_state=42)model.fit(X_train_scaled, y_train)



Giải thích các tham số:
Tham số	Ý nghĩa
hidden_layer_sizes=(16, 8)	Hai lớp ẩn, lần lượt 16 và 8 neuron
activation="relu"	Hàm kích hoạt ReLU
solver="adam"	Phương pháp tối ưu Adam
max_iter=1000	Số vòng lặp tối đa
random_state=42	Cố định yếu tố ngẫu nhiên

Cần nhấn mạnh: số neuron và số lớp ẩn là những tham số cấu hình mô hình. Chúng không phải là số lượng đặc trưng đầu vào.

Sau khi huấn luyện, sinh viên cần hiểu mô hình đã điều chỉnh các trọng số dựa trên dữ liệu huấn luyện để giảm sai số dự đoán.

Câu hỏi tư duy:
- Tại sao mô hình cần nhiều vòng huấn luyện?
- Nếu tăng số neuron hoặc số lớp ẩn thì mô hình luôn tốt hơn không?
- Nếu mô hình chưa hội tụ sau số vòng lặp tối đa thì cần kiểm tra điều gì?
Thời gian: 20 phút.

BT12.5 – Dự đoán và đánh giá mô hình
Bài tập tổng hợp
Mục tiêu: Đánh giá khả năng dự đoán của mô hình trên dữ liệu chưa được sử dụng để huấn luyện.
Phần A – Dự đoán
Sử dụng mô hình đã huấn luyện:
y_pred = model.predict(X_test_scaled)print(y_pred)



Phần B – Đánh giá Accuracy
accuracy = accuracy_score(y_test, y_pred)print("Accuracy:", accuracy)



Phần C – Ma trận nhầm lẫn
cm = confusion_matrix(    y_test,    y_pred,    labels=["Normal", "Warning"])print(cm)



Phần D – Báo cáo phân loại
print(    classification_report(        y_test,        y_pred,        labels=["Normal", "Warning"]    ))



Yêu cầu sinh viên:
1. Dự đoán trạng thái cho tập kiểm tra.
2. Tính Accuracy.
3. Xây dựng ma trận nhầm lẫn.
4. Đọc các chỉ số Precision, Recall và F1-score.
5. Xác định số mẫu Warning bị dự đoán nhầm thành Normal.
6. Nhận xét về khả năng phân loại của mô hình.
Câu hỏi kỹ thuật quan trọng:
- Accuracy cao có đồng nghĩa với mô hình tốt trong mọi trường hợp không?
- Trong hệ thống giám sát, vì sao cần quan tâm đến mẫu Warning bị dự đoán thành Normal?
- Nếu mô hình có Accuracy thấp, cần kiểm tra dữ liệu, nhãn hay cấu trúc mô hình trước?
Thời gian: 25 phút.

5. Bài tập về nhà
Tôi đề xuất 3 bài tập, theo ba mục tiêu: củng cố quy trình, mở rộng khả năng đánh giá mô hình và chuẩn bị tư duy cho việc học sâu.
HW12.1 – Thay đổi cấu hình mạng MLP
Mục tiêu: Hiểu ảnh hưởng của cấu trúc mạng đến kết quả huấn luyện.

Sử dụng lại dữ liệu sensor_ml.csv.

Yêu cầu:

Thử nghiệm ba cấu hình:
Mô hình	Cấu trúc lớp ẩn
MLP 1	(8,)
MLP 2	(16, 8)
MLP 3	(32, 16)

Sinh viên thực hiện:
1. Huấn luyện ba mô hình trên cùng tập huấn luyện.
2. Sử dụng cùng tập kiểm tra.
3. Tính Accuracy của từng mô hình.
4. So sánh số vòng lặp huấn luyện.
5. Nhận xét sự khác biệt giữa các cấu hình.
Câu hỏi mở rộng:

Mô hình có nhiều neuron và nhiều lớp hơn có luôn cho kết quả tốt hơn không? Vì sao?

Không yêu cầu sinh viên phải tìm ra cấu hình tốt nhất. Mục đích là hiểu rằng việc lựa chọn cấu trúc mạng là một vấn đề cần thử nghiệm và đánh giá.
HW12.2 – Đánh giá mô hình theo từng lớp
Mục tiêu: Hiểu sâu hơn về Precision, Recall và F1-score.

Sử dụng mô hình MLP đã huấn luyện ở BT12.4.

Yêu cầu:
1. In ma trận nhầm lẫn.
2. Xác định số mẫu Normal bị phân loại thành Warning.
3. Xác định số mẫu Warning bị phân loại thành Normal.
4. Tính Precision, Recall và F1-score cho lớp Warning.
5. Viết nhận xét về khả năng phát hiện trạng thái Warning.
Câu hỏi tư duy:

Trong hệ thống giám sát cảm biến, trường hợp bỏ sót một mẫu Warning có thể gây hậu quả khác với trường hợp cảnh báo nhầm một mẫu Normal như thế nào?

Qua bài tập này, sinh viên cần hiểu rằng việc đánh giá mô hình phải gắn với mục tiêu ứng dụng, không chỉ nhìn một con số Accuracy.
HW12.3 – Xây dựng quy trình phân loại dữ liệu mới
Mục tiêu: Vận dụng toàn bộ quy trình đã học và bước đầu biết sử dụng mô hình đã huấn luyện để dự đoán dữ liệu mới.

Tạo một tệp new_sensor_data.csv gồm các mẫu đo mới, có các cột:
Temperature_C,Voltage_V,Humidity_pct
26.5,1.35,62
34.5,2.10,75
29.0,2.95,68
37.0,1.80,82


Yêu cầu:
1. Đọc dữ liệu mới bằng Pandas.
2. Kiểm tra tên cột, kiểu dữ liệu và giá trị thiếu.
3. Chọn đúng ba đặc trưng đầu vào.
4. Sử dụng đối tượng scaler đã huấn luyện ở bước trước để chuẩn hóa dữ liệu mới.
5. Sử dụng mô hình model đã huấn luyện để dự đoán.
6. Thêm cột Predicted_Status vào DataFrame.
7. Xuất kết quả thành prediction_result.csv.
Gợi ý:
new_df = pd.read_csv("new_sensor_data.csv")X_new = new_df[    ["Temperature_C", "Voltage_V", "Humidity_pct"]]X_new_scaled = scaler.transform(X_new)new_df["Predicted_Status"] = model.predict(    X_new_scaled)new_df.to_csv(    "prediction_result.csv",    index=False)



Điểm cần nhấn mạnh: Không huấn luyện lại mô hình và không tạo một StandardScaler mới khi xử lý dữ liệu mới. Mô hình và bộ chuẩn hóa phải được sử dụng nhất quán với quá trình huấn luyện.

6. Phân bổ thời gian thực hành
Tổng thời gian thực hành là 3 tiết, mỗi tiết 45 phút.
Tiết	Nội dung	Thời gian
Tiết 1	BT12.1 – Khảo sát dữ liệu	15 phút
	BT12.2 – Xác định X và y	15 phút
	BT12.3 – Chia và chuẩn hóa dữ liệu	15 phút
Tiết 2	Hoàn thiện BT12.3	10 phút
	BT12.4 – Huấn luyện MLP	25 phút
	Kiểm tra kết quả huấn luyện	10 phút
Tiết 3	BT12.5 – Dự đoán	10 phút
	Đánh giá Accuracy và Confusion Matrix	20 phút
	Hoàn thiện chương trình tích hợp	10 phút
	Tổng kết học phần	5 phút

Ở tiết 2, giảng viên cần dành thời gian giải thích kết quả huấn luyện, đặc biệt là hiện tượng mô hình chưa hội tụ. Không nên chỉ yêu cầu sinh viên chạy lệnh fit() và chờ kết quả.

7. Đánh giá kết quả thực hành
Đề xuất thang điểm 10 cho sản phẩm tổng hợp:
Tiêu chí	Điểm
Đọc và khảo sát dữ liệu bằng Pandas	1.0
Xác định đúng Features và Labels	1.5
Chia dữ liệu và chuẩn hóa đúng quy trình	1.5
Xây dựng và huấn luyện mô hình MLP	2.0
Dự đoán và đánh giá mô hình	2.0
Giải thích kết quả và nhận xét giới hạn	2.0
Tổng	10.0

Các lỗi cần kiểm tra khi chấm
1. Đưa cột nhãn vào tập đặc trưng X.
2. Không chia tập huấn luyện và kiểm tra.
3. Chuẩn hóa toàn bộ dữ liệu trước khi chia tập.
4. Gọi fit_transform() trên tập kiểm tra.
5. Dự đoán bằng dữ liệu chưa được chuẩn hóa theo đúng bộ scaler.
6. Đánh giá mô hình trên chính dữ liệu huấn luyện.
7. Chỉ báo cáo Accuracy mà không xem xét các mẫu bị phân loại nhầm.
8. Kết luận mô hình tốt chỉ từ một lần chạy mà không xem xét dữ liệu và cách chia tập.

8. Bài toán tích hợp cuối học phần
Tôi cho rằng Buổi 12 nên có thêm một sản phẩm tổng hợp để sinh viên nhìn lại toàn bộ kiến thức Python đã học.

Tên sản phẩm: Xây dựng chương trình phân tích và phân loại dữ liệu cảm biến.
Quy trình xử lý dữ liệu hoàn chỉnh
1. Nhập dữ liệu
   
   Đọc dữ liệu đo lường từ tệp CSV bằng Pandas.
2. Kiểm tra dữ liệu
   
   Kiểm tra kiểu dữ liệu, dữ liệu thiếu và giá trị không hợp lệ.
3. Xử lý dữ liệu
   
   Lọc, chọn thuộc tính, thống kê bằng NumPy và Pandas.
4. Trực quan hóa
   
   Sử dụng Matplotlib để quan sát phân bố và xu hướng dữ liệu.
5. Chuẩn bị dữ liệu học máy
   
   Xác định Features, Labels, chia tập và chuẩn hóa.
6. Huấn luyện mô hình
   
   Sử dụng MLP để học mối quan hệ giữa dữ liệu đầu vào và nhãn.
7. Đánh giá và dự đoán
   
   Sử dụng Accuracy, Confusion Matrix và dự đoán dữ liệu mới.

Sản phẩm cuối cùng gồm:
- Mã nguồn Python.
- Tệp dữ liệu đầu vào.
- Biểu đồ khảo sát dữ liệu.
- Bảng kết quả thống kê.
- Kết quả đánh giá mô hình.
- Báo cáo ngắn về quy trình và kết quả.

9. Những nội dung cần giới hạn trong Buổi 12
Đây là phần tôi muốn cân nhắc kỹ để tránh làm quá tải chương trình.
Nội dung	Đề xuất
Phân biệt lập trình quy tắc và học máy	Bắt buộc
Features và Labels	Bắt buộc
Training và Testing	Bắt buộc
Chuẩn hóa dữ liệu	Bắt buộc
MLP và neuron	Bắt buộc ở mức nguyên lý
Huấn luyện và dự đoán	Bắt buộc
Accuracy, Confusion Matrix	Bắt buộc
Backpropagation	Giải thích nguyên lý
CNN, xử lý ảnh	Không đưa vào
RNN, LSTM, Transformer	Không đưa vào
TensorFlow, PyTorch	Chưa thực hành
Tự lập trình mạng nơ-ron từ đầu	Không yêu cầu

Đặc biệt, không nên đưa CNN hoặc xử lý ảnh vào buổi cuối. Điều đó sẽ làm chương trình chuyển hướng khỏi mục tiêu xử lý dữ liệu kỹ thuật và khiến sinh viên không đủ thời gian hiểu quy trình học máy cơ bản.

10. Nhìn lại lộ trình 12 buổi
Với Buổi 12, chúng ta có thể khép lại lộ trình theo hướng phát triển năng lực từng bước:
Giai đoạn	Buổi	Trọng tâm
Nền tảng Python	1–3	Biến, kiểu dữ liệu, điều kiện, vòng lặp
Tổ chức chương trình	4–5	Hàm, cấu trúc dữ liệu, xử lý tệp
Xử lý dữ liệu kỹ thuật	6–7	Xử lý chuỗi, dữ liệu và tổ chức chương trình
Tính toán dữ liệu	8–9	NumPy, lọc và thống kê
Trực quan hóa	10	Matplotlib
Quản lý dữ liệu	11	Pandas
Tích hợp và ứng dụng	12	Phân tích dữ liệu, nhập môn ML/DL

Bảng này thể hiện các nhóm nội dung ở mức tổng quát; tên và phạm vi chính xác của Buổi 1–7 vẫn cần đối chiếu với bộ 9 Lab đã biên soạn.
11. Nhận xét và định hướng hoàn thiện
Theo tôi, Buổi 12 cần đạt ba kết quả quan trọng.

Thứ nhất – Sinh viên hiểu được một quy trình xử lý dữ liệu hoàn chỉnh.

Không chỉ biết từng thư viện riêng lẻ, sinh viên phải biết khi nào dùng Pandas, khi nào dùng NumPy, khi nào dùng Matplotlib và khi nào cần đến mô hình học máy.

Thứ hai – Sinh viên hiểu bản chất của học máy, không chỉ biết gọi thư viện.

Cần hiểu dữ liệu đầu vào, nhãn, huấn luyện, kiểm tra, dự đoán và đánh giá. MLP là ví dụ giúp sinh viên bước đầu tiếp cận học sâu mà không phải học quá nhiều toán và thuật toán cùng lúc.

Thứ ba – Sinh viên có khả năng tiếp tục tự học.

Sau học phần, sinh viên nên có đủ nền tảng để tiếp tục học:
- Phân tích dữ liệu kỹ thuật bằng Python.
- Machine Learning cơ bản.
- Neural Network và Deep Learning.
- Xử lý dữ liệu cảm biến và ứng dụng trong hệ thống nhúng.
Một lưu ý chuyên môn quan trọng: bộ dữ liệu mô phỏng trong bài học có nhãn được tạo từ quy tắc định trước. Vì vậy, Accuracy cao chỉ chứng minh mô hình có khả năng tái tạo quy tắc trên bộ dữ liệu đó, không chứng minh mô hình có thể chẩn đoán lỗi cảm biến trong thực tế. Khi chuyển sang bài toán thực tế, cần có dữ liệu đo đáng tin cậy và nhãn được xác định dựa trên quy trình kỹ thuật phù hợp.

Theo tôi, đây là giới hạn cần giữ để Buổi 12 vừa có tính ứng dụng, vừa không tạo cho sinh viên nhận thức sai về năng lực của học sâu.

Đề xuất của tôi: Sau khi thống nhất Buổi 12, bước tiếp theo nên là rà soát lại toàn bộ 12 buổi theo ba tiêu chí: mức độ kiến thức, khối lượng bài tập và sự kế thừa giữa các buổi. Đặc biệt cần kiểm tra xem kiến thức nào được giới thiệu, kiến thức nào được luyện tập và kiến thức nào thực sự được vận dụng độc lập. Như vậy, chúng ta mới đánh giá được tính khả thi của toàn bộ chương trình 12 buổi.