BUỔI 8 – NUMPY: MẢNG SỐ, VECTƠ HÓA VÀ XỬ LÝ DỮ LIỆU ĐO
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành · Ngữ cảnh: dữ liệu cảm biến, ADC, điện áp và nhiệt độ
I. Định vị Buổi 8 trong lộ trình 12 buổi
Theo lộ trình đã điều chỉnh, Buổi 7 là bước hoàn thiện năng lực xử lý dữ liệu bằng Python thuần; Buổi 8 chuyển sang NumPy để xử lý mảng số hiệu quả hơn. Buổi 9 sẽ tiếp tục khai thác Boolean Mask, lọc và nhận diện giá trị bất thường theo tiêu chí. Buổi 10 mới tập trung vào Matplotlib; Pandas được bố trí sau đó. Văn bản đã dán (1)(2).txt


Vì vậy, Buổi 8 không nên biến thành một buổi giới thiệu toàn bộ NumPy. Trọng tâm cần giới hạn ở:
1. Hiểu ndarray và sự khác biệt giữa List Python với mảng NumPy.
2. Tạo mảng, xem thuộc tính và truy cập phần tử.
3. Thực hiện phép toán theo phần tử bằng vector hóa.
4. Chuyển đổi một dãy ADC thành dãy điện áp.
5. Tính toán thống kê cơ bản trên mảng.
6. Làm quen Boolean Mask ở mức nhận biết, chuẩn bị cho Buổi 9.
Sản phẩm cuối buổi: Sinh viên có thể viết một chương trình NumPy xử lý dãy dữ liệu ADC, chuyển đổi thành điện áp, tính thống kê và kiểm tra kết quả với chương trình Python thuần đã học.
1. Mục tiêu đầu ra
Sau buổi học, sinh viên có thể:
Nhóm năng lực	Yêu cầu cần đạt
Nhận biết mảng	Phân biệt List và ndarray; hiểu kiểu dữ liệu phần tử
Tạo mảng	Tạo mảng từ List và một số cách sinh dãy cơ bản
Truy cập	Sử dụng chỉ số, slicing và thuộc tính shape, size, ndim, dtype
Tính toán	Thực hiện phép toán theo phần tử
Vector hóa	Thay thế vòng lặp Python bằng phép toán trên mảng
Kỹ thuật	Chuyển ADC 12-bit thành điện áp
Thống kê	Tính tổng, trung bình, nhỏ nhất, lớn nhất và độ lệch chuẩn
Kiểm chứng	So sánh kết quả NumPy với cách tính Python thuần

2. Kiến thức đầu vào và giới hạn
Sinh viên cần biết:
- Biến, kiểu dữ liệu, List, vòng lặp và hàm.
- Cách đọc dữ liệu TXT/CSV và kiểm tra dữ liệu ở các buổi trước.
- Cách tính tổng, trung bình, min/max và lọc dữ liệu bằng Python thuần.
- Công thức chuyển ADC sang điện áp.
Trong Buổi 8 sử dụng:
import numpy as np



Các nội dung bắt buộc:
- np.array()
- np.arange(), np.linspace() ở mức cơ bản.
- ndim, shape, size, dtype.
- Truy cập chỉ số và slicing.
- Phép toán giữa mảng với số và giữa hai mảng cùng kích thước.
- np.sum(), np.mean(), np.min(), np.max(), np.std().
- Boolean Mask ở mức nhập môn.
Chưa yêu cầu trong Buổi 8:
- Pandas, DataFrame, groupby().
- Matplotlib và thiết kế biểu đồ.
- np.convolve() nếu đã được bố trí ở buổi trước.
- Xử lý ảnh, OpenCV, CNN.
- Machine Learning, Deep Learning.
- Các phép toán ma trận nâng cao, đại số tuyến tính và tối ưu hiệu năng chuyên sâu.
II. Nội dung lý thuyết – 45 phút
1. Vì sao cần NumPy?
Ở các buổi trước, sinh viên sử dụng List và vòng lặp để xử lý dữ liệu đo.

Ví dụ:
adc_values = [1250, 2100, 3050, 4095, 0]voltages = []for adc in adc_values:    voltage = adc / 4095 * 3.3    voltages.append(voltage)



Cách làm này đúng, dễ hiểu và phù hợp với các bài toán nhỏ. Tuy nhiên, khi số lượng mẫu đo tăng lên, việc thực hiện các phép tính lặp đi lặp lại bằng vòng lặp Python có thể trở nên dài dòng và kém hiệu quả.

NumPy cung cấp kiểu mảng số ndarray, cho phép thực hiện phép toán trên toàn bộ mảng mà không cần viết vòng lặp Python tường minh.
import numpy as npadc_values = np.array([1250, 2100, 3050, 4095, 0])voltages = adc_values / 4095 * 3.3print(voltages)



Điểm cần nhấn mạnh: NumPy không làm thay đổi bản chất bài toán kỹ thuật. Nó cung cấp cách biểu diễn và xử lý dữ liệu số thuận tiện hơn.
2. List Python và ndarray
Đây là nội dung cần giải thích kỹ, không nên chỉ giới thiệu cú pháp.

List Python:
adc_list = [1250, 2100, 3050, 4095]



List có thể chứa các phần tử thuộc nhiều kiểu dữ liệu:
data = [1250, 25.6, "ST01"]



NumPy ndarray:
adc_array = np.array([1250, 2100, 3050, 4095])



Mảng NumPy thường được sử dụng cho dữ liệu số có kiểu dữ liệu đồng nhất. Kiểu dữ liệu được thể hiện qua thuộc tính dtype.

Ví dụ:
values = np.array([10, 20, 30, 40])print(values)print(values.dtype)



Khi cần lưu dữ liệu số thực:
temperatures = np.array([25.6, 26.1, 27.4], dtype=float)



Cần làm rõ:
- List là cấu trúc dữ liệu tổng quát của Python.
- ndarray là cấu trúc mảng nhiều chiều được thiết kế cho tính toán số.
- NumPy hỗ trợ phép toán trực tiếp trên toàn bộ mảng.
- Việc chuyển List sang ndarray không có nghĩa là mọi thao tác List đều giống thao tác ndarray.
3. Tạo mảng NumPy
Các cách tạo mảng cần giới thiệu:

Tạo từ List:
values = np.array([10, 20, 30, 40])



Tạo dãy cách đều bằng arange():
samples = np.arange(0, 10, 1)



Kết quả:
[0 1 2 3 4 5 6 7 8 9]


Tạo dãy có số lượng điểm xác định bằng linspace():
time = np.linspace(0, 1, 6)



Kết quả:
[0.  0.2 0.4 0.6 0.8 1. ]


Giải thích sự khác nhau:
- arange(start, stop, step): xác định bước nhảy.
- linspace(start, stop, num): xác định số điểm cần tạo.
Trong ngữ cảnh kỹ thuật, linspace() thuận tiện khi tạo trục thời gian hoặc các điểm lấy mẫu trong một khoảng xác định.

Không cần giới thiệu quá nhiều hàm tạo mảng trong tiết này.
4. Thuộc tính của ndarray
Ví dụ:
values = np.array([10, 20, 30, 40])print(values.ndim)print(values.shape)print(values.size)print(values.dtype)



Ý nghĩa:
Thuộc tính	Ý nghĩa
ndim	Số chiều của mảng
shape	Kích thước theo từng chiều
size	Tổng số phần tử
dtype	Kiểu dữ liệu của phần tử

Với mảng trên:
- ndim = 1
- shape = (4,)
- size = 4
Giảng viên nên giải thích shape là thông tin rất quan trọng khi làm việc với dữ liệu nhiều chiều. Sinh viên cần hiểu (4,) biểu diễn mảng một chiều có bốn phần tử, không phải ma trận có bốn hàng.
5. Truy cập phần tử và slicing
values = np.array([1200, 1800, 2500, 3000, 3500])print(values[0])print(values[-1])print(values[1:4])



Kết quả:
1200
3500
[1800 2500 3000]


Cần nhấn mạnh rằng cách truy cập bằng chỉ số và slicing khá tương đồng với List Python đã học. Đây là điểm thuận lợi để sinh viên chuyển từ Python thuần sang NumPy.
6. Vector hóa – nội dung trọng tâm
Vector hóa là cách thực hiện phép toán trên toàn bộ mảng thay vì viết vòng lặp Python để xử lý từng phần tử.

Ví dụ với List:
adc_values = [1000, 2000, 3000]voltages = []for adc in adc_values:    voltages.append(adc / 4095 * 3.3)



Với NumPy:
adc_values = np.array([1000, 2000, 3000])voltages = adc_values / 4095 * 3.3



Kết quả về mặt toán học tương đương.

Các phép toán thường dùng:
values = np.array([10, 20, 30])print(values + 5)print(values * 2)print(values / 10)print(values ** 2)



Kết quả:
[15 25 35]
[20 40 60]
[1. 2. 3.]
[100 400 900]


Phép toán giữa hai mảng:
adc_a = np.array([1000, 2000, 3000])adc_b = np.array([100, 200, 300])difference = adc_a - adc_b



Kết quả:
[ 900 1800 2700]


Ở mức này, chỉ yêu cầu sinh viên làm việc với hai mảng có cùng kích thước. Chưa cần giảng sâu về broadcasting.
7. Chuyển đổi ADC sang điện áp bằng NumPy
Đây là ví dụ xuyên suốt, kết nối trực tiếp với kiến thức chuyên ngành.

Giả thiết:
- ADC 12-bit.
- Giá trị số từ 0 đến 4095.
- Điện áp tham chiếu 3.3 V.
Công thức:
\[
V=\frac{ADC}{4095}\times3.3
\]

Với một dãy ADC:
adc_values = np.array([1250, 2100, 3050, 4095, 0])voltages = adc_values / 4095 * 3.3



Không cần viết vòng lặp. NumPy thực hiện phép tính cho tất cả phần tử.

Giảng viên cần làm rõ:
- Phép chia được thực hiện trên từng phần tử.
- Kết quả là một ndarray mới.
- Mảng ADC ban đầu không bị thay đổi bởi phép tính trên.
- Giá trị ADC bằng 0 cho điện áp 0 V.
- Giá trị ADC bằng 4095 cho điện áp 3.3 V theo mô hình lý tưởng.
8. Thống kê trên mảng
Các hàm thống kê cơ bản:
values = np.array([25.6, 27.4, 24.8, 31.2, 28.5])print(np.sum(values))print(np.mean(values))print(np.min(values))print(np.max(values))print(np.std(values))



Ý nghĩa:
Hàm	Ý nghĩa
np.sum()	Tổng
np.mean()	Trung bình
np.min()	Nhỏ nhất
np.max()	Lớn nhất
np.std()	Độ lệch chuẩn

Ở Buổi 8, sử dụng np.std() với mặc định ddof=0, tức độ lệch chuẩn của toàn bộ tập dữ liệu đang xét. Chưa cần đi sâu vào ước lượng độ lệch chuẩn mẫu.

Một lưu ý quan trọng: NumPy không tự kiểm tra dữ liệu có ý nghĩa vật lý hay không. Nếu mảng chứa giá trị ADC ngoài miền, phép tính vẫn có thể thực hiện. Việc kiểm tra dữ liệu đầu vào vẫn cần được kế thừa từ các buổi Python thuần.
9. Làm quen Boolean Mask
Boolean Mask là cách tạo mặt nạ logic từ điều kiện trên mảng.

Ví dụ:
temperatures = np.array([25.1, 28.5, 31.2, 29.0, 35.0])mask = temperatures > 30print(mask)



Kết quả:
[False False  True False  True]


Mặt nạ này có thể dùng để lấy các phần tử thỏa mãn điều kiện:
high_values = temperatures[mask]print(high_values)



Kết quả:
[31.2 35. ]


Ở Buổi 8 chỉ giới thiệu ý tưởng và một ví dụ ngắn. Các bài toán lọc nhiều điều kiện, đếm, phát hiện bất thường và đánh giá dữ liệu sẽ được triển khai đầy đủ ở Buổi 9 để tránh quá tải.
III. Ví dụ minh họa của giảng viên
VD8.1 – Tạo và quan sát mảng dữ liệu ADC
import numpy as npadc_values = np.array([1250, 2100, 3050, 4095, 0])print("Array:", adc_values)print("Dimension:", adc_values.ndim)print("Shape:", adc_values.shape)print("Size:", adc_values.size)print("Data type:", adc_values.dtype)



Mục đích: sinh viên nhận biết cấu trúc ndarray trước khi tính toán.
VD8.2 – Truy cập và cắt mảng
adc_values = np.array([1250, 2100, 3050, 4095, 0, 2750])print("First sample:", adc_values[0])print("Last sample:", adc_values[-1])print("First three samples:", adc_values[:3])print("Middle samples:", adc_values[2:5])



Mục đích: kết nối kỹ thuật slicing của List với ndarray.
VD8.3 – Chuyển ADC sang điện áp
import numpy as npadc_values = np.array([1250, 2100, 3050, 4095, 0, 2750, 3300, 1800])voltages = adc_values / 4095 * 3.3print("ADC:", adc_values)print("Voltage:", np.round(voltages, 3))



Kết quả:
[1.007 1.692 2.458 3.3   0.    2.216 2.659 1.451]


Mục đích: làm rõ vector hóa và phép toán trên toàn bộ mảng.
VD8.4 – Thống kê dãy điện áp
import numpy as npadc_values = np.array([1250, 2100, 3050, 4095, 0, 2750, 3300, 1800])voltages = adc_values / 4095 * 3.3print(f"Mean: {np.mean(voltages):.3f} V")print(f"Min: {np.min(voltages):.3f} V")print(f"Max: {np.max(voltages):.3f} V")print(f"Std: {np.std(voltages):.3f} V")



Kết quả tham chiếu:
- Trung bình: 1.848 V.
- Nhỏ nhất: 0.000 V.
- Lớn nhất: 3.300 V.
- Độ lệch chuẩn: khoảng 0.999 V.
VD8.5 – Làm quen Boolean Mask
temperatures = np.array([24.5, 25.0, 31.2, 28.5, 35.0,                         29.0, 32.5, 26.0, 38.0, 27.5])mask = temperatures > 30print("Mask:", mask)print("High temperatures:", temperatures[mask])



Kết quả:
High temperatures: [31.2 35.  32.5 38. ]


Mục đích: chuẩn bị cho Buổi 9, không mở rộng thành bài phân tích bất thường nhiều điều kiện trong buổi này.
IV. Bài tập thực hành trên lớp
Bài tập được thiết kế theo tiến trình: nhận biết mảng → thao tác mảng → vector hóa → thống kê → kiểm chứng kết quả. Sinh viên làm cá nhân và sử dụng Jupyter Notebook hoặc VS Code.

Mỗi bài cần yêu cầu sinh viên giải thích kết quả, không chỉ chạy mã nguồn.
BT8.1 – Tạo mảng và khảo sát thuộc tính
Mức 1 – Cơ bản
Bối cảnh: Một bộ ADC ghi nhận các giá trị số của tín hiệu điện áp.

Dữ liệu:
adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]



Yêu cầu:
1. Import NumPy.
2. Chuyển List thành ndarray.
3. In mảng và kiểu dữ liệu.
4. In ndim, shape, size, dtype.
5. Tạo một mảng số thực chứa các giá trị nhiệt độ [25.6, 27.4, 24.8, 31.2].
6. So sánh kiểu dữ liệu của hai mảng.
7. Giải thích vì sao mảng ADC và mảng nhiệt độ có thể có dtype khác nhau.
Mã tham khảo:
import numpy as npadc_list = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]adc_array = np.array(adc_list)temperature_array = np.array(    [25.6, 27.4, 24.8, 31.2],    dtype=float)print("ADC array:", adc_array)print("ADC dimension:", adc_array.ndim)print("ADC shape:", adc_array.shape)print("ADC size:", adc_array.size)print("ADC dtype:", adc_array.dtype)print("Temperature array:", temperature_array)print("Temperature dtype:", temperature_array.dtype)



Kết quả mong đợi:
- Mảng ADC có 8 phần tử, một chiều.
- shape = (8,), size = 8.
- Mảng nhiệt độ có 4 phần tử, một chiều.
- Mảng ADC có kiểu số nguyên; mảng nhiệt độ có kiểu số thực.
Chấm 10 điểm: tạo mảng 2; thuộc tính 4; tạo mảng số thực 2; giải thích 2.
BT8.2 – Truy cập và trích xuất dữ liệu từ mảng
Mức 1 – Cơ bản
Bối cảnh: Một cảm biến gửi liên tiếp 10 mẫu ADC.

Dữ liệu:
adc_values = np.array([    1200, 1350, 1480, 1600, 1750,    1900, 2100, 2250, 2400, 2550])



Yêu cầu:
1. In mẫu đầu tiên và mẫu cuối cùng.
2. Lấy 3 mẫu đầu tiên.
3. Lấy các mẫu từ vị trí 3 đến vị trí 6.
4. Lấy 4 mẫu cuối cùng.
5. Tạo một mảng mới chứa các mẫu ở vị trí chẵn.
6. Giải thích ý nghĩa của chỉ số bắt đầu và kết thúc trong slicing.
Mã tham khảo:
print("First:", adc_values[0])print("Last:", adc_values[-1])print("First three:", adc_values[:3])print("Samples 3 to 6:", adc_values[3:7])print("Last four:", adc_values[-4:])print("Even-index samples:", adc_values[::2])



Kết quả tham chiếu:
First: 1200
Last: 2550
First three: [1200 1350 1480]
Samples 3 to 6: [1600 1750 1900 2100]
Last four: [2100 2250 2400 2550]
Even-index samples: [1200 1480 1750 2100 2400]


Lưu ý: vị trí trong slicing bắt đầu từ 0 và điểm kết thúc không được lấy.

Chấm 10 điểm: truy cập 2; slicing 4; tạo mảng con 2; giải thích 2.
BT8.3 – Chuyển đổi dãy ADC sang điện áp bằng vector hóa
Mức 2 – Vận dụng
Bối cảnh: Bộ chuyển đổi ADC 12-bit, điện áp tham chiếu 3.3 V.

Dữ liệu:
adc_values = np.array([    1250, 2100, 3050, 4095,    0, 2750, 3300, 1800])



Yêu cầu:
1. Viết chương trình chuyển toàn bộ dãy ADC thành điện áp.
2. Không sử dụng vòng lặp for để thực hiện phép chuyển đổi.
3. In mảng điện áp với 3 chữ số thập phân.
4. Kiểm tra giá trị điện áp tương ứng với ADC bằng 0 và 4095.
5. Giải thích tại sao phép toán trên ndarray có thể thực hiện cho toàn bộ phần tử.
Mã tham khảo:
import numpy as npadc_values = np.array([    1250, 2100, 3050, 4095,    0, 2750, 3300, 1800])voltages = adc_values / 4095 * 3.3print("ADC values:", adc_values)print("Voltages:", np.round(voltages, 3))



Kết quả tham chiếu:
ADC	Điện áp (V)
1250	1.007
2100	1.692
3050	2.458
4095	3.300
0	0.000
2750	2.216
3300	2.659
1800	1.451

Chấm 10 điểm: chuyển List/khai báo mảng 2; công thức đúng 3; vector hóa 2; kết quả 2; giải thích 1.
BT8.4 – Thống kê dữ liệu đo bằng NumPy
Mức 2 – Vận dụng
Bối cảnh: Một cảm biến nhiệt độ ghi nhận 10 mẫu trong một khoảng thời gian.

Dữ liệu:
temperatures = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])



Yêu cầu:
1. Tính số lượng mẫu.
2. Tính tổng và nhiệt độ trung bình.
3. Tìm nhiệt độ nhỏ nhất và lớn nhất.
4. Tính độ lệch chuẩn.
5. Làm tròn các kết quả để dễ đọc.
6. So sánh với cách tính bằng vòng lặp Python thuần đã học.
7. Giải thích ý nghĩa của giá trị trung bình và độ lệch chuẩn trong dữ liệu đo.
Mã tham khảo:
import numpy as nptemperatures = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])print("Number of samples:", temperatures.size)print("Total:", np.sum(temperatures))print("Mean:", np.mean(temperatures))print("Minimum:", np.min(temperatures))print("Maximum:", np.max(temperatures))print("Standard deviation:", np.std(temperatures))



Kết quả tham chiếu:
Đại lượng	Kết quả
Số mẫu	10
Tổng	297.2
Trung bình	29.72 °C
Nhỏ nhất	24.5 °C
Lớn nhất	38.0 °C
Độ lệch chuẩn tổng thể	Khoảng 4.20 °C

Lưu ý: độ lệch chuẩn mô tả mức độ phân tán của các mẫu quanh giá trị trung bình. Nó không tự xác định mẫu nào là lỗi hoặc bất thường.

Chấm 10 điểm: số mẫu 1; tổng và trung bình 3; min/max 2; độ lệch chuẩn 2; nhận xét 2.
BT8.5 – Kiểm chứng kết quả Python thuần và NumPy
Mức 3 – Tích hợp và kiểm chứng
Bối cảnh: Sinh viên đã giải bài toán thống kê ADC bằng vòng lặp Python ở các buổi trước. Nay thực hiện lại bằng NumPy.

Dữ liệu:
adc_values = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]



Yêu cầu:
1. Tính tổng ADC bằng vòng lặp Python.
2. Tính tổng ADC bằng NumPy.
3. Tính trung bình theo hai cách.
4. Chuyển ADC thành điện áp bằng hai cách.
5. So sánh kết quả.
6. Sử dụng np.testing.assert_allclose() để kiểm tra hai dãy điện áp tương đương.
7. Viết nhận xét ngắn về ưu điểm của NumPy và trường hợp Python thuần vẫn phù hợp.
Mã tham khảo:
import numpy as npadc_list = [1250, 2100, 3050, 4095, 0, 2750, 3300, 1800]# Python thuầntotal_python = 0voltage_python = []for adc in adc_list:    total_python += adc    voltage_python.append(adc / 4095 * 3.3)average_python = total_python / len(adc_list)# NumPyadc_array = np.array(adc_list)total_numpy = np.sum(adc_array)average_numpy = np.mean(adc_array)voltage_numpy = adc_array / 4095 * 3.3print("Python total:", total_python)print("NumPy total:", total_numpy)print("Python average:", average_python)print("NumPy average:", average_numpy)np.testing.assert_allclose(    voltage_python,    voltage_numpy)print("Voltage results are equivalent.")



Kết quả tham chiếu:
Đại lượng	Python thuần	NumPy
Tổng ADC	18345	18345
Trung bình ADC	2293.125	2293.125
Trung bình điện áp	Khoảng 1.848 V	Khoảng 1.848 V

Điểm cần nhấn mạnh: mục đích không phải chứng minh NumPy luôn nhanh hơn trong mọi trường hợp. Với vài mẫu đo, sự khác biệt thời gian có thể không đáng kể. Giá trị quan trọng của NumPy là cách biểu diễn mảng và thực hiện phép toán số đồng nhất, gọn và thuận tiện khi dữ liệu tăng lên.

Chấm 10 điểm: Python thuần 2; NumPy 3; so sánh 2; kiểm chứng 2; nhận xét 1.
V. Bài tập về nhà
Bài tập về nhà tiếp tục ba mục tiêu: củng cố kỹ thuật NumPy, mở rộng dữ liệu đo và tạo cầu nối cho Buổi 9. Không yêu cầu sinh viên học trước Pandas hoặc Matplotlib.
HW8.1 – Phân tích một bộ dữ liệu ADC bằng NumPy
Vai trò: Củng cố và tối ưu.

Dữ liệu:
adc_values = np.array([    1250, 2100, 3050, 4095, 0,    2750, 3300, 1800, 2600, 2900,    1500, 3500])



Yêu cầu:
1. In các thuộc tính cơ bản của mảng.
2. Chuyển ADC sang điện áp.
3. Tính tổng, trung bình, min, max và độ lệch chuẩn ADC.
4. Tính trung bình điện áp.
5. In kết quả với đơn vị và số chữ số thập phân phù hợp.
6. Kiểm tra hai trường hợp biên ADC = 0 và ADC = 4095.
7. Viết nhận xét 3–5 câu về kết quả.
Kết quả tham chiếu:

Kết quả được tính theo dữ liệu 12 mẫu đã cho.
Đại lượng	Kết quả
Số mẫu	12
Tổng ADC	31420
Trung bình ADC	2618.333
Min ADC	0
Max ADC	4095
Trung bình điện áp	Khoảng 2.111 V
Min điện áp	0.000 V
Max điện áp	3.300 V

HW8.2 – Phân tích dữ liệu nhiệt độ của nhiều lần đo
Vai trò: Mở rộng thao tác mảng và thống kê.

Dữ liệu:
temperature = np.array([    25.1, 25.4, 25.7, 26.0, 26.2,    26.5, 26.8, 27.0, 27.4, 27.8,    28.1, 28.5])



Yêu cầu:
1. Tạo mảng thời gian gồm 12 điểm, cách đều trong khoảng 0–11 phút bằng np.arange().
2. Tính nhiệt độ trung bình.
3. Tính min, max và độ lệch chuẩn.
4. Tính độ thay đổi giữa mẫu cuối và mẫu đầu.
5. Tạo một mảng mới chứa nhiệt độ sau khi trừ đi giá trị trung bình.
6. Giải thích ý nghĩa của phép trừ giá trị trung bình đối với dãy dữ liệu.
Gợi ý:
centered_temperature = temperature - np.mean(temperature)



Đây là thao tác dịch chuyển dữ liệu quanh giá trị trung bình, chưa phải chuẩn hóa theo độ lệch chuẩn.
HW8.3 – Chuẩn bị cho Boolean Mask ở Buổi 9
Vai trò: Cầu nối sang bài học tiếp theo.

Dữ liệu:
temperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])



Yêu cầu:
1. Tạo mặt nạ cho điều kiện nhiệt độ lớn hơn 30 °C.
2. In mặt nạ Boolean.
3. Sử dụng mặt nạ để lấy các giá trị thỏa điều kiện.
4. Đếm số phần tử thỏa điều kiện.
5. Giải thích sự khác nhau giữa mảng dữ liệu và mảng Boolean.
Kết quả tham chiếu:
[31.2 35.  32.5 38. ]


Số mẫu lớn hơn 30 °C là 4.

Chưa yêu cầu xử lý nhiều điều kiện kết hợp, thay thế giá trị bất thường hoặc xóa dữ liệu. Các thao tác đó thuộc nội dung trọng tâm của Buổi 9.
VI. Chuẩn dữ liệu và quy tắc kỹ thuật
Để các bài tập trong Buổi 8 và các buổi tiếp theo thống nhất, cần giữ một quy ước dữ liệu chung.
1. Quy ước dữ liệu ADC
Thuộc tính	Quy ước
Độ phân giải	12 bit
Giá trị ADC nhỏ nhất	0
Giá trị ADC lớn nhất	4095
Điện áp tham chiếu	3.3 V
Kiểu dữ liệu ADC	Số nguyên
Kiểu dữ liệu điện áp	Số thực
Công thức chuyển đổi	\(V=ADC/4095\times3.3\)

2. Quy tắc khi sử dụng NumPy
1. Kiểm tra dữ liệu đầu vào trước khi đưa vào mảng tính toán.
2. Không coi việc NumPy thực hiện được phép toán là bằng chứng dữ liệu hợp lệ.
3. Giữ dữ liệu gốc khi thực hiện phép biến đổi.
4. Phân biệt mảng đầu vào và mảng kết quả.
5. Ghi rõ đơn vị của dữ liệu và kết quả.
6. Khi so sánh số thực, sử dụng sai số cho phép thay vì so sánh bằng tuyệt đối.
7. Không tự ý xóa hoặc thay thế giá trị bất thường nếu chưa có tiêu chí kỹ thuật.
Ví dụ kiểm tra miền ADC ở mức cơ bản:
adc_values = np.array([1250, 2100, 3050, 4095, 0])valid = np.all((adc_values >= 0) & (adc_values <= 4095))print("ADC data valid:", valid)



Ở Buổi 8, sinh viên chỉ cần hiểu ý nghĩa kiểm tra miền. Việc sử dụng Boolean Mask để lọc, thống kê và xử lý dữ liệu bất thường sẽ được phát triển ở Buổi 9.
3. Một số trường hợp cần kiểm thử
Trường hợp	Dữ liệu	Kết quả mong đợi
Bình thường	[1250, 2100, 3050]	Mảng hợp lệ
Biên dưới	[0]	Điện áp 0 V
Biên trên	[4095]	Điện áp 3.3 V
Một phần tử	[2500]	Mảng một chiều, size=1
Mảng rỗng	[]	Không tính trung bình; cần xử lý riêng
Ngoài miền	[5000]	Dữ liệu không hợp lệ theo quy ước ADC
Số âm	[-10]	Dữ liệu không hợp lệ theo quy ước ADC

Đặc biệt, với mảng rỗng, các hàm thống kê có thể trả về giá trị không có ý nghĩa hoặc phát sinh cảnh báo. Sinh viên cần kiểm tra size trước khi tính toán.
VII. Hướng dẫn tổ chức thực hành
Tổng thời lượng thực hành: 3 tiết, tương ứng khoảng 150 phút.
Tiết thực hành 1 – Làm quen với ndarray
Mục tiêu: Nắm được cấu trúc mảng
Thời gian	Nội dung
5 phút	Khởi tạo Notebook, import NumPy
20 phút	BT8.1 – Tạo mảng và khảo sát thuộc tính
20 phút	BT8.2 – Truy cập và slicing
5 phút	Kiểm tra nhanh và tổng kết

Giảng viên cần quan sát sinh viên có hiểu shape, size, ndim và dtype hay chỉ ghi nhớ kết quả in ra.
Tiết thực hành 2 – Vector hóa và chuyển đổi dữ liệu kỹ thuật
Mục tiêu: Thực hiện phép toán trên mảng
Thời gian	Nội dung
10 phút	Nhắc lại List và vòng lặp
15 phút	Phân tích ví dụ Python thuần và NumPy
25 phút	BT8.3 – Chuyển ADC sang điện áp

Giảng viên cần yêu cầu sinh viên giải thích tại sao phép toán:
voltages = adc_values / 4095 * 3.3



có thể xử lý toàn bộ mảng mà không cần viết vòng lặp for.
Tiết thực hành 3 – Thống kê và kiểm chứng
Mục tiêu: Vận dụng và so sánh hai phương pháp
Thời gian	Nội dung
20 phút	BT8.4 – Thống kê dữ liệu
20 phút	BT8.5 – Kiểm chứng Python thuần và NumPy
5 phút	Giới thiệu Boolean Mask
5 phút	Tổng kết, giao bài tập về nhà

Ở bài BT8.5, giảng viên không nên biến việc đo tốc độ thành yêu cầu bắt buộc. Trọng tâm là kiểm tra kết quả hai cách tính có tương đương hay không.
VIII. Đáp án và tiêu chí đánh giá tổng hợp
1. Phân bổ điểm bài tập trên lớp
Bài	Nội dung	Điểm
BT8.1	Tạo mảng và thuộc tính	10
BT8.2	Truy cập và slicing	10
BT8.3	Vector hóa và chuyển ADC	10
BT8.4	Thống kê	10
BT8.5	Kiểm chứng kết quả	10
Tổng		50

Có thể quy đổi sang thang điểm của học phần.
2. Tiêu chí đánh giá năng lực
- Mức cơ bản: tạo được ndarray, truy cập phần tử, xem thuộc tính.
- Mức vận dụng: thực hiện phép toán vector hóa và tính toán thống kê.
- Mức tích hợp: giải lại bài toán đã làm bằng Python thuần, kiểm tra kết quả tương đương và giải thích được sự khác biệt.
Không nên đánh giá sinh viên chỉ bằng việc chương trình chạy được. Cần có câu hỏi giải thích kết quả, chẳng hạn:
- Tại sao kết quả của phép chia ndarray lại là số thực?
- Tại sao shape và size khác nhau?
- Vì sao cần kiểm tra ADC trước khi chuyển đổi?
- Vì sao hai cách tính có thể cho kết quả tương đương nhưng cách viết khác nhau?
- Độ lệch chuẩn có cho biết mẫu nào chắc chắn là lỗi không?
IX. Kiểm tra tính chính xác của đáp án
Một số kết quả cần dùng thống nhất khi xây dựng Notebook đáp án và bảng kiểm thử:
Bài	Đại lượng	Giá trị tham chiếu
BT8.3	Tổng ADC	18345
BT8.3	Trung bình ADC	2293.125
BT8.3	Trung bình điện áp	1.848 V
BT8.4	Trung bình nhiệt độ	29.72 °C
BT8.4	Độ lệch chuẩn tổng thể	4.203 °C
BT8.5	Tổng ADC	18345
BT8.5	Trung bình ADC	2293.125
BT8.5	Trung bình điện áp	1.848 V

Đính chính kết quả HW8.1: Với đúng 12 mẫu ADC trong đề, tổng là 28845, trung bình là 2403.75, độ lệch chuẩn tổng thể khoảng 1082.834, trung bình điện áp khoảng 1.937 V. Đây là các giá trị cần dùng trong đáp án và bộ kiểm thử.
X. Sản phẩm giảng dạy cần chuẩn bị
Theo cấu trúc hồ sơ biên soạn mà chúng ta đã thống nhất, Buổi 8 sau khi được duyệt sẽ được triển khai thành 8 sản phẩm:
STT	Sản phẩm	Nội dung
1	01_Theory.docx	Lý thuyết ndarray, thuộc tính, slicing, vector hóa, thống kê
2	02_Lecture_Examples.ipynb	VD8.1–VD8.5, mã nguồn và kết quả
3	03_Class_Exercises.docx	BT8.1–BT8.5
4	04_Homework.docx	HW8.1–HW8.3
5	05_Data_Standard.docx	Quy ước ADC, điện áp, nhiệt độ và dữ liệu kiểm thử
6	06_Answer_Key.ipynb	Đáp án đầy đủ và giải thích
7	07_Test_Cases.xlsx	Bộ kiểm thử bình thường, biên, rỗng và không hợp lệ
8	08_Teaching_Guide.docx	Phân bổ thời gian, lỗi thường gặp, rubric và hướng dẫn giảng dạy

XI. Checklist nghiệm thu Buổi 8
- [ ] Bám sát mục tiêu NumPy, không đưa Pandas vào.
- [ ] Không đưa thị giác máy tính hoặc Deep Learning vào.
- [ ] Có giải thích bản chất ndarray, không chỉ liệt kê cú pháp.
- [ ] Phân biệt rõ List và ndarray.
- [ ] Giải thích được vector hóa bằng bài toán ADC.
- [ ] Có ví dụ và bài tập sử dụng dữ liệu kỹ thuật.
- [ ] Có bài thống kê và kiểm chứng kết quả.
- [ ] Có 5 bài thực hành tăng dần độ khó.
- [ ] Có 3 bài tập về nhà gồm củng cố, mở rộng và cầu nối.
- [ ] Có đáp án và kết quả tham chiếu chính xác.
- [ ] Có kiểm thử dữ liệu biên và mảng rỗng.
- [ ] Boolean Mask chỉ giới thiệu ở mức phù hợp, không lấn sang Buổi 9.
- [ ] Có hướng dẫn tổ chức đủ 1 tiết lý thuyết + 3 tiết thực hành.

XII. Định hướng nối tiếp Buổi 9
Để không làm Buổi 8 quá tải, mình đề xuất phân định như sau:
Nội dung	Buổi 8	Buổi 9
ndarray	Học nền tảng	Tái sử dụng
Vector hóa	Học và vận dụng	Tái sử dụng
ADC → điện áp	Bài toán trọng tâm	Dùng lại
Thống kê	sum, mean, min, max, std	Thống kê trên dữ liệu đã lọc
Boolean Mask	Giới thiệu và ví dụ đơn giản	Học và vận dụng đầy đủ
Lọc dữ liệu	Chưa mở rộng	Lọc theo một và nhiều điều kiện
Bất thường	Chưa phân tích sâu	Phát hiện theo ngưỡng và tiêu chí
Xử lý dữ liệu	Mảng số cơ bản	Chọn, phân loại và đánh giá dữ liệu

Mạch phát triển tư duy
Buổi 7 – Python thuần

Hiểu thuật toán và xử lý dữ liệu bằng List, vòng lặp, hàm.


Buổi 8 – NumPy

Biểu diễn dữ liệu bằng ndarray và tính toán vector hóa.


Buổi 9 – Lọc và phân tích bằng NumPy

Boolean Mask, lọc theo điều kiện và phát hiện giá trị bất thường.


Nhận xét chuyên môn: Mình đề xuất giữ Buổi 8 ở mức như trên, không đưa thêm tích chập, lọc tín hiệu, chuẩn hóa dữ liệu hay đo hiệu năng thành các nội dung bắt buộc. Những nội dung này có thể làm buổi học bị dàn trải, trong khi sinh viên chưa thực sự nắm chắc cách biểu diễn và tính toán trên ndarray.

Điểm cần đạt sau Buổi 8 là sinh viên hiểu được: cùng một bài toán kỹ thuật đã giải bằng Python thuần có thể được biểu diễn và giải bằng NumPy như thế nào, vì sao kết quả tương đương và khi nào cách tiếp cận bằng mảng có lợi.