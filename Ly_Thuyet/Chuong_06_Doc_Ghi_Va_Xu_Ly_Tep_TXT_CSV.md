# CHƯƠNG 6: ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 05 ([`Buoi_05`](../Thuc_Hanh/Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md))  
> **Ngữ cảnh xuyên suốt:** Đọc nhật ký cảm biến từ tệp văn bản (`TXT`) và tệp phân tách dấu phẩy (`CSV`), bỏ qua dòng tiêu đề và dòng trống, kiểm định dữ liệu theo quy trình bốn tầng, tính thống kê và xuất báo cáo độc lập ra tệp.

---

## 6.1. Giới thiệu chương

Ở các chương trước, dữ liệu đo được nhập trực tiếp từ bàn phím hoặc khai báo cố định trong mã nguồn. Cách làm đó chỉ phù hợp với quy mô vài phép đo thử nghiệm; trong thực tế đo lường và thu thập dữ liệu cảm biến, kết quả đo cần được **lưu trữ bền vững trên tệp** để đọc lại, so sánh giữa nhiều đợt đo, lọc bản ghi lỗi và xuất báo cáo tự động.

Chương 6 trình bày cơ chế mở, đọc, ghi và quản lý tệp văn bản cơ bản trong Python (`open()`, `with open()`, các chế độ `"r"`, `"w"`, `"a"`, các phương thức đọc/ghi và xử lý lỗi `FileNotFoundError`), đồng thời kết nối trực tiếp với thao tác chuỗi (`strip()`, `split()`), danh sách (`list`) và hàm đã học.

Trong hệ thống đo lường và giám sát, dữ liệu thường được lưu dưới dạng các bản ghi có cấu trúc, trong đó mỗi bản ghi chứa thời gian đo, mã cảm biến hoặc trạm đo và các đại lượng vật lý tương ứng. Khi đọc dữ liệu từ tệp, chương trình không thể mặc định mọi bản ghi đều hợp lệ. Một số trường có thể bị bỏ trống, sai định dạng hoặc nằm ngoài miền đo cho phép. Vì vậy, quy trình xử lý dữ liệu cần bao gồm các bước đọc, kiểm định, phân loại, tính toán và lưu kết quả ra tệp mới để bảo toàn dữ liệu đo ban đầu. Đây là cơ sở để tổ chức các chương trình xử lý dữ liệu cảm biến ở những chương tiếp theo.

---

## 6.2. Mục tiêu học tập

Sau khi hoàn thành Chương 6, sinh viên có khả năng:

1. Giải thích vai trò của tệp trong lưu trữ dữ liệu đo lường; phân biệt tệp văn bản thuần (`TXT`) và tệp dữ liệu có cấu trúc (`CSV`).
2. Sử dụng đúng `with open(..., mode, encoding="utf-8")`; phân biệt chính xác ba chế độ mở tệp cốt lõi (`"r"`, `"w"`, `"a"`) và xử lý lỗi tệp bằng `try-except FileNotFoundError`.
3. Lựa chọn phù hợp giữa bốn phương thức đọc: `read()`, `readline()`, `readlines()` và duyệt từng dòng `for line in file`.
4. Trình bày bản chất lưu trữ tuần tự của tệp văn bản, sử dụng `write()`, `writelines()` kèm `\n` để ghi mới hoặc ghi thêm (`"a"`) mà vẫn bảo toàn dữ liệu gốc.
5. Đọc và ghi tệp `CSV` chuẩn bằng thư viện `csv` (`csv.reader`, `csv.DictReader`, `csv.writer`, `csv.DictWriter`, `newline=""`), đồng thời giải thích khi nào chỉ nên dùng `split(",")` để minh họa nguyên lý.
6. Kết hợp đọc tệp với quy trình kiểm định bốn tầng (và mở rộng kiểm tra ngữ nghĩa 12 trạm) để lọc bản ghi hợp lệ, lưu dấu vết bản ghi lỗi và xuất báo cáo độc lập.

> **Lưu ý phân tầng kiến thức:** Các nội dung về con trỏ tệp (`tell()`, `seek()`), chế độ mở tệp mở rộng (`"x"`, `"r+"`, `"w+"`, `"a+"`), chèn/cập nhật/xóa dòng và ghi qua tệp tạm `os.replace()` được xếp ở mức **đọc thêm mở rộng**, không bắt buộc trong phần thực hành chính của Buổi 05.

---

## 6.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu, `if/elif/else`, vòng lặp `for`, `try-except ValueError`, chuỗi (`strip`, `split`), danh sách (`list`) và hàm (`def`) (Chương 2, 3, 4 và 5).
- **Phạm vi và giới hạn kiến thức của Chương 6:**

| Nhóm | Nội dung | Mức độ |
| :--- | :--- | :--- |
| **Ôn tập** | `strip()`, `split()`, `list`, vòng lặp, hàm, `try-except` | Kế thừa |
| **Kiến thức chính** | `open()`, `with open()`, `"r"`/`"w"`/`"a"`, UTF-8, đọc từng dòng, `write()`, `writelines()`, `FileNotFoundError` | Bắt buộc |
| **CSV chuẩn** | `csv.reader`, `csv.DictReader`, `csv.writer`, `csv.DictWriter`, `newline=""` | Bắt buộc |
| **Mở rộng** | `tell()`, `seek()`, `"x"`, `"r+"`, `"w+"`, `"a+"`, cập nhật/chèn/xóa dòng, `os.replace()` | Đọc thêm |
| **Chưa học** | Pandas, NumPy, Excel, cơ sở dữ liệu | Chưa thuộc Chương 6 |

---

## 6.4. Tệp văn bản (`TXT`) và tệp dữ liệu (`CSV`) trong kỹ thuật

Hai định dạng tệp văn bản phổ biến nhất trong thu thập dữ liệu đo lường cơ bản là:

- **Tệp văn bản `TXT`:** Lưu từng giá trị đo hoặc nhật ký dạng tự do theo từng dòng (ví dụ `temperature.txt`, `voltage.txt`, `adc_data.txt`, `sensor_report.txt`).
- **Tệp `CSV` (*Comma-Separated Values*):** Tệp văn bản có cấu trúc bảng; dòng đầu tiên thường là **dòng tiêu đề** nêu tên các trường, mỗi dòng tiếp theo là **một bản ghi** có các trường ngăn cách nhau bằng dấu phẩy:

```text
sensor_id,temperature_c,adc_value
S01,25.6,2500
S02,27.4,3120
S03,29.1,1800
```

Điểm cốt lõi cần lưu ý: khi đọc bằng các phương thức tệp chuẩn của Python, **mọi dòng dữ liệu đều được trả về dưới dạng chuỗi (`str`)** kèm ký tự xuống dòng `\n` ở cuối. Do đó, dữ liệu số trong tệp bắt buộc phải được làm sạch bằng `strip()` và chuyển kiểu (`float()`, `int()`) trước khi tính toán.

---

## 6.5. Cơ chế mở tệp, quản lý `with open()` và ba chế độ `"r"`, `"w"`, `"a"`

### 6.5.1. Cú pháp `with open()` và bảng mã UTF-8

Khi mở tệp bằng `open()`, hệ điều hành cấp phát một luồng tài nguyên tệp. Thay vì mở thủ công rồi tự gọi `file.close()` (dễ bị quên khi phát sinh lỗi giữa chừng), ta **luôn ưu tiên cấu trúc `with open()`** để Python tự động đóng tệp ngay khi thoát khỏi khối lệnh:

```python
with open("sensor_log.csv", "r", encoding="utf-8") as file:
    content = file.read()
```

Tham số `encoding="utf-8"` bảo đảm tệp chứa tiếng Việt có dấu hoặc ký hiệu đơn vị (`°C`) được đọc và ghi nhất quán trên mọi hệ điều hành.

### 6.5.2. So sánh ba chế độ mở tệp và bốn phương thức đọc

Hình 6.1 tổng hợp sự khác biệt giữa ba chế độ mở tệp (`"r"`, `"w"`, `"a"`) và bốn phương thức đọc tệp cơ bản. Đặc biệt cần phân biệt chế độ **`"w"`** (xóa sạch toàn bộ nội dung cũ nếu tệp đã tồn tại) với chế độ **`"a"`** (giữ nguyên dữ liệu cũ và ghi nối tiếp vào cuối tệp).

| Phương thức | Kết quả | Khi phù hợp |
| :--- | :--- | :--- |
| `read()` | Một chuỗi chứa toàn bộ nội dung | Tệp nhỏ, cần xử lý toàn bộ nội dung |
| `readline()` | Một dòng mỗi lần gọi | Đọc tiêu đề hoặc đọc tuần tự có kiểm soát |
| `readlines()` | Danh sách tất cả các dòng | Tệp nhỏ cần chỉnh sửa danh sách dòng |
| `for line in file` | Duyệt từng dòng | Đọc tuần tự, phù hợp với tệp lớn hơn |

> **Lưu ý bộ nhớ:** `readlines()` đưa toàn bộ các dòng vào danh sách trong bộ nhớ; không nên khuyến khích dùng cách này cho tệp có dung lượng rất lớn.

<p align="center"><img src="assets/ch06/fig06_01_so_sanh_che_do_mo_tep_va_phuong_thuc_doc.png" alt="So sánh 3 chế độ mở tệp r, w, a và 4 phương thức đọc tệp trong Python" width="780"/></p>
<p align="center"><em>Hình 6.1: So sánh đặc tính ba chế độ mở tệp (<code>"r"</code>, <code>"w"</code>, <code>"a"</code>) và bốn phương thức đọc dữ liệu cơ bản trong Python.</em></p>

Từ Hình 6.1, việc thao tác tệp văn bản trong Python cần nắm rõ ba điểm chính:
1. **Ba chế độ mở tệp:** `"r"` dùng để đọc tệp đã có (báo `FileNotFoundError` nếu thiếu), `"w"` tạo mới hoặc ghi đè toàn bộ nội dung cũ, còn `"a"` ghi nối tiếp vào cuối tệp.
2. **Bốn phương thức đọc:** `read()` lấy toàn bộ chuỗi, `readline()` đọc từng dòng, `readlines()` nạp danh sách dòng vào bộ nhớ, còn `for line in file` duyệt tuần tự tiết kiệm bộ nhớ cho tệp lớn.
3. **Đóng tệp an toàn:** Luôn kết hợp `with open(...)` với `encoding="utf-8"` để tự động giải phóng tài nguyên ngay cả khi phát sinh lỗi.

#### Ví dụ 6.1: Đọc từng dòng và bỏ qua dòng trống

```python
count = 0
with open("temperature.txt", "r", encoding="utf-8") as file:
    for line in file:
        value = line.strip()
        if value != "":
            count += 1
            print(value)
print("Số phép đo:", count)
```

### 6.5.3. Con trỏ tệp (*File Pointer*) và bảng mở rộng các chế độ mở tệp *(Đọc thêm)*

Mỗi khi mở tệp, hệ điều hành duy trì một **con trỏ tệp** (*file pointer / cursor*) đánh dấu vị trí hiện tại đang đọc hoặc ghi. Trong chế độ văn bản, `tell()` trả về giá trị vị trí hiện tại để có thể sử dụng lại với `seek()` nhằm khôi phục vị trí đọc/ghi. Không nên mặc định giá trị này luôn tương ứng trực tiếp với số byte tính từ đầu tệp, do việc giải mã ký tự và xử lý xuống dòng.

```python
with open("temperature.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()
    position = file.tell()
    second_line = file.readline()
    file.seek(position)
    second_line_again = file.readline()

print(first_line.strip())
print(second_line.strip())
print(second_line_again.strip())  # Giống second_line
```

Ngoài ba chế độ cơ bản `"r"`, `"w"`, `"a"`, người lập trình cần nắm rõ chế độ tạo mới an toàn `"x"` và nhóm chế độ đọc–ghi kết hợp (`"r+"`, `"w+"`, `"a+"`) trong Bảng 6.1:

| Chế độ | Chức năng chính | Nếu tệp chưa tồn tại | Nếu tệp đã tồn tại | Vị trí con trỏ ban đầu |
| :--- | :--- | :--- | :--- | :--- |
| `"r"` | Chỉ đọc (*read*) | Báo `FileNotFoundError` | Giữ nguyên nội dung | Đầu tệp (`0`) |
| `"w"` | Chỉ ghi (*write*) | Tự tạo tệp mới | **Xóa trắng toàn bộ nội dung cũ** | Đầu tệp (`0`) |
| `"a"` | Ghi nối tiếp (*append*) | Tự tạo tệp mới | Giữ nguyên nội dung cũ | Cuối tệp |
| `"x"` | Tạo mới độc quyền (*exclusive create*) | Tự tạo tệp mới | Báo `FileExistsError` (tránh ghi đè nhầm) | Đầu tệp (`0`) |
| `"r+"` | Đọc và ghi | Báo `FileNotFoundError` | Giữ nguyên nội dung (ghi sẽ **đè theo byte** từ vị trí con trỏ) | Đầu tệp (`0`) |
| `"w+"` | Ghi và đọc | Tự tạo tệp mới | **Xóa trắng nội dung cũ** | Đầu tệp (`0`) |
| `"a+"` | Ghi nối tiếp và đọc | Tự tạo tệp mới | Giữ nguyên nội dung cũ (mọi lệnh ghi luôn đẩy về cuối tệp) | Cuối tệp (phải `seek(0)` trước khi đọc) |

> **Lưu ý học thuật quan trọng:** Khi mở bằng `"r+"`, lệnh `file.write()` không "đẩy lùi" dữ liệu phía sau mà **ghi đè trực tiếp lên các byte kế tiếp**, rất dễ làm hỏng cấu trúc dòng CSV nếu chuỗi mới dài hoặc ngắn hơn chuỗi cũ. Vì vậy, trong thực tế kỹ thuật, thao tác cập nhật/chèn/xóa dòng trong tệp văn bản **không dùng `"r+"` ghi đè tại chỗ** mà tuân theo mô hình xử lý theo danh sách dòng ở Mục 6.6.3.

---

## 6.6. Ghi, ghi thêm, chèn, cập nhật, xóa dòng và xử lý lỗi tệp

### 6.6.1. Ghi mới bằng `write()`, `writelines()` và ghi thêm (`"a"`) an toàn

Cả hai phương thức `write(s)` và `writelines(list_of_strings)` đều **không tự động chèn ký tự xuống dòng**. Khi ghi từng dòng báo cáo hoặc dòng CSV, người lập trình phải chủ động thêm `\n` ở cuối chuỗi:

```python
with open("sensor_report.txt", "w", encoding="utf-8") as file:
    file.write("BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN\n")
    file.write("Số bản ghi hợp lệ: 6\n")
```

Khi **ghi thêm (append)** một bản ghi đo mới vào cuối tệp nhật ký (`"a"`), cần phân biệt rõ hai trường hợp và lưu ý về ký tự xuống dòng:
1. **Tệp mới hoặc tệp rỗng:** cần ghi dòng tiêu đề cột trước rồi mới ghi dòng dữ liệu.
2. **Tệp đã có dữ liệu:** không ghi lại dòng tiêu đề; chỉ ghi nối tiếp bản ghi mới vào cuối tệp.
3. **Giả định an toàn ở mức nhập môn:** ví dụ minh họa dưới đây giả định mọi bản ghi đã có trong tệp đều kết thúc bằng `\n` (nếu dòng cuối trước đó thiếu `\n`, bản ghi mới sẽ bị dính liền vào cuối dòng cũ).

```python
import os

log_path = "sensor_log.csv"
is_new_or_empty = (not os.path.exists(log_path)) or (os.path.getsize(log_path) == 0)

with open(log_path, "a", encoding="utf-8") as file:
    if is_new_or_empty:
        file.write("sensor_id,temperature_c,adc_value\n")
    file.write("S09,28.4,2640\n")
```

### 6.6.2. Tại sao tệp văn bản không thể chèn hoặc xóa dòng trực tiếp tại chỗ?

Về mặt tổ chức dữ liệu ở mức hệ điều hành, một tệp văn bản (`TXT`/`CSV`) là một **dòng byte tuần tự liên tiếp** trên đĩa; mỗi dòng có độ dài ký tự khác nhau và được phân tách bởi ký tự xuống dòng (`\n` hoặc `\r\n`). Hệ thống tệp **không cung cấp phép toán "chèn thêm vài byte vào giữa tệp" hay "rút gọn vài byte ở giữa tệp"** — nếu muốn chèn hoặc xóa một dòng ở vị trí bất kỳ, toàn bộ phần dữ liệu nằm phía sau vị trí đó đều phải dịch chuyển.

Do đó, trong lập trình Python, mọi thao tác **chèn dòng**, **cập nhật (sửa) dòng** và **xóa dòng** trên tệp văn bản cỡ nhỏ và vừa đều thực hiện theo **quy trình 3 bước chuẩn**:
1. **Đọc** toàn bộ các dòng hiện có vào danh sách `lines` (bằng `file.readlines()`).
2. **Biến đổi** danh sách `lines` trong bộ nhớ (dùng `insert()`, gán cập nhật phần tử, hoặc lọc bỏ các dòng cần xóa).
3. **Ghi** danh sách `lines` đã xử lý ra tệp đích (ưu tiên ghi sang **tệp mới** để bảo toàn tệp gốc, hoặc ghi vào **tệp tạm rồi thay thế an toàn** bằng `os.replace()`).

### 6.6.3. Đọc – biến đổi – ghi sang tệp mới và phần đọc thêm *(Cập nhật/Chèn/Xóa dòng)*

Khi cần hiệu chỉnh dữ liệu từ tệp gốc, cách làm an toàn nhất ở mức nhập môn là **đọc từ tệp nguồn, biến đổi trong bộ nhớ và ghi sang một tệp mới** (giữ nguyên tệp gốc):

```python
with open("sensor_log.csv", "r", encoding="utf-8") as src:
    lines = src.readlines()

updated_lines = []
for line in lines:
    if line.startswith("S02,"):
        updated_lines.append("S02,26.8,2510\n")
    else:
        updated_lines.append(line)

with open("sensor_log_updated.csv", "w", encoding="utf-8") as dst:
    dst.writelines(updated_lines)
```

> **Đọc thêm (mở rộng — không bắt buộc ở Buổi 05):**
> - **Chèn dòng:** dùng `lines.insert(1, "ST00,25.0,2482\n")` rồi ghi sang `sensor_log_inserted.csv`.
> - **Xóa dòng theo điều kiện (giữ tiêu đề):** duyệt `enumerate(lines)`, luôn giữ `idx == 0` và bỏ qua dòng trống hoặc dòng thỏa điều kiện xóa trước khi ghi ra `sensor_log_cleaned.csv`.
> - **Xử lý tệp rất lớn theo luồng:** mở đồng thời tệp nguồn `"r"` và tệp tạm `.tmp` ở chế độ `"w"`, duyệt từng dòng `for line in src:`. Khi đó bộ nhớ sử dụng không cần tăng theo tổng số bản ghi; chương trình xử lý tuần tự từng dòng, ngoài bộ đệm và dữ liệu của dòng hiện tại.
> - **Thay thế nguyên tử (`os.replace()`):** nếu bắt buộc cập nhật chính tệp gốc, ghi hoàn chỉnh vào `sensor_log.tmp`, đóng tệp rồi gọi `os.replace("sensor_log.tmp", "sensor_log.csv")`.
> - **Nguyên tắc trong bài thực hành đo lường:** luôn ưu tiên xuất ra **tệp mới độc lập** (`clean_measurements.csv`, `audit_report.txt`) và giữ nguyên tệp đo gốc (*Data Integrity*).

### 6.6.4. Xử lý lỗi tệp (`FileNotFoundError`, `FileExistsError`)

Khi mở tệp ở chế độ `"r"` mà sai tên tệp hoặc sai thư mục làm việc, Python phát sinh ngoại lệ `FileNotFoundError`; khi tạo tệp bằng chế độ `"x"` mà tệp đã tồn tại, Python phát sinh `FileExistsError`. Ta bọc thao tác mở tệp bằng khối `try-except` để thông báo rõ nguyên nhân:

```python
try:
    with open("sensor_log.csv", "r", encoding="utf-8") as file:
        content = file.read()
    print(content)
except FileNotFoundError:
    print("Lỗi: Không tìm thấy tệp dữ liệu đầu vào.")
```

Cần phân biệt rõ lỗi mở tệp với lỗi dữ liệu bên trong bản ghi:

| Nhóm lỗi | Ví dụ | Xử lý |
| :--- | :--- | :--- |
| Lỗi truy cập tệp | `FileNotFoundError` | Kiểm tra đường dẫn, tên tệp |
| Lỗi nội dung dữ liệu | `ValueError` | Kiểm tra dữ liệu trước khi chuyển kiểu |
| Lỗi tạo tệp độc quyền *(đọc thêm)* | `FileExistsError` | Kiểm tra tệp đã tồn tại khi dùng chế độ `"x"` |

---

## 6.7. Quy trình đọc, kiểm định và xuất báo cáo cho tệp CSV cảm biến

### 6.7.1. Bước chuyển từ dữ liệu đơn trường (`TXT`) sang dữ liệu nhiều trường có cấu trúc (`CSV`)

Trước khi đi vào quy trình đầy đủ cho tệp `CSV`, cần làm rõ mối liên hệ giữa việc đọc tệp `TXT` (đã thực hiện ở Ví dụ 6.1) và đọc tệp `CSV`. CSV là một dạng tệp văn bản có cấu trúc bảng. Khi học nguyên lý, có thể dùng `split(",")` với dữ liệu đơn giản, không có dấu phẩy bên trong trường được trích dẫn. Với CSV thực tế, nên sử dụng thư viện chuẩn `csv` để xử lý dấu phân cách, dấu ngoặc kép và các trường hợp đặc biệt theo quy tắc CSV (Bảng 6.2).

Ví dụ đối chiếu:

```text
Station_ID,Description,Temperature_C
S01,"Khu đo, phía Bắc",25.6
```

Với dòng dữ liệu trên, `split(",")` tạo ra 4 phần tử sai cấu trúc do dấu phẩy nằm bên trong `"Khu đo, phía Bắc"`, trong khi `csv.reader` tách đúng thành 3 trường. Vì vậy, không nên xem `split(",")` là giải pháp tổng quát để đọc CSV; chỉ dùng để minh họa nguyên lý tách chuỗi đã học ở Chương 4.

| Tiêu chí so sánh | Dữ liệu lưu ở tệp `TXT` (đơn trường / tự do) | Dữ liệu lưu ở tệp `CSV` (nhiều trường có cấu trúc) |
| :--- | :--- | :--- |
| **Hình dạng nội dung** | Mỗi dòng thường chứa 1 giá trị đo (`25.6`) hoặc dòng nhật ký tự do (`S01: 25.6`) | Dòng đầu là tiêu đề cột (`sensor_id,temperature_c,adc_value`); mỗi dòng sau là 1 bản ghi nhiều trường ngăn cách bằng dấu phẩy (`S01,25.6,2500`) |
| **Xử lý dòng đầu tiên** | Thường đọc xử lý ngay từ dòng 1 (nếu không có tiêu đề) | Gọi `file.readline()` một lần trước vòng lặp để bỏ qua dòng tiêu đề |
| **Bước xử lý mỗi dòng** | `line.strip()` → chuyển kiểu trực tiếp `float(line)` | `line.strip()` → **thêm bước tách cột `split(",")`** → kiểm tra số trường rồi mới chuyển kiểu từng cột |
| **Rủi ro lỗi thường gặp** | Dòng trống, ký tự không phải số (`ValueError`) | Thêm lỗi cấu trúc bảng: thiếu/thừa cột (`IndexError`), một trường bị bỏ trống giữa hai dấu phẩy (`S06,,2200`) |
| **Khi nào sử dụng** | Nhật ký đo một đại lượng duy nhất, tệp báo cáo cho người đọc (`sensor_report.txt`) | Dữ liệu bảng nhiều đại lượng của nhiều cảm biến, đầu vào chuẩn cho `Pandas` ở Chương 11 |

Sự chuyển giao mềm giữa hai định dạng thể hiện trực tiếp qua hai đoạn mã song song sau:

```python
# 1. Đọc tệp TXT đơn trường (temperature.txt)
with open("temperature.txt", "r", encoding="utf-8") as file:
    for line in file:
        s = line.strip()
        if s != "":
            temp = float(s)

# 2. Đọc tệp CSV nhiều trường (sensor_log.csv): chỉ bổ sung readline() và split(",")
with open("sensor_log.csv", "r", encoding="utf-8") as file:
    header = file.readline()          # Bước thêm 1: bỏ dòng tiêu đề
    for line in file:
        s = line.strip()
        if s != "":
            fields = s.split(",")     # Bước thêm 2: tách các trường theo dấu phẩy
            sid, temp, adc = fields[0], float(fields[1]), int(fields[2])
```

Nhìn theo mạch này, đọc `CSV` không phải kỹ thuật tách rời mà là **phần mở rộng tự nhiên** của đọc `TXT` kết hợp với thao tác tách chuỗi `split(",")` đã học ở Chương 4.

### 6.7.2. Quy trình bốn bước đọc, kiểm định và xuất báo cáo cho tệp CSV

Khi tệp `CSV` thực tế có thể chứa dòng thiếu trường, trường rỗng, sai kiểu hoặc vượt miền đo, chương trình chuẩn vận hành theo bốn công đoạn liên tiếp trên Hình 6.2: mở tệp và bỏ dòng tiêu đề → duyệt từng dòng và kiểm định bốn tầng (số trường, trường rỗng, chuyển kiểu `try-except ValueError`, miền kỹ thuật) → lưu các bản ghi hợp lệ vào danh sách và tính thống kê → xuất báo cáo ra tệp đầu ra độc lập.

Ở mức cơ bản, mỗi bản ghi được kiểm tra theo bốn tầng: cấu trúc, trường rỗng, kiểu dữ liệu và miền giá trị. Khi áp dụng vào hệ thống 12 trạm (Buổi 05), quy trình được mở rộng thêm kiểm tra mã trạm hợp lệ và tính nhất quán giữa lệnh điều khiển với số đo điện. Hai kiểm tra mở rộng này là kiểm tra ngữ nghĩa và tính nhất quán nghiệp vụ, không thay thế bốn tầng cơ bản.

<p align="center"><img src="assets/ch06/fig06_02_luong_doc_kiem_dinh_va_xuat_csv.png" alt="Luồng 4 bước đọc tệp CSV, kiểm định 4 tầng, thống kê và ghi báo cáo" width="780"/></p>
<p align="center"><em>Hình 6.2: Luồng xử lý khép kín từ tệp dữ liệu cảm biến <code>CSV</code> qua bốn tầng kiểm định đến tệp báo cáo <code>TXT</code>.</em></p>

Từ Hình 6.2, luồng xử lý tệp `CSV` khép kín đi qua bốn công đoạn liên tiếp:
1. **Đọc tệp nguồn:** Mở tệp đầu vào bằng `with open(...)`, tách hoặc bỏ qua dòng tiêu đề trước khi duyệt bản ghi.
2. **Kiểm định dữ liệu:** Áp dụng bốn tầng kiểm tra (số trường, trường rỗng, chuyển kiểu, miền giá trị) và mở rộng kiểm tra mã trạm/tính nhất quán khi xử lý hệ 12 trạm.
3. **Tổng hợp kết quả:** Lưu riêng các bản ghi hợp lệ để tính thống kê, đồng thời ghi nhận số lượng và nguyên nhân bản ghi lỗi.
4. **Xuất tệp mới:** Ghi kết quả sạch và báo cáo kiểm định ra tệp đầu ra độc lập nhằm bảo toàn dữ liệu gốc.

---


### 6.7.3. Đọc và ghi tệp CSV chuẩn bằng thư viện `csv` (`csv.reader`, `csv.writer`, `csv.DictReader`, `csv.DictWriter`)

Bên cạnh việc tự tách dòng bằng `split(",")` để hiểu nguyên lý với dữ liệu đơn giản, thư viện chuẩn `csv` của Python là công cụ chính thức để đọc và ghi tệp `CSV` an toàn (tự xử lý dấu phẩy nằm trong dấu ngoặc kép và chuẩn hóa ký tự xuống dòng).

| Công cụ | Dữ liệu trả về | Khi nào sử dụng |
| :--- | :--- | :--- |
| `csv.reader` | `list` các trường | Khi cần truy cập theo vị trí cột |
| `csv.DictReader` | `dict` theo tên cột | Khi cần truy cập theo tên trường |
| `csv.writer` | Ghi từng dòng từ `list` | Khi dữ liệu đầu ra dạng danh sách |
| `csv.DictWriter` | Ghi từ `dict` | Khi dữ liệu đầu ra có tên trường rõ ràng |

Quy ước mở tệp khi dùng mô-đun `csv`:
- **Khi đọc và ghi CSV:** khuyến nghị truyền `newline=""` để mô-đun `csv` tự quản lý ký tự xuống dòng đúng cách trên mọi hệ điều hành.
- **Bảng mã:** dữ liệu nội bộ ưu tiên `encoding="utf-8"`; nếu cần mở trực tiếp bằng Excel trên Windows và muốn có BOM để nhận diện tiếng Việt thuận tiện, có thể quy định thống nhất dùng `encoding="utf-8-sig"` cho tệp đó.

```python
import csv

# Đọc bằng csv.reader()
with open("data/measurements.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)           # Bỏ qua dòng tiêu đề
    first_row = next(reader)
    print("Tiêu đề:", header[:4], "| Bản ghi 1:", first_row[:4])

# Ghi bằng csv.writer()
with open("output/sample_out.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Station_ID", "Temperature_C", "Pump_Voltage_V"])
    writer.writerow(["S01", 25.2, 1.25])
```

#### Đọc và ghi tệp CSV theo tên cột với `csv.DictReader()` và `csv.DictWriter()`

Thay vì truy cập từng cột theo chỉ số `row[0]`, `row[3]` (rất dễ lệch cột khi tệp CSV bổ sung trường mới), `csv.DictReader` tự động ánh xạ mỗi dòng dữ liệu thành một từ điển theo đúng dòng tiêu đề:

```python
import csv

with open("data/He_12_Tram/measurements.csv", "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        station_id = row["Station_ID"]
        temp_c = float(row["Temperature_C"])
        soil_pct = float(row["SoilMoisture_pct"])
```

Tương tự, `csv.DictWriter` giúp ghi dữ liệu từ điển ra tệp CSV chuẩn kèm dòng tiêu đề tự động bằng `writeheader()`:

```python
import csv

fields = ["Station_ID", "Temp_Mean", "Moist_Mean"]
with open("summary.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerow({"Station_ID": "S01", "Temp_Mean": 27.51, "Moist_Mean": 36.07})
```

> **Ghi chú phạm vi đọc thêm (nâng cao):** Các kỹ thuật con trỏ tệp (`seek()`, `tell()`), chế độ hỗn hợp (`r+`, `w+`, `a+`), ghi tệp tạm với `os.replace()` và xử lý song song hai luồng tệp lớn là nội dung **đọc thêm nâng cao**, không bắt buộc cho bài thực hành Buổi 05.

## 6.8. Ví dụ tổng hợp

### Ví dụ 6.2: Đọc `sensor_log.csv`, phân tách hợp lệ/lỗi và ghi `sensor_report.txt`

Xét tệp `sensor_log.csv` gồm 8 bản ghi đo (`S01` → `S08`), trong đó quy ước miền kiểm định minh họa là nhiệt độ `0–60 °C` và `ADC` 12 bit `0–4095` ($V_{ref} = 3.3\text{ V}$; công thức $V_{avg} = \frac{ADC_{avg}}{4095} \times 3.3$ là công thức quy đổi lý tưởng theo giả định bài tập, không phải mô hình hiệu chuẩn đầy đủ của ADC thực tế). Chương trình phân tách rõ `valid_rows`, `invalid_rows` (lưu mã định danh và nguyên nhân lỗi), chỉ tính thống kê trên dữ liệu hợp lệ, không ghi đè tệp nguồn và vẫn xuất báo cáo an toàn ngay cả khi không có bản ghi hợp lệ:

```python
valid_rows = []
invalid_rows = []
total_records = 0

try:
    with open("sensor_log.csv", "r", encoding="utf-8") as file:
        file.readline()  # Bỏ qua dòng tiêu đề
        for line in file:
            line = line.strip()
            if line == "":
                continue
            total_records += 1
            fields = line.split(",")
            if len(fields) != 3:
                invalid_rows.append((f"Dòng #{total_records}", "Thiếu hoặc thừa cột"))
                continue
            sid, t_str, a_str = fields[0].strip(), fields[1].strip(), fields[2].strip()
            if sid == "" or t_str == "" or a_str == "":
                invalid_rows.append((sid or f"Dòng #{total_records}", "Trường rỗng"))
                continue
            try:
                temp = float(t_str)
                adc = int(a_str)
            except ValueError:
                invalid_rows.append((sid, "Sai kiểu dữ liệu số"))
                continue
            if temp < 0 or temp > 60 or adc < 0 or adc > 4095:
                invalid_rows.append((sid, "Ngoài miền kỹ thuật"))
                continue
            valid_rows.append((sid, temp, adc))
except FileNotFoundError:
    print("Lỗi: Không tìm thấy tệp sensor_log.csv")

valid_count = len(valid_rows)
with open("sensor_report.txt", "w", encoding="utf-8") as out:
    out.write("BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN\n")
    out.write(f"Tổng số bản ghi: {total_records}\n")
    out.write(f"Hợp lệ: {valid_count} | Không hợp lệ: {len(invalid_rows)}\n")
    if valid_count > 0:
        valid_temps = [row[1] for row in valid_rows]
        valid_adcs = [row[2] for row in valid_rows]
        t_avg = sum(valid_temps) / valid_count
        t_min, t_max = min(valid_temps), max(valid_temps)
        warn_count = sum(1 for t in valid_temps if t > 30)
        adc_avg = sum(valid_adcs) / valid_count
        v_avg = adc_avg / 4095 * 3.3
        out.write(f"Nhiệt độ TB: {t_avg:.2f} °C | Min: {t_min:.2f} °C | Max: {t_max:.2f} °C | >30 °C: {warn_count}\n")
        out.write(f"ADC TB: {adc_avg:.2f} | Điện áp TB: {v_avg:.3f} V\n")
    else:
        out.write("Không có bản ghi hợp lệ để tính thống kê.\n")
    for err_id, reason in invalid_rows:
        out.write(f"- Lỗi {err_id}: {reason}\n")
```

---

## 6.9. Phân tích kết quả và ý nghĩa kỹ thuật

- Với bộ 8 bản ghi mẫu của `BT_TL_5.5` (`S03` có nhiệt độ `"abc"` sai kiểu, `S04` có `ADC = 4200` vượt `4095`), chương trình giữ lại đúng **6 bản ghi hợp lệ** (`S01, S02, S05, S06, S07, S08`) và loại **2 bản ghi lỗi**.
- Thống kê trên 6 bản ghi hợp lệ cho: nhiệt độ trung bình `28.32 °C` (`28.3167 °C`), nhỏ nhất `24.80 °C`, lớn nhất `32.40 °C`, `2` phép đo lớn hơn `30 °C`; `ADC` trung bình `2419.17` (`14515 / 6`), tương ứng điện áp trung bình **`1.950 V`** (`1.949512 V`).
- Lưu ý: `ADC = 0` (tương ứng `0.000 V`) là **giá trị hợp lệ** thuộc biên dưới của bộ ADC 12 bit, không được xếp vào nhóm lỗi.

---

## 6.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Mất toàn bộ dữ liệu cũ trong tệp nhật ký | Mở tệp bằng chế độ `"w"` khi mục đích là bổ sung dòng mới | Chuyển sang chế độ `"a"` để ghi nối tiếp |
| Lỗi `ValueError` ngay ở dòng đầu tiên của CSV | Quên bỏ qua dòng tiêu đề `sensor_id,temperature_c,adc_value` | Gọi `file.readline()` một lần trước vòng lặp `for line in file:` |
| Dữ liệu ghép dính trên một dòng khi ghi tệp hoặc `append` | `write()`/`writelines()` không tự thêm `\n`, hoặc tệp cũ thiếu `\n` ở dòng cuối | Chủ động thêm `\n` ở cuối mỗi dòng chuỗi và kiểm tra tệp rỗng khi ghi tiêu đề |
| Hỏng cấu trúc dòng khi dùng `"r+"` sửa giữa tệp | `"r+"` ghi đè theo từng byte chứ không tự dịch chuyển dữ liệu phía sau | Đọc các dòng vào danh sách (hoặc duyệt từng dòng sang tệp tạm), biến đổi rồi ghi lại qua tệp mới / `os.replace()` |
| Mất sạch dữ liệu gốc khi chương trình lỗi giữa chừng lúc ghi đè | Mở trực tiếp tệp gốc bằng `"w"` để cập nhật tại chỗ | Ghi sang tệp đầu ra mới (hoặc ghi xong tệp `.tmp` rồi mới gọi `os.replace()`) |
| Lỗi `FileNotFoundError` dù tệp có tồn tại | Thư mục làm việc hiện tại khác thư mục chứa tệp | Kiểm tra đường dẫn tương đối (`data/sensor_log.csv`) và bọc `try-except FileNotFoundError` |
| Lỗi `ZeroDivisionError` khi tệp toàn dòng lỗi | Không kiểm tra `valid_count > 0` trước khi tính trung bình | Luôn kiểm tra số bản ghi hợp lệ lớn hơn `0` trước khi chia |
| Bỏ qua sai mọi loại lỗi trong im lặng | Dùng `except:` tổng quát cho toàn bộ chương trình | Tách riêng `FileNotFoundError` và `ValueError`, in rõ lý do loại bản ghi |
| `KeyError` khi dùng `DictReader` | Tên cột không tồn tại hoặc sai chính tả | Kiểm tra chính xác tên trường trong dòng tiêu đề CSV |
| CSV đọc sai trường khi có dấu phẩy trong ngoặc kép | Dùng `split(",")` thay vì bộ đọc CSV | Sử dụng `csv.reader` hoặc `csv.DictReader` |

---

## 6.11. Tổng kết kiến thức và Liên kết kế thừa

- **`with open(path, mode, encoding="utf-8")`** là chuẩn mở tệp an toàn; phân biệt chặt `"r"` (đọc), `"w"` (ghi đè), `"a"` (ghi nối tiếp).
- Duyệt tệp bằng **`for line in file:`** kết hợp `strip()` và `split(",")` giúp xử lý mượt tệp có hàng nghìn bản ghi mà không tốn nhiều bộ nhớ.
- **Bảng kế thừa sang các buổi tiếp theo:**

| Năng lực đã đạt ở Chương 6 | Hạn chế hiện tại | Giải pháp ở Buổi/Chương sau |
| :--- | :--- | :--- |
| Kế thừa String/List (Chương 4) và hàm phân rã (Chương 5) để nạp dữ liệu từ tệp `TXT`/`CSV`, kiểm định và xuất báo cáo độc lập | Việc quản lý thông tin nhiều trạm bằng nhiều `list` rời dễ lệch chỉ số khi số lượng trạm tăng | Chuyển sang **Dictionary** (Chương 7 / Buổi 06) để ánh xạ trực tiếp theo `Station_ID`, sau đó xử lý dữ liệu quy mô lớn bằng **NumPy** (Chương 9) và **Pandas** (Chương 11) |

---

## 6.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

**Nhóm câu hỏi bắt buộc:**
1. Phân biệt tệp văn bản thuần (`TXT`) và tệp dữ liệu (`CSV`). Khi đọc một dòng CSV bằng `for line in file:`, dữ liệu nhận được có kiểu gì?
2. Giải thích sự khác nhau giữa ba chế độ mở tệp `"r"`, `"w"` và `"a"`, và vai trò của `with open(...)`.
3. Khi nào nên dùng `file.readline()`, `file.read()`, `readlines()` và `for line in file:`?
4. Vì sao dữ liệu đọc từ `csv.reader` hoặc `csv.DictReader` vẫn cần chuyển kiểu trước khi tính toán?
5. Vì sao cần kiểm định dữ liệu trước khi thống kê và phải bảo toàn tệp dữ liệu gốc?

**Nhóm câu hỏi đọc thêm (nâng cao):**
6. `tell()` và `seek()` trong chế độ văn bản hoạt động như thế nào? Vì sao không nên mặc định `tell()` là số byte tuyệt đối?
7. Phân biệt `"r+"`, `"w+"`, `"a+"` và nêu quy trình 3 bước đọc – biến đổi – ghi sang tệp mới (hoặc qua tệp tạm `os.replace()`).

---

## 6.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 6 được biên soạn tại [**Buổi 05 – Đọc, ghi và xử lý tệp TXT, CSV**](../Thuc_Hanh/Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) (`BT_TL_5.1` → `BT_TL_5.5` và `BT_VN_5.1` → `BT_VN_5.3`).
---

## 6.14. Tài liệu tham khảo

1. Python Software Foundation, *Reading and Writing Files — Official Python 3 Tutorial*, https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
