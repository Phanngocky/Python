# CHƯƠNG 1: TỔNG QUAN VỀ PYTHON VÀ MÔI TRƯỜNG LẬP TRÌNH

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 01 ([`Buoi_01`](../Thuc_Hanh/Buoi_01_Python_Co_Ban_Va_Dai_Luong_Ky_Thuat.md))  
> **Ngữ cảnh xuyên suốt:** Thiết lập môi trường thực thi Python cục bộ (`VS Code`) và trực tuyến (`Google Colab`), phân biệt quy trình thực thi của C/C++ với Python (`CPython`), và chạy chương trình hiển thị thông số trạm cảm biến đầu tiên.  
> **Phạm vi chương:** Chương này giới thiệu vai trò của Python trong kỹ thuật Điện – Điện tử, môi trường lập trình, cách tổ chức và thực thi chương trình, cùng những nguyên tắc cơ bản khi làm việc với mã nguồn. Các kiến thức về biến, kiểu dữ liệu, nhập/xuất, chuyển đổi kiểu và biểu thức số học được trình bày chính thức trong **Chương 2**. **Buổi thực hành 01** kết hợp kiến thức của cả Chương 1 và Chương 2 để xây dựng chương trình kỹ thuật tuần tự đầu tiên.

---

## 1.1. Giới thiệu vấn đề và vai trò của Python trong kỹ thuật Điện tử

Trong lĩnh vực Điện – Điện tử, người kỹ sư thường xuyên phải tính toán các đại lượng kỹ thuật, đọc và kiểm định dữ liệu đo lường dạng bảng, thống kê, trực quan hóa và dự báo xu hướng. **Python** đáp ứng tốt các nhu cầu xử lý dữ liệu và tự động hóa tính toán này nhờ cú pháp dễ đọc, chạy đa nền tảng và hệ sinh thái thư viện khoa học phong phú (`NumPy`, `Matplotlib`, `Pandas`, `scikit-learn`).

Bảng 1.1 định vị các bước phổ biến trong quy trình xử lý dữ liệu kỹ thuật bằng Python trong học phần này (mô hình các trạm cảm biến được dùng làm bối cảnh mô phỏng gần với chuyên ngành Điện – Điện tử để người học hình dung quy trình xử lý dữ liệu, không gắn với giao tiếp phần cứng thực tế):

| Công việc xử lý dữ liệu kỹ thuật | Công cụ trong học phần | Ví dụ minh họa |
| :--- | :--- | :--- |
| Tính toán đại lượng cơ bản | Python cơ bản | Tính điện áp từ mã ADC, công suất tức thời, trung bình mẫu |
| Tổ chức và đọc/ghi dữ liệu đo | Python (`List`, `Dictionary`, `TXT/CSV`) | Lưu và đọc bảng dữ liệu mô phỏng 12 trạm cảm biến |
| Kiểm tra, lọc và tính toán mảng | Python với `NumPy` | Lọc giá trị ngoài miền, phát hiện bất thường thống kê |
| Trực quan hóa dữ liệu | Python với `Matplotlib` | Vẽ biến thiên nhiệt độ, độ ẩm, biểu đồ cột, histogram |
| Quản lý bảng và phân tích tổng hợp | Python với `Pandas` | Xử lý dữ liệu thiếu, gom nhóm theo trạm, ghép bảng, dự báo cơ bản |

Vì sinh viên năm thứ hai ngành Điện tử **đã được học và làm quen với** ngôn ngữ lập trình **C** (các khái niệm biến, kiểu dữ liệu, điều kiện và vòng lặp), Chương 1 tận dụng nền tảng đó để giúp sinh viên so sánh quy trình thực thi giữa **C** và **Python**, thiết lập môi trường lập trình chuẩn và chạy thành công chương trình Python đầu tiên.

---

## 1.2. Mục tiêu học tập

Sau khi hoàn thành Chương 1, sinh viên có khả năng:

1. Trình bày được vai trò của Python trong chuỗi thu thập, xử lý và phân tích dữ liệu kỹ thuật Điện – Điện tử.
2. Phân biệt được quy trình thực thi chương trình **C** và **Python** ở mức khái quát.
3. Nhận biết được các thành phần cơ bản của môi trường lập trình Python và lựa chọn được môi trường cục bộ (`VS Code`) hoặc trực tuyến (`Google Colab`) phù hợp.
4. Cài đặt và kiểm tra được môi trường Python `3.11+` cục bộ bằng `VS Code`, hoặc sử dụng được môi trường `Google Colab` để tạo, lưu và chạy một chương trình Python đơn giản.
5. Nhận diện được một số lỗi thường gặp khi cài đặt môi trường và chạy chương trình ban đầu.

---

## 1.3. Kiến thức nền tảng và cơ chế thực thi

### 1.3.1. Chương trình Python và mã nguồn

- **Chương trình** là tập hợp các câu lệnh được viết theo đúng cú pháp của ngôn ngữ lập trình để máy tính thực hiện một nhiệm vụ xác định.
- **Tệp mã nguồn Python** thường có phần mở rộng **`.py`** (ví dụ `hello.py`, `station_info.py`), được lưu dưới dạng văn bản thuần (*plain text*) theo bảng mã `UTF-8`.
- Nội dung bên trong tệp `.py` là **mã nguồn** con người đọc được, **chưa phải mã máy** mà CPU có thể thực thi trực tiếp; chương trình cần một môi trường Python tương ứng để thực thi.
- Mã nguồn Python có thể được chạy trực tiếp từ **Terminal/PowerShell** (`python hello.py`), từ trình soạn thảo **VS Code**, hoặc trong các ô mã của môi trường **Notebook** (`.ipynb`).

Ví dụ tệp mã nguồn tối giản `hello.py`:

```python
print("Python 3.11+ ready for Electronics!")
```

Khi lưu đoạn mã trên thành tệp `hello.py`, máy tính chỉ lưu một chuỗi ký tự văn bản; phải đến khi gọi lệnh `python hello.py`, môi trường Python mới phân tích và thực thi câu lệnh `print(...)`.

### 1.3.2. Trình thông dịch Python và CPython

Cần phân biệt hai khái niệm thường bị dùng lẫn:
- **Python** là tên của **ngôn ngữ lập trình** (quy định cú pháp, ngữ nghĩa và thư viện chuẩn).
- **CPython** là **triển khai chính thức và phổ biến nhất** của ngôn ngữ Python (được cài đặt khi tải Python từ `python.org`).

Khi chạy một chương trình Python bằng **CPython**, trình thông dịch **không** đọc nguyên văn từng dòng văn bản thô rồi thực thi trực tiếp từng dòng theo nghĩa đen. Thay vào đó, CPython phân tích cú pháp mã nguồn, biên dịch mã nguồn sang dạng mã trung gian gọi là **`bytecode`**, rồi giao cho **môi trường thực thi Python** — thường được mô tả thông qua **Python Virtual Machine (`PVM`)** — thực hiện các chỉ lệnh bytecode đó.

### 1.3.3. Quy trình thực thi mã nguồn Python

Hình 1.1 mô tả năm giai đoạn khái quát khi chạy một tệp `.py` bằng CPython:

<p align="center"><img src="assets/ch01/fig01_00_quy_trinh_thuc_thi_cpython.png" alt="Quy trình thực thi mã nguồn Python qua CPython và PVM" width="780"/></p>
<p align="center"><em>Hình 1.1: Quy trình thực thi mã nguồn Python trên CPython (Mã nguồn .py → Phân tích &amp; biên dịch → Bytecode → PVM → Kết quả).</em></p>

Từ Hình 1.1, quy trình thực thi mã nguồn Python trên trình thông dịch chuẩn `CPython` gồm bốn điểm cốt lõi sau:
1. **Chức năng từng khối:** (1) *Mã nguồn `.py`* chứa các câu lệnh Python; (2) *Phân tích cú pháp & biên dịch* kiểm tra tính hợp lệ của cú pháp và chuyển mã nguồn sang dạng trung gian; (3) *Bytecode* lưu tập chỉ lệnh trung gian của Python (có thể được lưu đệm trong thư mục `__pycache__` dưới dạng tệp `.pyc`); (4) *PVM* đọc và thực thi lần lượt từng chỉ lệnh bytecode; (5) *Kết quả chương trình* được xuất ra màn hình, tệp dữ liệu hoặc thông báo lỗi thực thi.
2. **Vì sao cần bước phân tích và biên dịch:** Bước này bảo đảm mã nguồn tuân thủ đúng cú pháp Python trước khi chạy, đồng thời chuyển câu lệnh văn bản dài sang dạng chỉ lệnh gọn hơn để PVM thực thi hiệu quả hơn.
3. **Bytecode khác mã máy CPU ở điểm nào:** Mã máy CPU (chẳng hạn tệp thực thi `.exe` sinh ra khi biên dịch chương trình C trên Windows) gắn chặt với hệ điều hành và kiến trúc CPU để thực thi trực tiếp. Ngược lại, **bytecode** là mã trung gian chỉ dành cho máy ảo Python (`PVM`), không chạy trực tiếp trên CPU nếu thiếu môi trường Python.
4. **Luồng xử lý tổng thể:** Khi người dùng chạy `python hello.py`, toàn bộ quá trình phân tích cú pháp → tạo bytecode → thực thi trên PVM diễn ra tự động trong một lần gọi lệnh, nên người lập trình thấy kết quả ngay mà không cần thao tác biên dịch – liên kết thủ công như trong C/C++.

### 1.3.4. Một số đặc điểm của quá trình thực thi

- Python kiểm tra lỗi cú pháp (`SyntaxError`) trước khi thực thi phần mã tương ứng.
- Các lỗi trong quá trình chạy (*runtime error*, như `NameError` hay chia cho `0`) chỉ xuất hiện khi luồng thực thi đi tới đúng câu lệnh gây lỗi.
- Chương trình Python thông thường không yêu cầu sinh viên tự tạo tệp thực thi `.exe` như quy trình biên dịch C/C++.
- Dù mã Python chạy qua PVM, Python vẫn có thể gọi các thư viện tính toán khoa học được tối ưu hoặc viết bằng C/C++ (như `NumPy` ở Chương 9) để đạt hiệu năng cao.

---

## 1.4. Cài đặt, giới thiệu Python và luồng thực thi chương trình

### 1.4.1. Cài đặt Python và thiết lập môi trường lập trình (Windows)

Toàn bộ học phần và bộ kiểm thử được chuẩn hóa thống nhất trên phiên bản **Python 3.11 trở lên (`Python 3.11+`)**. Trước khi bắt đầu, cần phân biệt rõ các thành phần:
- **Python (`3.11+`):** thành phần **bắt buộc** để chạy mã nguồn.
- **Visual Studio Code (VS Code):** công cụ soạn thảo và hỗ trợ chạy mã.
- **Tiện ích mở rộng Python / Jupyter trong VS Code:** phần mở rộng cài thêm vào VS Code (khác với **Jupyter Notebook** là môi trường sổ tay tương tác chạy độc lập trên trình duyệt).

**Quy trình cài đặt và kiểm tra trên Windows:**

1. **Cài đặt Python `3.11+`:**
   - Truy cập https://www.python.org/downloads/ và tải bộ cài Python `3.11+` (bản 64-bit).
   - Khi chạy bộ cài, **bắt buộc đánh dấu chọn ô `Add python.exe to PATH`** ở phía dưới cửa sổ cài đặt, rồi chọn **Install Now**.
2. **Kiểm tra phiên bản trình thông dịch:** Mở PowerShell hoặc Command Prompt và chạy:

   ```powershell
   python --version
   python -m pip --version
   ```

   Nếu màn hình trả về phiên bản `Python 3.11.x` (hoặc mới hơn) và đường dẫn `pip` không báo lỗi, việc cài đặt đã thành công.
3. **Cài đặt VS Code và tiện ích Python:**
   - Cài đặt VS Code tại https://code.visualstudio.com/.
   - Mở mục *Extensions* (`Ctrl + Shift + X`), tìm và cài tiện ích chính thức **Python** của Microsoft (cài thêm tiện ích **Jupyter** khi làm việc với tệp `.ipynb`).
4. **Chọn đúng Python Interpreter trong VS Code:**
   - Nhấn `Ctrl + Shift + P` → gõ `Python: Select Interpreter` → chọn đúng bản `Python 3.11+` vừa cài.
5. **Tạo và chạy tệp `hello.py` đầu tiên:**
   - Tạo thư mục làm việc của học phần, tạo tệp `hello.py` chứa dòng `print("Python ready for Electronics!")` và chạy bằng nút *Run* trong VS Code hoặc lệnh `python hello.py` trong Terminal.

> **Khuyến nghị chuẩn hóa môi trường toàn học phần (mở rộng – môi trường ảo `.venv`):**
> Để tránh xung đột phiên bản thư viện giữa các môn học, sinh viên nên tạo một môi trường ảo riêng ngay trong thư mục học phần. Sử dụng `python -m pip install ...` thay cho `pip install ...` để bảo đảm thư viện được cài đúng vào trình thông dịch đang chọn. Các thư viện khoa học (`numpy`, `matplotlib`, `pandas`) **chưa cần dùng ở Chương 1** và chỉ cài khi học tới các chương tương ứng (hoặc cài trước một lần từ `requirements.txt`):
>
> ```powershell
> # Tạo môi trường ảo tên .venv
> python -m venv .venv
>
> # Kích hoạt trên Windows PowerShell:
> .\.venv\Scripts\Activate.ps1
> # (Trên macOS / Linux: source .venv/bin/activate)
>
> # Kiểm tra phiên bản Python và danh sách thư viện đã cài trong môi trường:
python --version
python -m pip list

# Cài thư viện cho các chương sau (NumPy, Matplotlib, Pandas) khi cần:
> python -m pip install -r requirements.txt
> ```
>
> *(Xử lý sự cố trên Windows PowerShell: nếu hệ thống báo chặn chạy script kích hoạt `.ps1`, chỉ khi gặp lỗi đó mới cần chạy một lần lệnh `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` rồi kích hoạt lại).*

### 1.4.2. Sử dụng Python trực tuyến trên Google Colab

Bên cạnh việc cài đặt cục bộ trên máy tính, sinh viên có thể sử dụng **Google Colaboratory (Google Colab)** tại https://colab.research.google.com/ như một phương án dự phòng chạy trực tiếp trên trình duyệt web. Đây là môi trường notebook đám mây **thường có sẵn nhiều thư viện phổ biến** (`NumPy`, `Matplotlib`, `Pandas`...), **nhưng phiên bản và danh sách thư viện có thể thay đổi theo cấu hình runtime từng thời điểm**.

**Quy trình 5 bước cơ bản trên Google Colab:**

1. **Tạo sổ tay mới:** Đăng nhập tài khoản Google → **File → New notebook in Drive** (tệp `.ipynb` được lưu trên Google Drive trong thư mục `Colab Notebooks`).
2. **Phân biệt hai loại ô (*cell*):** **Code cell** chứa mã Python thực thi được; **Text cell** chứa văn bản ghi chú Markdown.
3. **Chạy ô mã và kiểm tra phiên bản:** Nhập đoạn mã sau vào *Code cell* và nhấn `Shift + Enter`:

   ```python
   import sys
   print("Python trên Colab:", sys.version.split()[0])
   print("Môi trường sẵn sàng cho thực hành Điện - Điện tử!")
   ```

   *(Ghi chú: nếu cần cài bổ sung gói trong notebook, cú pháp `!pip install ...` là lệnh shell đặc thù của môi trường Notebook/IPython, **không** phải câu lệnh Python hợp lệ trong tệp `.py` thông thường).*
4. **Phân biệt lưu trữ tệp notebook và vùng lưu trữ tạm `/content/`:**
   - Tệp `.ipynb` nằm trên Google Drive được lưu lâu dài.
   - Thư mục `/content/` là **vùng lưu trữ tạm của phiên chạy (runtime)**; mọi tệp dữ liệu tải lên `/content/` sẽ **bị xóa khi runtime tự ngắt hoặc khởi động lại**. Khi làm việc với tệp dữ liệu (từ Buổi 05 trở đi), cần tải kết quả về máy hoặc gắn Google Drive (`drive.mount("/content/drive")`).
5. **Tải tệp nộp bài:** Chọn **File → Download → Download .ipynb** (hoặc **Download .py** theo yêu cầu bài thực hành).

**Bảng 1.2: So sánh môi trường cục bộ và Google Colab**

| Tiêu chí | Cài đặt cục bộ (`VS Code` + `.venv`) | Google Colab (Trình duyệt) |
| :--- | :--- | :--- |
| **Cài đặt ban đầu** | Cần cài Python `3.11+` và VS Code | Không cần cài đặt, chỉ cần tài khoản Google và Internet |
| **Thư viện khoa học** | Cài chủ động bằng `python -m pip install` | Thường có sẵn nhiều thư viện phổ biến; phiên bản có thể thay đổi theo runtime |
| **Lưu trữ tệp dữ liệu** | Lưu bền vững trên ổ cứng máy tính | Tệp trong `/content/` mang tính tạm thời, bị mất khi đặt lại runtime; cần lưu trên Drive |
| **Làm việc ngoại tuyến / quản lý tệp** | Chạy hoàn toàn ngoại tuyến; dễ tổ chức thư mục mã nguồn và tệp dữ liệu trên máy cá nhân | Phụ thuộc kết nối Internet và phiên chạy đám mây |

### 1.4.3. Phân biệt quy trình thực thi giữa ngôn ngữ C và Python (`CPython`)

- **Đối với ngôn ngữ C:** Mã nguồn (`.c`) đi qua chuỗi công cụ gồm các bước **tiền xử lý, biên dịch, hợp dịch và liên kết** để tạo tệp thực thi mã máy (ví dụ `.exe` trên Windows). CPU thực thi trực tiếp mã máy này.
- **Đối với Python chạy bằng CPython:** Khi chạy chương trình, mã nguồn Python được **phân tích cú pháp và biên dịch thành bytecode**, sau đó môi trường thực thi Python (`PVM`) thực hiện các chỉ lệnh bytecode này. Vì vậy, Python thường được xếp vào nhóm ngôn ngữ thông dịch, nhưng không nên hiểu rằng trình thông dịch đọc trực tiếp từng dòng văn bản và thực thi nguyên văn dòng đó.

**Bảng 1.3: So sánh khái quát giữa ngôn ngữ C và Python chạy bằng CPython**

| Tiêu chí | Ngôn ngữ C | Python chạy bằng CPython |
| :--- | :--- | :--- |
| **Quá trình thực thi** | Qua chuỗi công cụ biên dịch và liên kết thành tệp thực thi trước khi chạy | Mã nguồn được phân tích, biên dịch thành bytecode rồi thực thi bởi môi trường Python (`PVM`) |
| **Sản phẩm trung gian / đầu ra** | Tệp mã máy thực thi (`.exe`...) phù hợp với hệ điều hành và CPU đích | Bytecode và kết quả thực thi trong môi trường Python |
| **Phát hiện lỗi** | Lỗi cú pháp và lỗi kiểu dữ liệu thường được phát hiện khi biên dịch; lỗi logic và lỗi khi chạy vẫn có thể tồn tại | Lỗi cú pháp được phát hiện ở bước phân tích/biên dịch; lỗi thực thi xuất hiện khi đi tới câu lệnh gây lỗi |
| **Tốc độ** | Thường có lợi thế với mã máy được tối ưu trực tiếp cho hệ thống | Phụ thuộc cách triển khai và thư viện; mã Python thuần thường chậm hơn mã C tương đương nhưng có thể dùng thư viện tính toán tối ưu bằng C/C++ |
| **Thế mạnh sử dụng** | Lập trình hệ thống, chương trình cần tốc độ cao và kiểm soát sát bộ nhớ | Xử lý, phân tích, thống kê, trực quan hóa dữ liệu và thử nghiệm thuật toán nhanh |

Trong chương trình đào tạo, kiến thức nền từ **ngôn ngữ C** giúp sinh viên nhanh chóng làm quen với tư duy thuật toán, còn **Python** giúp triển khai nhanh các bài toán tính toán và xử lý dữ liệu kỹ thuật.

### 1.4.4. Thứ tự thực thi tuần tự và chú thích trong mã nguồn

Ở dạng cơ bản nhất, một chương trình Python gồm các câu lệnh được đặt trên từng dòng và **thực thi tuần tự từ trên xuống dưới** theo luồng khái quát: **Mã nguồn `.py` → Môi trường Python (`CPython/PVM`) → Kết quả chương trình**. Các thao tác nhập dữ liệu (`input()`), chuyển đổi kiểu (`int()`, `float()`), tính toán biểu thức và định dạng hiển thị sẽ được học chính thức ở **Chương 2**.

Trong mã nguồn, ký tự **`#`** đánh dấu **chú thích (*comment*)**. Mọi nội dung đứng sau `#` trên cùng một dòng sẽ được trình thông dịch bỏ qua khi thực thi. Chú thích dùng để ghi lại mục đích của chương trình hoặc giải thích ngắn gọn ý nghĩa câu lệnh giúp người đọc dễ theo dõi.

---

## 1.5. Ví dụ ứng dụng: Chương trình đầu tiên hiển thị thông số trạm cảm biến

```python
# Chương trình đầu tiên: hiển thị thông tin tĩnh của trạm cảm biến S01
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

**Giải thích:**
- Đây là chương trình minh họa việc thực thi các câu lệnh Python và hiển thị thông tin đã được xác định trước trong mã nguồn (lấy bối cảnh mô phỏng trạm cảm biến để gần với chuyên ngành Điện – Điện tử). Chương trình **chưa** nhập dữ liệu từ người dùng và **chưa** xử lý giá trị đo; các thao tác nhập dữ liệu và tính toán đại lượng kỹ thuật sẽ được học chính thức ở **Chương 2**.
- Hàm `print()` hiển thị nội dung văn bản ra màn hình.
- Bốn câu lệnh `print()` được thực thi lần lượt đúng theo thứ tự xuất hiện từ trên xuống dưới.
- Sinh viên có thể lưu đoạn mã trên thành tệp `station_s01.py` và chạy trực tiếp từ Terminal bằng lệnh `python station_s01.py` hoặc nhấn nút *Run* trong VS Code.

---

## 1.6. Lỗi thường gặp khi cài đặt môi trường, chạy chương trình và cách khắc phục

Bảng 1.4 tổng hợp các lỗi phổ biến nhất khi mới làm quen môi trường Python (ở Chương 1 chỉ yêu cầu nhận diện và kiểm tra nguyên nhân cơ bản, chưa yêu cầu viết cấu trúc bắt lỗi `try-except`):

| Lỗi thường gặp | Nguyên nhân thường gặp | Cách khắc phục |
| :--- | :--- | :--- |
| Không nhận diện lệnh `python` | Chưa cài Python hoặc quên đánh dấu `Add python.exe to PATH` lúc cài đặt | Kiểm tra cài đặt và cấu hình lại biến môi trường `PATH` |
| VS Code không chạy được Python | Chưa cài tiện ích Python hoặc chưa chọn Python interpreter | Cài tiện ích Python và chọn đúng trình thông dịch qua `Python: Select Interpreter` |
| Không tìm thấy tệp `.py` | Terminal đang đứng ở thư mục khác hoặc gõ sai tên tệp | Dùng lệnh `cd` chuyển tới đúng thư mục chứa tệp hoặc kiểm tra lại tên tệp |
| Chạy nhầm phiên bản Python | Máy có nhiều bản Python hoặc nhiều môi trường ảo khác nhau | Kiểm tra `python --version` và đối chiếu interpreter đang chọn trong VS Code |
| Lỗi `SyntaxError` | Viết sai cú pháp (thiếu dấu ngoặc, thiếu dấu nháy đóng, sai ký tự) | Đọc số dòng báo lỗi, kiểm tra cặp dấu ngoặc `()` và dấu nháy `"..."` |
| Lỗi `NameError` | Sử dụng tên hàm hoặc tên đối tượng chưa định nghĩa (ví dụ gõ nhầm `prnt(...)`) | Kiểm tra chính tả tên hàm/tên biến và vị trí khai báo |
| Không thấy kết quả mong đợi | Chưa lưu tệp, chạy nhầm tệp cũ hoặc chưa chạy đúng ô notebook | Lưu tệp (`Ctrl + S`), kiểm tra tên tệp đang chạy và thứ tự chạy các ô notebook |
| Mất tệp tạm trên Google Colab | Runtime bị ngắt hoặc đặt lại làm xóa dữ liệu trong `/content/` | Lưu tệp quan trọng trên Google Drive hoặc tải về máy cá nhân |

---

## 1.7. Tóm tắt chương và câu hỏi ôn tập

### Tóm tắt
1. **Vai trò của Python:** Python là ngôn ngữ bậc cao linh hoạt, phù hợp cho xử lý, kiểm tra, phân tích, thống kê và trực quan hóa dữ liệu kỹ thuật trong chuyên ngành Điện – Điện tử.
2. **Quy trình thực thi C và Python:** Ngôn ngữ C biên dịch – liên kết mã nguồn thành tệp mã máy thực thi trước khi chạy; Python (`CPython`) biên dịch mã nguồn `.py` sang `bytecode` rồi thực thi trong môi trường `PVM`.
3. **Cơ chế CPython:** Mã nguồn `.py` chưa phải mã máy CPU; bước phân tích cú pháp phát hiện `SyntaxError` trước khi chạy, còn lỗi thực thi xuất hiện khi luồng chạy tới câu lệnh gây lỗi.
4. **Môi trường & xử lý lỗi ban đầu:** Có thể lập trình cục bộ bằng Python `3.11+` + `VS Code` (khuyến nghị dùng `.venv` và `python -m pip`) hoặc trực tuyến bằng `Google Colab`, đồng thời nắm cách nhận diện các lỗi môi trường và cú pháp cơ bản.

### Câu hỏi ôn tập
1. Vì sao Python thuận lợi cho việc xử lý, phân tích và trực quan hóa dữ liệu kỹ thuật so với việc viết toàn bộ từ đầu bằng ngôn ngữ C?
2. Phân biệt **Python** (ngôn ngữ lập trình) và **CPython** (một triển khai của ngôn ngữ).
3. **Bytecode** khác mã máy CPU ở những điểm nào?
4. Tại sao không nên hiểu CPython là trình thông dịch đọc trực tiếp từng dòng văn bản thô rồi thực thi nguyên văn?
5. Phân biệt môi trường chạy tệp `.py` cục bộ (`VS Code`) với môi trường sổ tay trực tuyến (`Google Colab`) về cách cài đặt, lưu trữ tệp và khả năng làm việc ngoại tuyến.
6. Khi `VS Code` không chạy được tệp Python hoặc không hiện kết quả mong đợi, cần kiểm tra những yếu tố nào?

---

## 1.8. Tài liệu tham khảo

1. Python Software Foundation, *The Python Tutorial — Using the Python Interpreter*, https://docs.python.org/3/tutorial/interpreter.html.
2. Python Software Foundation, *The Python Language Reference — Execution Model*, https://docs.python.org/3/reference/executionmodel.html.
3. Python Software Foundation, *venv — Creation of virtual environments*, https://docs.python.org/3/library/venv.html.
4. Microsoft Visual Studio Code Documentation, *Python in Visual Studio Code & Using Python Environments*, https://code.visualstudio.com/docs/python/environments.
5. Google Colaboratory Documentation, *Welcome to Colaboratory & External data / Runtime guide*, https://colab.research.google.com/.
