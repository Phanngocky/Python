# CHƯƠNG 7: DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU ĐỐI TƯỢNG

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** [`Buổi 06`](../Thuc_Hanh/Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md)  
> **Ngữ cảnh xuyên suốt:** Thay thế các danh sách song song rời rạc bằng `Dictionary`, `List of Dictionaries` và `Nested Dictionary` để lưu trữ, truy xuất theo mã định danh, cập nhật, lọc và thống kê hệ thống nhiều cảm biến (`S01`–`S08`).

---

## 7.1. Giới thiệu chương

Ở các chương trước, khi xử lý dữ liệu nhiều cảm biến với nhiều đại lượng đo (`temperature_c`, `humidity_pct`, `adc_value`), ta phải duy trì nhiều danh sách song song (`sensor_ids`, `temperatures`, `humidities`, `adc_values`). Cách làm này bộc lộ hai hạn chế lớn: người lập trình phải ghi nhớ chỉ số đồng bộ giữa nhiều danh sách, và chỉ cần sắp xếp hoặc xóa nhầm phần tử ở một danh sách là toàn bộ quan hệ dữ liệu của cảm biến bị sai lệch.

Chương 7 giới thiệu kiểu dữ liệu **từ điển (`dict`)** lưu trữ thông tin theo cặp **`khóa : giá trị` (*key : value*)**, phát triển qua ba cấp độ ứng dụng kỹ thuật: `Dictionary` đơn cho một cảm biến, `List of Dictionaries` cho nhiều bản ghi đo và `Nested Dictionary` cho hệ thống nhiều cảm biến phân nhóm theo mã định danh.

---

## 7.2. Mục tiêu học tập

Sau khi hoàn thành Chương 7, sinh viên có khả năng:

1. Giải thích bản chất cặp `key : value` của `dict` và phân biệt tình huống lựa chọn giữa `list`, `dict`, `List of Dictionaries` và `Nested Dictionary`.
2. Khởi tạo, truy xuất, thêm, cập nhật (`update()`) và xóa (`del`, `pop()`) phần tử trong `dict`.
3. Kiểm tra sự tồn tại của khóa bằng toán tử `in` và truy xuất an toàn bằng `get(key, None)` để tránh `KeyError`, đồng thời không thay dữ liệu thiếu bằng `0` một cách tùy tiện.
4. Duyệt `dict` bằng `keys()`, `values()` và `items()`; duyệt cấu trúc hai tầng trong `List of Dictionaries` và `Nested Dictionary`.
5. Kết hợp `Nested Dictionary` với hàm (`def`) để xây dựng chương trình lọc và thống kê hệ thống nhiều cảm biến có xử lý trường hợp rỗng.

---

## 7.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, điều kiện, vòng lặp `for`, chuỗi (`strip`, `split`), danh sách (`list`), đọc tệp TXT/CSV và hàm (`def`, `return`, `None`) (Chương 1 đến Chương 6).
- **Phạm vi và giới hạn kiến thức của Chương 7:**

| Nhóm kiến thức | Nội dung cụ thể | Yêu cầu tại Chương 7 |
| :--- | :--- | :--- |
| **Ôn tập** | `list`, vòng lặp `for`, `def`, `return`, đọc tệp TXT | Truyền `dict` vào hàm và đọc tệp chuyển thành `List of Dictionaries` |
| **Kiến thức chính thức** | `dict`, truy xuất khóa, `in`, `get()`, `update()`, `pop()`, `del`, `keys()`, `values()`, `items()`, `List of Dictionaries`, `Nested Dictionary` | Thiết kế đúng tầng khóa, truy xuất an toàn, lọc và thống kê nhiều cảm biến |
| **Kiến thức chưa học** | `csv.DictReader()`, `dict comprehension`, `set`, `JSON`, `class`/OOP, `NumPy`, `Pandas` | Không đưa vào phần bắt buộc; bài cầu nối cuối buổi dùng `dict` chứa `list` nhiều lần đo để mở đường sang `NumPy` |

---

## 7.4. Ba cấp độ tổ chức dữ liệu cảm biến với `Dictionary`

### 7.4.1. Bước chuyển từ nhiều `List` song song sang `Dictionary` và `Nested Dictionary`

Ở Chương 3 đến Chương 6, dữ liệu nhiều cảm biến được quản lý bằng các danh sách song song (`sensor_ids`, `temperatures`, `adc_values`). Cách làm này vẫn sử dụng cùng các kiểu dữ liệu cơ bản (`str`, `float`, `int`), nhưng buộc người lập trình phải đồng bộ chỉ số vị trí thủ công. Bảng 7.1 làm rõ bước chuyển sang cấu trúc khóa – giá trị của `Dictionary`.

| Tiêu chí so sánh | Nhiều `List` song song (Chương 4–6) | `Dictionary` / `Nested Dictionary` (Chương 7) |
| :--- | :--- | :--- |
| **Cách tổ chức dữ liệu** | Tách mỗi đại lượng sang một `list` riêng theo cùng chỉ số `i` | Gom mọi đại lượng của cùng một cảm biến vào một khối gắn khóa định danh |
| **Cách truy xuất** | Phải biết chỉ số vị trí (`temperatures[1]`) | Truy xuất trực tiếp theo mã và tên trường (`sensors["S02"]["temperature_c"]`) |
| **Rủi ro khi cập nhật / xóa** | Xóa hoặc sắp xếp nhầm một `list` sẽ làm lệch toàn bộ quan hệ dữ liệu | Thêm, sửa hoặc xóa trường của một cảm biến không ảnh hưởng cảm biến khác |
| **Rủi ro lỗi mới** | Lỗi vượt biên chỉ số (`IndexError`) | Lỗi khóa không tồn tại (`KeyError`) → khắc phục bằng `in` và `get(key, None)` |
| **Khi nào sử dụng** | Chuỗi mẫu số cùng loại của một đại lượng đơn | Đối tượng nhiều thuộc tính hoặc hệ thống nhiều cảm biến cần tra cứu theo mã |

```python
# 1. Cách cũ (3 List song song): phải nhớ đúng chỉ số vị trí i = 1 của S02
sensor_ids   = ["S01", "S02", "S03"]
temperatures = [25.6,   27.4,   29.1]
adc_values   = [2500,   3120,   1800]
temp_st02 = temperatures[1]

# 2. Cách mới (Nested Dictionary): tra cứu trực tiếp bằng mã định danh và tên trường
sensors = {
    "S01": {"temperature_c": 25.6, "adc_value": 2500},
    "S02": {"temperature_c": 27.4, "adc_value": 3120},
    "S03": {"temperature_c": 29.1, "adc_value": 1800},
}
temp_st02 = sensors["S02"]["temperature_c"]
```

Như vậy, `Dictionary` không thay thế hoàn toàn `List` mà giải quyết đúng bài toán tổ chức nhiều thuộc tính gắn với từng cảm biến.

### 7.4.2. Ba cấp độ tổ chức dữ liệu bằng `Dictionary`

Hình 7.1 đối chiếu ba cấu trúc dữ liệu nền tảng cùng tiêu chí lựa chọn cho bài toán đo lường:
1. **`Dictionary` đơn:** Lưu nhiều thuộc tính của **một cảm biến** hoặc một bản ghi đo.
2. **`List of Dictionaries`:** Lớp ngoài là `list` lưu tuần tự nhiều bản ghi (phù hợp dữ liệu đọc từng dòng từ tệp CSV), mỗi phần tử là một `dict` có cùng bộ khóa.
3. **`Nested Dictionary`:** Khóa tầng ngoài là **mã định danh cảm biến** (`"S01"`, `"S02"`...), giá trị tương ứng là một `dict` chứa các thông số đo của cảm biến đó.

<p align="center"><img src="assets/ch06/fig06_01_so_sanh_ba_cau_truc_dictionary.png" alt="So sánh Dictionary đơn, List of Dictionaries và Nested Dictionary trong dữ liệu cảm biến" width="780"/></p>
<p align="center"><em>Hình 7.1: Ba cấp độ tổ chức dữ liệu đo bằng <code>dict</code> và tiêu chí lựa chọn cấu trúc phù hợp với bài toán kỹ thuật.</em></p>

---

## 7.5. Các thao tác cốt lõi trên `Dictionary`

| Thao tác | Cú pháp | Lưu ý kỹ thuật |
| :--- | :--- | :--- |
| Khởi tạo | `sensor = {"sensor_id": "S01", "temperature_c": 25.6}` | Mỗi khóa trong cùng một `dict` phải là duy nhất |
| Truy xuất trực tiếp | `sensor["temperature_c"]` | Phát sinh `KeyError` nếu khóa không tồn tại |
| Kiểm tra khóa | `"light_lux" in sensor` | Toán tử `in` kiểm tra **khóa**; muốn kiểm tra giá trị dùng `in sensor.values()` |
| Truy xuất an toàn | `sensor.get("light_lux", None)` | Không gây `KeyError`; ưu tiên mặc định `None` thay vì `0` cho dữ liệu đo thiếu |
| Thêm / Cập nhật | `sensor["light_lux"] = 450.0` hoặc `sensor.update({...})` | Khóa chưa có → thêm mới; khóa đã có → cập nhật giá trị |
| Xóa phần tử | `del sensor["humidity_pct"]` hoặc `sensor.pop("humidity_pct", None)` | `pop()` trả về giá trị đã xóa; thêm mặc định `None` tránh `KeyError` |
| Duyệt `dict` | `for k, v in sensor.items():` | Dùng `keys()` (khóa), `values()` (giá trị), `items()` (cặp khóa – giá trị) |

#### Ví dụ 7.1: Thêm trường dẫn xuất `voltage_v`, cập nhật và xóa trường

```python
sensor = {
    "sensor_id": "S02",
    "temperature_c": 27.4,
    "humidity_pct": 68.5,
    "adc_value": 3120,
}
sensor["temperature_c"] = 28.0
sensor["light_lux"] = 520.0
sensor["voltage_v"] = sensor["adc_value"] / 4095 * 3.3

if "light_lux" in sensor:
    print("Ánh sáng:", sensor["light_lux"], "lux")

removed = sensor.pop("humidity_pct", None)
print("Đã xóa độ ẩm:", removed)
```

Lưu ý kỹ thuật: trường `voltage_v` là **dữ liệu dẫn xuất** tính từ `adc_value` ($V = \text{ADC}/4095 \times 3.3$). Mỗi khi `adc_value` được cập nhật, `voltage_v` phải được tính lại tương ứng.

---

## 7.6. `Nested Dictionary` và truy xuất an toàn hai cấp khóa

Trong `Nested Dictionary`, thao tác `sensors["S02"]["temperature_c"]` thực hiện hai bước liên tiếp: lấy `dict` của cảm biến `"S02"` ở tầng ngoài, sau đó truy xuất khóa `"temperature_c"` ở tầng trong. Hình 7.2 minh họa cây cấu trúc hai tầng và hai lỗi phổ biến cần tránh khi truy xuất.

<p align="center"><img src="assets/ch06/fig06_02_cau_truc_nested_dict_va_truy_xuat_an_toan.png" alt="Cấu trúc cây 2 tầng của Nested Dictionary và quy tắc truy xuất an toàn tránh KeyError" width="780"/></p>
<p align="center"><em>Hình 7.2: Sơ đồ phân tầng <code>Nested Dictionary</code> cho hệ thống nhiều cảm biến và nguyên tắc phân biệt <code>None</code> với giá trị đo bằng <code>0</code>.</em></p>

### Vì sao không thay dữ liệu thiếu bằng `0`?

Trong đo lường kỹ thuật, `light_lux = 0` hay `adc_value = 0` là một **giá trị đo vật lý có thật** (môi trường tối hoàn toàn hoặc mức điện áp `0.000 V`). Nếu dùng `sensor.get("light_lux", 0)` khi cảm biến không có kênh đo ánh sáng, số `0` giả tạo này sẽ làm sai lệch giá trị trung bình và giá trị nhỏ nhất. Vì vậy, ta trả về `None` để tách bạch hoàn toàn trạng thái thiếu dữ liệu.

---

## 7.7. Duyệt hai tầng và kết hợp `Nested Dictionary` với hàm

Khi kết hợp với hàm (`def`) đã học ở Chương 6, mỗi hàm nhận `sensors` qua tham số, kiểm tra `len(sensors) == 0` để tránh chia cho `0` và trả kết quả bằng `return`.

---


### Đặc tính khóa của `Dictionary` và phương thức `setdefault()`

- **Tính duy nhất và khả năng băm (*hashable*):** Mỗi khóa trong `dict` phải là duy nhất và thuộc kiểu bất biến (*hashable*) như `str`, `int`, `tuple` (không thể dùng `list` làm khóa). Vì vậy, mã trạm kiểu chuỗi (`"S01"`–`"S12"`) là lựa chọn rất phù hợp. Từ Python 3.7+, `dict` bảo toàn thứ tự chèn các khóa.
- **Khởi tạo nhóm gọn bằng `setdefault()`:** Khi gom các bản ghi đo theo từng mã trạm, `groups.setdefault(sid, []).append(val)` tự động tạo danh sách rỗng nếu `sid` chưa tồn tại rồi thêm phần tử vào ngay trong một dòng lệnh:

```python
groups = {}
for sid, temp in [("S01", 25.4), ("S02", 26.1), ("S01", 27.0)]:
    groups.setdefault(sid, []).append(temp)
# Kết quả: {'S01': [25.4, 27.0], 'S02': [26.1]}
```

## 7.8. Ví dụ tổng hợp ứng dụng trong kỹ thuật Điện – Điện tử

### Ví dụ 7.2: Thống kê hệ thống 5 cảm biến bằng `Nested Dictionary` và bộ hàm độc lập

```python
sensors = {
    "S01": {"temperature_c": 25.6, "humidity_pct": 65.2, "adc_value": 2500},
    "S02": {"temperature_c": 27.4, "humidity_pct": 68.5, "adc_value": 3120},
    "S03": {"temperature_c": 29.1, "humidity_pct": 70.1, "adc_value": 1800},
    "S04": {"temperature_c": 31.2, "humidity_pct": 72.0, "adc_value": 4095},
    "S05": {"temperature_c": 24.8, "humidity_pct": 63.5, "adc_value": 0},
}


def calculate_average(sensors_dict, field):
    total = 0.0
    count = 0
    for data in sensors_dict.values():
        if field in data:
            total += data[field]
            count += 1
    return None if count == 0 else total / count


def find_warning_sensors(sensors_dict, field, threshold):
    result = []
    for sid, data in sensors_dict.items():
        if field in data and data[field] > threshold:
            result.append(sid)
    return result


def calculate_average_voltage(sensors_dict):
    if len(sensors_dict) == 0:
        return None
    total_v = 0.0
    for data in sensors_dict.values():
        total_v += data["adc_value"] / 4095 * 3.3
    return total_v / len(sensors_dict)


print(f"Nhiệt độ trung bình: {calculate_average(sensors, 'temperature_c'):.2f} °C")
print(f"Độ ẩm trung bình: {calculate_average(sensors, 'humidity_pct'):.2f} %")
print("Cảm biến > 30 °C:", find_warning_sensors(sensors, "temperature_c", 30.0))
print("Cảm biến > 70 % RH:", find_warning_sensors(sensors, "humidity_pct", 70.0))
print(f"Điện áp trung bình: {calculate_average_voltage(sensors):.3f} V")
```

---

## 7.9. Phân tích kết quả và ý nghĩa kỹ thuật

- Với 5 cảm biến `S01` → `S05`: nhiệt độ trung bình là **`27.62 °C`** (`138.1 / 5`), độ ẩm trung bình là **`67.86 %`** (`339.3 / 5`), cảm biến vượt `30 °C` là `['S04']`, cảm biến vượt `70 % RH` là `['S03', 'S04']`.
- Tổng giá trị ADC của 5 cảm biến là `2500 + 3120 + 1800 + 4095 + 0 = 11515` (bao gồm `S05` có `ADC = 0` hợp lệ); điện áp trung bình là `11515 / 5 / 4095 * 3.3 = 1.855897 V`, làm tròn 3 chữ số thập phân là **`1.856 V`**.
- Thiết kế hàm `calculate_average(sensors_dict, field)` tham số hóa tên trường giúp tái sử dụng cùng một hàm cho cả `temperature_c` và `humidity_pct` mà không cần viết lặp mã.

---

## 7.10. Lỗi thường gặp và cách khắc phục

| Lỗi thường gặp | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| Phát sinh `KeyError` | Truy xuất `sensor["light_lux"]` khi khóa chưa tồn tại | Kiểm tra bằng `if key in sensor:` hoặc dùng `sensor.get(key, None)` |
| Đảo ngược cấp khóa trong `Nested Dictionary` | Viết `sensors["temperature_c"]["S04"]` | Luôn viết đúng thứ tự `sensors[ma_cam_bien][ten_truong]` |
| Truy xuất `dict` bằng chỉ số số nguyên `sensor[0]` | Nhầm lẫn cú pháp `list` với `dict` | Truy xuất theo khóa chuỗi (`sensor["sensor_id"]`) |
| Nhầm kiểm tra giá trị bằng toán tử `in` | Viết `25.6 in sensor` (chỉ kiểm tra khóa, trả về `False`) | Dùng `25.6 in sensor.values()` |
| Thay dữ liệu thiếu bằng `0` khi dùng `get()` | Làm sai lệch trung bình và giá trị nhỏ nhất của cảm biến | Dùng `get(key, None)` và kiểm tra `is not None` trước khi tính |
| Không tính lại `voltage_v` sau khi cập nhật `adc_value` | Dữ liệu dẫn xuất bị lệch pha so với `adc_value` mới | Tính trực tiếp từ `adc_value` hoặc cập nhật đồng thời cả hai |

---

## 7.11. Tổng kết kiến thức và Liên kết kế thừa

- `dict` tổ chức dữ liệu theo cặp `key : value`; `List of Dictionaries` tổ chức nhiều bản ghi đồng nhất; `Nested Dictionary` phân nhóm theo mã định danh.
- **Bảng kế thừa sang Chương 7 (`NumPy`):**

| Năng lực đã đạt ở Chương 7 | Hạn chế khi dữ liệu tăng quy mô | Giải pháp ở Chương 7 (`NumPy`) |
| :--- | :--- | :--- |
| Tổ chức nhiều cảm biến bằng `Nested Dictionary` và duyệt tính toán bằng vòng lặp Python thuần | Khi mỗi cảm biến có hàng nghìn đến hàng triệu mẫu số, vòng lặp Python thuần chạy chậm và dài dòng | Chuyển sang mảng số **`NumPy ndarray`**, tính toán **vectơ hóa** toàn mảng và lọc bằng **Boolean Mask** (Buổi 08–09) |

---

## 7.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Nêu hai nhược điểm của việc dùng nhiều danh sách song song so với `Nested Dictionary` khi quản lý 5 cảm biến.
2. Phân biệt `sensor["light_lux"]` và `sensor.get("light_lux", None)` khi khóa `"light_lux"` không tồn tại.
3. Vì sao không nên viết `sensor.get("light_lux", 0)` nếu muốn phân biệt cảm biến không có dữ liệu với cảm biến đo được `0 lux`?
4. Khi nào nên chọn `List of Dictionaries` và khi nào nên chọn `Nested Dictionary`?
5. Trong `measurements = {"S01": [25.2, 25.5, 26.1]}`, kiểu dữ liệu của `measurements` và `measurements["S01"]` lần lượt là gì?
6. Làm thế nào để hàm `calculate_average(sensors, field)` không bị lỗi khi `sensors` rỗng hoặc một cảm biến bị thiếu trường `field`?

---

## 7.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 7 được biên soạn tại [**Buổi 06 – Dictionary và tổ chức dữ liệu nhiều cảm biến**](../Thuc_Hanh/Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md) (`BT_TL_6.1` → `BT_TL_6.5` và `BT_VN_6.1` → `BT_VN_6.3`).
---

## 7.14. Tài liệu tham khảo

1. Python Software Foundation, *Data Structures — Dictionaries (Official Python 3 Tutorial)*, https://docs.python.org/3/tutorial/datastructures.html#dictionaries.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
