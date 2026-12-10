# CHƯƠNG 3: XỬ LÝ CHUỖI (STRING) VÀ DANH SÁCH (LIST) TRONG PYTHON

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** Buổi 03 (`Thuc_Hanh/Buoi_03/`)  
> **Ngữ cảnh xuyên suốt:** Chuẩn hóa mã cảm biến, tách và kiểm định bản ghi cảm biến dạng `"ST01,25.6,2500"`, quản lý chuỗi mẫu đo bằng danh sách (`list`), đồng bộ ba danh sách song song và phát hiện mã cảm biến trùng.

---

## 3.1. Giới thiệu chương

Ở Chương 2, chương trình đã biết kiểm tra miền và thống kê từng giá trị số rời rạc nhập từ bàn phím. Tuy nhiên, trong hệ thống đo lường và vi điều khiển thực tế, dữ liệu thường được truyền theo từng **bản ghi chuỗi nhiều trường** (ví dụ `"ST01,25.6,2500"`) và cần lưu trữ đồng thời hàng chục hoặc hàng nghìn mẫu đo để tính toán, lọc ngưỡng và phát hiện mã lặp.

Chương 3 giới thiệu hai cấu trúc dữ liệu nền tảng của Python: **chuỗi ký tự (`str`)** để chuẩn hóa và tách trường dữ liệu, cùng **danh sách (`list`)** để lưu trữ, cập nhật, duyệt thống kê và quản lý tập mẫu đo nhiều cảm biến.

---

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:

1. Thực hiện các thao tác cơ bản trên chuỗi ký tự (`len`, chỉ số, cắt lát, `strip`, `split`, `upper`, `lower`, `replace`) và hiểu tính bất biến (*immutable*) của chuỗi.
2. Xây dựng quy trình tám bước tách và kiểm định một bản ghi cảm biến (`số trường → trường rỗng → chuyển kiểu → miền giá trị`).
3. Khởi tạo, truy cập, cắt lát, cập nhật, thêm (`append`, `insert`) và xóa (`remove`, `pop`) phần tử trong `list`.
4. Duyệt `list` bằng vòng lặp để tính tổng, trung bình, đếm mẫu vượt ngưỡng và tìm giá trị nhỏ nhất/lớn nhất bằng thuật toán duyệt (không phụ thuộc hàm dựng sẵn).
5. Quản lý đồng bộ nhiều danh sách song song (`valid_ids`, `valid_temperatures`, `valid_adc`) và phát hiện mã cảm biến trùng mà không tự ý xóa bản ghi đo hợp lệ.

---

## 3.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `if/elif/else`, `for`, `while`, biến đếm/tích lũy, `try-except ValueError` (Chương 1 và Chương 2).
- **Phạm vi và giới hạn kiến thức của Chương 3:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 3 |
| :--- | :--- | :--- |
| **Ôn tập** | `if/elif/else`, `for`, `try-except ValueError`, công thức ADC 12 bit | Vận dụng kế thừa vào kiểm định từng trường bản ghi |
| **Kiến thức chính thức** | `str` (chỉ số, slicing, `strip`, `split`, `upper`, `lower`, `replace`), `list` (`append`, `insert`, `remove`, `pop`, `in`), duyệt `list`, tìm `min`/`max` bằng vòng lặp, danh sách song song, phát hiện trùng | Hiểu bản chất, tự viết và kiểm thử đủ các tình huống lỗi cấu trúc, rỗng, sai kiểu, ngoài miền |
| **Kiến thức chưa học** | Hàm tự định nghĩa (`def`), `dict`, đọc/ghi tệp (`open`), thư viện `csv`, `NumPy`, `Pandas`, `Matplotlib` | Không sử dụng trong phần bắt buộc; bài cầu nối cuối chương chỉ phân tích nhóm thao tác lặp để dẫn sang Hàm |

---

## 3.4. Chuỗi ký tự (`str`) và các thao tác chuẩn hóa

### 3.4.1. Bước chuyển từ dữ liệu đơn lẻ sang bản ghi chuỗi nhiều trường

Ở Chương 2, mỗi lần nhập chỉ tiếp nhận một đại lượng số rời rạc (`temp = float(input(...))`). Trong hệ thống đo lường thực tế, vi điều khiển hoặc bộ ghi dữ liệu thường truyền gộp nhiều thông số trên cùng một dòng chuỗi dạng `"ST01,25.6,2500"`. Về bản chất, quy trình xử lý không bỏ kiến thức Chương 2 mà chỉ bổ sung bước làm sạch và tách chuỗi trước bước chuyển kiểu đã học (Bảng 3.1).

| Tiêu chí so sánh | Dữ liệu đơn lẻ (Chương 1–2) | Bản ghi chuỗi nhiều trường (Chương 3) |
| :--- | :--- | :--- |
| **Hình dạng đầu vào** | Một giá trị riêng (`"25.6"` hoặc `"2500"`) | Nhiều trường gộp trên 1 dòng ngăn cách bởi dấu phẩy (`"ST01,25.6,2500"`) |
| **Bước xử lý trước khi tính** | Ép kiểu trực tiếp `float()` / `int()` | Gọi `strip()` → tách trường bằng `split(",")` → kiểm tra đủ trường → mới ép kiểu từng cột |
| **Rủi ro lỗi mới** | Sai kiểu số (`ValueError`), ngoài miền giá trị | Thêm lỗi thiếu/thừa trường (`IndexError`) và lỗi trường rỗng (`"ST06,,2200"`) |
| **Vai trò kỹ thuật** | Luyện phép tính và điều kiện trên từng đại lượng | Nền tảng trực tiếp để đọc từng dòng tệp CSV ở Chương 4 |

```python
# 1. Chương 2: xử lý một đại lượng đơn lẻ
temp = float("25.6")

# 2. Chương 3: bản ghi nhiều trường -> chỉ thêm bước strip() và split(",") trước ép kiểu
fields = "ST01,25.6,2500".strip().split(",")
sensor_id, temp, adc = fields[0], float(fields[1]), int(fields[2])
```

Như vậy, xử lý bản ghi chuỗi là phần mở rộng trực tiếp của quy trình chuyển kiểu ở Chương 2, kết hợp thêm các phương thức chuỗi cơ bản dưới đây.

### 3.4.2. Bản chất và tính bất biến của chuỗi

Chuỗi ký tự (`str`) biểu diễn một dãy ký tự có thứ tự. Cần phân biệt rõ chuỗi chứa chữ số `"2500"` với số nguyên `2500`: chuỗi không dùng trực tiếp được trong phép tính số học cho đến khi chuyển kiểu bằng `int()` hoặc `float()`.

**Tính bất biến (*immutable*):** Sau khi tạo chuỗi, ta không thể sửa trực tiếp một ký tự bên trong bằng phép gán `s[0] = "A"`. Mọi phương thức như `strip()`, `upper()`, `replace()` đều trả về một **chuỗi mới**, giữ nguyên chuỗi ban đầu nếu không gán lại.

### 3.4.3. Chỉ số, cắt lát và các phương thức thông dụng

Bảng 3.2 tổng hợp các thao tác chuỗi sử dụng thường xuyên khi xử lý dữ liệu cảm biến.

| Cú pháp | Ý nghĩa | Ví dụ kỹ thuật | Kết quả |
| :--- | :--- | :--- | :--- |
| `len(s)` | Độ dài chuỗi | `len("ST01")` | `4` |
| `s[i]` | Truy cập ký tự tại vị trí `i` (bắt đầu từ `0`) | `"ST01"[0]` | `"S"` |
| `s[-1]` | Truy cập ký tự cuối cùng | `"ST01"[-1]` | `"1"` |
| `s[a:b]` | Cắt chuỗi con từ `a` đến `b - 1` | `"ST01,25.6"[0:4]` | `"ST01"` |
| `s.strip()` | Loại khoảng trắng hai đầu (không xóa khoảng trắng giữa) | `"  ST01  ".strip()` | `"ST01"` |
| `s.split(",")` | Tách chuỗi theo dấu phân cách, trả về một `list` các chuỗi | `"ST01,25.6".split(",")` | `['ST01', '25.6']` |
| `s.upper()` / `s.lower()` | Chuyển toàn bộ sang chữ hoa / chữ thường | `"st01".upper()` | `"ST01"` |
| `s.replace(a, b)` | Thay thế chuỗi con `a` bằng `b` | `"25,6".replace(",", ".")` | `"25.6"` |

#### Ví dụ 3.1: Chuẩn hóa mã cảm biến

```python
sensor_id = "  st01  "
clean_id = sensor_id.strip().upper()

print("Ban đầu:", repr(sensor_id))
print("Sau chuẩn hóa:", clean_id)
print("Độ dài:", len(clean_id))
if len(clean_id) > 0:
    print("Ký tự đầu:", clean_id[0])
    print("Ký tự cuối:", clean_id[-1])
```

**Kết quả:** `clean_id` là `"ST01"`, độ dài `4`, ký tự đầu `"S"`, ký tự cuối `"1"`; biến `sensor_id` ban đầu vẫn giữ nguyên `'  st01  '`.

---

## 3.5. Quy trình tách và kiểm tra một bản ghi cảm biến

Một bản ghi đo chuẩn có dạng `sensor_id,temperature_c,adc_value` (ví dụ `"ST01,25.6,2500"`). Khi xử lý dữ liệu từ chuỗi thô, ta bắt buộc tuân thủ trình tự bốn tầng thể hiện trên Hình 3.1:

1. Nhận bản ghi chuỗi và gọi `strip()` loại khoảng trắng thừa hai đầu.
2. Gọi `split(",")` để tách thành danh sách các chuỗi trường.
3. Kiểm tra **đúng 3 trường** (`len(fields) == 3`) và **không có trường rỗng** trước khi ép kiểu.
4. Chuyển kiểu (`float()`, `int()`) trong khối `try-except ValueError`, sau đó kiểm tra miền kỹ thuật (nhiệt độ `[-40, 125] °C`, ADC `[0, 4095]`) rồi mới tính điện áp hoặc lưu trữ.

<p align="center"><img src="../assets/ch03/fig03_01_quy_trinh_tach_va_kiem_tra_ban_ghi.png" alt="Quy trình 4 tầng tách và kiểm tra bản ghi cảm biến bằng String và List" width="780"/></p>
<p align="center"><em>Hình 3.1: Quy trình bốn tầng chuẩn hóa, kiểm tra cấu trúc, chuyển kiểu và kiểm tra miền cho một bản ghi cảm biến.</em></p>

#### Ví dụ 3.2: Tách một bản ghi và tính điện áp từ ADC

```python
record = "ST01,25.6,2500"
fields = record.strip().split(",")

if len(fields) != 3:
    print("Bản ghi sai số trường")
else:
    sensor_id = fields[0].strip()
    temperature = float(fields[1].strip())
    adc_value = int(fields[2].strip())
    voltage = adc_value / 4095 * 3.3
    print(f"Cảm biến: {sensor_id} | Nhiệt độ: {temperature:.1f} °C | ADC: {adc_value} | Điện áp: {voltage:.3f} V")
```

**Kết quả:** `Cảm biến: ST01 | Nhiệt độ: 25.6 °C | ADC: 2500 | Điện áp: 2.015 V`.

---

## 3.6. Danh sách (`list`) và các thao tác cơ bản

### 3.6.1. Đặc tính của `list`

Danh sách (`list`) lưu trữ nhiều phần tử theo thứ tự xác định trong cùng một biến, **cho phép thay đổi phần tử (*mutable*)** và **cho phép giá trị trùng lặp**.

```python
temperatures = [23.8, 24.2, 24.5, 25.1, 24.9]
sensor_ids = ["ST01", "ST02", "ST03"]
```

### 3.6.2. Các thao tác truy cập, cập nhật, thêm và xóa

| Cú pháp | Chức năng | Lưu ý kỹ thuật |
| :--- | :--- | :--- |
| `len(values)` | Số lượng phần tử | Dùng kiểm tra danh sách rỗng (`len(values) > 0`) trước khi chia trung bình |
| `values[i]` / `values[a:b]` | Truy cập theo chỉ số / cắt lát | Chỉ số vượt biên gây `IndexError` |
| `values[i] = x` | Cập nhật trực tiếp phần tử tại `i` | Khả năng mà `str` không có |
| `values.append(x)` | Thêm `x` vào cuối danh sách | Thao tác thêm phổ biến nhất khi thu thập mẫu |
| `values.insert(i, x)` | Chèn `x` vào vị trí chỉ số `i` | Đẩy các phần tử từ `i` về sau dịch sang phải |
| `values.remove(x)` | Xóa phần tử đầu tiên có **giá trị** bằng `x` | Nếu `x` không tồn tại sẽ báo `ValueError`; nên kiểm tra `if x in values:` trước |
| `values.pop(i)` | Xóa theo **vị trí** `i` (mặc định cuối) và **trả về** giá trị bị xóa | Gọi trên danh sách rỗng sẽ báo `IndexError` |
| `x in values` | Kiểm tra `x` có mặt trong danh sách không | Trả về `True` hoặc `False` |

---

## 3.7. Duyệt `list`, thống kê, tìm `min`/`max` và phát hiện mã trùng

### 3.7.1. Duyệt thống kê và tìm giá trị lớn nhất, nhỏ nhất

Để rèn tư duy thuật toán, ta khởi tạo `maximum` và `minimum` bằng **phần tử đầu tiên `values[0]`** (sau khi đảm bảo danh sách không rỗng), không khởi tạo bằng `0` vì dữ liệu đo có thể toàn số dương (ví dụ `23.8..25.1 °C`) hoặc toàn số âm (kho lạnh `-20..-5 °C`).

#### Ví dụ 3.3: Thống kê dãy nhiệt độ bằng vòng lặp

```python
temperatures = [23.8, 24.2, 24.5, 25.1, 24.9]
total = 0
count_above_25 = 0
maximum = temperatures[0]
minimum = temperatures[0]

for value in temperatures:
    total += value
    if value > 25:
        count_above_25 += 1
    if value > maximum:
        maximum = value
    if value < minimum:
        minimum = value

average = total / len(temperatures)
print(f"Trung bình: {average:.2f} °C | Lớn nhất: {maximum:.1f} °C | Nhỏ nhất: {minimum:.1f} °C | Trên 25 °C: {count_above_25}")
```

**Kết quả:** Tổng `122.5`, trung bình `24.50 °C`, lớn nhất `25.1 °C`, nhỏ nhất `23.8 °C`, số mẫu lớn hơn `25 °C` là `1`.

### 3.7.2. Quản lý ba danh sách song song và phát hiện mã trùng

Khi chưa học `dict`, dữ liệu nhiều trường của các bản ghi hợp lệ được lưu vào **ba danh sách song song** (`valid_ids`, `valid_temperatures`, `valid_adc`) sao cho cùng một chỉ số `i` luôn ứng với cùng một bản ghi đo.

Để phát hiện mã cảm biến lặp lại, ta dùng hai danh sách phụ `seen` (mã đã gặp) và `duplicates` (mã xuất hiện từ 2 lần trở lên, mỗi mã ghi 1 lần). **Nguyên tắc kỹ thuật quan trọng:** phát hiện mã cảm biến trùng **không đồng nghĩa với việc xóa bản ghi**, vì một cảm biến gửi nhiều lần đo ở các thời điểm khác nhau là hoạt động bình thường.

<p align="center"><img src="../assets/ch03/fig03_02_thao_tac_list_va_phat_hien_trung.png" alt="Biến đổi List qua các phương thức, đồng bộ 3 List song song và phát hiện mã trùng" width="780"/></p>
<p align="center"><em>Hình 3.2: Biến đổi trực tiếp của <code>list</code> qua từng phương thức, cơ chế đồng bộ ba danh sách song song và tách biệt phát hiện mã trùng với dữ liệu đo.</em></p>

---

## 3.8. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 3.4: Kiểm định và thống kê tập 8 bản ghi nhiều cảm biến

```python
records = [
    "ST01,25.6,2500",
    "ST02,31.2,3200",
    "ST03,28.5,2100",
    "ST02,30.5,3000",
    "ST04,abc,1800",
    "ST05,26.0,5000",
    "ST06,,2200",
    "ST01,24.8,2400",
]

valid_ids = []
valid_temps = []
valid_adc = []
invalid_count = 0

for record in records:
    fields = record.strip().split(",")
    if len(fields) != 3:
        invalid_count += 1
        continue
    sid = fields[0].strip().upper()
    t_str = fields[1].strip()
    a_str = fields[2].strip()
    if sid == "" or t_str == "" or a_str == "":
        invalid_count += 1
        continue
    try:
        temp = float(t_str)
        adc = int(a_str)
    except ValueError:
        invalid_count += 1
        continue
    if temp < -40 or temp > 125 or adc < 0 or adc > 4095:
        invalid_count += 1
        continue
    valid_ids.append(sid)
    valid_temps.append(temp)
    valid_adc.append(adc)

seen = []
duplicates = []
for sid in valid_ids:
    if sid in seen:
        if sid not in duplicates:
            duplicates.append(sid)
    else:
        seen.append(sid)

total_temp = 0
count_above_30 = 0
for t in valid_temps:
    total_temp += t
    if t > 30:
        count_above_30 += 1

print(f"Tổng bản ghi: {len(records)} | Hợp lệ: {len(valid_ids)} | Không hợp lệ: {invalid_count}")
print(f"Mã trùng: {duplicates}")
if len(valid_temps) > 0:
    print(f"Nhiệt độ trung bình: {total_temp / len(valid_temps):.2f} °C | Trên 30 °C: {count_above_30}")
```

**Phân tích kết quả:** Trong 8 bản ghi, có **3 bản ghi không hợp lệ** (`ST04,abc,1800` sai kiểu; `ST05,26.0,5000` ADC vượt 4095; `ST06,,2200` trường nhiệt độ rỗng) và **5 bản ghi hợp lệ** với nhiệt độ `[25.6, 31.2, 28.5, 30.5, 24.8]` (trung bình `28.12 °C`, `2` mẫu lớn hơn `30 °C`, hai mã xuất hiện nhiều lần là `['ST02', 'ST01']`).

---

## 3.9. Phân tích kết quả và ý nghĩa kỹ thuật

- Quy trình kiểm định bản ghi ở Ví dụ 3.4 bảo đảm mọi lỗi cấu trúc, rỗng, kiểu và miền đều bị chặn trước khi đưa vào thống kê; kết quả trung bình `28.12 °C` chỉ phản ánh các phép đo hợp lệ.
- Khi lọc ra danh sách con (ví dụ chỉ lấy mẫu `HIGH` > `30 °C`), ta tạo một **danh sách mới** thay vì xóa trực tiếp trên danh sách gốc để bảo toàn dữ liệu đo ban đầu phục vụ kiểm chứng sau này.

---

## 3.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Truy cập `fields[2]` gây `IndexError` | Bản ghi thiếu trường nhưng chưa kiểm tra `len(fields) == 3` | Luôn kiểm tra số lượng trường ngay sau `split(",")` |
| Quên `split()` trả về `list` chuỗi | Thực hiện phép tính trực tiếp trên `fields[1]` | Gọi `float(fields[1].strip())` và `int(fields[2].strip())` |
| Nhầm lẫn `remove()` và `pop()` | Gọi `remove(0)` với ý định xóa phần tử đầu tiên | `remove(x)` xóa theo **giá trị**; `pop(i)` xóa theo **chỉ số** và trả về giá trị |
| Khởi tạo `minimum = 0` | Mọi nhiệt độ đều dương (`> 0`) nên kết quả `minimum` luôn sai là `0` | Luôn khởi tạo `minimum = values[0]` và `maximum = values[0]` |
| Mất đồng bộ ba danh sách song song | `append()` vào `valid_ids` trước khi kiểm tra miền `adc` | Chỉ `append()` đồng thời vào cả 3 danh sách sau khi mọi điều kiện đều đạt |
| Xóa nhầm bản ghi khi thấy mã cảm biến trùng | Đồng nhất "mã lặp" với "bản ghi lỗi" | Chỉ ghi nhận danh sách `duplicates`; giữ lại mọi bản ghi đo hợp lệ |

---

## 3.11. Tổng kết kiến thức và Liên kết kế thừa

- **Chuỗi (`str`)** bất biến; bộ thao tác cốt lõi gồm `strip()`, `split()`, `upper()`, chỉ số và cắt lát.
- **Danh sách (`list`)** khả biến; hỗ trợ `append()`, `insert()`, `remove()`, `pop()`, kiểm tra `in`, duyệt thống kê và tìm `min`/`max`.
- **Bảng kế thừa sang các chương tiếp theo:**

| Năng lực đã đạt ở Chương 3 | Hạn chế hiện tại | Giải pháp ở Chương sau |
| :--- | :--- | :--- |
| Tách, kiểm tra và thống kê danh sách bản ghi khai báo sẵn trong mã | Dữ liệu còn nằm trong mã nguồn; khối lệnh kiểm tra lặp lại dài dòng; 3 danh sách song song dễ lệch chỉ số | Đọc/ghi tệp TXT–CSV (Chương 4), đóng gói thành **Hàm (`def`)** (Chương 5) và dùng **Dictionary** (Chương 6) |

---

## 3.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Vì sao chuỗi `"2500"` khác số nguyên `2500`? Hàm `split(",")` trả về kiểu dữ liệu gì?
2. Với `s = "ST01"`, giá trị của `s[0]`, `s[-1]` và `s[0:2]` là gì?
3. Điểm khác biệt cơ bản giữa `str` và `list` khi muốn thay đổi một phần tử ở vị trí chỉ số `0` là gì?
4. Phân biệt chức năng của `append()`, `insert()`, `remove()` và `pop()`.
5. Giải thích vì sao khi tìm `minimum` của dãy nhiệt độ dương, không nên khởi tạo `minimum = 0`.
6. Vì sao khi phát hiện mã cảm biến xuất hiện hai lần trong tập bản ghi, ta không tự động xóa bản ghi thứ hai?

---

## 3.13. Bài tập vận dụng và Thực hành tương ứng

Toàn bộ bộ bài tập thực hành trên lớp (`BT3.1` → `BT3.5`) và bài tập về nhà (`HW3.1` → `HW3.3`) gắn với Chương 3 được đóng gói đầy đủ tại thư mục **`Thuc_Hanh/Buoi_03/`**:
- **Trên lớp (`03_Class_Exercises.docx`):** `BT3.1` (chuẩn hóa mã cảm biến), `BT3.2` (tách và kiểm tra bản ghi đo), `BT3.3` (quản lý dãy mẫu ADC và tìm `min`/`max` bằng vòng lặp), `BT3.4` (cập nhật danh sách qua từng phương thức), `BT3.5` (tích hợp phân tích 8 bản ghi nhiều cảm biến bằng 3 danh sách song song).
- **Về nhà (`04_Homework.docx`):** `HW3.1` (phân tích chuỗi có khoảng trắng thừa và kiểm thử 5 dạng lỗi), `HW3.2` (phân tích 10 mẫu nhiệt độ và tạo danh sách lọc `HIGH` giữ nguyên dữ liệu gốc), `HW3.3` (cầu nối sang Hàm: phân tích các nhóm thao tác lặp và viết giả mã quy trình kiểm tra bản ghi, chưa dùng `def`).

---

## 3.14. Tài liệu tham khảo

1. Python Software Foundation, *An Informal Introduction to Python (Strings & Lists) & Data Structures — Official Python 3 Documentation*, https://docs.python.org/3/tutorial/datastructures.html.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
