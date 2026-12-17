# CHƯƠNG 4: CHUỖI (STRING), LIST VÀ TỔ CHỨC DỮ LIỆU

> **Thời lượng triển khai:** 1 tiết lý thuyết định hướng (50 phút) + 3 tiết thực hành (150 phút) tại **Buổi 03**; sinh viên đọc trước chương lý thuyết theo mô hình lớp học đảo ngược.  
> **Liên kết thực hành:** Buổi 03 ([`Buoi_03`](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md))  
> **Ngữ cảnh xuyên suốt:** Chuẩn hóa mã cảm biến, tách và kiểm định bản ghi cảm biến dạng `"S01,25.6,2500"`, quản lý chuỗi mẫu đo bằng danh sách (`list`), đồng bộ ba danh sách song song và phát hiện mã cảm biến trùng.

---

## 4.1. Giới thiệu chương

Ở Chương 2 và Chương 3, sinh viên đã biết nhập, chuyển kiểu, tính toán, kiểm tra miền và xử lý từng giá trị đo độc lập. Trong hệ thống dữ liệu mô phỏng phục vụ ngành Điện – Điện tử, dữ liệu thường được lưu hoặc truyền dưới dạng **bản ghi chứa nhiều trường** (ví dụ `"S01,25.6,2500"`) và kết hợp thành **tập hợp nhiều bản ghi**. Mỗi trường ban đầu biểu diễn dưới dạng chuỗi ký tự nên chương trình cần chuẩn hóa, tách trường và kiểm tra trước khi tính toán.

Khi cần xử lý nhiều bản ghi, chương trình phải có cấu trúc lưu trữ nhiều giá trị trong bộ nhớ để hỗ trợ duyệt, cập nhật, lọc và thống kê. Chương 4 giới thiệu **chuỗi ký tự (`str`)** để xử lý từng trường dữ liệu và **danh sách (`list`)** để tổ chức nhiều giá trị đo; đây là nền tảng trực tiếp để xử lý dữ liệu từ tệp `TXT/CSV` ở Chương 6.

---

## 4.2. Mục tiêu học tập

Sau khi hoàn thành Chương 4, sinh viên có khả năng:

1. Giải thích được tính bất biến (*immutable*) của chuỗi `str`, tính khả biến (*mutable*) của `list` và sự khác biệt giữa hai cấu trúc dữ liệu.
2. Sử dụng được chỉ số, cắt lát và các phương thức chuỗi `strip()`, `split()`, `upper()`, `lower()`, `replace()` để chuẩn hóa và tách dữ liệu cảm biến.
3. Xây dựng được quy trình kiểm tra bản ghi cảm biến bốn tầng theo thứ tự: số trường → trường rỗng → chuyển kiểu → miền giá trị.
4. Khởi tạo, truy cập, cập nhật, thêm và xóa phần tử trong `list`; giải thích được sự khác nhau giữa `append()`, `insert()`, `remove()` và `pop()`.
5. Duyệt `list` bằng vòng lặp để tính tổng, trung bình, đếm mẫu theo điều kiện và tìm giá trị nhỏ nhất/lớn nhất bằng thuật toán duyệt.
6. Tổ chức dữ liệu nhiều trường bằng các danh sách song song, bảo đảm các phần tử cùng chỉ số thuộc cùng một bản ghi.
7. Phát hiện mã cảm biến xuất hiện nhiều lần nhưng không nhầm lẫn mã lặp với bản ghi đo không hợp lệ.

---

## 4.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, kiểu dữ liệu (`int`, `float`, `str`, `bool`), `if/elif/else`, `for`, `while`, biến đếm/tích lũy, `try-except ValueError` (Chương 2 và Chương 3).
- **Phạm vi và giới hạn kiến thức của Chương 4:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 4 |
| :--- | :--- | :--- |
| **Ôn tập** | `if/elif/else`, `for`, `try-except ValueError`, công thức ADC 12 bit | Vận dụng kế thừa vào kiểm định từng trường bản ghi |
| **Kiến thức chính thức** | `str` (chỉ số, slicing, `strip`, `split`, `upper`, `lower`, `replace`), `list` (`append`, `insert`, `remove`, `pop`, `in`), duyệt `list`, tìm `min`/`max` bằng vòng lặp, danh sách song song, phát hiện trùng | Hiểu bản chất, tự viết và kiểm thử đủ các tình huống lỗi cấu trúc, rỗng, sai kiểu, ngoài miền |
| **Kiến thức chưa học** | Hàm tự định nghĩa (`def`), `dict`, đọc/ghi tệp (`open`), thư viện `csv`, `NumPy`, `Pandas`, `Matplotlib` | Không sử dụng trong phần bắt buộc; bài cầu nối cuối chương chỉ phân tích nhóm thao tác lặp để dẫn sang Hàm |

Trong phạm vi Chương 4, dữ liệu nhiều trường được tổ chức bằng các **danh sách song song** để sinh viên hiểu mối liên hệ giữa chỉ số và bản ghi. Đây là giải pháp học tập có giới hạn; khi số lượng trường tăng hoặc cấu trúc dữ liệu phức tạp hơn, việc dùng danh sách song song làm tăng nguy cơ mất đồng bộ — các cấu trúc phù hợp hơn (`Dictionary`, `DataFrame`) sẽ được giới thiệu ở các chương sau.

---

## 4.4. Chuỗi ký tự (`str`) và các thao tác chuẩn hóa

### 4.4.1. Bước chuyển từ dữ liệu đơn lẻ sang bản ghi chuỗi nhiều trường

Ở Chương 2 và Chương 3, mỗi lần nhập chỉ tiếp nhận một đại lượng số rời rạc (`temp = float(input(...))`). Trong các tệp nhật ký đo hoặc bản ghi truyền dữ liệu, nhiều thông số thường được ghép trên cùng một dòng chuỗi dạng `"S01,25.6,2500"`. Quy trình xử lý chỉ bổ sung bước làm sạch và tách chuỗi trước bước chuyển kiểu đã học (Bảng 4.1).

| Tiêu chí so sánh | Dữ liệu đơn lẻ (Chương 2–3) | Bản ghi chuỗi nhiều trường (Chương 4) |
| :--- | :--- | :--- |
| **Hình dạng đầu vào** | Một giá trị riêng (`"25.6"` hoặc `"2500"`) | Nhiều trường gộp trên 1 dòng ngăn cách bởi dấu phẩy (`"S01,25.6,2500"`) |
| **Bước xử lý trước khi tính** | Ép kiểu trực tiếp `float()` / `int()` | Gọi `strip()` → tách trường bằng `split(",")` → kiểm tra đủ trường → mới ép kiểu từng cột |
| **Rủi ro lỗi mới** | Sai kiểu số (`ValueError`), ngoài miền giá trị | Thêm lỗi thiếu/thừa trường (`IndexError`) và lỗi trường rỗng (`"S06,,2200"`) |
| **Vai trò kỹ thuật** | Luyện phép tính và điều kiện trên từng đại lượng | Nền tảng trực tiếp để đọc từng dòng tệp CSV ở Chương 6 |

```python
# Minh họa quy trình tách bản ghi cơ bản (chưa kiểm định lỗi; phần kiểm định đầy đủ học ở Mục 4.5)
record = "S01,25.6,2500"
fields = record.strip().split(",")
sensor_id = fields[0].strip()
temperature_text = fields[1].strip()
adc_text = fields[2].strip()
temperature = float(temperature_text)
adc_value = int(adc_text)
```

- `record` là một chuỗi (`str`); `split(",")` tạo ra một `list` các chuỗi; từng phần tử trong `fields` ban đầu vẫn là `str`; chỉ sau khi tách từng trường mới chuyển sang `float` hoặc `int`.

### 4.4.2. Bản chất và tính bất biến của chuỗi

Chuỗi ký tự (`str`) biểu diễn một dãy ký tự có thứ tự. Cần phân biệt rõ chuỗi `"2500"` với số nguyên `2500`: chuỗi không dùng trực tiếp được trong phép tính số học cho đến khi chuyển kiểu bằng `int()` hoặc `float()`.

**Tính bất biến (*immutable*):** Sau khi tạo chuỗi, ta không thể sửa trực tiếp một ký tự bên trong bằng `s[0] = "A"`. Mọi phương thức chuỗi đều trả về một **chuỗi mới**; nếu không gán lại, biến ban đầu không thay đổi:

```python
sensor_id = "  st01  "
sensor_id.strip().upper()
print(sensor_id)  # Vẫn là '  st01  '

sensor_id = sensor_id.strip().upper()
print(sensor_id)  # 'ST01'
```

### 4.4.3. Chỉ số, cắt lát và các phương thức thông dụng

Bảng 4.2 tổng hợp các thao tác chuỗi sử dụng thường xuyên khi xử lý dữ liệu cảm biến.

| Cú pháp | Ý nghĩa | Ví dụ kỹ thuật | Kết quả |
| :--- | :--- | :--- | :--- |
| `len(s)` | Số ký tự của chuỗi | `len("S01")` | `3` |
| `s[i]` | Truy cập ký tự tại chỉ số `i` (từ `0`) | `"S01"[0]` | `"S"` |
| `s[-1]` | Truy cập ký tự cuối cùng | `"S01"[-1]` | `"1"` |
| `s[a:b]` | Cắt chuỗi con từ `a` đến `b - 1` | `"S01,25.6"[0:3]` | `"S01"` |
| `s.strip()` | Loại khoảng trắng hai đầu | `"  S01  ".strip()` | `"S01"` |
| `s.split(",")` | Tách chuỗi theo dấu phẩy, trả về `list` chuỗi | `"S01,25.6".split(",")` | `['S01', '25.6']` |
| `s.upper()` / `s.lower()` | Chuyển sang chữ hoa / chữ thường | `"st01".upper()` | `"ST01"` |
| `s.replace(a, b)` | Thay thế chuỗi con `a` bằng `b` | `"S01".replace("S", "T")` | `"T01"` |

*(Lưu ý về `replace()`: chỉ dùng `"25,6".replace(",", ".")` khi biết chắc dấu phẩy là dấu thập phân bên trong một trường đơn; không thay toàn bộ dấu phẩy trong một bản ghi nhiều trường trước khi `split(",")` vì sẽ phá vỡ cấu trúc tách trường).*

#### Ví dụ 4.1: Chuẩn hóa mã cảm biến

```python
sensor_id = "  s01  "
clean_id = sensor_id.strip().upper()

print("Ban đầu:", repr(sensor_id))
print("Sau chuẩn hóa:", clean_id)
print("Độ dài:", len(clean_id))
if len(clean_id) > 0:
    print("Ký tự đầu:", clean_id[0])
    print("Ký tự cuối:", clean_id[-1])
```

**Kết quả:** `clean_id` là `"S01"`, độ dài **`3`**, ký tự đầu `"S"`, ký tự cuối `"1"`; biến `sensor_id` ban đầu vẫn giữ nguyên `'  s01  '`.

---

## 4.5. Quy trình tách và kiểm tra một bản ghi cảm biến

Một bản ghi đo cơ bản ở Chương 4 có dạng `sensor_id,temperature_c,adc_value` (3 trường, ví dụ `"S01,25.6,2500"`). *(Ghi chú: trong bài tập tích hợp `BT_TL_3.2` của Buổi 03, bản ghi có 7 trường là định dạng mở rộng riêng để gắn đủ thông số máy bơm, không phải định dạng duy nhất của Chương 4).*

Sau bước chuẩn hóa bằng `strip()` và tách trường bằng `split(",")`, quy trình kiểm định bốn tầng (Hình 4.1) kiểm tra lần lượt:
1. **Tầng 1 – Cấu trúc:** Đúng số trường quy định (`len(fields) == 3`) để tránh thiếu/thừa trường.
2. **Tầng 2 – Nội dung:** Không có trường nào rỗng sau `.strip()`.
3. **Tầng 3 – Kiểu dữ liệu:** Chuyển kiểu (`float()`, `int()`) an toàn trong `try-except ValueError`.
4. **Tầng 4 – Miền giá trị:** Nhiệt độ trong `[-40, 125] °C` *(miền làm việc giả định trong ví dụ, không phải giới hạn chung mọi cảm biến)* và `ADC` trong `[0, 4095]`.

| Bản ghi mẫu | Loại lỗi | Giải thích |
| :--- | :--- | :--- |
| `"S01,25.6"` | Sai cấu trúc | Thiếu trường ADC |
| `"S01,25.6,2500,EXTRA"` | Sai cấu trúc | Thừa trường |
| `"S01,,2500"` | Trường rỗng | Trường nhiệt độ không có dữ liệu |
| `"S01,abc,2500"` | Sai kiểu | Không chuyển được `"abc"` thành `float` (`ValueError`) |
| `"S01,25.6,5000"` | Ngoài miền | `ADC = 5000` vượt `4095` |
| `"S01,25.6,-1"` | Ngoài miền | `ADC = -1` nhỏ hơn `0` |

<p align="center"><img src="assets/ch04/fig04_01_quy_trinh_kiem_tra_ban_ghi.png" alt="Quy trình 4 tầng tách và kiểm tra bản ghi cảm biến bằng String và List" width="780"/></p>
<p align="center"><em>Hình 4.1: Quy trình chuẩn hóa và kiểm định bốn tầng (cấu trúc → nội dung rỗng → kiểu dữ liệu → miền giá trị) cho một bản ghi cảm biến.</em></p>

Từ Hình 4.1, quy trình chuẩn hóa và kiểm định một bản ghi cảm biến đi qua bốn tầng tuần tự:
1. **Kiểm tra cấu trúc:** Loại bỏ khoảng trắng đầu/cuối bằng `strip()`, tách chuỗi bằng `split(",")` và kiểm tra đủ `3` trường.
2. **Kiểm tra nội dung rỗng:** Làm sạch từng trường và từ chối bản ghi nếu có trường bằng chuỗi rỗng `""`.
3. **Chuyển đổi kiểu dữ liệu:** Dùng `try-except ValueError` để ép nhiệt độ sang `float` và mã ADC sang `int`.
4. **Kiểm tra miền giá trị:** Đối chiếu nhiệt độ và mã ADC (`0–4095`) trước khi công nhận bản ghi hợp lệ.

#### Ví dụ 4.2: Tách và kiểm định đầy đủ bốn tầng cho một bản ghi

```python
record = "S01,25.6,2500"
fields = record.strip().split(",")

if len(fields) != 3:
    print("Lỗi: Bản ghi phải có đúng 3 trường")
else:
    sensor_id = fields[0].strip().upper()
    temp_text = fields[1].strip()
    adc_text = fields[2].strip()
    if sensor_id == "" or temp_text == "" or adc_text == "":
        print("Lỗi: Có trường dữ liệu rỗng")
    else:
        try:
            temperature = float(temp_text)
            adc_value = int(adc_text)
            if not (-40 <= temperature <= 125):
                print("Lỗi: Nhiệt độ ngoài miền")
            elif not (0 <= adc_value <= 4095):
                print("Lỗi: ADC ngoài miền")
            else:
                voltage = adc_value / 4095 * 3.3
                print(f"Cảm biến: {sensor_id} | Nhiệt độ: {temperature:.1f} °C | ADC: {adc_value} | Điện áp: {voltage:.3f} V")
                print("Trạng thái bản ghi: HỢP LỆ")
        except ValueError:
            print("Lỗi: Sai kiểu dữ liệu")
```

**Kết quả:** `Cảm biến: S01 | Nhiệt độ: 25.6 °C | ADC: 2500 | Điện áp: 2.015 V` — `Trạng thái bản ghi: HỢP LỆ` (kiểm thử với 6 bản ghi ở bảng trên đều phân loại chính xác từng loại lỗi).

*(Giới hạn của `split(",")`: Trong Chương 4, `split(",")` chỉ dùng cho bản ghi đơn giản mà nội dung trường không chứa dấu phẩy; với tệp CSV có dấu ngoặc kép bao trường chứa dấu phẩy, cần dùng thư viện `csv` ở Chương 6).*

---

## 4.6. Danh sách (`list`) và các thao tác cơ bản

### 4.6.1. Đặc tính của `list`

Danh sách (`list`) lưu trữ nhiều phần tử theo thứ tự xác định trong cùng một biến, **cho phép thay đổi phần tử (*mutable*)** và **cho phép giá trị trùng lặp**. Một danh sách có thể chứa nhiều kiểu dữ liệu khác nhau, tuy nhiên trong các bài tập đo lường nên tổ chức mỗi danh sách theo một loại dữ liệu thống nhất (nhiệt độ, ADC hoặc mã cảm biến) để việc tính toán và kiểm tra rõ ràng.

```python
temperatures = [23.8, 24.2, 24.5, 25.1, 24.9]
sensor_ids = ["S01", "S02", "S03"]
empty_adc = []  # len(empty_adc) == 0 -> không chia len() hoặc truy cập [0] khi rỗng
```

### 4.6.2. Các thao tác truy cập, cập nhật, thêm và xóa

| Cú pháp | Chức năng | Lưu ý kỹ thuật |
| :--- | :--- | :--- |
| `len(values)` | Số lượng phần tử | Luôn kiểm tra `len(values) > 0` trước khi chia trung bình hoặc truy cập `values[0]` |
| `values[i]` / `values[a:b]` | Truy cập theo chỉ số / cắt lát | Chỉ số vượt biên gây `IndexError` |
| `values[i] = x` | Cập nhật trực tiếp phần tử tại `i` | Khả năng mà `str` không có |
| `values.append(x)` | Thêm `x` vào cuối danh sách | Thao tác thêm phổ biến nhất khi thu thập mẫu |
| `values.insert(i, x)` | Chèn `x` vào vị trí chỉ số `i` | Đẩy các phần tử từ `i` về sau dịch sang phải |
| `values.remove(x)` | Xóa phần tử đầu tiên có **giá trị** bằng `x` | Nếu `x` không tồn tại sẽ báo `ValueError`; nên kiểm tra `if x in values:` trước |
| `values.pop(i)` | Xóa theo **vị trí** `i` (mặc định cuối) và **trả về** giá trị bị xóa | Gọi trên danh sách rỗng hoặc chỉ số sai sẽ báo `IndexError` |
| `x in values` | Kiểm tra `x` có mặt trong danh sách không | Trả về `True` hoặc `False` |

```python
values = [1200, 1800, 2500, 3000]
values[1] = 2000        # [1200, 2000, 2500, 3000]
values.append(3200)     # [1200, 2000, 2500, 3000, 3200]
values.insert(1, 1500)  # [1200, 1500, 2000, 2500, 3000, 3200]
values.remove(3000)     # [1200, 1500, 2000, 2500, 3200]
removed = values.pop()  # values=[1200, 1500, 2000, 2500], removed=3200
```

---

## 4.7. Duyệt `list`, thống kê, tìm `min`/`max` và phát hiện mã trùng

### 4.7.1. Duyệt thống kê và tìm giá trị lớn nhất, nhỏ nhất

Để rèn tư duy thuật toán, ta khởi tạo `maximum` và `minimum` bằng **phần tử đầu tiên `values[0]`** (sau khi đảm bảo danh sách không rỗng), không khởi tạo bằng `0` vì dữ liệu đo có thể toàn số dương (ví dụ `23.8..25.1 °C`) hoặc toàn số âm (kho lạnh `-20..-5 °C`).

#### Ví dụ 4.3: Thống kê dãy nhiệt độ bằng vòng lặp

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

**Bảng mô phỏng trạng thái các biến qua từng lượt (giả định danh sách đầu vào không rỗng; thực tế cần kiểm tra `len(temperatures) > 0` trước khi chạy):**

| Lượt | Giá trị | `total` | `maximum` | `minimum` | `count_above_25` |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `23.8` | `23.8` | `23.8` | `23.8` | `0` |
| 2 | `24.2` | `48.0` | `24.2` | `23.8` | `0` |
| 3 | `24.5` | `72.5` | `24.5` | `23.8` | `0` |
| 4 | `25.1` | `97.6` | `25.1` | `23.8` | `1` |
| 5 | `24.9` | `122.5` | `25.1` | `23.8` | `1` |

### 4.7.2. Quản lý ba danh sách song song và phát hiện mã trùng

Khi chưa học `dict`, dữ liệu nhiều trường của các bản ghi hợp lệ được lưu vào **ba danh sách song song** (`valid_ids`, `valid_temperatures`, `valid_adc`) sao cho cùng một chỉ số `i` luôn ứng với cùng một bản ghi đo:

| Chỉ số | `valid_ids` | `valid_temperatures` | `valid_adc` |
| :-: | :-: | :-: | :-: |
| `0` | `S01` | `25.6` | `2500` |
| `1` | `S02` | `31.2` | `3200` |
| `2` | `S03` | `28.5` | `2100` |

**Quy tắc bắt buộc:** Chỉ `append()` vào cả ba danh sách sau khi **toàn bộ bản ghi đã qua kiểm định**; không thêm một phần rồi mới kiểm tra phần còn lại.

Cần phân biệt **mã cảm biến xuất hiện nhiều lần** (bình thường khi một trạm gửi nhiều mẫu theo thời gian) với **bản ghi đo trùng khóa** (ví dụ trùng cả `(Timestamp, Station_ID)`). Khi dùng `seen` và `duplicates`, `duplicates` chỉ ghi mỗi mã xuất hiện lặp một lần (kể cả khi mã xuất hiện 3 lần); không tự động xóa dữ liệu đo hợp lệ.

<p align="center"><img src="assets/ch04/fig04_02_list_song_song_va_phat_hien_ma_trung.png" alt="Biến đổi List qua các phương thức, đồng bộ 3 List song song và phát hiện mã trùng" width="780"/></p>
<p align="center"><em>Hình 4.2: Biến đổi trực tiếp của <code>list</code> qua từng phương thức, cơ chế đồng bộ ba danh sách song song và tách biệt phát hiện mã trùng với dữ liệu đo.</em></p>

Từ Hình 4.2, ba cơ chế cốt lõi khi tổ chức dữ liệu đo bằng `list` gồm:
1. **Biến đổi tại chỗ của `list`:** Các phương thức `append()`, `insert()`, `remove()`, `pop()` cập nhật trực tiếp nội dung danh sách trong bộ nhớ.
2. **Đồng bộ danh sách song song:** Ba danh sách `valid_ids`, `valid_temperatures`, `valid_adc` dùng chung chỉ số `i` cho cùng một bản ghi và chỉ `append()` đồng thời sau khi bản ghi đạt cả bốn tầng kiểm định.
3. **Tách biệt phát hiện mã trùng:** Tập `seen` và danh sách `duplicates` dùng để ghi nhận mã trạm lặp lại phục vụ kiểm tra dữ liệu, không tự động xóa các mẫu đo hợp lệ theo thời gian.

---

## 4.8. Ví dụ tổng hợp

### Ví dụ 4.4: Kiểm định và thống kê tập 8 bản ghi nhiều cảm biến

*(Phạm vi: Ví dụ này tập trung kiểm định cấu trúc và giá trị đo của bản ghi; việc kiểm tra mã trạm có thuộc danh mục `S01`–`S12` được thực hiện riêng tại `BT_TL_3.5` của Buổi 03).*

```python
records = [
    "S01,25.6,2500",
    "S02,31.2,3200",
    "S03,28.5,2100",
    "S02,30.5,3000",
    "S04,abc,1800",
    "S05,26.0,5000",
    "S06,,2200",
    "S01,24.8,2400",
]

valid_ids = []
valid_temperatures = []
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
    valid_temperatures.append(temp)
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
for t in valid_temperatures:
    total_temp += t
    if t > 30:
        count_above_30 += 1

print(f"Tổng bản ghi: {len(records)} | Hợp lệ: {len(valid_ids)} | Không hợp lệ: {invalid_count}")
print("Kiểm tra đồng bộ 3 danh sách:", len(valid_ids), len(valid_temperatures), len(valid_adc))
print(f"Mã xuất hiện nhiều lần: {duplicates}")
if len(valid_temperatures) > 0:
    print(f"Tổng nhiệt độ: {total_temp:.1f} °C | Trung bình: {total_temp / len(valid_temperatures):.2f} °C | Trên 30 °C: {count_above_30}")
```

**Bảng phân tích 8 bản ghi & Kết quả:**

| Bản ghi | Mã | Nhiệt độ | ADC | Kết quả kiểm định |
| :-: | :-: | :-: | :-: | :--- |
| 1 | `S01` | `25.6` | `2500` | Hợp lệ |
| 2 | `S02` | `31.2` | `3200` | Hợp lệ |
| 3 | `S03` | `28.5` | `2100` | Hợp lệ |
| 4 | `S02` | `30.5` | `3000` | Hợp lệ, mã xuất hiện nhiều lần |
| 5 | `S04` | `abc` | `1800` | Sai kiểu nhiệt độ (`ValueError`) |
| 6 | `S05` | `26.0` | `5000` | ADC ngoài miền (`> 4095`) |
| 7 | `S06` | `Rỗng` | `2200` | Trường rỗng |
| 8 | `S01` | `24.8` | `2400` | Hợp lệ, mã xuất hiện nhiều lần |

- Kết quả chạy: `5` bản ghi hợp lệ (`len(valid_ids) == len(valid_temperatures) == len(valid_adc) == 5`), `3` bản ghi không hợp lệ; tổng nhiệt độ `140.6 °C`, trung bình `28.12 °C`, `2` mẫu trên `30 °C`, các mã xuất hiện nhiều lần: `['S02', 'S01']` *(ghi chú: nếu một mã xuất hiện 3 lần như `["S01", "S02", "S01", "S01"]`, `duplicates` vẫn chỉ ghi `['S01']` một lần; nội dung kiểm tra giá trị số đặc biệt như `"nan"` là phần mở rộng chuyên sâu)*.

---

## 4.9. Phân tích kết quả và ý nghĩa kỹ thuật

- Quy trình kiểm định bản ghi ở Ví dụ 4.4 bảo đảm mọi lỗi cấu trúc, rỗng, kiểu và miền đều bị chặn trước khi đưa vào thống kê; kết quả trung bình `28.12 °C` chỉ phản ánh các phép đo hợp lệ.
- Khi lưu dữ liệu vào ba danh sách song song, số phần tử của ba danh sách phải luôn bằng nhau để truy cập cùng chỉ số không ghép nhầm mã cảm biến với giá trị đo.
- Khi lọc ra danh sách con (ví dụ chỉ lấy mẫu `HIGH` > `30 °C`), ta tạo một **danh sách mới** thay vì xóa trực tiếp trên danh sách gốc để bảo toàn dữ liệu đo ban đầu phục vụ kiểm chứng sau này.

---

## 4.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Ghi sai độ dài chuỗi hoặc cắt lát thừa dấu phân cách | Nhầm chỉ số cuối với số ký tự; quên `s[a:b]` không lấy chỉ số `b` | Dùng `len()` kiểm tra trực tiếp; nhớ `"S01,25.6"[0:3]` trả về `"S01"` |
| Truy cập `fields[2]` gây `IndexError` | Bản ghi thiếu trường nhưng chưa kiểm tra `len(fields) == 3` | Luôn kiểm tra số lượng trường ngay sau `split(",")` |
| Quên `split()` trả về `list` chuỗi | Thực hiện phép tính trực tiếp trên `fields[1]` | Gọi `float(fields[1].strip())` và `int(fields[2].strip())` |
| Dùng `replace()` sai vị trí | Thay dấu phẩy phân cách trường trước khi `split(",")` | Phân biệt dấu phân cách trường và dấu thập phân trong trường đơn |
| Danh sách rỗng gây lỗi | Truy cập `values[0]` hoặc chia cho `len(values)` khi rỗng | Kiểm tra `len(values) > 0` trước khi tính toán |
| Nhầm lẫn `remove()` và `pop()` | Gọi `remove(0)` với ý định xóa phần tử đầu tiên | `remove(x)` xóa theo **giá trị**; `pop(i)` xóa theo **chỉ số** và trả về giá trị |
| Khởi tạo `minimum = 0` | Mọi nhiệt độ đều dương (`> 0`) nên kết quả `minimum` luôn sai là `0` | Luôn khởi tạo `minimum = values[0]` và `maximum = values[0]` (khi không rỗng) |
| Mất đồng bộ ba danh sách song song | Thêm vào 1–2 danh sách trước khi phát hiện trường sau bị lỗi | Kiểm định xong toàn bộ bản ghi rồi mới `append()` đồng thời cả 3 danh sách |
| Coi mã cảm biến lặp là bản ghi lỗi | Không phân biệt khóa nhận diện bản ghi với mã thiết bị | Chỉ phát hiện mã lặp; không tự động xóa dữ liệu đo hợp lệ |

---

## 4.11. Tổng kết kiến thức và Liên kết kế thừa

- **Chuỗi (`str`)** bất biến; bộ thao tác cốt lõi gồm `strip()`, `split()`, `upper()`, `lower()`, `replace()`, chỉ số và cắt lát.
- **Danh sách (`list`)** khả biến; hỗ trợ `append()`, `insert()`, `remove()`, `pop()`, kiểm tra `in`, duyệt thống kê và tìm `min`/`max`.
- **Bảng kế thừa sang các chương tiếp theo:**

| Năng lực ở Chương 4 | Hạn chế | Chương kế thừa |
| :--- | :--- | :--- |
| Xử lý một bản ghi chuỗi | Mã kiểm tra còn lặp lại ở nhiều nơi | **Chương 5** – Hàm (`def`) |
| Lưu dữ liệu trong các danh sách | Dữ liệu chỉ tồn tại trong bộ nhớ chương trình | **Chương 6** – Đọc/ghi `TXT`, `CSV` |
| Tổ chức dữ liệu nhiều trường bằng danh sách song song | Có nguy cơ lệch chỉ số khi mở rộng | **Chương 7** – Tổ chức dữ liệu có cấu trúc (`Dictionary`) |
| Duyệt và thống kê các mẫu | Chưa có công cụ xử lý mảng và bảng chuyên dụng | **Chương 9–11** – `NumPy`, `Pandas` |

---

## 4.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Vì sao chuỗi `"2500"` khác số nguyên `2500`? Hàm `split(",")` trả về kiểu dữ liệu gì?
2. Với `s = "S01"`, giá trị của `s[0]`, `s[-1]` và `s[0:2]` là gì?
3. Điểm khác biệt cơ bản giữa `str` và `list` khi muốn thay đổi một phần tử ở vị trí chỉ số `0` là gì?
4. Phân biệt chức năng của `append()`, `insert()`, `remove()` và `pop()`.
5. Giải thích vì sao khi tìm `minimum` của dãy nhiệt độ dương, không nên khởi tạo `minimum = 0`.
6. Vì sao khi phát hiện mã cảm biến xuất hiện hai lần trong tập bản ghi, ta không tự động xóa bản ghi thứ hai?
7. Vì sao `strip()` cần được gọi cho từng trường sau khi `split(",")`?
8. Kết quả của `"S01,25.6,2500".split(",")` có kiểu dữ liệu gì? Các phần tử bên trong có kiểu gì?
9. Sự khác nhau giữa `remove(2500)` và `pop(2)` là gì?
10. Vì sao phải kiểm tra danh sách không rỗng trước khi tìm `min`/`max` hoặc tính trung bình?

---

## 4.13. Bài tập vận dụng và Thực hành tương ứng

Thực hành trực tiếp Chương 4 được triển khai trong [**Buổi 03 – Cấu trúc lặp và xử lý chuỗi dữ liệu**](../Thuc_Hanh/Buoi_03_Cau_Truc_Lap_Va_Xu_Ly_Chuoi_Du_Lieu.md), gồm các bài tập `BT_TL_3.1` → `BT_TL_3.5` và `BT_VN_3.1` → `BT_VN_3.3`. Các cấu trúc chuỗi và danh sách tiếp tục được tái sử dụng trong [**Buổi 04**](../Thuc_Hanh/Buoi_04_Chuoi_List_Va_Ham_Trong_Python.md) khi sinh viên học cách phân rã chương trình và xây dựng hàm (Chương 5).

---

## 4.14. Tài liệu tham khảo

1. Python Software Foundation, *Text Sequence Type — `str` (`Built-in Types`)*, https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str.
2. Python Software Foundation, *Sequence Types — `list` & Data Structures*, https://docs.python.org/3/tutorial/datastructures.html.
3. Python Software Foundation, *Built-in Types (`list` methods)*, https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range.
4. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), Chapter 8 & 10 (Strings and Lists), O'Reilly Media, 2024.
