# CHƯƠNG 1: TỔNG QUAN VỀ PYTHON VÀ MÔI TRƯỜNG LẬP TRÌNH

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 01 ([`Buoi_01`](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md))  
> **Ngữ cảnh xuyên suốt:** Thiết lập môi trường thực thi Python cục bộ (`VS Code`) và trực tuyến (`Google Colab (lưu ý phiên bản thư viện cài sẵn trên Colab có thể thay đổi theo thời điểm; người lập trình có thể kiểm tra bằng `import numpy; print(numpy.__version__)` và cài bổ sung bằng `!pip install ...` khi cần)`), phân biệt cơ chế thông dịch với biên dịch và chạy chương trình hiển thị thông số trạm cảm biến đầu tiên.

---

## 1.1. Giới thiệu vấn đề và vai trò của Python trong kỹ thuật Điện tử

Trong lĩnh vực Điện – Điện tử và đo lường tự động, bên cạnh lập trình nhúng C/C++ trực tiếp trên vi điều khiển hay ngôn ngữ mô tả phần cứng (Verilog/VHDL), người kỹ sư cần một ngôn ngữ bậc cao gọn nhẹ để thu thập nhật ký đo, kiểm định dữ liệu cảm biến, tính toán thống kê và vẽ biểu đồ báo cáo. **Python** đáp ứng trọn vẹn vai trò này nhờ cú pháp gần với ngôn ngữ tự nhiên, chạy đa nền tảng và sở hữu hệ sinh thái thư viện khoa học chuẩn hóa (`NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`).

Vì sinh viên năm thứ hai ngành Điện tử **đã được học qua ngôn ngữ lập trình C** (đã nắm vững các khái niệm khai báo biến, kiểu dữ liệu, biến cục bộ, biến toàn cục, lưu đồ thuật toán, điều kiện và vòng lặp), Chương 1 tập trung vào quá trình **chuyển đổi tư duy từ ngôn ngữ biên dịch (C) sang ngôn ngữ thông dịch (Python)** và thiết lập môi trường thực hành nhanh chóng.

## 1.2. Mục tiêu học tập

> **Cơ chế thực thi chính xác trên CPython:** Mã nguồn Python trước hết được phân tích cú pháp, sau đó **CPython biên dịch thành mã trung gian (*bytecode*)**, cuối cùng **máy ảo Python (*PVM – Python Virtual Machine*)** thực thi *bytecode* đó — không phải trình thông dịch đọc và chạy thô từng dòng văn bản theo nghĩa đen.

Sau khi hoàn thành Chương 1, sinh viên có khả năng:
1. Giải thích vai trò của Python trong chuỗi xử lý dữ liệu kỹ thuật Điện – Điện tử.
2. Phân biệt rõ bản chất giữa **ngôn ngữ biên dịch** (như C/C++) và **ngôn ngữ thông dịch** (như Python).
3. Cài đặt thành công Python `3.11+` kèm `VS Code` trên máy cá nhân hoặc sử dụng thành thạo **Google Colab** trên trình duyệt.
4. Tổ chức thư mục mã nguồn gọn gàng, chạy được chương trình Python đầu tiên và đọc hiểu thông báo lỗi cú pháp cơ bản.

## 1.3. Kiến thức nền tảng và cơ chế thực thi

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

<p align="center"><img src="assets/ch01/fig01_01_luong_xu_ly_du_lieu_cam_bien.png" alt="Luồng xử lý dữ liệu đo lường cơ bản 4 bước trong Python" width="780"/></p>
<p align="center"><em>Hình 1.1: Luồng xử lý dữ liệu đo lường cơ bản bốn bước trong Python ở Chương 1.</em></p>

Trong mã nguồn, ký tự `#` đánh dấu phần chú thích (comment). Trình thông dịch bỏ qua toàn bộ nội dung đứng sau `#` trên cùng một dòng. Chú thích dùng để giải thích ý nghĩa vật lý, đơn vị hoặc công thức, giúp mã nguồn dễ đọc và dễ kiểm tra lại.

---



## 1.5. Ví dụ ứng dụng: Chương trình đầu tiên hiển thị thông số trạm cảm biến

```python
# Chương trình đầu tiên: hiển thị thông tin trạm cảm biến S01
print("=== HỆ THỐNG GIÁM SÁT 12 TRẠM CẢM BIẾN ===")
print("Mã trạm      : S01")
print("Tọa độ (X,Y) : (10 m, 10 m)")
print("Trạng thái   : Sẵn sàng thu thập dữ liệu 24 giờ")
```

**Kết quả thực thi:**
```text
=== HỆ THỐNG GIÁM SÁT 12 TRẠM CẢM BIẾN ===
Mã trạm      : S01
Tọa độ (X,Y) : (10 m, 10 m)
Trạng thái   : Sẵn sàng thu thập dữ liệu 24 giờ
```

## 1.6. Lỗi thường gặp khi cài đặt môi trường và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Lệnh `python` không được nhận diện trên Windows | Quên tích chọn `Add python.exe to PATH` lúc cài đặt | Cài đặt lại hoặc bổ sung đường dẫn Python vào biến môi trường `PATH` |
| Sai tiếng Việt có dấu khi in hoặc đọc tệp | Terminal chưa dùng bảng mã UTF-8 | Luôn khai báo `encoding="utf-8"` khi mở tệp và dùng VS Code / Colab |
| Mất dữ liệu tệp trên Google Colab sau khi đóng trình duyệt | Máy ảo Colab cấp phát tạm thời | Tải kết quả về máy hoặc gắn Google Drive trước khi kết thúc phiên |

## 1.7. Tóm tắt chương và câu hỏi ôn tập

- Python là ngôn ngữ **thông dịch** (thực thi tuần tự từng dòng qua bytecode), dễ đọc, phù hợp xử lý dữ liệu đo lường; có thể chạy cục bộ (`VS Code`) hoặc trực tuyến (`Google Colab`).
- **Câu hỏi ôn tập:** (1) Phân biệt ngôn ngữ biên dịch và ngôn ngữ thông dịch? (2) Khi nào nên dùng `VS Code` cục bộ và khi nào nên dùng `Google Colab`? (3) Dấu `#` trong mã Python có tác dụng gì?

## 1.8. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — Using the Python Interpreter*, https://docs.python.org/3/tutorial/interpreter.html.
