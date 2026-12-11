# CHƯƠNG 6: ĐỌC, GHI VÀ XỬ LÝ TỆP TXT, CSV

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 05 ([`Buoi_05`](../Thuc_Hanh/Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md))  
> **Ngữ cảnh xuyên suốt:** Đọc nhật ký cảm biến từ tệp văn bản (`TXT`) và tệp phân tách dấu phẩy (`CSV`), bỏ qua dòng tiêu đề và dòng trống, kiểm định dữ liệu theo quy trình bốn tầng, tính thống kê và xuất báo cáo độc lập ra tệp.

---

## 6.1. Giới thiệu chương

Ở các chương trước, dữ liệu đo được nhập trực tiếp từ bàn phím hoặc khai báo cố định trong mã nguồn. Cách làm đó chỉ phù hợp với quy mô vài phép đo thử nghiệm; trong thực tế đo lường và thu thập dữ liệu cảm biến, kết quả đo cần được **lưu trữ bền vững trên tệp** để đọc lại, so sánh giữa nhiều đợt đo, lọc bản ghi lỗi và xuất báo cáo tự động.

Chương 6 trình bày cơ chế mở, đọc, ghi và quản lý tệp văn bản cơ bản trong Python (`open()`, `with open()`, các chế độ `"r"`, `"w"`, `"a"`, các phương thức đọc/ghi và xử lý lỗi `FileNotFoundError`), đồng thời kết nối trực tiếp với thao tác chuỗi (`strip()`, `split()`), danh sách (`list`) và hàm đã học.

---

## 6.2. Mục tiêu học tập

Sau khi hoàn thành Chương 6, sinh viên có khả năng:

1. Giải thích vai trò của tệp trong lưu trữ dữ liệu đo lường; phân biệt tệp văn bản thuần (`TXT`) và tệp dữ liệu có cấu trúc (`CSV`).
2. Sử dụng đúng `with open(..., mode, encoding="utf-8")`; phân biệt chính xác các chế độ mở tệp (`"r"`, `"w"`, `"a"`, `"x"`, `"r+"`, `"a+"`) và giải thích cơ chế **con trỏ tệp** (`tell()`, `seek()`).
3. Lựa chọn phù hợp giữa bốn phương thức đọc: `read()`, `readline()`, `readlines()` và duyệt từng dòng `for line in file`.
4. Trình bày bản chất lưu trữ tuần tự của tệp văn bản và vận dụng đúng quy trình **ghi thêm (`append`), chèn dòng, cập nhật dòng và xóa dòng** mà vẫn bảo toàn dữ liệu gốc (xuất tệp mới hoặc ghi qua tệp tạm `os.replace()`).
5. Kết hợp đọc tệp với `strip()`, `split(",")`, chuyển đổi kiểu và kiểm định bốn tầng để lọc bản ghi hợp lệ khỏi bản ghi lỗi.
6. Ghi báo cáo thống kê và xuất tách dữ liệu ra tệp mới bằng `write()`, `writelines()` kèm ký tự xuống dòng `\n`, đồng thời xử lý lỗi tệp bằng `try-except FileNotFoundError` và `FileExistsError`.

---

## 6.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu, `if/elif/else`, vòng lặp `for`, `try-except ValueError`, chuỗi (`strip`, `split`), danh sách (`list`) và hàm (`def`) (Chương 2, 3, 4 và 5).
- **Phạm vi và giới hạn kiến thức của Chương 6:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 6 |
| :--- | :--- | :--- |
| **Ôn tập** | `strip()`, `split(",")`, `int()`, `float()`, `list`, vòng lặp `for`, `try-except ValueError` | Vận dụng trực tiếp trên từng dòng đọc từ tệp |
| **Kiến thức chính thức** | `open()`, `with open()`, chế độ `"r"`/`"w"`/`"a"`/`"x"`/`"r+"`/`"a+"`, `encoding="utf-8"`, con trỏ tệp (`tell()`, `seek()`), `read()`, `readline()`, `readlines()`, `for line in file`, `write()`, `writelines()`, thao tác ghi thêm – chèn – cập nhật – xóa dòng, `FileNotFoundError`, `FileExistsError` | Hiểu bản chất dòng byte tuần tự, đọc/ghi/chỉnh sửa tệp chuẩn UTF-8 an toàn, lọc bản ghi lỗi và bảo toàn dữ liệu gốc |
| **Kiến thức chưa học** | Thư viện `csv`, `Pandas`, `NumPy`, đọc tệp Excel, duyệt cây thư mục đa cấp, kết nối cơ sở dữ liệu | Không sử dụng trong phần bắt buộc; tự tách dòng CSV bằng `split(",")` để nắm bản chất trước khi dùng thư viện |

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

<p align="center"><img src="assets/ch04/fig04_02_so_sanh_che_do_mo_tep_va_phuong_thuc_doc.png" alt="So sánh 3 chế độ mở tệp r, w, a và 4 phương thức đọc tệp trong Python" width="780"/></p>
<p align="center"><em>Hình 6.1: So sánh đặc tính ba chế độ mở tệp (<code>"r"</code>, <code>"w"</code>, <code>"a"</code>) và bốn phương thức đọc dữ liệu cơ bản trong Python.</em></p>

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

### 6.5.3. Con trỏ tệp (*File Pointer*) và bảng mở rộng các chế độ mở tệp

Mỗi khi mở tệp, hệ điều hành duy trì một **con trỏ tệp** (*file pointer / cursor*) đánh dấu vị trí con trỏ (*opaque cookie* trong chế độ văn bản — dùng để truyền lại cho `seek()`, không mặc định là số byte tuyệt đối với chuỗi UTF-8) hiện tại đang đọc hoặc ghi. Trong Python:
- `file.tell()` trả về vị trí hiện tại của con trỏ (tính theo byte từ đầu tệp).
- `file.seek(0)` đưa con trỏ quay về đầu tệp (thường dùng khi cần đọc lại từ đầu mà không đóng/mở lại tệp).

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

> **Lưu ý học thuật quan trọng:** Khi mở bằng `"r+"`, lệnh `file.write()` không "đẩy lùi" dữ liệu phía sau mà **ghi đè trực tiếp lên các byte kế tiếp**, rất dễ làm hỏng cấu trúc dòng CSV nếu chuỗi mới dài hoặc ngắn hơn chuỗi cũ. Vì vậy, trong thực tế kỹ thuật, thao tác cập nhật/chèn/xóa dòng trong tệp văn bản **không dùng `"r+"` ghi đè tại chỗ** mà tuân theo mô hình xử lý theo danh sách dòng ở Mục 4.6.3.

---

## 6.6. Ghi, ghi thêm, chèn, cập nhật, xóa dòng và xử lý lỗi tệp

### 6.6.1. Ghi mới bằng `write()`, `writelines()` và ghi thêm (`"a"`) an toàn

Cả hai phương thức `write(s)` và `writelines(list_of_strings)` đều **không tự động chèn ký tự xuống dòng**. Khi ghi từng dòng báo cáo hoặc dòng CSV, người lập trình phải chủ động thêm `\n` ở cuối chuỗi:

```python
with open("sensor_report.txt", "w", encoding="utf-8") as file:
    file.write("BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN\n")
    file.write("Số bản ghi hợp lệ: 6\n")
```

Khi **ghi thêm (append)** một bản ghi đo mới vào cuối tệp nhật ký (`"a"`), có hai chi tiết kỹ thuật quan trọng thường bị bỏ sót:
1. **Nếu tệp chưa tồn tại (hoặc rỗng):** cần ghi dòng tiêu đề cột trước rồi mới ghi dòng dữ liệu.
2. **Nếu tệp đã tồn tại nhưng dòng cuối chưa kết thúc bằng `\n`:** ghi nối tiếp ngay sẽ khiến dòng mới bị dính liền vào cuối dòng cũ (`S03,29.1,1800S04,30.2,2100`). Do đó, nên kiểm tra ký tự cuối hoặc luôn kết thúc mọi dòng ghi bằng `\n`.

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

### 6.6.3. Kỹ thuật chèn dòng, cập nhật dòng và xóa dòng trong tệp văn bản

#### (a) Chèn dòng vào vị trí xác định (đầu tệp hoặc giữa tệp)

Ví dụ: chèn dòng tiêu đề bị thiếu vào đầu tệp (`index = 0`) hoặc chèn một bản ghi đo bù vào vị trí ngay sau dòng tiêu đề (`index = 1`):

```python
with open("sensor_log.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Chèn một bản ghi hiệu chuẩn ngay sau dòng tiêu đề (chỉ số 1)
new_record = "ST00,25.0,2482\n"
lines.insert(1, new_record)

with open("sensor_log_inserted.csv", "w", encoding="utf-8") as file:
    file.writelines(lines)
```

#### (b) Cập nhật (sửa) nội dung một dòng theo điều kiện

Ví dụ: cảm biến `S02` được đo lại với giá trị chính xác `26.8 °C`, `ADC = 2510`; chương trình duyệt qua từng dòng và chỉ thay thế dòng bắt đầu bằng `"S02,"`:

```python
with open("sensor_log.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()

updated_lines = []
for line in lines:
    if line.startswith("S02,"):
        updated_lines.append("S02,26.8,2510\n")
    else:
        updated_lines.append(line)

with open("sensor_log_updated.csv", "w", encoding="utf-8") as file:
    file.writelines(updated_lines)
```

#### (c) Xóa dòng theo điều kiện (giữ nguyên dòng tiêu đề)

Ví dụ: loại bỏ toàn bộ bản ghi của cảm biến hỏng `S04` hoặc các dòng trống khỏi tệp nhật ký:

```python
with open("sensor_log.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()

kept_lines = []
for idx, line in enumerate(lines):
    if idx == 0:
        kept_lines.append(line)  # Luôn giữ dòng tiêu đề
    elif line.strip() != "" and not line.startswith("S04,"):
        kept_lines.append(line)

with open("sensor_log_cleaned.csv", "w", encoding="utf-8") as file:
    file.writelines(kept_lines)
```

#### (d) Ghi tệp lớn và thay thế nguyên tử an toàn (`os.replace()`)

- **Khi tệp có dung lượng rất lớn** (hàng triệu dòng, không nên nạp hết bằng `readlines()`): ta mở đồng thời tệp nguồn ở chế độ `"r"` và tệp tạm (`sensor_log.tmp`) ở chế độ `"w"`, duyệt từng dòng theo luồng (`for line in src:`), bỏ qua dòng cần xóa hoặc ghi thêm dòng cần chèn vào `dst`. Cách này chỉ tốn bộ nhớ bằng đúng **1 dòng** tại mỗi thời điểm ($O(1)$ RAM).
- **Khi bắt buộc phải cập nhật chính tệp hiện có:** thay vì mở trực tiếp tệp gốc bằng `"w"` (nếu mất điện hoặc lỗi giữa chừng sẽ mất sạch cả dữ liệu cũ lẫn mới), ta ghi hoàn chỉnh sang tệp tạm `sensor_log.tmp`, đóng tệp rồi gọi `os.replace("sensor_log.tmp", "sensor_log.csv")` để hệ điều hành tráo đổi nguyên tử (*atomic replace*).
- **Nguyên tắc trong bài thực hành đo lường:** luôn ưu tiên xuất ra **tệp mới độc lập** (`valid_data.csv`, `sensor_report.txt`) và giữ nguyên tệp đo gốc (*Data Integrity*).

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

---

## 6.7. Quy trình đọc, kiểm định và xuất báo cáo cho tệp CSV cảm biến

### 6.7.1. Bước chuyển từ dữ liệu đơn trường (`TXT`) sang dữ liệu nhiều trường có cấu trúc (`CSV`)

Trước khi đi vào quy trình đầy đủ cho tệp `CSV`, cần làm rõ mối liên hệ giữa việc đọc tệp `TXT` (đã thực hiện ở Ví dụ 6.1) và đọc tệp `CSV`: **về bản chất lưu trữ, `CSV` vẫn là tệp văn bản thuần** — Python mở, đọc từng dòng và đóng tệp bằng đúng cùng một cấu trúc `with open(..., "r", encoding="utf-8")`. Điểm khác biệt duy nhất nằm ở **cấu trúc bên trong mỗi dòng** (Bảng 6.2).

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

Khi tệp `CSV` thực tế có thể chứa dòng thiếu trường, trường rỗng, sai kiểu hoặc vượt miền đo, chương trình chuẩn vận hành theo bốn công đoạn liên tiếp trên Hình 6.2: mở tệp và bỏ dòng tiêu đề bằng `file.readline()` → duyệt từng dòng và kiểm định bốn tầng (số trường, trường rỗng, chuyển kiểu `try-except ValueError`, miền kỹ thuật) → lưu các bản ghi hợp lệ vào danh sách và tính thống kê → xuất báo cáo ra tệp đầu ra độc lập.

<p align="center"><img src="assets/ch04/fig04_01_luong_xu_ly_tep_txt_csv.png" alt="Luồng 4 bước đọc tệp CSV, kiểm định 4 tầng, thống kê và ghi báo cáo" width="780"/></p>
<p align="center"><em>Hình 6.2: Luồng xử lý khép kín từ tệp dữ liệu cảm biến <code>CSV</code> qua bốn tầng kiểm định đến tệp báo cáo <code>TXT</code>.</em></p>

---


### 6.7.3. Đọc và ghi tệp CSV chuẩn bằng thư viện `csv` (`csv.reader` và `csv.writer`)

Bên cạnh việc tự tách dòng bằng `split(",")` để hiểu bản chất lưu trữ, thư viện chuẩn `csv` của Python hỗ trợ đọc và ghi tệp `CSV` an toàn hơn (tự xử lý dấu phẩy nằm trong dấu ngoặc kép và chuẩn hóa ký tự xuống dòng bằng `newline=""`):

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

---


### Đọc và ghi tệp CSV theo tên cột với `csv.DictReader()` và `csv.DictWriter()`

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

## 6.8. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 6.2: Đọc `sensor_log.csv`, lọc bản ghi lỗi và ghi `sensor_report.txt`

Xét tệp `sensor_log.csv` gồm 8 bản ghi đo (`S01` → `S08`), trong đó quy ước miền kiểm định thực hành là nhiệt độ `0–60 °C` và `ADC` 12 bit `0–4095` ($V_{ref} = 3.3\text{ V}$):

```python
valid_temps = []
valid_adcs = []
total_records = 0
error_count = 0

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
                error_count += 1
                continue
            sid, t_str, a_str = fields[0].strip(), fields[1].strip(), fields[2].strip()
            if sid == "" or t_str == "" or a_str == "":
                error_count += 1
                continue
            try:
                temp = float(t_str)
                adc = int(a_str)
            except ValueError:
                error_count += 1
                continue
            if temp < 0 or temp > 60 or adc < 0 or adc > 4095:
                error_count += 1
                continue
            valid_temps.append(temp)
            valid_adcs.append(adc)
except FileNotFoundError:
    print("Lỗi: Không tìm thấy tệp sensor_log.csv")

valid_count = len(valid_temps)
if valid_count > 0:
    t_avg = sum(valid_temps) / valid_count
    t_min = min(valid_temps)
    t_max = max(valid_temps)
    warn_count = sum(1 for t in valid_temps if t > 30)
    adc_avg = sum(valid_adcs) / valid_count
    v_avg = adc_avg / 4095 * 3.3

    with open("sensor_report.txt", "w", encoding="utf-8") as out:
        out.write("BÁO CÁO XỬ LÝ DỮ LIỆU CẢM BIẾN\n")
        out.write(f"Tổng số bản ghi: {total_records}\n")
        out.write(f"Hợp lệ: {valid_count} | Không hợp lệ: {error_count}\n")
        out.write(f"Nhiệt độ TB: {t_avg:.2f} °C | Min: {t_min:.2f} °C | Max: {t_max:.2f} °C | >30 °C: {warn_count}\n")
        out.write(f"ADC TB: {adc_avg:.2f} | Điện áp TB: {v_avg:.3f} V\n")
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

---

## 6.11. Tổng kết kiến thức và Liên kết kế thừa

- **`with open(path, mode, encoding="utf-8")`** là chuẩn mở tệp an toàn; phân biệt chặt `"r"` (đọc), `"w"` (ghi đè), `"a"` (ghi nối tiếp).
- Duyệt tệp bằng **`for line in file:`** kết hợp `strip()` và `split(",")` giúp xử lý mượt tệp có hàng nghìn bản ghi mà không tốn nhiều bộ nhớ.
- **Bảng kế thừa sang các buổi tiếp theo:**

| Năng lực đã đạt ở Chương 6 | Hạn chế hiện tại | Giải pháp ở Buổi/Chương sau |
| :--- | :--- | :--- |
| Đọc/ghi TXT–CSV, kiểm định bốn tầng và xuất báo cáo độc lập | Toàn bộ luồng đọc tệp – kiểm tra – thống kê – ghi tệp còn viết gộp trong một khối lệnh dài | Tái cấu trúc chương trình xử lý tệp thành mô-đun hàm độc lập (**Buổi 06**), sau đó chuyển sang **Dictionary** (Chương 6), **NumPy** (Chương 6) và **Pandas** (Chương 11) |

---

## 6.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Phân biệt tệp văn bản thuần (`TXT`) và tệp dữ liệu (`CSV`). Khi đọc một dòng CSV bằng `for line in file:`, dữ liệu nhận được có kiểu gì?
2. Giải thích sự khác nhau giữa ba chế độ mở tệp `"r"`, `"w"` và `"a"`.
3. Vì sao nên ưu tiên `with open(...)` thay cho cặp lệnh `open()` và `close()` thủ công?
4. Khi nào nên dùng `file.readline()`, khi nào dùng `file.read()` và khi nào dùng `for line in file:`?
5. Vì sao phải gọi `line.strip()` trước khi gọi `line.split(",")`?
6. Điều gì xảy ra nếu mở một tệp có 100 dòng hợp lệ và 10 dòng lỗi mà không có kiểm tra cấu trúc và `try-except ValueError`?
7. Giải thích vì sao tệp văn bản không thể chèn hoặc xóa một dòng ở giữa tệp trực tiếp tại chỗ, và trình bày quy trình 3 bước chuẩn để chèn/cập nhật/xóa dòng.
8. So sánh ưu và nhược điểm giữa việc cập nhật tệp bằng cách mở trực tiếp chế độ `"w"` với cách ghi qua tệp tạm `.tmp` rồi thay thế bằng `os.replace()`.
9. Khi một tệp nhật ký đo có hàng triệu dòng cần xóa các dòng lỗi, vì sao không nên dùng `readlines()` mà nên mở đồng thời hai luồng tệp (`src` và `dst`)?

---

## 6.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 6 được biên soạn tại [**Buổi 05 – Đọc, ghi và xử lý tệp TXT, CSV**](../Thuc_Hanh/Buoi_05_Doc_Ghi_Va_Xu_Ly_Tep_TXT_CSV.md) (`BT_TL_5.1` → `BT_TL_5.5` và `BT_VN_5.1` → `BT_VN_5.3`).
---

## 6.14. Tài liệu tham khảo

1. Python Software Foundation, *Reading and Writing Files — Official Python 3 Tutorial*, https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
