BUỔI 9 – NUMPY: LỌC DỮ LIỆU, THỐNG KÊ VÀ PHÁT HIỆN GIÁ TRỊ BẤT THƯỜNG
Thời lượng: 1 tiết lý thuyết + 3 tiết thực hành · Đối tượng: sinh viên Điện tử/Điện – Điện tử

Mình sẽ giữ đúng mạch phát triển đã thống nhất: Buổi 8 giúp sinh viên biểu diễn và tính toán trên mảng NumPy; Buổi 9 giúp sinh viên lựa chọn, lọc, đánh giá và nhận diện những giá trị cần chú ý trong mảng dữ liệu đo.

Buổi 9 không phải là buổi học thêm nhiều hàm NumPy rời rạc. Sinh viên cần giải quyết được một nhiệm vụ kỹ thuật hoàn chỉnh: nhận một dãy phép đo, đặt tiêu chí, tạo mặt nạ, trích xuất dữ liệu thỏa điều kiện, tính toán thống kê và đưa ra nhận xét có căn cứ.
I. Định vị và mục tiêu Buổi 9
1. Vị trí trong lộ trình 12 buổi
Buổi	Trọng tâm	Vai trò
7	Python thuần: lọc, tìm kiếm, sắp xếp, thống kê, dữ liệu lỗi	Nền tảng thuật toán
8	NumPy: ndarray, vector hóa, ADC sang điện áp, thống kê	Nền tảng xử lý mảng
9	NumPy: Boolean Mask, lọc, thống kê dữ liệu được chọn, phát hiện bất thường	Phân tích và đánh giá dữ liệu đo
10	Matplotlib	Trực quan hóa và quan sát kết quả
11	Pandas	Quản lý, lọc và tổng hợp dữ liệu dạng bảng
12	Quy trình phân tích dữ liệu và ML nhập môn	Tích hợp, đánh giá
Buổi 9 tiếp tục sử dụng dữ liệu ADC, điện áp và nhiệt độ đã xuất hiện ở các buổi trước. Không đưa xử lý ảnh, OpenCV, CNN hoặc phân loại ảnh vào nội dung này. Văn bản đã dán (1)(2).txt

2. Mục tiêu đầu ra
Sau buổi học, sinh viên có thể:

| Nhóm năng lực | Yêu cầu cần đạt |
|---|---|
| Boolean Mask | Tạo mặt nạ từ điều kiện so sánh trên ndarray |
| Lọc dữ liệu | Trích xuất các phần tử thỏa một điều kiện |
| Kết hợp điều kiện | Lọc theo nhiều điều kiện sử dụng &, |, ~ |
| Thống kê | Tính toán thống kê trên toàn bộ hoặc phần dữ liệu được chọn |
| Phân tích ngưỡng | Phân biệt giá trị bình thường, cảnh báo và ngoài giới hạn |
| Phát hiện bất thường | Đánh dấu giá trị cần kiểm tra theo tiêu chí xác định |
| Bảo toàn dữ liệu | Giữ lại dữ liệu gốc, không tự ý xóa giá trị bất thường |
| Kiểm chứng | Kiểm tra kết quả lọc bằng số lượng, chỉ số và thống kê |
3. Sản phẩm cuối buổi
Sinh viên hoàn thành một chương trình NumPy có khả năng:
1. Nhận một mảng dữ liệu đo.
2. Kiểm tra miền giá trị theo giới hạn kỹ thuật đã cho.
3. Tạo mặt nạ để chọn các mẫu hợp lệ.
4. Lọc các mẫu theo một hoặc nhiều điều kiện.
5. Tính thống kê trên dữ liệu được chọn.
6. Đánh dấu các giá trị cần kiểm tra.
7. In báo cáo gồm số mẫu ban đầu, số mẫu hợp lệ, số mẫu cần chú ý và các thống kê tương ứng.
Yêu cầu quan trọng: chương trình phải phân biệt được giá trị vượt ngưỡng cảnh báo, giá trị ngoài giới hạn kỹ thuật và giá trị bất thường theo tiêu chí thống kê. Ba khái niệm này không được đánh đồng.
4. Kiến thức đầu vào và giới hạn
Sinh viên cần nắm:
- np.array(), dtype, shape, size.
- Truy cập phần tử và slicing.
- Phép toán vector hóa.
- np.sum(), np.mean(), np.min(), np.max(), np.std().
- Công thức ADC sang điện áp.
- Điều kiện logic and, or, not trong Python.
Buổi 9 tập trung vào:
- So sánh phần tử của ndarray.
- Boolean Mask.
- Lọc theo một điều kiện và nhiều điều kiện.
- Đếm, trích xuất, thống kê dữ liệu được chọn.
- Phát hiện và đánh dấu giá trị cần kiểm tra theo ngưỡng kỹ thuật hoặc tiêu chí thống kê.
Chưa yêu cầu:
- Pandas và DataFrame.
- Matplotlib và biểu đồ.
- Xử lý dữ liệu nhiều chiều phức tạp.
- Các thuật toán phát hiện bất thường nâng cao như Isolation Forest, LOF.
- Machine Learning hoặc Deep Learning.
II. Nội dung lý thuyết – 45 phút
1. Từ thống kê toàn bộ dữ liệu đến phân tích dữ liệu được chọn
Ở Buổi 8, sinh viên đã biết tính trung bình của toàn bộ mảng:
import numpy as nptemperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])print(np.mean(temperature))
Kết quả:
29.72
Nhưng trong bài toán kỹ thuật, người ta thường không chỉ quan tâm đến giá trị trung bình của toàn bộ dữ liệu.

Ví dụ:
- Có bao nhiêu mẫu nhiệt độ lớn hơn 30 °C?
- Những mẫu nào vượt ngưỡng cảnh báo?
- Nhiệt độ trung bình của các mẫu trong vùng bình thường là bao nhiêu?
- Có mẫu nào nằm ngoài giới hạn đo của cảm biến không?
Để trả lời các câu hỏi đó, cần chọn ra một phần dữ liệu theo điều kiện. NumPy sử dụng Boolean Mask để thực hiện công việc này.
2. Boolean Mask – mặt nạ logic
Cho mảng:
temperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0])
Tạo điều kiện:
mask = temperature > 30
Kết quả:
[False False  True False  True]
Giải thích:
Chỉ số	Nhiệt độ	Điều kiện > 30	Kết quả
0	24.5	24.5 > 30	False
1	25.0	25.0 > 30	False
2	31.2	31.2 > 30	True
3	28.5	28.5 > 30	False
4	35.0	35.0 > 30	True
Điểm cần giải thích:
- Mặt nạ có cùng số phần tử với mảng dữ liệu.
- Mỗi phần tử mặt nạ tương ứng với một phần tử dữ liệu.
- True biểu thị phần tử thỏa điều kiện.
- False biểu thị phần tử không thỏa điều kiện.
- Mặt nạ không làm thay đổi mảng dữ liệu gốc.
Đây là nội dung cốt lõi đầu tiên của Buổi 9.
3. Sử dụng Boolean Mask để lọc dữ liệu
Từ mặt nạ đã tạo:
high_temperature = temperature[mask]print(high_temperature)
Kết quả:
[31.2 35. ]
Có thể viết trực tiếp:
high_temperature = temperature[temperature > 30]
Hai cách trên tương đương.

Cần phân biệt:
- temperature > 30: tạo một mảng Boolean.
- temperature[temperature > 30]: lấy các phần tử thỏa điều kiện.
Đây là điểm sinh viên thường nhầm lẫn trong lần đầu sử dụng Boolean Mask.
4. Đếm số phần tử thỏa điều kiện
Trong NumPy, giá trị Boolean có thể được sử dụng để đếm số phần tử thỏa điều kiện thông qua np.sum() hoặc np.count_nonzero().
mask = temperature > 30count = np.sum(mask)print(count)
Kết quả:
2
Cách viết khác:
count = np.count_nonzero(temperature > 30)
Nên giới thiệu cả hai nhưng chỉ yêu cầu sinh viên sử dụng thành thạo một cách.

Có thể tính tỷ lệ:
percentage = np.count_nonzero(mask) / temperature.size * 100
Với ví dụ trên, tỷ lệ mẫu lớn hơn 30 °C là 40%.
5. Lọc theo nhiều điều kiện
Trong thực tế, một tiêu chí đơn lẻ thường chưa đủ.

Ví dụ, cần chọn các mẫu nhiệt độ nằm trong khoảng từ 25 °C đến 32 °C:
mask = (temperature >= 25) & (temperature <= 32)selected = temperature[mask]
Kết quả:
[25.  31.2 28.5 29.  32.  27.5]
Các toán tử cần giới thiệu:

| Toán tử | Ý nghĩa |
|---|---|
| & | Và – cả hai điều kiện đúng |
| | | Hoặc – ít nhất một điều kiện đúng |
| ~ | Phủ định – đảo True/False |

Ví dụ:
mask = (temperature < 25) | (temperature > 35)
Chọn các mẫu nhỏ hơn 25 °C hoặc lớn hơn 35 °C.

Lưu ý đặc biệt: khi kết hợp điều kiện trên ndarray, phải dùng &, |, ~, không sử dụng and, or, not như với các giá trị Boolean đơn lẻ. Mỗi điều kiện nên được đặt trong dấu ngoặc đơn.

Ví dụ sai:
mask = temperature >= 25 and temperature <= 32
Ví dụ đúng:
mask = (temperature >= 25) & (temperature <= 32)
6. Thống kê trên phần dữ liệu đã lọc
Sau khi lọc, sinh viên có thể tiếp tục sử dụng các hàm thống kê của Buổi 8.
normal_temperature = temperature[    (temperature >= 25) & (temperature <= 32)]if normal_temperature.size > 0:    print("Mean:", np.mean(normal_temperature))    print("Min:", np.min(normal_temperature))    print("Max:", np.max(normal_temperature))
Điểm quan trọng là sinh viên hiểu:
- Thống kê toàn bộ mảng mô tả toàn bộ dữ liệu.
- Thống kê sau khi lọc chỉ mô tả nhóm mẫu thỏa điều kiện.
- Không được diễn giải thống kê của nhóm đã lọc như thống kê của toàn bộ hệ thống.
Cũng cần kiểm tra mảng sau lọc có phần tử hay không trước khi tính trung bình, min hoặc max.
7. Phân biệt ba loại giá trị cần chú ý
Đây là nội dung có ý nghĩa kỹ thuật lớn nhất của Buổi 9.

a. Giá trị vượt ngưỡng cảnh báo

Ví dụ: nhiệt độ lớn hơn 35 °C cần cảnh báo.
warning_mask = temperature > 35
Giá trị vượt ngưỡng cảnh báo chưa chắc là dữ liệu sai. Nó có thể phản ánh tình trạng thực tế của thiết bị.

b. Giá trị ngoài giới hạn kỹ thuật

Ví dụ: giả sử cảm biến được quy định chỉ hoạt động trong khoảng 0–50 °C.
valid_mask = (temperature >= 0) & (temperature <= 50)
Giá trị ngoài giới hạn này cần được đánh dấu để kiểm tra. Tuy nhiên, cần phân biệt giới hạn đo, giới hạn vận hành và giới hạn cảnh báo. Chúng có thể khác nhau tùy cảm biến và ứng dụng.

c. Giá trị bất thường theo tiêu chí thống kê

Một giá trị có thể khác đáng kể so với phần lớn các mẫu còn lại. Ví dụ, sử dụng tiêu chí:
\[
|x_i-\mu|>2\sigma
\]
Trong đó:
- \(x_i\): mẫu đang xét.
- \(\mu\): giá trị trung bình.
- \(\sigma\): độ lệch chuẩn của tập dữ liệu đang xét.
Mã minh họa:
mean_value = np.mean(temperature)std_value = np.std(temperature)outlier_mask = np.abs(temperature - mean_value) > 2 * std_value
Đây là tiêu chí đánh dấu để kiểm tra, không phải kết luận chắc chắn rằng cảm biến bị lỗi.

Cần nhấn mạnh ba nguyên tắc:
1. Vượt ngưỡng cảnh báo không đồng nghĩa với dữ liệu sai.
2. Khác biệt thống kê không đồng nghĩa với lỗi đo.
3. Không tự động xóa hoặc thay thế dữ liệu khi chưa có quy tắc kỹ thuật.
8. Giữ lại vị trí của các mẫu cần kiểm tra
Khi chỉ lọc giá trị, sinh viên có thể mất thông tin về vị trí ban đầu của mẫu.

Ví dụ:
temperature = np.array([25.1, 26.0, 39.5, 27.2, 41.0])mask = temperature > 35positions = np.where(mask)[0]values = temperature[mask]print("Positions:", positions)print("Values:", values)
Kết quả:
Positions: [2 4]
Values: [39.5 41. ]
np.where() ở đây được sử dụng để lấy chỉ số các phần tử thỏa điều kiện.

Nội dung này cần được giới thiệu sau khi sinh viên hiểu Boolean Mask, vì nó giúp duy trì mối liên hệ giữa giá trị đo và vị trí mẫu.

Giới hạn kiến thức: chỉ yêu cầu np.where(condition) để lấy chỉ số. Chưa dạy các dạng sử dụng np.where() để thay thế giá trị hoặc tạo mảng kết quả phức tạp.
III. Ví dụ minh họa của giảng viên
Các ví dụ cần ngắn, tập trung vào một thao tác mới. Không nên biến phần minh họa thành những chương trình lớn vì sinh viên cần thời gian tự xây dựng lời giải trong ba tiết thực hành.
VD9.1 – Tạo mặt nạ và lọc nhiệt độ theo một điều kiện
import numpy as nptemperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0,    29.0, 32.5, 26.0, 38.0, 27.5])mask = temperature > 30print("Mask:", mask)print("Selected:", temperature[mask])print("Count:", np.count_nonzero(mask))
Kết quả:
Mask:
[False False  True False  True False  True False  True False]

Selected:
[31.2 35.  32.5 38. ]

Count:
4
Mục tiêu: hiểu quan hệ giữa điều kiện, mặt nạ và dữ liệu được lọc.
VD9.2 – Lọc theo khoảng nhiệt độ
Giả sử cần lấy các mẫu có nhiệt độ từ 25 °C đến 32 °C.
mask = (temperature >= 25) & (temperature <= 32)selected = temperature[mask]print("Selected:", selected)print("Count:", selected.size)print("Mean:", np.mean(selected))
Kết quả:
Selected: [25.  31.2 28.5 29.  26.  27.5]
Count: 6
Mean: 27.8667
Mục tiêu: sử dụng điều kiện kết hợp và thống kê trên dữ liệu được chọn.
VD9.3 – Kiểm tra miền giá trị ADC
Giả sử ADC 12-bit có miền hợp lệ từ 0 đến 4095.
adc = np.array([    1250, 2100, 3050, 4095,    0, 2750, 3300, 1800,    5000, -20, 2900, 3100])valid_mask = (adc >= 0) & (adc <= 4095)valid_adc = adc[valid_mask]invalid_adc = adc[~valid_mask]print("Valid ADC:", valid_adc)print("Invalid ADC:", invalid_adc)print("Valid count:", np.count_nonzero(valid_mask))print("Invalid count:", np.count_nonzero(~valid_mask))
Kết quả:
Valid ADC:
[1250 2100 3050 4095    0 2750 3300 1800 2900 3100]

Invalid ADC:
[5000  -20]

Valid count: 10
Invalid count: 2
Mục tiêu: phân biệt dữ liệu trong giới hạn kỹ thuật với dữ liệu ngoài giới hạn. Mảng ban đầu vẫn được giữ nguyên.
VD9.4 – Đánh dấu giá trị khác biệt theo tiêu chí thống kê
Giả sử điện áp đo được trong một lần thử nghiệm:
voltage = np.array([    1.02, 1.05, 1.08, 1.04, 1.07, 1.03,    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])mean_value = np.mean(voltage)std_value = np.std(voltage)mask = np.abs(voltage - mean_value) > 2 * std_valueprint("Mean:", mean_value)print("Std:", std_value)print("Flagged values:", voltage[mask])print("Positions:", np.where(mask)[0])
Kết quả tham chiếu:
- Trung bình: khoảng 1.133 V.
- Độ lệch chuẩn: khoảng 0.602 V.
- Giá trị được đánh dấu: [2.95].
- Vị trí: [6].
Điều cần thảo luận: 2.95 V có thể là một biến động thực của tín hiệu, một trạng thái vận hành khác hoặc một phép đo cần kiểm tra. Chỉ từ tiêu chí thống kê này chưa thể kết luận nguyên nhân.
VD9.5 – Báo cáo số lượng mẫu theo tiêu chí kỹ thuật
temperature = np.array([    24.8, 25.1, 26.0, 25.5, 39.8, 26.2,    -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])valid_mask = (temperature >= 0) & (temperature <= 50)warning_mask = valid_mask & (temperature > 35)valid_temperature = temperature[valid_mask]warning_temperature = temperature[warning_mask]print("Total:", temperature.size)print("Valid:", valid_temperature.size)print("Outside range:", np.count_nonzero(~valid_mask))print("Warning:", warning_temperature.size)print("Valid mean:", np.mean(valid_temperature))
Kết quả:
Total: 12
Valid: 10
Outside range: 2
Warning: 2
Valid mean: 28.56
Mục tiêu: kết hợp nhiều mặt nạ để tạo một báo cáo đơn giản.
IV. Bài tập thực hành trên lớp
Các bài tập được thiết kế theo tiến trình:
1. Tạo và đọc Boolean Mask.
2. Lọc theo nhiều điều kiện.
3. Kiểm tra giới hạn kỹ thuật.
4. Phát hiện giá trị cần chú ý theo tiêu chí thống kê.
5. Tích hợp thành chương trình phân tích dữ liệu đo.
Mỗi bài cần có đầu vào, yêu cầu, kết quả mong đợi và tiêu chí đánh giá.
BT9.1 – Lọc và đếm các mẫu nhiệt độ vượt ngưỡng
Mức 1 – Cơ bản
Bối cảnh: Một cảm biến nhiệt độ ghi nhận 12 mẫu trong quá trình vận hành.

Dữ liệu:
temperature = np.array([    24.5, 25.0, 31.2, 28.5, 35.0, 29.0,    32.5, 26.0, 38.0, 27.5, 30.5, 33.0])
Yêu cầu:
1. Tạo mặt nạ cho điều kiện nhiệt độ lớn hơn 30 °C.
2. In mặt nạ Boolean.
3. Trích xuất các mẫu lớn hơn 30 °C.
4. Đếm số mẫu thỏa điều kiện.
5. Tính tỷ lệ phần trăm số mẫu vượt ngưỡng.
6. Tính nhiệt độ trung bình của các mẫu vượt ngưỡng.
7. So sánh trung bình của toàn bộ dữ liệu với trung bình của nhóm vượt ngưỡng.
Mã tham khảo:
mask = temperature > 30selected = temperature[mask]count = np.count_nonzero(mask)percentage = count / temperature.size * 100print("Selected:", selected)print("Count:", count)print(f"Percentage: {percentage:.2f}%")if selected.size > 0:    print("Selected mean:", np.mean(selected))print("All mean:", np.mean(temperature))
Kết quả tham chiếu:
- Các mẫu vượt 30 °C: [31.2, 35.0, 32.5, 38.0, 30.5, 33.0].
- Số mẫu: 6.
- Tỷ lệ: 50%.
- Trung bình nhóm vượt ngưỡng: 33.367 °C.
- Trung bình toàn bộ: 30.392 °C.
Chấm 10 điểm: tạo mặt nạ 2; lọc đúng 2; đếm và tính tỷ lệ 2; thống kê 2; nhận xét 2.
BT9.2 – Lọc dữ liệu theo nhiều điều kiện
Mức 2 – Vận dụng
Bối cảnh: Một hệ thống đo nhiệt độ cần phân chia các mẫu thành ba vùng để phục vụ đánh giá vận hành.

Quy ước của bài tập:
- Vùng thấp: nhiệt độ nhỏ hơn 25 °C.
- Vùng bình thường: từ 25 °C đến 32 °C, bao gồm hai biên.
- Vùng cảnh báo: lớn hơn 32 °C.
Dữ liệu:
temperature = np.array([    22.5, 24.8, 25.0, 26.5, 28.0,    30.5, 32.0, 32.5, 34.0, 35.5,    27.5, 23.8, 31.0, 33.2])
Yêu cầu:
1. Tạo ba mặt nạ tương ứng với ba vùng.
2. Trích xuất các giá trị thuộc từng vùng.
3. Đếm số mẫu của mỗi vùng.
4. Tính nhiệt độ trung bình của từng vùng.
5. Kiểm tra tổng số mẫu của ba vùng có bằng số mẫu ban đầu hay không.
6. Giải thích vì sao các điều kiện cần được xây dựng sao cho không chồng lấn và không bỏ sót mẫu.
Mã tham khảo:
low_mask = temperature < 25normal_mask = (    (temperature >= 25) &    (temperature <= 32))warning_mask = temperature > 32low = temperature[low_mask]normal = temperature[normal_mask]warning = temperature[warning_mask]print("Low:", low)print("Normal:", normal)print("Warning:", warning)print("Counts:",      low.size, normal.size, warning.size)print("Mean low:", np.mean(low))print("Mean normal:", np.mean(normal))print("Mean warning:", np.mean(warning))total = low.size + normal.size + warning.sizeprint("Total checked:", total)
Kết quả tham chiếu:
Nhóm	Số mẫu	Trung bình
Thấp	4	23.475 °C
Bình thường	7	28.643 °C
Cảnh báo	3	34.233 °C
Tổng	14	
Tổng số mẫu sau phân nhóm phải bằng 14.

Lưu ý: nếu nhóm nào không có mẫu, phải kiểm tra size trước khi tính trung bình.

Chấm 10 điểm: ba mặt nạ 3; trích xuất 2; thống kê 2; kiểm tra tổng số mẫu 1; giải thích 2.
BT9.3 – Kiểm tra giá trị ADC ngoài giới hạn kỹ thuật
Mức 2 – Vận dụng
Bối cảnh: Một thiết bị thu thập dữ liệu ADC 12-bit. Trong quá trình ghi nhận, có thể xuất hiện một số giá trị không hợp lệ do lỗi nhập liệu hoặc lỗi truyền dữ liệu.

Dữ liệu:
adc = np.array([    1250, 2100, 3050, 4095, 0, 2750,    3300, 1800, 5000, -20, 2900, 3100])
Yêu cầu:
1. Tạo mặt nạ xác định giá trị ADC hợp lệ.
2. Tách dữ liệu hợp lệ và không hợp lệ.
3. In vị trí của các mẫu không hợp lệ.
4. Đếm số mẫu hợp lệ và không hợp lệ.
5. Tính trung bình ADC của nhóm hợp lệ.
6. Chuyển nhóm ADC hợp lệ sang điện áp.
7. Tính điện áp trung bình.
8. Giữ nguyên mảng ADC ban đầu và giải thích vì sao không nên tự động thay giá trị sai bằng 0.
Mã tham khảo:
adc = np.array([    1250, 2100, 3050, 4095, 0, 2750,    3300, 1800, 5000, -20, 2900, 3100])valid_mask = (adc >= 0) & (adc <= 4095)valid_adc = adc[valid_mask]invalid_adc = adc[~valid_mask]invalid_positions = np.where(~valid_mask)[0]valid_voltage = valid_adc / 4095 * 3.3print("Valid ADC:", valid_adc)print("Invalid ADC:", invalid_adc)print("Invalid positions:", invalid_positions)print("Valid count:", valid_adc.size)print("Invalid count:", invalid_adc.size)print("Mean ADC:", np.mean(valid_adc))print("Mean voltage:", np.mean(valid_voltage))
Kết quả tham chiếu:
Đại lượng	Kết quả
Tổng số mẫu	12
Mẫu hợp lệ	10
Mẫu không hợp lệ	2
Giá trị không hợp lệ	[5000, -20]
Vị trí không hợp lệ	[8, 9]
Trung bình ADC hợp lệ	2434
Trung bình điện áp hợp lệ	Khoảng 1.963 V
Chấm 10 điểm: mặt nạ 2; tách dữ liệu 2; vị trí 1; thống kê 2; chuyển điện áp 2; nhận xét 1.
BT9.4 – Phát hiện giá trị khác biệt theo tiêu chí thống kê
Mức 3 – Phân tích
Bối cảnh: Một cảm biến điện áp được theo dõi trong điều kiện tương đối ổn định. Phần lớn các phép đo tập trung quanh một giá trị, nhưng có thể xuất hiện một số mẫu khác biệt đáng kể.

Dữ liệu:
voltage = np.array([    1.02, 1.05, 1.08, 1.04, 1.07, 1.03,    2.95, 1.06, 1.01, 1.09, 0.15, 1.05])
Sử dụng tiêu chí đánh dấu:
\[
|x_i-\mu|>2\sigma
\]
Yêu cầu:
1. Tính trung bình và độ lệch chuẩn của dãy điện áp.
2. Tạo mặt nạ xác định các mẫu thỏa tiêu chí.
3. Trích xuất các mẫu được đánh dấu.
4. Xác định vị trí ban đầu của chúng.
5. Tính khoảng cách tuyệt đối của từng mẫu đến giá trị trung bình.
6. So sánh hai giá trị 2.95 V và 0.15 V với tiêu chí đã cho.
7. Nhận xét vì sao kết quả đánh dấu chưa đủ để kết luận cảm biến bị lỗi.
Mã tham khảo:
mean_value = np.mean(voltage)std_value = np.std(voltage)distance = np.abs(voltage - mean_value)threshold = 2 * std_valuemask = distance > thresholdflagged_values = voltage[mask]flagged_positions = np.where(mask)[0]print("Mean:", mean_value)print("Std:", std_value)print("Threshold:", threshold)print("Flagged:", flagged_values)print("Positions:", flagged_positions)
Kết quả tham chiếu:
- Trung bình: khoảng 1.133 V.
- Độ lệch chuẩn: khoảng 0.602 V.
- \(2\sigma\): khoảng 1.203 V.
- Giá trị được đánh dấu: 2.95 V.
- Vị trí: 6.
Giá trị 0.15 V không được đánh dấu theo tiêu chí này. Điều này là một cơ hội tốt để giảng viên thảo luận: tiêu chí thống kê phụ thuộc vào toàn bộ phân bố dữ liệu, không phải cứ giá trị nhỏ hoặc lớn là được đánh dấu.

Chấm 10 điểm: tính thống kê 2; tạo mặt nạ 2; lấy giá trị và vị trí 2; tính khoảng cách 2; giải thích 2.
BT9.5 – Tích hợp: xây dựng chương trình kiểm tra và báo cáo dữ liệu cảm biến
Mức 4 – Tích hợp
Bối cảnh: Một cảm biến nhiệt độ ghi nhận 12 mẫu. Sinh viên cần xây dựng chương trình kiểm tra dữ liệu theo quy định kỹ thuật của bài tập.

Dữ liệu:
temperature = np.array([    24.8, 25.1, 26.0, 25.5, 39.8, 26.2,    -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])
Quy định:
- Giới hạn hợp lệ: 0–50 °C.
- Ngưỡng cảnh báo: lớn hơn 35 °C.
- Giá trị ngoài giới hạn hợp lệ phải được đánh dấu để kiểm tra.
- Giá trị vượt ngưỡng cảnh báo nhưng vẫn nằm trong giới hạn hợp lệ phải được ghi nhận là cảnh báo.
- Không tự động xóa hoặc thay thế các mẫu.
Yêu cầu:
1. Tạo mặt nạ dữ liệu hợp lệ.
2. Tạo mặt nạ dữ liệu ngoài giới hạn.
3. Tạo mặt nạ cảnh báo, chỉ xét các mẫu hợp lệ.
4. In giá trị và vị trí của các mẫu ngoài giới hạn.
5. In giá trị và vị trí của các mẫu cảnh báo.
6. Tính trung bình, min, max của dữ liệu hợp lệ.
7. In tỷ lệ mẫu hợp lệ trên tổng số mẫu.
8. Tạo báo cáo kết quả có tiêu đề, số lượng và đơn vị.
9. Giải thích sự khác nhau giữa dữ liệu cảnh báo và dữ liệu ngoài giới hạn.
Mã tham khảo:
import numpy as nptemperature = np.array([    24.8, 25.1, 26.0, 25.5, 39.8, 26.2,    -5.0, 25.9, 52.0, 26.1, 25.7, 40.5])# 1. Xác định dữ liệu hợp lệvalid_mask = (    (temperature >= 0) &    (temperature <= 50))# 2. Dữ liệu ngoài giới hạninvalid_mask = ~valid_mask# 3. Cảnh báo trong nhóm dữ liệu hợp lệwarning_mask = valid_mask & (temperature > 35)valid_values = temperature[valid_mask]invalid_values = temperature[invalid_mask]warning_values = temperature[warning_mask]invalid_positions = np.where(invalid_mask)[0]warning_positions = np.where(warning_mask)[0]# 4. Báo cáoprint("SENSOR TEMPERATURE REPORT")print("-------------------------")print("Total samples:", temperature.size)print("Valid samples:", valid_values.size)print("Invalid samples:", invalid_values.size)print("Warning samples:", warning_values.size)print("Invalid values:", invalid_values)
Kết quả tham chiếu:
Đại lượng	Kết quả
Tổng số mẫu	12
Hợp lệ	10
Ngoài giới hạn	2
Cảnh báo	2
Giá trị ngoài giới hạn	[-5.0, 52.0]
Vị trí ngoài giới hạn	[6, 8]
Giá trị cảnh báo	[39.8, 40.5]
Vị trí cảnh báo	[4, 11]
Trung bình nhóm hợp lệ	28.56 °C
Min nhóm hợp lệ	24.8 °C
Max nhóm hợp lệ	40.5 °C
Tỷ lệ hợp lệ	83.33%
Điểm cần đánh giá không chỉ là chương trình cho ra đúng các con số. Sinh viên phải hiểu rằng 39.8 °C và 40.5 °C là mẫu hợp lệ nhưng vượt ngưỡng cảnh báo; trong khi -5 °C và 52 °C nằm ngoài giới hạn hợp lệ đã quy định trong bài.

Chấm 10 điểm: kiểm tra miền 2; tạo mặt nạ cảnh báo 2; xác định vị trí 1; thống kê 2; báo cáo 1; diễn giải kỹ thuật 2.
V. Bài tập về nhà
Bài tập về nhà tiếp tục ba mục tiêu đã thống nhất:
- Củng cố: sinh viên sử dụng thành thạo Boolean Mask và các phép lọc cơ bản.
- Mở rộng: sinh viên áp dụng nhiều tiêu chí và thống kê nhóm dữ liệu.
- Cầu nối: sinh viên xử lý các mảng dữ liệu có quan hệ với nhau, chuẩn bị cho Pandas ở Buổi 11.
HW9.1 – Phân tích dãy điện áp theo ngưỡng kỹ thuật
Củng cố
Bối cảnh: Một mạch đo điện áp ghi nhận các mẫu sau:
voltage = np.array([    1.20, 1.45, 2.10, 2.85, 3.10,    2.50, 0.95, 3.25, 1.75, 2.95,    3.40, 1.05, 2.30, 2.70])
Quy định của bài tập:
- Vùng điện áp thấp: nhỏ hơn 1.0 V.
- Vùng làm việc bình thường: từ 1.0 V đến 3.0 V, bao gồm hai biên.
- Vùng cao: lớn hơn 3.0 V.
Yêu cầu:
1. Tạo ba mặt nạ tương ứng với ba vùng.
2. Trích xuất các giá trị trong từng vùng.
3. Đếm số mẫu và tính tỷ lệ của mỗi vùng.
4. Tính trung bình của từng vùng.
5. Kiểm tra tổng số mẫu của ba vùng.
6. Nhận xét về phân bố điện áp.
Bài này không yêu cầu vẽ biểu đồ. Sinh viên cần trình bày kết quả bằng bảng hoặc các dòng báo cáo.
HW9.2 – Đánh dấu mẫu khác biệt bằng tiêu chí thống kê
Vận dụng
Bối cảnh: Một bộ đo ghi nhận điện áp trong điều kiện tương đối ổn định.
voltage = np.array([    2.01, 2.03, 2.02, 2.04, 2.01,    2.05, 2.02, 2.03, 2.04, 2.02,    2.03, 2.01, 2.85, 2.02, 2.04])
Sử dụng tiêu chí:
\[
|x_i-\mu|>2\sigma
\]
Yêu cầu:
1. Tính trung bình và độ lệch chuẩn.
2. Tạo mặt nạ đánh dấu mẫu thỏa tiêu chí.
3. In các mẫu được đánh dấu và vị trí của chúng.
4. Tính số lượng và tỷ lệ mẫu được đánh dấu.
5. Thử thay đổi hệ số từ \(2\sigma\) thành \(3\sigma\).
6. So sánh hai kết quả.
7. Nhận xét vì sao thay đổi tiêu chí có thể làm thay đổi số mẫu được đánh dấu.
Mục tiêu mở rộng: sinh viên nhận ra kết quả phát hiện bất thường phụ thuộc vào tiêu chí lựa chọn, không có một ngưỡng thống kê phù hợp cho mọi bài toán.
HW9.3 – Lọc đồng thời mã cảm biến và nhiệt độ
Cầu nối sang Buổi 11
Bối cảnh: Hệ thống có nhiều cảm biến, mỗi phần tử trong mảng mã cảm biến tương ứng với một phần tử trong mảng nhiệt độ.
sensor_id = np.array([    "S01", "S02", "S01", "S03", "S02",    "S01", "S03", "S02", "S01", "S03",    "S02", "S01"])temperature = np.array([    25.1, 28.2, 31.5, 26.0, 35.2,    29.0, 33.5, 27.8, 38.0, 25.5,    30.1, 26.4])
Quy ước:
- Ngưỡng cảnh báo nhiệt độ: lớn hơn 30 °C.
- Cần đánh giá riêng cảm biến S01, S02 và S03.
Yêu cầu:
1. Tạo mặt nạ chọn các mẫu thuộc S01.
2. Dùng mặt nạ đó để lọc đồng thời sensor_id và temperature.
3. Tính nhiệt độ trung bình của S01.
4. Đếm số mẫu S01 lớn hơn 30 °C.
5. Lặp lại với S02 và S03.
6. Tạo báo cáo gồm mã cảm biến, số mẫu, nhiệt độ trung bình và số mẫu cảnh báo.
7. Giải thích vì sao hai mảng phải có cùng số phần tử và cùng thứ tự tương ứng.
Gợi ý:
mask = sensor_id == "S01"selected_id = sensor_id[mask]selected_temperature = temperature[mask]
Đây là bài quan trọng để chuyển từ tư duy xử lý các mảng độc lập sang tư duy dữ liệu có quan hệ giữa các trường. Sang Buổi 11, Pandas sẽ giúp biểu diễn kiểu dữ liệu này thuận tiện hơn bằng DataFrame.
VI. Chuẩn dữ liệu và quy tắc xử lý
1. Quy ước dữ liệu trong Buổi 9
Dữ liệu	Kiểu	Quy ước trong bài tập
ADC	Số nguyên	0–4095
Điện áp	Số thực	0–3.3 V theo mô hình ADC lý tưởng
Nhiệt độ	Số thực	Giới hạn 0–50 °C trong các bài có quy định
Mã cảm biến	Chuỗi	S01, S02, S03...
Boolean Mask	Boolean	True hoặc False
Chỉ số mẫu	Số nguyên	Bắt đầu từ 0
Cần nhấn mạnh rằng giới hạn nhiệt độ 0–50 °C và ngưỡng cảnh báo 35 °C chỉ là quy ước của bài tập, không phải thông số mặc định của mọi cảm biến.
2. Quy tắc xử lý dữ liệu cần chú ý
Trong Buổi 9, thống nhất bốn trạng thái xử lý:
Trạng thái	Ý nghĩa	Hướng xử lý trong bài
Hợp lệ, bình thường	Trong giới hạn, không vượt ngưỡng	Giữ và phân tích
Hợp lệ, cảnh báo	Trong giới hạn nhưng vượt ngưỡng cảnh báo	Giữ, đánh dấu cảnh báo
Ngoài giới hạn	Không thỏa miền kỹ thuật	Giữ bản gốc, đánh dấu kiểm tra
Khác biệt thống kê	Thỏa tiêu chí đánh dấu thống kê	Giữ bản gốc, yêu cầu xem xét
Không được tự động thay mẫu ngoài giới hạn bằng 0, trung bình hoặc một giá trị tùy chọn. Nếu bài toán yêu cầu loại bỏ khỏi phép thống kê, phải tạo một mảng dữ liệu hợp lệ riêng và lưu lại thông tin về những mẫu bị loại khỏi phép tính.
3. Các lỗi sinh viên thường gặp
| Lỗi | Nguyên nhân | Cách khắc phục |
|---|---|---|
| Dùng and, or cho ndarray | Nhầm với điều kiện đơn lẻ | Dùng &, | và đặt ngoặc |
| Quên ngoặc quanh điều kiện | Sai thứ tự ưu tiên toán tử | Viết rõ từng điều kiện |
| Dùng np.sum(mask) để tính tổng dữ liệu | Nhầm mặt nạ với dữ liệu | Dùng np.sum(data[mask]) |
| Tính trung bình mảng rỗng | Không kiểm tra số mẫu | Kiểm tra size |
| Mất vị trí mẫu sau lọc | Chỉ lấy giá trị | Dùng np.where(mask)[0] |
| Xóa mẫu bất thường ngay | Đồng nhất khác biệt với lỗi | Giữ dữ liệu gốc và đánh dấu |
| Lọc hai mảng không cùng mặt nạ | Không hiểu quan hệ giữa các mảng | Dùng chung một mặt nạ |
4. Bộ kiểm thử tối thiểu
Trường hợp	Dữ liệu	Kết quả mong đợi
Không có mẫu thỏa điều kiện	[10, 12, 15], điều kiện >20	Mảng rỗng, count 0
Tất cả mẫu thỏa điều kiện	[25, 30, 35], điều kiện >20	Giữ cả 3 mẫu
Mẫu đúng biên dưới	[0, 10, 20], điều kiện >=0	Giữ cả 3 mẫu
Mẫu đúng biên trên	[10, 20, 30], điều kiện <=30	Giữ cả 3 mẫu
Chỉ một mẫu	[35], điều kiện >30	[35]
Dữ liệu có giá trị âm	[-5, 10, 20], miền hợp lệ 0–4095	Đánh dấu -5
Dữ liệu có giá trị vượt miền	[100, 4095, 5000]	Đánh dấu 5000
Không có mẫu hợp lệ	[-5, 5000]	Không tính thống kê nhóm hợp lệ
VII. Tổ chức giảng dạy và phân bổ thời gian
Tổng thời lượng: 4 tiết, tương đương khoảng 180 phút nếu mỗi tiết 45 phút. Cấu trúc vẫn là 1 tiết lý thuyết và 3 tiết thực hành.
1. Tiết lý thuyết – Boolean Mask và tư duy lọc dữ liệu
| Thời gian | Nội dung | Trọng tâm |
|---:|---|---|
| 5 phút | Ôn lại ndarray và vector hóa | Kế thừa Buổi 8 |
| 10 phút | Boolean Mask | Điều kiện tạo mặt nạ |
| 10 phút | Lọc một và nhiều điều kiện | &, |, ~ |
| 10 phút | Thống kê trên dữ liệu được lọc | mean, min, max, count_nonzero |
| 10 phút | Phân biệt cảnh báo, ngoài giới hạn và khác biệt thống kê | Tư duy kỹ thuật |

Không nên dành quá nhiều thời gian cho việc liệt kê các hàm NumPy. Giảng viên cần tập trung vào cách xây dựng tiêu chí lọc và diễn giải kết quả.
2. Tiết thực hành 1 – Boolean Mask và lọc dữ liệu
Mục tiêu: Hiểu và sử dụng mặt nạ logic
Thời gian	Hoạt động
5 phút	Ôn lại VD9.1
15 phút	BT9.1 – Lọc và đếm nhiệt độ vượt ngưỡng
20 phút	BT9.2 – Phân nhóm theo nhiều điều kiện
5 phút	Kiểm tra kết quả và sửa lỗi
Giảng viên nên yêu cầu sinh viên giải thích từng mặt nạ trước khi dùng nó để lọc dữ liệu.
3. Tiết thực hành 2 – Kiểm tra giới hạn và thống kê nhóm
Mục tiêu: Phân biệt dữ liệu hợp lệ và dữ liệu cần kiểm tra
Thời gian	Hoạt động
5 phút	Ôn cách kết hợp mặt nạ
25 phút	BT9.3 – Kiểm tra ADC
15 phút	Phân tích vị trí mẫu và thống kê dữ liệu hợp lệ
Cần nhấn mạnh rằng giá trị ngoài miền kỹ thuật không được tự động thay bằng 0 hoặc trung bình.
4. Tiết thực hành 3 – Phát hiện giá trị khác biệt và tích hợp
Mục tiêu: Phân tích và xây dựng báo cáo
Thời gian	Hoạt động
15 phút	BT9.4 – Tiêu chí thống kê
25 phút	BT9.5 – Chương trình kiểm tra dữ liệu cảm biến
5 phút	Đánh giá sản phẩm và giao bài tập về nhà
BT9.5 là sản phẩm quan trọng nhất. Nếu sinh viên chưa hoàn thành toàn bộ chương trình trong giờ, yêu cầu tối thiểu là hoàn thành các mặt nạ, trích xuất dữ liệu và thống kê cơ bản.
VIII. Đáp án tham chiếu và bộ kiểm thử
1. Bảng đáp án tổng hợp bài tập trên lớp
Bài	Nội dung kiểm tra	Kết quả tham chiếu
BT9.1	Số mẫu >30 °C	6
BT9.1	Tỷ lệ mẫu >30 °C	50%
BT9.1	Trung bình toàn bộ	30.058 °C
BT9.1	Trung bình nhóm >30 °C	33.367 °C
BT9.2	Nhóm thấp	3 mẫu, trung bình 23.700 °C
BT9.2	Nhóm bình thường	7 mẫu, trung bình 28.643 °C
BT9.2	Nhóm cảnh báo	4 mẫu, trung bình 33.800 °C
BT9.3	Mẫu ADC hợp lệ	10
BT9.3	Mẫu ADC không hợp lệ	2
BT9.3	Trung bình ADC hợp lệ	2434.5
BT9.3	Trung bình điện áp hợp lệ	Khoảng 1.962 V
BT9.4	Giá trị được đánh dấu	2.95 V
BT9.4	Vị trí	6
BT9.5	Mẫu hợp lệ	10
BT9.5	Mẫu ngoài giới hạn	2
BT9.5	Mẫu cảnh báo	2
BT9.5	Trung bình nhóm hợp lệ	28.56 °C
2. Kiểm tra lại một số đáp án cần thống nhất
Để tránh sai lệch khi biên soạn Notebook đáp án, cần chốt các kết quả sau:
- BT9.1: trung bình toàn bộ là 30.0583 °C, không phải 30.392 °C.
- BT9.2: ba nhóm có số lượng lần lượt 3, 7, 4, tổng đúng 14 mẫu.
- BT9.3: trung bình ADC hợp lệ là 2434.5, điện áp trung bình khoảng 1.962 V.
- BT9.5: dữ liệu hợp lệ có trung bình 28.56 °C; hai mẫu cảnh báo vẫn thuộc nhóm hợp lệ.
3. Điều chỉnh HW9.2 để sinh viên thấy rõ tác động của tiêu chí
Để bài tập về nhà có sự khác biệt thực sự khi thay đổi hệ số, nên dùng dữ liệu:
voltage = np.array([    2.01, 2.03, 2.02, 2.04, 2.01,    2.05, 2.02, 2.03, 2.04, 2.02,    2.03, 2.01, 2.35, 2.45, 2.85,    2.02, 2.04])
Yêu cầu so sánh hai tiêu chí:
\[
|x_i-\mu|>\sigma
\]
và
\[
|x_i-\mu|>2\sigma
\]
Kết quả tham chiếu:
- Trung bình khoảng 2.119 V.
- Độ lệch chuẩn khoảng 0.220 V.
- Theo tiêu chí \(1\sigma\): đánh dấu 2.45 V và 2.85 V.
- Theo tiêu chí \(2\sigma\): chỉ đánh dấu 2.85 V.
Như vậy, sinh viên sẽ quan sát được trực tiếp tác động của việc thay đổi tiêu chí.
4. Rubric đánh giá sản phẩm Buổi 9
Tiêu chí	Điểm
Tạo đúng mặt nạ và điều kiện lọc	2.0
Kết hợp điều kiện chính xác	1.5
Trích xuất dữ liệu và vị trí mẫu	1.5
Thống kê đúng trên nhóm được chọn	2.0
Bảo toàn dữ liệu gốc và xử lý mảng rỗng	1.0
Báo cáo kết quả có đơn vị	1.0
Giải thích được ý nghĩa kỹ thuật	1.0
Tổng	10.0
Rubric này dùng để đánh giá sản phẩm tích hợp BT9.5 hoặc bài kiểm tra thực hành tương đương.
IX. Câu hỏi kiểm tra mức độ hiểu bài
Sau Buổi 9, giảng viên nên dùng một số câu hỏi ngắn để kiểm tra tư duy, không chỉ kiểm tra cú pháp.
1. Khi thực hiện temperature > 30, kết quả nhận được là dữ liệu nhiệt độ hay mảng Boolean?
2. Vì sao temperature[temperature > 30] chỉ trả về các giá trị thỏa điều kiện?
3. Vì sao cần dấu ngoặc khi kết hợp hai điều kiện bằng &?
4. Sự khác nhau giữa np.sum(mask) và np.sum(data[mask]) là gì?
5. Vì sao cần sử dụng np.where(mask)[0] trong bài toán phân tích vị trí mẫu?
6. Một mẫu vượt ngưỡng cảnh báo có nhất thiết là dữ liệu sai không?
7. Vì sao không nên tự động xóa giá trị khác biệt so với trung bình?
8. Khi không có phần tử nào thỏa điều kiện, chương trình cần xử lý như thế nào?
9. Nếu có hai mảng sensor_id và temperature, vì sao phải dùng cùng một mặt nạ khi lọc?
10. Tiêu chí \(2\sigma\) có phải là quy tắc phát hiện bất thường phù hợp cho mọi loại cảm biến không?
Các câu 6, 7 và 10 đặc biệt quan trọng. Chúng giúp sinh viên hình thành tư duy xử lý dữ liệu kỹ thuật, thay vì chỉ học cách sử dụng thư viện.
X. Hồ sơ sản phẩm cần chuẩn bị cho Buổi 9
Giữ nguyên cấu trúc 8 sản phẩm đã thống nhất ở Buổi 8:
STT	Tên sản phẩm	Nội dung
1	01_Theory.docx	Boolean Mask, lọc, thống kê, tiêu chí bất thường
2	02_Lecture_Examples.ipynb	VD9.1–VD9.5
3	03_Class_Exercises.docx	BT9.1–BT9.5
4	04_Homework.docx	HW9.1–HW9.3
5	05_Data_Standard.docx	Quy định miền ADC, điện áp, nhiệt độ và tiêu chí lọc
6	06_Answer_Key.ipynb	Đáp án đầy đủ, kết quả và giải thích
7	07_Test_Cases.xlsx	Kiểm thử điều kiện biên, mảng rỗng, không có mẫu phù hợp, ngoài miền
8	08_Teaching_Guide.docx	Phân bổ thời gian, rubric, lỗi thường gặp và câu hỏi kiểm tra
XI. Checklist nghiệm thu Buổi 9
- [ ] Kế thừa được ndarray và vector hóa từ Buổi 8.
- [ ] Giải thích được bản chất Boolean Mask.
- [ ] Sử dụng được điều kiện đơn và điều kiện kết hợp.
- [ ] Phân biệt được &, |, ~ với and, or, not.
- [ ] Biết trích xuất giá trị và vị trí mẫu.
- [ ] Biết tính thống kê trên nhóm dữ liệu được lọc.
- [ ] Phân biệt dữ liệu hợp lệ, cảnh báo và ngoài giới hạn.
- [ ] Biết sử dụng một tiêu chí thống kê để đánh dấu giá trị khác biệt.
- [ ] Không tự động xóa hoặc thay thế dữ liệu.
- [ ] Có 5 bài tập thực hành tăng dần độ khó.
- [ ] Có 3 bài tập về nhà với mục tiêu củng cố, mở rộng và cầu nối.
- [ ] Có đáp án, dữ liệu kiểm thử và rubric.
- [ ] Hoàn thành được một chương trình báo cáo dữ liệu cảm biến.
XII. Cầu nối sang Buổi 10 và Buổi 11
Buổi 9 không nên mở rộng sang biểu đồ hoặc DataFrame. Tuy nhiên, cần tạo ra sản phẩm dữ liệu đủ tốt để sử dụng tiếp.
Đã học – Buổi 8
NumPy cơ bản

Biểu diễn dữ liệu bằng ndarray, vector hóa, chuyển đổi ADC sang điện áp và thống kê.
Đang hoàn thiện – Buổi 9
NumPy lọc và phân tích

Boolean Mask, lọc theo tiêu chí, thống kê nhóm và đánh dấu giá trị cần kiểm tra.
Tiếp theo – Buổi 10
Matplotlib

Biểu diễn dữ liệu đo bằng biểu đồ đường, scatter, bar; thể hiện ngưỡng, đơn vị và các mẫu được đánh dấu.
Buổi 11
Pandas

Tổ chức dữ liệu nhiều cảm biến thành DataFrame, đọc CSV, lọc, sắp xếp, groupby và xử lý giá trị thiếu cơ bản.
Sản phẩm chuyển tiếp: chương trình Buổi 9 phải tạo được các nhóm dữ liệu đã lọc và thông tin về những mẫu cần kiểm tra. Buổi 10 sử dụng chúng để trực quan hóa; Buổi 11 tổ chức chúng thành dữ liệu bảng để phân tích thuận tiện hơn.
Nhận xét chuyên môn và đề xuất chốt
Mình đánh giá cấu trúc Buổi 9 này phù hợp với tiến trình hiện tại, nhưng có một điểm cần giữ thật chặt khi triển khai: không để nội dung phát hiện bất thường lấn át mục tiêu chính là học Boolean Mask và xử lý dữ liệu bằng NumPy.

Nên xác định trọng tâm theo tỷ lệ:
Nội dung	Mức ưu tiên
Boolean Mask và lọc một điều kiện	Rất cao
Kết hợp nhiều điều kiện	Rất cao
Thống kê trên dữ liệu được lọc	Cao
Kiểm tra giới hạn kỹ thuật	Cao
Phát hiện khác biệt theo thống kê	Vừa phải
Các thuật toán phát hiện bất thường nâng cao	Không đưa vào
Điểm quan trọng nhất là sự phát triển tư duy qua ba buổi:
- Buổi 7: Sinh viên tự xây dựng thuật toán lọc bằng Python thuần.
- Buổi 8: Sinh viên biết biểu diễn và tính toán trên mảng bằng NumPy.
- Buổi 9: Sinh viên biết đặt tiêu chí, lựa chọn dữ liệu, kiểm tra và đánh giá kết quả.
Như vậy, sinh viên không chỉ học thêm một thư viện mà còn hiểu được quy trình xử lý dữ liệu đo trong một bài toán kỹ thuật thực tế.

Mình đề xuất giữ Buổi 9 theo cấu trúc này để chuyển sang hoàn thiện Buổi 10 – Matplotlib, trong đó biểu đồ sẽ trở thành công cụ giúp sinh viên quan sát và giải thích những kết quả lọc, cảnh báo và thống kê đã thực hiện ở Buổi 9.