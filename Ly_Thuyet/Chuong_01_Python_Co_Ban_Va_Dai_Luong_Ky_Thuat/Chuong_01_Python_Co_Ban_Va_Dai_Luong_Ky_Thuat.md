# CHƯƠNG 1: PYTHON CƠ BẢN VÀ CÁC ĐẠI LƯỢNG KỸ THUẬT

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 01 (`Thuc_Hanh/Buoi_01/`)  
> **Ngữ cảnh xuyên suốt:** Cảm biến nhiệt độ, bộ chuyển đổi tương tự – số ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$), điện áp, dòng điện và công suất trên mạch điện cơ bản.

---

## 1.1. Giới thiệu chương

Trong kỹ thuật Điện – Điện tử hiện đại, việc thu thập dữ liệu từ cảm biến, chuyển đổi giá trị số sang đại lượng vật lý và tính toán thông số mạch không còn thực hiện thủ công bằng máy tính bỏ túi. Python cung cấp một môi trường lập trình có cú pháp rõ ràng, cho phép người kỹ sư biểu diễn trực tiếp các đại lượng đo, thực hiện phép tính theo công thức vật lý và xuất kết quả có đơn vị một cách nhất quán.

Chương 1 xây dựng nền tảng đầu tiên cho toàn bộ học phần: cách một chương trình Python thực thi tuần tự, cách lưu trữ đại lượng kỹ thuật bằng biến và kiểu dữ liệu, cách tiếp nhận dữ liệu từ bàn phím, thực hiện phép toán số học và trình bày kết quả chuẩn xác. Chương này đóng vai trò tài liệu tự học trước giờ lên lớp theo mô hình lớp học đảo ngược và là cơ sở trực tiếp cho Buổi thực hành 01.

---

## 1.2. Mục tiêu học tập

Sau khi hoàn thành Chương 1, sinh viên có khả năng:

1. Cài đặt được Python 3.10+, cấu hình công cụ lập trình cục bộ (VS Code / Jupyter Notebook, `.venv`) hoặc sử dụng môi trường trực tuyến Google Colab để chạy kiểm chứng chương trình đầu tiên.
2. Trình bày được cấu trúc thực thi tuần tự của một chương trình Python cơ bản và vai trò của chú thích.
3. Khai báo, đặt tên và sử dụng biến lưu trữ các đại lượng đo lường theo quy ước kỹ thuật.
4. Phân biệt và lựa chọn đúng bốn kiểu dữ liệu cơ bản (`int`, `float`, `str`, `bool`) và kiểm tra kiểu bằng hàm `type()`.
5. Tiếp nhận dữ liệu từ bàn phím bằng `input()` và chuyển đổi kiểu dữ liệu sang số nguyên (`int()`) hoặc số thực (`float()`) trước khi tính toán.
6. Vận dụng các toán tử số học và thứ tự ưu tiên phép toán để tính toán điện áp từ giá trị ADC, dòng điện, công suất và giá trị trung bình của nhiều phép đo.
7. Định dạng kết quả hiển thị kèm đơn vị đo bằng `print()` và `f-string`, đồng thời phân biệt rõ độ chính xác hiển thị với giá trị gốc lưu trong biến.

---

## 1.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Kiến thức đại số cơ bản và kiến thức mạch điện sơ cấp (định luật Ohm $I = U / R$, công suất $P = U \cdot I$, khái niệm cơ bản về bộ chuyển đổi tương tự – số). Không yêu cầu kinh nghiệm lập trình trước đó.
- **Phạm vi và giới hạn kiến thức của Chương 1:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 1 |
| :--- | :--- | :--- |
| **Kiến thức chính thức** | Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `input()`, `int()`, `float()`, `str()`, toán tử số học, thứ tự ưu tiên, `print()`, `f-string` | Hiểu bản chất, tự viết chương trình và kiểm chứng kết quả |
| **Kiến thức chưa học** | Câu lệnh điều kiện (`if/elif/else`), vòng lặp (`for/while`), `list`, `dict`, hàm tự định nghĩa (`def`), xử lý ngoại lệ (`try/except`), đọc/ghi tệp | Không sử dụng trong phần bắt buộc; chỉ nhận diện vấn đề dữ liệu sai để chuẩn bị cho Chương 2 |

---

## 1.4. Cài đặt, giới thiệu Python và luồng thực thi chương trình

### 1.4.1. Cài đặt Python và thiết lập môi trường lập trình

Trước khi viết chương trình đầu tiên, ta chuẩn bị môi trường làm việc thống nhất trên máy tính (khuyến nghị **Python 3.10 trở lên**):

1. **Tải và cài đặt Python trên Windows:**
   - Truy cập trang chính thức https://www.python.org/downloads/ và tải bộ cài Python 3.x (bản 64-bit).
   - Khi chạy bộ cài, **bắt buộc đánh dấu chọn ô `Add python.exe to PATH`** ở phía dưới cửa sổ cài đặt, sau đó chọn **Install Now**. Nếu bỏ qua tùy chọn này, cửa sổ dòng lệnh (Terminal / PowerShell) sẽ không nhận diện được lệnh `python`.
2. **Kiểm tra cài đặt thành công:**
   Mở PowerShell hoặc Command Prompt và chạy hai lệnh kiểm tra phiên bản trình thông dịch và trình quản lý gói (`pip`):

   ```powershell
   python --version
   pip --version
   ```

   Nếu màn hình trả về phiên bản (ví dụ `Python 3.11.9`) và đường dẫn `pip` không báo lỗi, việc cài đặt đã hoàn tất.
3. **Cài đặt công cụ lập trình (IDE — *Integrated Development Environment*):**
   - **Visual Studio Code (VS Code):** cài đặt tại https://code.visualstudio.com/, sau đó mở mục *Extensions* cài thêm hai tiện ích mở rộng chính thức của Microsoft là **Python** và **Jupyter**. VS Code dùng để soạn và chạy cả tệp mã nguồn `.py` lẫn tệp notebook `.ipynb`.
   - **Jupyter Notebook:** cho phép chạy từng khối lệnh độc lập và hiển thị bảng dữ liệu, biểu đồ trực tiếp ngay dưới mã nguồn, đặc biệt thuận lợi từ các chương xử lý dữ liệu và trực quan hóa về sau.
4. **Tạo và kích hoạt môi trường ảo (`.venv`):**
   Để tránh xung đột phiên bản thư viện giữa các môn học hoặc dự án khác nhau, ta tạo một môi trường ảo riêng ngay trong thư mục dự án học phần:

   ```powershell
   # Tạo môi trường ảo tên .venv trong thư mục hiện tại
   python -m venv .venv

   # Kích hoạt môi trường ảo trên Windows PowerShell
   .\.venv\Scripts\Activate.ps1

   # Cài đặt thư viện khi cần ở các chương sau (ví dụ NumPy, Matplotlib, Pandas)
   pip install numpy matplotlib pandas
   ```

   *(Trường hợp PowerShell chặn chạy kịch bản kích hoạt, thực hiện một lần lệnh `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` rồi chạy lại lệnh kích hoạt).*
5. **Chạy kiểm chứng chương trình đầu tiên:**
   Tạo tệp `hello.py` chứa dòng lệnh `print("Python ready for Electronics!")` và chạy bằng `python hello.py` trong Terminal (hoặc nhấn nút *Run* trong VS Code). Khi dòng chữ hiển thị sạch trên màn hình, môi trường đã sẵn sàng cho toàn bộ học phần.

### 1.4.2. Sử dụng Python trực tuyến trên Google Colab

Bên cạnh việc cài đặt cục bộ trên máy tính, sinh viên có thể lập trình và thực hành Python trực tiếp trên trình duyệt web bằng **Google Colaboratory (Google Colab)** tại https://colab.research.google.com/ mà không cần cài đặt trình thông dịch hay thư viện. Đây là môi trường Jupyter Notebook chạy trên máy chủ đám mây, đã cài sẵn toàn bộ thư viện trọng tâm của học phần (`NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`).

**Quy trình 5 bước làm việc trên Google Colab:**

1. **Đăng nhập và tạo sổ tay mới:** Truy cập https://colab.research.google.com/, đăng nhập bằng tài khoản Google và chọn **File → New notebook in Drive** (tạo tệp sổ tay `.ipynb` tự động lưu trên Google Drive trong thư mục `Colab Notebooks`).
2. **Phân biệt hai loại ô (*cell*):**
   - **Code cell (`+ Code`):** Chứa mã nguồn Python thực thi được.
   - **Text cell (`+ Text`):** Chứa văn bản mô tả, công thức và nhận xét kỹ thuật theo cú pháp Markdown.
3. **Chạy mã nguồn và kiểm tra phiên bản:** Nhập hai dòng lệnh sau vào một *Code cell* rồi nhấn **`Shift + Enter`** (hoặc biểu tượng nút *Play* bên trái ô):

   ```python
   import sys
   print("Python trên Colab:", sys.version.split()[0])
   print("Môi trường sẵn sàng cho thực hành Điện - Điện tử!")
   ```

   *(Lưu ý quan trọng: các biến đã khai báo ở ô trên được giữ lại trong bộ nhớ cho các ô bên dưới; do đó luôn chạy các ô theo đúng thứ tự từ trên xuống dưới, hoặc chọn **Runtime → Run all** để kiểm chứng chương trình hoàn chỉnh).*
4. **Đưa tệp dữ liệu (`.txt`, `.csv`) vào Colab (phục vụ từ Buổi 05 trở đi):**
   - *Cách 1 (tải tạm trong phiên làm việc):* Nhấn biểu tượng thư mục **Files** ở thanh bên trái → nhấn biểu tượng **Upload to session storage** để tải tệp dữ liệu vào thư mục `/content/`.
   - *Cách 2 (lưu lâu dài qua Google Drive):* Kết nối Google Drive để đọc/ghi tệp bền vững ngay cả khi phiên chạy tự ngắt:

   ```python
   from google.colab import drive
   drive.mount("/content/drive")
   ```

5. **Lưu và tải tệp nộp bài:** Chọn **File → Download → Download .ipynb** (hoặc **Download .py** khi bài yêu cầu tệp mã nguồn thuần) để nộp bài thực hành đúng định dạng.

**So sánh chọn môi trường thực hành (Cài đặt cục bộ vs Google Colab):**

| Tiêu chí | Cài đặt cục bộ (VS Code + `.venv`) | Google Colab (Trình duyệt) |
| :--- | :--- | :--- |
| **Cài đặt ban đầu** | Cần cài Python, VS Code và tạo `.venv` | Không cần cài đặt, chỉ cần tài khoản Google và Internet |
| **Thư viện khoa học** | Cài thủ công bằng `pip install` khi cần | Cài sẵn `NumPy`, `Matplotlib`, `Pandas`, `scikit-learn` |
| **Lưu trữ tệp dữ liệu** | Lưu trực tiếp trên ổ cứng máy tính, không bị xóa khi tắt máy | Tệp tải lên `/content/` **tự động bị xóa** khi ngắt phiên (*runtime reset*); cần lưu trên Google Drive |
| **Kết nối phần cứng / ngoại tuyến** | Làm việc được khi không có Internet; đọc trực tiếp cổng nối tiếp COM/UART từ vi điều khiển | Phụ thuộc Internet; không truy cập trực tiếp cổng COM cục bộ |

### 1.4.3. Giới thiệu Python và phân biệt ngôn ngữ biên dịch với ngôn ngữ thông dịch

**Python** là ngôn ngữ lập trình bậc cao, cú pháp ngắn gọn, dễ đọc và sở hữu hệ sinh thái thư viện phong phú (`NumPy`, `Pandas`, `Matplotlib`, `scikit-learn`...). Trong chuỗi công việc của kỹ sư Điện – Điện tử, Python thường đảm nhiệm tầng xử lý ở máy tính: thu thập dữ liệu đo gửi lên từ vi điều khiển hoặc cảm biến, đổi giá trị đếm số sang đơn vị vật lý, lọc nhiễu, thống kê, vẽ đồ thị và xây dựng mô hình phân loại trạng thái thiết bị.

Để hiểu rõ vị trí của Python so với các ngôn ngữ lập trình quen thuộc trong ngành (đặc biệt là **C/C++** dùng lập trình vi điều khiển STM32), ta cần phân biệt **ngôn ngữ biên dịch** (*Compiled Language*) và **ngôn ngữ thông dịch** (*Interpreted Language*):

- **Ngôn ngữ biên dịch (ví dụ: C, C++):** Toàn bộ tệp mã nguồn (`.c`, `.cpp`) phải đi qua **trình biên dịch** (*Compiler*, như GCC, Keil ARMCC) để dịch một lần sang mã máy nhị phân (`.exe`, `.hex`, `.bin`) trước khi chạy. CPU thực thi trực tiếp mã máy này nên tốc độ rất cao và kiểm soát sát phần cứng.
- **Ngôn ngữ thông dịch (ví dụ: Python):** Không cần bước biên dịch riêng thành tệp thực thi `.exe` trước khi chạy. Khi chạy lệnh `python script.py`, **trình thông dịch** (*Interpreter*, cụ thể là CPython) chuyển mã nguồn sang mã trung gian (*bytecode*) trong bộ nhớ rồi thực thi tuần tự từng lệnh. Cách làm này cho phép thử nghiệm nhanh, chạy tương tác từng dòng lệnh và gỡ lỗi thuận tiện.

Bảng 1.1 đối chiếu những khác biệt cốt lõi giữa hai nhóm ngôn ngữ trong thực tế kỹ thuật Điện – Điện tử.

| Tiêu chí so sánh | Ngôn ngữ biên dịch (C / C++) | Ngôn ngữ thông dịch (Python) |
| :--- | :--- | :--- |
| **Cơ chế thực thi** | Dịch toàn bộ mã nguồn sang mã máy (`.exe`, `.hex`) trước rồi mới chạy | Trình thông dịch đọc và thực thi trực tiếp từng câu lệnh lúc chạy (*runtime*) |
| **Thời điểm phát hiện lỗi** | Phát hiện lỗi cú pháp và lỗi kiểu dữ liệu toàn cục ngay ở bước biên dịch | Phát hiện lỗi cú pháp trước khi chạy; lỗi kiểu và lỗi logic chỉ xuất hiện khi luồng chạy đi tới dòng lệnh đó |
| **Tốc độ thực thi** | Rất nhanh, tối ưu bộ nhớ và định thời thời gian thực | Chậm hơn ở vòng lặp thuần, nhưng đạt tốc độ cao khi gọi thư viện viết bằng C/C++ (như NumPy) |
| **Tính di động** | Tệp mã máy phụ thuộc hệ điều hành và kiến trúc CPU (x86, ARM Cortex-M) | Cùng một tệp `.py` chạy được trên Windows, Linux, macOS miễn có trình thông dịch Python |
| **Vai trò trong Điện – Điện tử** | Viết firmware thời gian thực trên vi điều khiển (STM32, ESP32), điều khiển ngắt, PWM, ADC phần cứng | Thu thập log, tính toán khoa học, phân tích dữ liệu đo, trực quan hóa, kiểm thử tự động và học máy |

Trong kỹ thuật hiện đại, hai nhóm ngôn ngữ này **bổ trợ lẫn nhau** chứ không thay thế nhau: C/C++ chạy trực tiếp trên vi điều khiển để đọc cảm biến theo thời gian thực, còn Python chạy trên máy tính để phân tích, trực quan hóa và đánh giá dữ liệu thu được.

### 1.4.4. Thứ tự thực thi tuần tự và luồng xử lý bốn bước

Một chương trình Python cơ bản gồm chuỗi các câu lệnh được thực hiện lần lượt từ trên xuống dưới. Khi viết chương trình xử lý phép đo ở Chương 1, ta tổ chức mã nguồn theo bốn bước chuẩn thể hiện ở Hình 1.1: **Nhập dữ liệu → Chuyển đổi kiểu → Tính toán biểu thức → Hiển thị kết quả kèm đơn vị**.

<p align="center"><img src="../assets/ch01/fig01_01_luong_xu_ly_du_lieu_cam_bien.png" alt="Luồng xử lý dữ liệu đo lường cơ bản 4 bước trong Python" width="780"/></p>
<p align="center"><em>Hình 1.1: Luồng xử lý dữ liệu đo lường cơ bản bốn bước trong Python ở Chương 1.</em></p>

Trong mã nguồn, ký tự `#` đánh dấu phần chú thích (comment). Trình thông dịch bỏ qua toàn bộ nội dung đứng sau `#` trên cùng một dòng. Chú thích dùng để giải thích ý nghĩa vật lý, đơn vị hoặc công thức, giúp mã nguồn dễ đọc và dễ kiểm tra lại.

---

## 1.5. Biến và các kiểu dữ liệu cơ bản

### 1.5.1. Biến và quy tắc đặt tên trong kỹ thuật

**Biến** (*variable*) là tên định danh dùng để tham chiếu đến một giá trị đang lưu trong bộ nhớ. Phép gán sử dụng dấu `=` theo cú pháp:

```python
ten_bien = gia_tri
```

Trong đó, dấu `=` mang nghĩa *gán giá trị bên phải cho tên biến bên trái*, không phải phép so sánh bằng trong toán học. Nếu gán lại một giá trị mới cho cùng tên biến, biến sẽ tham chiếu đến giá trị mới đó.

Quy tắc đặt tên biến hợp lệ trong Python:
- Chỉ chứa chữ cái (`a–z`, `A–Z`), chữ số (`0–9`) và dấu gạch dưới (`_`).
- Không được bắt đầu bằng chữ số (ví dụ `1_sensor` là sai, `sensor_1` là đúng).
- Phân biệt chữ hoa và chữ thường (`voltage` và `Voltage` là hai biến khác nhau).
- Không trùng với các từ khóa dành riêng của Python (`if`, `for`, `class`, `import`, `True`, `False`, `None`...).

**Quy ước đặt tên kỹ thuật áp dụng thống nhất trong toàn học phần:** sử dụng tiếng Anh dạng chữ thường nối bằng dấu gạch dưới (*snake_case*) và gắn hậu tố đơn vị khi cần thiết, chẳng hạn `adc_value`, `v_ref`, `voltage_v`, `temperature_c`, `resistance_ohm`, `sensor_id`.

### 1.5.2. Bốn kiểu dữ liệu cơ bản và hàm `type()`

Mỗi giá trị trong Python đều thuộc một kiểu dữ liệu xác định. Kiểu dữ liệu quyết định những phép toán nào có thể thực hiện trên giá trị đó. Bảng 1.2 tổng hợp bốn kiểu dữ liệu cơ bản dùng trong Chương 1.

| Kiểu dữ liệu | Tên đầy đủ | Bản chất lưu trữ | Ví dụ trong kỹ thuật Điện – Điện tử |
| :--- | :--- | :--- | :--- |
| `int` | Integer (Số nguyên) | Số nguyên không có phần thập phân | Giá trị đếm ADC (`0` đến `4095`), số lần lấy mẫu (`5`) |
| `float` | Floating-point (Số thực) | Số thực có dấu chấm thập phân | Điện áp (`3.3`), nhiệt độ (`25.6`), điện trở (`1000.0`) |
| `str` | String (Chuỗi ký tự) | Dãy ký tự đặt trong dấu nháy đơn `'...'` hoặc nháy kép `"..."` | Mã cảm biến (`"ST01"`), tên đại lượng (`"Temperature"`) |
| `bool` | Boolean (Luận lý) | Chỉ nhận một trong hai giá trị `True` hoặc `False` | Cờ trạng thái cảm biến (`is_active = True`) |

Để kiểm tra kiểu dữ liệu hiện tại của một biến hoặc giá trị, ta dùng hàm dựng sẵn `type()`.

#### Ví dụ 1.1: Khai báo biến lưu thông tin cảm biến và kiểm tra kiểu dữ liệu

**Yêu cầu:** Lưu mã cảm biến `"ST01"`, tên đại lượng `"Temperature"`, giá trị nhiệt độ `25.6 °C` và hiển thị thông tin cùng kiểu dữ liệu của từng biến.

```python
sensor_id = "ST01"
measurement_name = "Temperature"
temperature_c = 25.6

print("Sensor ID:", sensor_id)
print("Measurement:", measurement_name)
print("Temperature:", temperature_c, "C")
print(type(sensor_id), type(temperature_c))
```

**Kết quả thực thi:**

```text
Sensor ID: ST01
Measurement: Temperature
Temperature: 25.6 C
<class 'str'> <class 'float'>
```

**Phân tích:** Mã cảm biến `"ST01"` chứa chữ cái nên phải lưu bằng kiểu `str`; kể cả khi mã chỉ gồm chữ số có số `0` đứng đầu (như `"01"`), ta vẫn dùng `str` để bảo toàn ký tự định danh thay vì lưu bằng số nguyên.

---

## 1.6. Nhập dữ liệu từ bàn phím và chuyển đổi kiểu

### 1.6.1. Đặc tính của hàm `input()`

Hàm `input(chuoi_nhac)` tạm dừng chương trình, hiển thị chuỗi nhắc ra màn hình và chờ người dùng nhập dữ liệu rồi nhấn phím `Enter`.

Điểm quan trọng về bản chất: **giá trị trả về của `input()` luôn có kiểu chuỗi (`str`)**, ngay cả khi người dùng gõ chữ số `2500` hay `25.6`. Nếu ta đem trực tiếp chuỗi `"2500"` thực hiện phép chia `"/ 4095"`, Python sẽ báo lỗi `TypeError` vì không thể chia một chuỗi ký tự cho một số.

```python
adc_text = input("Enter ADC value: ")
print(type(adc_text))  # Luôn in ra <class 'str'>
```

### 1.6.2. Chuyển đổi kiểu dữ liệu (Type Casting)

Để tính toán trên dữ liệu nhập từ bàn phím, ta chuyển chuỗi sang kiểu số tương ứng bằng hai hàm `int()` và `float()`:

```python
adc_value = int(input("Enter ADC value: "))
temperature_c = float(input("Enter temperature (C): "))
```

Ngược lại, hàm `str()` chuyển một giá trị số thành chuỗi khi cần ghép nối văn bản.

**Giới hạn tại Chương 1:** Nếu người dùng nhập một chuỗi không biểu diễn đúng định dạng số (ví dụ nhập `"abc"` cho `int()` hoặc nhập `"2500.5"` cho `int()`), trình thông dịch sẽ dừng chương trình và báo lỗi `ValueError`. Việc chủ động kiểm tra và xử lý lỗi nhập liệu sẽ được học chính thức ở Chương 2.

---

## 1.7. Phép toán số học và thứ tự ưu tiên

### 1.7.1. Hệ thống toán tử số học

Bảng 1.3 trình bày bảy toán tử số học cơ bản trong Python và ngữ cảnh ứng dụng kỹ thuật.

| Phép toán | Toán tử | Ví dụ biểu thức | Kết quả | Ứng dụng kỹ thuật |
| :--- | :-: | :--- | :-: | :--- |
| Cộng | `+` | `24.5 + 25.0` | `49.5` | Tính tổng nhiều lần đo |
| Trừ | `-` | `24.9 - 23.8` | `1.1` | Tính độ biến thiên giữa hai lần đo |
| Nhân | `*` | `5.0 * 0.005` | `0.025` | Tính công suất điện $P = U \cdot I$ |
| Chia thực | `/` | `5 / 1000` | `0.005` | Tính dòng điện $I = U / R$ (luôn trả về `float`) |
| Chia lấy phần nguyên | `//` | `125 // 60` | `2` | Tách số phút nguyên từ tổng số giây |
| Chia lấy phần dư | `%` | `125 % 60` | `5` | Tính số giây dư còn lại |
| Lũy thừa | `**` | `2 ** 12 - 1` | `4095` | Tính giá trị đếm cực đại của ADC 12 bit |

### 1.7.2. Thứ tự ưu tiên phép toán và vai trò của dấu ngoặc

Khi một biểu thức chứa nhiều toán tử, Python tính theo thứ tự ưu tiên từ cao xuống thấp:

1. Biểu thức trong ngoặc tròn `()`
2. Lũy thừa `**`
3. Nhân, chia, chia nguyên, chia dư (`*`, `/`, `//`, `%`) — tính từ trái sang phải
4. Cộng, trừ (`+`, `-`) — tính từ trái sang phải

Việc thiếu dấu ngoặc là nguyên nhân phổ biến gây sai kết quả kỹ thuật mà chương trình không hề báo lỗi cú pháp. Xét phép tính trung bình năm mẫu nhiệt độ:
- Viết đúng: `(t1 + t2 + t3 + t4 + t5) / 5` → cộng đủ 5 mẫu rồi mới chia 5.
- Viết sai: `t1 + t2 + t3 + t4 + t5 / 5` → chỉ chia riêng `t5` cho 5 rồi cộng bốn mẫu còn lại.

---

## 1.8. Hiển thị kết quả và định dạng bằng `f-string`

### 1.8.1. Hàm `print()` và chuỗi định dạng `f-string`

Hàm `print()` xuất giá trị ra màn hình chuẩn. Khi cần kết hợp nhãn mô tả, giá trị biến và đơn vị đo trên cùng một dòng, ta sử dụng chuỗi định dạng **`f-string`** (*formatted string literal*) bằng cách đặt chữ `f` ngay trước dấu mở nháy và đặt biểu thức trong cặp ngoặc nhọn `{...}`:

```python
voltage = 2.014652
print(f"Voltage: {voltage:.3f} V")
```

### 1.8.2. Định dạng chữ số thập phân và căn chỉnh cột

Các bộ định dạng dùng thường xuyên trong báo cáo kỹ thuật:
- `:.2f` — hiển thị số thực với đúng 2 chữ số sau dấu chấm thập phân (thường dùng cho nhiệt độ °C, dòng điện mA).
- `:.3f` — hiển thị số thực với đúng 3 chữ số sau dấu chấm thập phân (thường dùng cho điện áp V, công suất W).
- `:.4f` — hiển thị số thực với đúng 4 chữ số sau dấu chấm thập phân (thường dùng cho dòng điện nhỏ đơn vị A).
- `:<8` — căn lề trái trong khung rộng 8 ký tự, giúp căn thẳng cột khi in bảng nhiều cảm biến.

**Phân biệt giá trị gốc và giá trị hiển thị:** Định dạng `:.2f` hay `:.3f` chỉ làm tròn chuỗi ký tự xuất ra màn hình, **không làm thay đổi giá trị dấu phẩy động gốc đang lưu trong biến**.

<p align="center"><img src="../assets/ch01/fig01_02_chuyen_doi_adc_12bit_va_dinh_dang.png" alt="Chuyển đổi ADC 12-bit sang điện áp và phân biệt giá trị gốc với định dạng hiển thị" width="780"/></p>
<p align="center"><em>Hình 1.2: Ánh xạ mẫu chuẩn ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$) và sự khác biệt giữa giá trị lưu trong biến với kết quả định dạng hiển thị.</em></p>

---

## 1.9. Các ví dụ ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 1.2: Chuyển đổi giá trị ADC 12 bit sang điện áp

**Bối cảnh kỹ thuật:** Bộ chuyển đổi tương tự – số (**ADC** — *Analog-to-Digital Converter*) 12 bit trên vi điều khiển có giá trị đếm từ `0` đến $2^{12} - 1 = 4095$ với điện áp tham chiếu $V_{\text{ref}} = 3.3\text{ V}$. Mô hình chuyển đổi lý tưởng:

$$V = \frac{ADC}{4095} \times 3.3$$

```python
adc_value = 3200
v_ref = 3.3
adc_max = 4095

voltage = adc_value / adc_max * v_ref
print(f"ADC value: {adc_value}")
print(f"Voltage: {voltage:.3f} V")
```

**Kết quả thực thi:**

```text
ADC value: 3200
Voltage: 2.579 V
```

**Phân tích kết quả và ý nghĩa kỹ thuật:**
- `adc_value` là dữ liệu đếm nguyên đầu vào; `voltage` là **dữ liệu dẫn xuất** tính ra từ `adc_value`, không phải một phép đo độc lập bằng đồng hồ đo điện áp.
- Công thức trên là mô hình lý tưởng, chưa xét đến sai số tuyến tính của bộ ADC, sai số nguồn tham chiếu $V_{\text{ref}}$ và suy hao trên mạch đầu vào.
- Khi `adc_value = 0`, điện áp tính ra là `0.000 V`; khi `adc_value = 4095`, điện áp đạt giá trị tham chiếu `3.300 V`.

### Ví dụ 1.3: Tính dòng điện và công suất trên điện trở theo định luật Ohm

**Yêu cầu:** Nhập điện áp $U$ (V) và điện trở $R$ ($\Omega$), tính dòng điện $I = U / R$ (hiển thị theo A và mA) và công suất tiêu tán $P = U \cdot I$ (W).

```python
voltage = float(input("Enter voltage (V): "))
resistance = float(input("Enter resistance (Ohm): "))

current = voltage / resistance
power = voltage * current

print(f"Current: {current:.4f} A")
print(f"Current: {current * 1000:.2f} mA")
print(f"Power: {power:.3f} W")
```

**Kết quả thử với `voltage = 5`, `resistance = 1000`:**

```text
Enter voltage (V): 5
Enter resistance (Ohm): 1000
Current: 0.0050 A
Current: 5.00 mA
Power: 0.025 W
```

**Phân tích:** Việc quy đổi sang mA (`current * 1000`) giúp kỹ sư đọc nhanh dòng tải nhỏ trong mạch điện tử. Trường hợp nhập `resistance = 0` sẽ gây lỗi chia cho không (`ZeroDivisionError`), sẽ được kiểm tra bằng cấu trúc điều kiện ở Chương 2.

### Ví dụ 1.4: Tính tổng và giá trị trung bình của năm phép đo nhiệt độ

**Yêu cầu:** Một cảm biến nhiệt độ ghi nhận năm mẫu liên tiếp: `24.5`, `25.0`, `25.5`, `26.0`, `24.0` (°C). Tính tổng và nhiệt độ trung bình.

```python
t1 = 24.5
t2 = 25.0
t3 = 25.5
t4 = 26.0
t5 = 24.0

total = t1 + t2 + t3 + t4 + t5
average = total / 5

print(f"Total: {total:.2f} C")
print(f"Average temperature: {average:.2f} C")
```

**Kết quả thực thi:**

```text
Total: 125.00 C
Average temperature: 25.00 C
```

**Phân tích:** Ở Chương 1, việc dùng năm biến rời `t1..t5` giúp ta nắm chắc cơ chế lưu trữ từng đại lượng. Khi số lượng mẫu tăng lên hàng trăm hoặc hàng nghìn lần đo, cách khai báo từng biến sẽ không còn phù hợp — đó là động lực trực tiếp dẫn sang cấu trúc danh sách (`list`) và vòng lặp ở các chương tiếp theo.

### Ví dụ 1.5: Trình bày bảng kết quả đo của ba cảm biến

**Yêu cầu:** Tính điện áp cho ba cảm biến `ST01` (`ADC = 1000`), `ST02` (`ADC = 2000`), `ST03` (`ADC = 3000`) dùng ADC 12 bit ($V_{\text{ref}} = 3.3\text{ V}$) và in thành bảng căn thẳng cột.

```python
adc1 = 1000
adc2 = 2000
adc3 = 3000
v_ref = 3.3
adc_max = 4095

voltage1 = adc1 / adc_max * v_ref
voltage2 = adc2 / adc_max * v_ref
voltage3 = adc3 / adc_max * v_ref

print("Sensor   ADC      Voltage")
print(f"ST01     {adc1:<8} {voltage1:.3f} V")
print(f"ST02     {adc2:<8} {voltage2:.3f} V")
print(f"ST03     {adc3:<8} {voltage3:.3f} V")
```

**Kết quả thực thi:**

```text
Sensor   ADC      Voltage
ST01     1000     0.806 V
ST02     2000     1.612 V
ST03     3000     2.418 V
```

---

## 1.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách nhận diện và khắc phục |
| :--- | :--- | :--- |
| `TypeError` khi cộng hoặc chia dữ liệu nhập | Quên chuyển kiểu chuỗi trả về từ `input()` sang `int` hoặc `float` | Bọc `int(input(...))` hoặc `float(input(...))` trước khi tính toán |
| `ValueError` khi chuyển kiểu | Nhập chữ (`"abc"`) hoặc số thập phân (`"2500.5"`) vào hàm `int()` | Phân biệt **lỗi kiểu dữ liệu** (không ép kiểu được) với **lỗi miền giá trị** (`-10`, `5000` vẫn là `int` nhưng ngoài dải `0–4095`) |
| Sai kết quả tính trung bình | Thiếu dấu ngoặc tròn quanh tổng tử số (`t1 + ... + t5 / 5`) | Luôn nhóm tử số bằng ngoặc `(t1 + t2 + t3 + t4 + t5) / 5` |
| `NameError` | Gõ sai chính tả hoặc sai chữ hoa/thường tên biến đã khai báo | Kiểm tra nhất quán tên biến theo quy ước *snake_case* |
| Thiếu đơn vị đo ở kết quả | Chỉ in con số trần (`2.015`) gây mơ hồ giữa V và mV, A và mA | Luôn gắn đơn vị rõ ràng trong `f-string` (`V`, `mV`, `A`, `mA`, `W`, `C`) |
| Nhầm lẫn giữa làm tròn hiển thị và sửa biến | Nghĩ rằng `f"{v:.2f}"` làm thay đổi giá trị biến `v` | Nhớ rằng `f-string` chỉ định dạng chuỗi xuất; muốn đổi giá trị số mới dùng `round()` |

---

## 1.11. Tổng kết kiến thức và Liên kết kế thừa

- Một chương trình Python cơ bản thực hiện tuần tự qua bốn bước: **Nhập (`input`) → Ép kiểu (`int`/`float`) → Tính toán biểu thức → Xuất định dạng (`print` + `f-string`)**.
- Bốn kiểu dữ liệu nền tảng gồm `int`, `float`, `str`, `bool`; kiểm tra bằng `type()`.
- Thông số chuẩn dùng xuyên suốt học phần: **ADC 12 bit (`0–4095`), $V_{\text{ref}} = 3.3\text{ V}$, công thức lý tưởng $V = (ADC / 4095) \times 3.3$**.
- **Bảng kế thừa sang Chương 2 và Buổi thực hành tiếp theo:**

| Nội dung đã hình thành ở Chương 1 | Hạn chế hiện tại | Giải pháp ở Chương 2 – Chương 3 |
| :--- | :--- | :--- |
| Chuyển đổi ADC 12 bit và tính công suất | Chưa chặn được `ADC < 0`, `ADC > 4095`, `R = 0` hay nhập chữ `"abc"` | Câu lệnh `if/elif/else` và xử lý ngoại lệ `try/except` (Chương 2) |
| Tính trung bình 5 mẫu và bảng 3 cảm biến bằng biến rời | Không mở rộng được khi có 100 hoặc 1.000 mẫu đo | Vòng lặp `for/while` (Chương 2) và danh sách `list` (Chương 3) |

---

## 1.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Trình bày sự khác nhau giữa dấu `=` trong toán học và dấu `=` trong câu lệnh gán của Python.
2. Giải thích vì sao câu lệnh `adc = input("ADC: ")` sau đó tính `adc / 4095` sẽ phát sinh lỗi.
3. Trong bốn kiểu `int`, `float`, `str`, `bool`, ta nên chọn kiểu nào để lưu: (a) mã cảm biến `"ST04"`, (b) giá trị đếm ADC `2500`, (c) nhiệt độ `24.8 °C`, (d) trạng thái kích hoạt cảm biến?
4. Cho biến `voltage = 2.014652`. Sau khi chạy `print(f"{voltage:.2f} V")`, giá trị lưu trong biến `voltage` là `2.01` hay vẫn là `2.014652`? Giải thích.
5. Xét năm giá trị người dùng nhập cho đầu vào ADC 12 bit: `2500`, `abc`, `-10`, `5000`, `2500.5`. Phân loại từng trường hợp vào ba nhóm: *hợp lệ*, *lỗi kiểu dữ liệu*, *lỗi miền giá trị*.

---

## 1.13. Bài tập vận dụng và Thực hành tương ứng

Toàn bộ hệ thống bài thực hành trên lớp (`BT1.1` → `BT1.5`) và bài tập về nhà (`HW1.1` → `HW1.3`) gắn trực tiếp với Chương 1 được tổ chức thành gói học liệu hoàn chỉnh tại thư mục **`Thuc_Hanh/Buoi_01/`**:

- **Thực hành tại lớp (`03_Class_Exercises.docx`):** `BT1.1` (nhập/hiển thị thông tin cảm biến) → `BT1.2` (chuyển đổi ADC 12 bit) → `BT1.3` (định luật Ohm và công suất) → `BT1.4` (trung bình 5 phép đo) → `BT1.5` (bảng kết quả 3 cảm biến).
- **Bài tập về nhà (`04_Homework.docx`):** `HW1.1` (củng cố chuyển đổi 5 giá trị ADC: `500, 1200, 2000, 2800, 3500` → kết quả tham chiếu `0.403, 0.967, 1.612, 2.256, 2.821 V`), `HW1.2` (phân tích 5 phép đo nhiệt độ), `HW1.3` (cầu nối nhận diện lỗi kiểu dữ liệu và lỗi miền giá trị cho Chương 2).

---

## 1.14. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
3. STMicroelectronics, *RM0090 Reference Manual: STM32F405/415, STM32F407/417, STM32F427/437 and STM32F429/439 advanced Arm®-based 32-bit MCUs* (Mục 13: Analog-to-digital converter — chuẩn tham chiếu ADC 12 bit).
