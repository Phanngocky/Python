# CHƯƠNG 7: DICTIONARY VÀ TỔ CHỨC DỮ LIỆU NHIỀU ĐỐI TƯỢNG

> **Thời lượng dự kiến:** 1 giờ lên lớp (chốt cốt lõi & thảo luận) / 3 giờ tự học trước ở nhà (Lớp học đảo ngược)  
> **Liên kết thực hành:** [`Buổi 06`](../Thuc_Hanh/Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md)  
> **Ngữ cảnh xuyên suốt:** Tổ chức dữ liệu cấu hình và dữ liệu đo của hệ thống 12 trạm (`S01`–`S12`) bằng `Dictionary`, `List of Dictionaries` và `Nested Dictionary` (các ví dụ 3–5 cảm biến chỉ dùng để minh họa thu nhỏ); thực hiện tra cứu theo mã trạm, cập nhật trạng thái, nhóm bản ghi và thống kê dữ liệu cảm biến (`Station_ID`, `Pump_ID`, `Temperature_C`, `SoilMoisture_pct`, `Pump_Command`, `Pump_Voltage_V`, `Pump_Current_A`).

---

## 7.1. Giới thiệu chương

Ở các chương trước, khi xử lý dữ liệu nhiều cảm biến với nhiều đại lượng đo (`temperature_c`, `humidity_pct`, `adc_value`), ta phải duy trì nhiều danh sách song song (`sensor_ids`, `temperatures`, `humidities`, `adc_values`). Cách làm này bộc lộ hai hạn chế lớn: người lập trình phải ghi nhớ chỉ số đồng bộ giữa nhiều danh sách, và chỉ cần sắp xếp hoặc xóa nhầm phần tử ở một danh sách là toàn bộ quan hệ dữ liệu của cảm biến bị sai lệch.

Chương 7 giới thiệu kiểu dữ liệu **từ điển (`dict`)** lưu trữ thông tin theo cặp **`khóa : giá trị` (*key : value*)**, phát triển qua ba cấp độ ứng dụng kỹ thuật: `Dictionary` đơn cho một cảm biến/trạm đo, `List of Dictionaries` cho nhiều bản ghi đo và `Nested Dictionary` cho hệ thống nhiều trạm phân nhóm theo mã định danh. Cần lưu ý rằng `Dictionary` không thay thế `List` trong mọi trường hợp: `Dictionary` phù hợp với tra cứu theo khóa định danh, còn `List` phù hợp với dữ liệu có thứ tự, gồm nhiều bản ghi cần duyệt tuần tự.

---

## 7.2. Mục tiêu học tập

Sau khi hoàn thành Chương 7, sinh viên có khả năng:

1. Giải thích được cấu trúc khóa–giá trị của `Dictionary` và lựa chọn phù hợp giữa `List`, `Dictionary`, `List of Dictionaries` và `Nested Dictionary`.
2. Khởi tạo, truy xuất, thêm, cập nhật (`update()`) và xóa (`del`, `pop()`) phần tử trong `Dictionary`; xử lý an toàn trường hợp khóa không tồn tại.
3. Duyệt `Dictionary` bằng `keys()`, `values()`, `items()` và truy xuất dữ liệu lồng nhau theo đúng thứ tự khóa.
4. Chuyển dữ liệu đọc từ CSV (`csv.DictReader`) thành `List of Dictionaries` hoặc `Nested Dictionary` theo yêu cầu bài toán.
5. Tổ chức dữ liệu cấu hình và nhiều bản ghi đo của 12 trạm trong một cấu trúc `Nested Dictionary`; thực hiện truy xuất, đếm và thống kê theo mã trạm.

---

## 7.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Biến, điều kiện, vòng lặp `for`, chuỗi (`strip`, `split`), danh sách (`list`), hàm (`def`, `return`, `None` — Chương 5) và đọc tệp TXT/CSV (`csv.DictReader` — Chương 6).
- **Phạm vi và giới hạn kiến thức của Chương 7:**

| Nhóm kiến thức | Nội dung | Yêu cầu |
| :--- | :--- | :--- |
| **Ôn tập** | `List`, vòng lặp, điều kiện, hàm (`def`), đọc CSV bằng `csv.DictReader` | Vận dụng |
| **Kiến thức chính thức** | Khởi tạo `Dictionary`, khóa và giá trị, truy xuất, `in`, `get()`, gán khóa, `update()`, `pop()`, `del` | Bắt buộc |
| **Kiến thức chính thức** | `keys()`, `values()`, `items()`, duyệt `Dictionary` | Bắt buộc |
| **Kiến thức chính thức** | `List of Dictionaries`, `Nested Dictionary`, `Dictionary` chứa `List` bản ghi | Bắt buộc |
| **Kiến thức mở rộng** | `setdefault()`, `Dictionary comprehension`, `tuple` làm khóa, đặc tính *hashable* | Đọc thêm hoặc bài mở rộng |
| **Chưa học** | `Set`, `JSON`, `class`/OOP, `NumPy`, `Pandas` | Không sử dụng trong bài bắt buộc |

---

## 7.4. Ba cấp độ tổ chức dữ liệu cảm biến với `Dictionary`

### 7.4.1. Bước chuyển từ nhiều `List` song song sang `Dictionary` và `Nested Dictionary`

Ở Chương 3 đến Chương 6, dữ liệu nhiều cảm biến được quản lý bằng các danh sách song song (`sensor_ids`, `temperatures`, `adc_values`). Cách làm này vẫn sử dụng cùng các kiểu dữ liệu cơ bản (`str`, `float`, `int`), nhưng buộc người lập trình phải đồng bộ chỉ số vị trí thủ công. Bảng 7.1 làm rõ bước chuyển sang cấu trúc khóa – giá trị của `Dictionary`.

| Tiêu chí so sánh | Nhiều `List` song song (Chương 4–6) | `Dictionary` / `Nested Dictionary` (Chương 7) |
| :--- | :--- | :--- |
| **Cách tổ chức dữ liệu** | Tách mỗi đại lượng sang một `list` riêng theo cùng chỉ số `i` | Gom mọi đại lượng của cùng một cảm biến vào một khối gắn khóa định danh |
| **Cách truy xuất** | Phải biết chỉ số vị trí (`temperatures[1]`) | Truy xuất trực tiếp theo mã và tên trường (`sensors["S02"]["temperature_c"]`) |
| **Rủi ro khi cập nhật / xóa** | Xóa hoặc sắp xếp nhầm một `list` sẽ làm lệch toàn bộ quan hệ dữ liệu | Cập nhật một `Dictionary` độc lập của cảm biến không làm thay đổi các `Dictionary` độc lập khác; cần bảo đảm mỗi cảm biến được tổ chức thành một đối tượng dữ liệu riêng |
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

Hình 7.1 đối chiếu ba cấu trúc dữ liệu nền tảng cùng tiêu chí lựa chọn cho bài toán đo lường (minh họa bằng tên trường chuẩn của hệ 12 trạm):

```python
# 1. Dictionary đơn cho một trạm
station = {"Station_ID": "S01", "X_m": 10, "Y_m": 10, "Pump_ID": "P01"}

# 2. List of Dictionaries cho nhiều trạm (phù hợp khi đọc từng dòng từ CSV)
stations_list = [
    {"Station_ID": "S01", "X_m": 10, "Y_m": 10, "Pump_ID": "P01"},
    {"Station_ID": "S02", "X_m": 20, "Y_m": 10, "Pump_ID": "P02"},
]

# 3. Nested Dictionary để tra cứu trực tiếp theo mã trạm
stations = {
    "S01": {"X_m": 10, "Y_m": 10, "Pump_ID": "P01"},
    "S02": {"X_m": 20, "Y_m": 10, "Pump_ID": "P02"},
}
```

| Cấu trúc | Cách truy xuất | Phù hợp |
| :--- | :--- | :--- |
| `Dictionary` đơn | `station["Pump_ID"]` | Một đối tượng |
| `List of Dictionaries` | `stations_list[i]["Pump_ID"]` hoặc duyệt điều kiện | Nhiều bản ghi có thứ tự |
| `Nested Dictionary` | `stations["S01"]["Pump_ID"]` | Tra cứu trực tiếp theo mã trạm |

<p align="center"><img src="assets/fig06_01_so_sanh_ba_cau_truc_dictionary.png" alt="So sánh Dictionary đơn, List of Dictionaries và Nested Dictionary trong dữ liệu cảm biến" width="780"/></p>
<p align="center"><em>Hình 7.1: Ba cấp độ tổ chức dữ liệu đo bằng <code>dict</code> và tiêu chí lựa chọn cấu trúc phù hợp với bài toán kỹ thuật.</em></p>

Từ Hình 7.1, ba cấp độ tổ chức dữ liệu bằng `Dictionary` được phân biệt theo mục đích sử dụng:
1. **`Dictionary` đơn:** Lưu tập cặp khóa–giá trị của một đối tượng duy nhất (ví dụ một trạm hoặc một bản ghi).
2. **`List of Dictionaries`:** Lưu nhiều bản ghi theo thứ tự thời gian hoặc nhật ký đo, phù hợp khi duyệt tuần tự và lọc điều kiện.
3. **`Nested Dictionary`:** Dùng mã định danh (như `Station_ID`) làm khóa ngoài để tra cứu trực tiếp thông tin hoặc chuỗi bản ghi của từng trạm.

---

## 7.5. Các thao tác cốt lõi trên `Dictionary`

| Thao tác | Cú pháp | Lưu ý kỹ thuật |
| :--- | :--- | :--- |
| Khởi tạo rỗng & gán dần | `station = {}; station["Station_ID"] = "S01"` | Dùng khi nạp dữ liệu từng bước trong vòng lặp |
| Khởi tạo có sẵn | `sensor = {"sensor_id": "S01", "temperature_c": 25.6}` | Mỗi khóa trong cùng một `dict` phải là duy nhất |
| Truy xuất trực tiếp | `sensor["temperature_c"]` | Dùng khi khóa bắt buộc phải tồn tại; phát sinh `KeyError` nếu thiếu |
| Kiểm tra khóa | `"light_lux" in sensor` | Toán tử `in` kiểm tra **khóa**; muốn kiểm tra giá trị dùng `in sensor.values()` |
| Truy xuất an toàn | `sensor.get("light_lux", None)` | Chọn mặc định theo ý nghĩa dữ liệu (`None` cho số đo thiếu; `0` chỉ khi là giá trị khởi tạo bộ đếm hợp lý) |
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

Lưu ý kỹ thuật:
- Toán tử `in` chỉ kiểm tra **khóa** (`"temperature_c" in sensor` → `True`, `28.0 in sensor` → `False`); muốn kiểm tra giá trị phải dùng `28.0 in sensor.values()`.
- Trường `voltage_v` là **dữ liệu dẫn xuất** tính từ `adc_value` ($V = \text{ADC}/4095 \times 3.3$). Khi có thể, nên tính giá trị dẫn xuất tại thời điểm cần sử dụng hoặc cập nhật đồng thời các trường liên quan để tránh mất nhất quán.

---

## 7.6. `Nested Dictionary` và truy xuất an toàn hai cấp khóa

Trong `Nested Dictionary`, thao tác `stations["S01"]["Temperature_C"]` thực hiện hai bước liên tiếp: kiểm tra và lấy `dict` của trạm ở tầng ngoài, sau đó truy xuất khóa ở tầng trong. Hình 7.2 minh họa cây cấu trúc hai tầng và hai lỗi phổ biến cần tránh khi truy xuất.

```python
stations = {
    "S01": {"Temperature_C": 27.5, "Pump_ID": "P01"},
}
sid = "S01"
if sid in stations:
    temperature = stations[sid].get("Temperature_C", None)
    print(temperature)
else:
    print("Không tìm thấy mã trạm")
```

<p align="center"><img src="assets/fig06_02_cau_truc_nested_dict_va_truy_xuat_an_toan.png" alt="Cấu trúc cây 2 tầng của Nested Dictionary và quy tắc truy xuất an toàn tránh KeyError" width="780"/></p>
<p align="center"><em>Hình 7.2: Sơ đồ phân tầng <code>Nested Dictionary</code> cho hệ thống nhiều cảm biến và nguyên tắc phân biệt <code>None</code> với giá trị đo bằng <code>0</code>.</em></p>

Từ Hình 7.2, cấu trúc và quy tắc truy xuất `Nested Dictionary` gồm ba điểm cốt lõi:
1. **Phân tầng khóa hai cấp:** Tầng ngoài ánh xạ từ mã trạm (`"S01"`) tới từ điển con; tầng trong ánh xạ tới từng thuộc tính (`"Temperature_C"`, `"Pump_ID"`).
2. **Truy xuất an toàn hai bước:** Kiểm tra khóa ngoài tồn tại (`if sid in stations:`) trước khi dùng `.get(..., None)` ở tầng trong để tránh lỗi `KeyError`.
3. **Tách bạch `None` và `0`:** Dùng `None` biểu diễn dữ liệu thiếu để không làm sai lệch thống kê khi cảm biến thực sự đo được giá trị `0`.

### Vì sao không thay dữ liệu thiếu bằng `0`?

Trong đo lường kỹ thuật, `light_lux = 0` hay `adc_value = 0` là một **giá trị đo vật lý có thật** (môi trường tối hoàn toàn hoặc mức điện áp `0.000 V`). Nếu dùng `sensor.get("light_lux", 0)` khi cảm biến không có kênh đo ánh sáng, số `0` giả tạo này sẽ làm sai lệch giá trị trung bình và giá trị nhỏ nhất. Vì vậy, ta trả về `None` để tách bạch hoàn toàn trạng thái thiếu dữ liệu.

---

## 7.7. Duyệt hai tầng và kết hợp `Nested Dictionary` với hàm

Khi kết hợp với hàm (`def`) đã học ở Chương 5, mỗi hàm nhận `Dictionary` qua tham số, duyệt qua các khóa/giá trị, kiểm tra khóa cần tính và kiểm tra biến đếm `count == 0` sau khi duyệt (không chỉ kiểm tra `len(stations) == 0`, vì một `dict` có trạm nhưng thiếu trường cần tính vẫn có thể cho `count == 0`) trước khi chia trung bình.

#### Ví dụ 7.2: Duyệt `Nested Dictionary` hai tầng và hàm tính trung bình an toàn

```python
stations = {
    "S01": {"Temperature_C": 27.5, "SoilMoisture_pct": 35.0},
    "S02": {"Temperature_C": 29.0, "SoilMoisture_pct": 42.0},
}

# Duyệt hai tầng theo mã trạm
for sid, data in stations.items():
    print(sid, data["Temperature_C"], data["SoilMoisture_pct"])


def calculate_average_temperature(stations_dict):
    total = 0.0
    count = 0
    for sid, data in stations_dict.items():
        if "Temperature_C" in data and data["Temperature_C"] is not None:
            total += data["Temperature_C"]
            count += 1
    if count == 0:
        return None
    return total / count
```

> **Kiến thức mở rộng *(Đọc thêm — không bắt buộc trong phần cơ bản)*:**
> - **Tính duy nhất và khả năng băm (*hashable*):** Mỗi khóa trong `dict` phải duy nhất và bất biến (*hashable*: `str`, `int`, `tuple` chứa phần tử bất biến; không dùng `list` làm khóa). Từ Python 3.7+, `dict` bảo toàn thứ tự chèn.
> - **Khởi tạo nhóm với `if sid not in groups:` và `setdefault()`:** Cách chuẩn dễ hiểu là kiểm tra `if sid not in groups: groups[sid] = []` rồi `groups[sid].append(temp)`. Cách viết rút gọn tương đương là `groups.setdefault(sid, []).append(temp)`.
> - **Dictionary comprehension:** Cú pháp rút gọn `{k: v for ...}` là kiến thức mở rộng/khuyến khích; bài bắt buộc dùng vòng lặp `for` thông thường.

## 7.8. Ví dụ tổng hợp

### Ví dụ 7.3: Thống kê 5 cảm biến (minh họa thu nhỏ) và mô hình `stations_db` 12 trạm

Trước hết xét ví dụ thu nhỏ 5 cảm biến có xử lý an toàn khóa thiếu và `None`:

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
        val = data.get(field, None)
        if val is not None:
            total += val
            count += 1
    return None if count == 0 else total / count


def find_warning_sensors(sensors_dict, field, threshold):
    result = []
    for sid, data in sensors_dict.items():
        val = data.get(field, None)
        if val is not None and val > threshold:
            result.append(sid)
    return result


def calculate_average_voltage(sensors_dict):
    total_v = 0.0
    count = 0
    for data in sensors_dict.values():
        adc = data.get("adc_value", None)
        if adc is not None:
            total_v += adc / 4095 * 3.3
            count += 1
    return None if count == 0 else total_v / count


print(f"Nhiệt độ trung bình: {calculate_average(sensors, 'temperature_c'):.2f} °C")
print(f"Độ ẩm trung bình: {calculate_average(sensors, 'humidity_pct'):.2f} %")
print("Cảm biến > 30 °C:", find_warning_sensors(sensors, "temperature_c", 30.0))
print("Cảm biến > 70 % RH:", find_warning_sensors(sensors, "humidity_pct", 70.0))
print(f"Điện áp trung bình: {calculate_average_voltage(sensors):.3f} V")
```

Khi mở rộng sang hệ thống **12 trạm và 288 bản ghi đo** (Buổi 06), mỗi trạm vừa có thông tin cấu hình tĩnh vừa có danh sách nhiều bản ghi đo theo thời gian trong khóa `"records"`:

```python
stations_db = {
    "S01": {
        "Pump_ID": "P01",
        "X_m": 10,
        "Y_m": 10,
        "records": [
            {"Temperature_C": 27.1, "SoilMoisture_pct": 35.0, "Pump_Command": "ON"},
            {"Temperature_C": 27.3, "SoilMoisture_pct": 36.0, "Pump_Command": "ON"},
        ],
    }
}
```

| Cấu trúc | Ý nghĩa |
| :--- | :--- |
| `sensors["S01"]["Temperature_C"]` | Lưu thuộc tính hiện tại hoặc thông tin tổng hợp của một cảm biến/trạm |
| `stations_db["S01"]["records"]` | Lưu danh sách (`list`) nhiều bản ghi đo theo thời gian của trạm `"S01"` |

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
| `TypeError: unhashable type: 'list'` | Dùng `list` làm khóa `Dictionary` | Sử dụng khóa bất biến như `str` hoặc `int` |
| `KeyError` ở tầng trong | Khóa trạm tồn tại nhưng trường bên trong không tồn tại | Kiểm tra khóa tầng ngoài và dùng `.get()` ở tầng trong |
| Sai lệch thống kê do `get(key, 0)` | Dùng `0` thay thế dữ liệu thiếu làm nhầm với giá trị đo bằng `0` | Dùng `get(key, None)` và bỏ qua `None` khi tính thống kê |

---

## 7.11. Tổng kết kiến thức và Liên kết kế thừa

- `dict` tổ chức dữ liệu theo cặp `key : value`; `List of Dictionaries` tổ chức nhiều bản ghi đồng nhất; `Nested Dictionary` phân nhóm theo mã định danh.
- **Bảng kế thừa sang Chương 8, Chương 9 (`NumPy`) và Chương 11 (`Pandas`):**

| Năng lực Chương 7 | Hạn chế khi dữ liệu tăng quy mô | Kiến thức tiếp theo |
| :--- | :--- | :--- |
| Tổ chức dữ liệu theo mã trạm bằng `Dictionary` | Vẫn phải duyệt bằng vòng lặp Python | **Chương 8:** lọc, tìm kiếm, thống kê và sắp xếp bằng Python thuần |
| Lưu chuỗi nhiều bản ghi bằng `List` | Các phép toán số học còn thực hiện tuần tự | **Chương 9 (`NumPy`):** trích xuất các trường số thành mảng số, tính toán vectơ hóa |
| Quản lý dữ liệu có cấu trúc nhiều trường | Chưa có công cụ bảng dữ liệu chuyên dụng | **Chương 11 (`Pandas`):** `DataFrame`, `groupby` và tổng hợp bảng |

---

## 7.12. Câu hỏi ôn tập (Tự kiểm tra trước giờ lên lớp)

1. Nêu hai nhược điểm của việc dùng nhiều danh sách song song so với `Nested Dictionary` khi quản lý nhiều trạm/cảm biến.
2. Phân biệt `sensor["light_lux"]` và `sensor.get("light_lux", None)` khi khóa `"light_lux"` không tồn tại.
3. Vì sao không nên viết `sensor.get("light_lux", 0)` nếu muốn phân biệt cảm biến không có dữ liệu với cảm biến đo được `0 lux`?
4. Khi nào nên chọn `List of Dictionaries` thay vì `Nested Dictionary`?
5. Trong `stations_db["S01"]["records"]`, kiểu dữ liệu của từng cấp là gì?
6. Nếu `Station_ID` không tồn tại thì cần kiểm tra như thế nào trước khi truy xuất; và vì sao dữ liệu cấu hình trạm với dữ liệu đo theo thời gian nên tổ chức ở hai tầng khác nhau?
7. Làm thế nào để hàm `calculate_average(sensors, field)` không bị lỗi khi `sensors` rỗng, thiếu trường `field` hoặc có giá trị `None`?

---

## 7.13. Bài tập vận dụng và Thực hành tương ứng

Hệ thống bài thực hành gắn trực tiếp với Chương 7 được biên soạn tại [**Buổi 06 – Dictionary và tổ chức dữ liệu nhiều cảm biến**](../Thuc_Hanh/Buoi_06_Dictionary_Va_To_Chuc_Du_Lieu_Cam_Bien.md) (`BT_TL_6.1` → `BT_TL_6.5` và `BT_VN_6.1` → `BT_VN_6.3`).
---

## 7.14. Tài liệu tham khảo

1. Python Software Foundation, *Data Structures — Dictionaries (Official Python 3 Tutorial)*, https://docs.python.org/3/tutorial/datastructures.html#dictionaries.
2. Allen B. Downey, *Think Python: How to Think Like a Computer Scientist* (3rd Edition), O'Reilly Media, 2024.
