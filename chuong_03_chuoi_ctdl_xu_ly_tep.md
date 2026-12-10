# CHƯƠNG 3: CHUỖI, CẤU TRÚC DỮ LIỆU VÀ XỬ LÝ TỆP

**Thời lượng:** 6 giờ Lý thuyết + 6 giờ Thực hành (Tuần 6–8)  
**Mục tiêu chương:** Sau khi hoàn thành chương này, sinh viên có khả năng:
* Xử lý thành thạo chuỗi ký tự (`str`) để bóc tách, làm sạch và định dạng dữ liệu bản tin từ thiết bị đo/cảm biến.
* Lựa chọn và sử dụng đúng các cấu trúc dữ liệu tích hợp (`list`, `tuple`, `dict`, `set`) cùng kỹ thuật *list comprehension*.
* Đọc, ghi và lưu trữ dữ liệu đo đạc dưới các định dạng tệp phổ biến (`.txt`, `.csv`, `.json`) kết hợp `with open()` và `pathlib`.

---

## 3.1. Xử lý chuỗi ký tự (`str`)

Trong kỹ thuật đo lường và tự động hóa, dữ liệu gửi về từ vi điều khiển (UART/MQTT) hoặc lưu trong tệp log thường ở dạng chuỗi ký tự, ví dụ: `"  $TEMP,CH1,28.45,OK*  \n"`.

### 3.1.1. Chỉ số (Indexing) và cắt lát (Slicing)
Chuỗi là dãy ký tự **bất biến (immutable)** — không thể sửa trực tiếp từng ký tự mà sẽ tạo chuỗi mới.
* Chỉ số dương bắt đầu từ `0` (trái sang phải); chỉ số âm bắt đầu từ `-1` (phải sang trái).
* Cắt lát `s[start:stop:step]` lấy từ `start` đến `stop - 1` với bước nhảy `step`.

```python
ma_linh_kien = "RES-0402-10K"
print(ma_linh_kien[0:3])    # "RES"
print(ma_linh_kien[-3:])    # "10K"
print(ma_linh_kien[::-1])   # Đảo ngược chuỗi
```

### 3.1.2. Các phương thức xử lý chuỗi thông dụng

| Nhóm | Phương thức | Công dụng & Ví dụ |
| :--- | :--- | :--- |
| **Chữ hoa/thường** | `upper()`, `lower()`, `title()` | `"ok".upper()` → `"OK"` |
| **Xóa khoảng trắng** | `strip()`, `lstrip()`, `rstrip()` | `"  24.5\n".strip()` → `"24.5"` |
| **Kiểm tra đầu/cuối** | `startswith()`, `endswith()` | `fname.endswith(".csv")` → `True` |
| **Tìm kiếm & đếm** | `find()`, `count()`, `replace()` | `"V=12V".replace("V", "")` → `"=12"` |
| **Căn lề báo cáo** | `ljust(w)`, `rjust(w)`, `center(w)` | `"U (V)".center(12, "-")` → `"---U (V)----"` |
| **Tách & nối chuỗi** | `split(sep)`, `sep.join(list_str)` | `"10,20,30".split(",")` → `['10', '20', '30']` |

**Ví dụ tách bản tin cảm biến:**
```python
ban_tin = "  $DATA,2026-05-01 08:00:01,CH1,221.4,4.82,OK  \n"
sach = ban_tin.strip()

if sach.startswith("$DATA"):
    truong = sach.split(",")
    thoi_gian = truong[1]
    kenh = truong[2]
    dien_ap = float(truong[3])
    dong_dien = float(truong[4])
    trang_thai = truong[5]
    print(f"[{thoi_gian}] {kenh}: U={dien_ap}V, I={dong_dien}A ({trang_thai})")
```

---

## 3.2. Các cấu trúc dữ liệu tích hợp

### 3.2.1. Danh sách (`list`)
`list` là cấu trúc lưu trữ dãy phần tử **có thứ tự** và **có thể thay đổi (mutable)**, bao trong cặp ngoặc vuông `[...]`.

```python
mau_u = [219.5, 220.1, 221.4, 218.9]

mau_u.append(222.0)         # Thêm vào cuối
mau_u.insert(0, 219.0)      # Chèn vào vị trí 0
mau_u.remove(218.9)         # Xóa phần tử có giá trị 218.9 đầu tiên
cuoi = mau_u.pop()          # Lấy và xóa phần tử cuối
mau_u.sort()                # Sắp xếp tăng dần tại chỗ
mau_u.reverse()             # Đảo ngược thứ tự tại chỗ

# Cắt lát và duyệt kèm chỉ số
print("3 mẫu đầu:", mau_u[:3])
for i, val in enumerate(mau_u):
    print(f"Mẫu {i}: {val} V")
```

* **List comprehension** giúp tạo danh sách mới ngắn gọn, tốc độ nhanh hơn vòng `for` truyền thống:
  ```python
  # Chuyển danh sách giá trị ADC (12-bit, Vref = 3.3V) sang điện áp và chỉ giữ mẫu > 1.0V
  adc_list = [500, 1500, 2048, 3500, 4095]
  volt_list = [round(d * 3.3 / 4095, 3) for d in adc_list]
  volt_cao = [v for v in volt_list if v > 1.0]
  ```
* **List đa chiều (ma trận bảng dữ liệu):**
  ```python
  bang_do = [
      ["CH1", 220.5, 4.2],
      ["CH2", 219.8, 3.9],
  ]
  print(bang_do[0][1])  # 220.5
  ```

### 3.2.2. Bộ giá trị (`tuple`), Từ điển (`dict`) và Tập hợp (`set`)

| Cấu trúc | Ký hiệu | Đặc tính chính | Ứng dụng kỹ thuật tiêu biểu |
| :--- | :---: | :--- | :--- |
| **`tuple`** | `(x, y)` | Có thứ tự, **bất biến** (nhanh, an toàn) | Tọa độ điểm `(x, y)`, kích thước ảnh `(H, W)`, hằng số chuẩn |
| **`dict`** | `{k: v}` | Cặp **khóa – giá trị** (truy xuất cực nhanh $O(1)$) | Cấu hình thiết bị, bản ghi đo (`{"U": 220, "I": 4.5}`), dữ liệu JSON |
| **`set`** | `{a, b}` | **Không trùng lặp**, không có thứ tự | Lọc danh sách mã cảm biến duy nhất, phép giao/hợp tập lỗi |

```python
# Ví dụ Dictionary lưu thông số một thiết bị đo
thiet_bi = {
    "ma_tb": "PM-300",
    "u_dinh_muc": 220.0,
    "i_max": 16.0,
    "trang_thai": "ACTIVE"
}
print(thiet_bi["ma_tb"])
print(thiet_bi.get("tan_so", 50.0))  # Trả về mặc định 50.0 nếu khóa chưa tồn tại

for khoa, gia_tri in thiet_bi.items():
    print(f"  {khoa}: {gia_tri}")

# Ví dụ Set lọc danh sách kênh cảm biến duy nhất
kenh_log = ["CH1", "CH2", "CH1", "CH3", "CH2"]
kenh_duy_nhat = sorted(set(kenh_log))  # ['CH1', 'CH2', 'CH3']
```

---

## 3.3. Xử lý tệp (File I/O) phục vụ lưu trữ dữ liệu đo đạc

### 3.3.1. Vì sao cần lưu trữ tệp và các định dạng phổ biến?
Dữ liệu trong RAM bị mất khi chương trình kết thúc. Trong kỹ thuật, tệp được dùng để ghi nhật ký (logging) quá trình đo đạc dài hạn, trao đổi dữ liệu giữa các phần mềm (Python, Excel, MATLAB) và lưu tệp cấu hình hệ thống.

| Định dạng | Đặc điểm | Thư viện chuẩn Python |
| :--- | :--- | :--- |
| **`.txt` / `.log`** | Văn bản thuần, ghi nhanh từng dòng nhật ký thiết bị | Hàm tích hợp `open()` |
| **`.csv`** | Dữ liệu dạng bảng phân cách bằng dấu phẩy; mở trực tiếp bằng Excel | Module `csv` |
| **`.json`** | Dữ liệu có cấu trúc lồng nhau (dict/list); chuẩn cho cấu hình & API IoT | Module `json` |

### 3.3.2. Đọc và ghi tệp văn bản với `with open()`
Luôn dùng câu lệnh `with open(...)` (*context manager*) để Python **tự động đóng tệp** ngay cả khi có ngoại lệ xảy ra, và chỉ định `encoding="utf-8"` để hỗ trợ đầy đủ tiếng Việt.

* Các chế độ mở tệp chính: `"r"` (đọc), `"w"` (ghi mới/ghi đè), `"a"` (ghi nối tiếp vào cuối tệp).

```python
# Ghi nhật ký đo ra tệp văn bản
with open("nhat_ky.txt", "w", encoding="utf-8") as f:
    f.write("2026-05-01 08:00:00 | U=220.4V | I=4.12A\n")
    f.write("2026-05-01 08:00:05 | U=221.1V | I=4.15A\n")

# Đọc từng dòng từ tệp văn bản
with open("nhat_ky.txt", "r", encoding="utf-8") as f:
    for so_dong, dong in enumerate(f, start=1):
        print(f"Dòng {so_dong}: {dong.strip()}")
```

### 3.3.3. Đọc và ghi tệp CSV (`csv.DictReader` & `csv.DictWriter`)
Trên Windows, luôn truyền `newline=""` khi mở tệp CSV để tránh xuất hiện dòng trống xen kẽ.

```python
import csv

# Ghi bảng kết quả đo ra CSV
du_lieu_do = [
    {"thoi_gian": "08:00:00", "u_v": 220.4, "i_a": 4.10, "p_w": 903.64},
    {"thoi_gian": "08:00:01", "u_v": 221.0, "i_a": 4.15, "p_w": 917.15},
]

with open("ket_qua_do.csv", "w", encoding="utf-8", newline="") as f:
    cot = ["thoi_gian", "u_v", "i_a", "p_w"]
    writer = csv.DictWriter(f, fieldnames=cot)
    writer.writeheader()
    writer.writerows(du_lieu_do)

# Đọc tệp CSV thành từng dictionary
with open("ket_qua_do.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        u = float(row["u_v"])
        i = float(row["i_a"])
        print(row["thoi_gian"], u, i)
```

### 3.3.4. Đọc và ghi tệp JSON (`json`)
JSON rất thích hợp để lưu cấu hình bộ điều khiển, thông số hiệu chuẩn cảm biến hoặc bản tổng kết đo đạc.

```python
import json

cau_hinh = {
    "tram_do": "Tram_Bien_Ap_01",
    "chu_ky_lay_mau_s": 0.5,
    "nguong_canh_bao": {"u_min": 198.0, "u_max": 242.0, "i_max": 20.0},
    "kenh_kich_hoat": ["CH1", "CH2", "CH3"]
}

with open("cau_hinh.json", "w", encoding="utf-8") as f:
    json.dump(cau_hinh, f, ensure_ascii=False, indent=2)

with open("cau_hinh.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)
print("Trạm đo:", cfg["tram_do"], "| U_max:", cfg["nguong_canh_bao"]["u_max"])
```

---

## 3.4. Quản lý đường dẫn và duyệt tệp tự động với `pathlib`

Module chuẩn `pathlib` (từ Python 3.4+) cho phép thao tác đường dẫn độc lập hệ điều hành (Windows/Linux) gọn hơn hẳn `os.path`:

```python
from pathlib import Path

thu_muc_data = Path("data")
print("Tồn tại?", thu_muc_data.exists())

# Liệt kê toàn bộ tệp .csv trong thư mục data/
for tep_csv in sorted(thu_muc_data.glob("*.csv")):
    print("Tìm thấy:", tep_csv.name, "| Kích thước:", tep_csv.stat().st_size, "bytes")
```

---

## 3.5. Ví dụ tổng hợp Chương 3

Xem dữ liệu mẫu và chạy hai tệp mã nguồn đi kèm:
* Dữ liệu mẫu: [`data/sensor_log.txt`](./data/sensor_log.txt) và [`data/do_dien_ap.csv`](./data/do_dien_ap.csv)
* [`code/chuong_03/vd01_tach_ban_tin_cam_bien.py`](./code/chuong_03/vd01_tach_ban_tin_cam_bien.py): Đọc `data/sensor_log.txt`, dùng chuỗi + `dict` + `try/except` lọc bản tin hợp lệ và thống kê theo từng kênh cảm biến.
* [`code/chuong_03/vd02_xu_ly_log_csv_json.py`](./code/chuong_03/vd02_xu_ly_log_csv_json.py): Đọc `data/do_dien_ap.csv`, tính công suất, phát hiện quá dòng/quá áp, xuất kết quả sạch sang CSV mới và báo cáo tổng hợp sang JSON.

---

## Tóm tắt Chương 3
* Chuỗi (`str`) bất biến; kết hợp `strip()`, `startswith()`, `split()` giúp bóc tách nhanh dữ liệu bản tin đo.
* Dùng `list` cho dãy dữ liệu thay đổi, `tuple` cho dữ liệu cố định, `dict` cho cặp khóa–giá trị và `set` để loại bỏ trùng lặp.
* Luôn mở tệp với `with open(..., encoding="utf-8")`; dùng `csv` cho bảng đo đạc, `json` cho cấu hình/báo cáo và `pathlib` để quản lý đường dẫn.

---

## Câu hỏi ôn tập lý thuyết
1. Phân biệt sự khác nhau giữa `list` và `tuple`. Khi nào nên chọn `dict` thay vì `list` để lưu thông tin nhiều cảm biến?
2. Tại sao câu lệnh `s = "220.5V"; s[0] = "1"` gây ra `TypeError`? Hãy viết cách đúng để thay đổi chuỗi.
3. Giải thích ưu điểm của `with open(...)` so với cách gọi `f = open(...)` rồi `f.close()` thủ công.
4. Khi ghi tệp CSV trên Windows bằng Python, nếu quên tham số `newline=""` sẽ xảy ra hiện tượng gì?

---

## HƯỚNG DẪN THỰC HÀNH — LAB 4 & LAB 5 (6 giờ)

### LAB 4: Xử lý chuỗi bản tin & Cấu trúc dữ liệu (3 giờ)

**Bài 4.1: Bộ giải mã bản tin UART từ cảm biến (60 phút)**
Cho danh sách các dòng bản tin thô thu được từ cổng nối tiếp (chứa khoảng trắng thừa, dòng bình luận bắt đầu bằng `#`, và một số dòng bị lỗi định dạng):
```python
raw_frames = [
    "  $SENS,T01,25.4,60.2,OK  ",
    "# Comment line",
    "$SENS,T02,29.8,55.0,OK",
    "$SENS,T01,ERR,58.1,FAIL",
    "$SENS,T03,31.2,52.5,OK",
    "$SENS,T02,30.5,54.8,OK",
]
```
1. Lọc các dòng bắt đầu bằng `$SENS` và có trạng thái cuối là `OK`.
2. Tách chuỗi thành danh sách các `dict` có cấu trúc `{"id": ..., "temp": float, "humi": float}`.
3. Dùng `set` liệt kê các mã cảm biến duy nhất đã gửi dữ liệu hợp lệ.
4. Dùng `dict` tính nhiệt độ trung bình, lớn nhất, nhỏ nhất cho từng mã cảm biến.

**Bài 4.2: Quản lý kho linh kiện điện tử bằng `dict` và `list` (60 phút)**
Xây dựng chương trình quản lý danh mục linh kiện (mỗi linh kiện là một `dict` gồm: `ma`, `ten`, `loai`, `ton_kho`, `don_gia`):
1. Dùng *list comprehension* lọc tất cả linh kiện sắp hết hàng (`ton_kho < 10`).
2. Tính tổng giá trị tồn kho theo từng nhóm `loai` (`"Dien tro"`, `"Tu dien"`, `"IC"`).
3. Sắp xếp danh sách linh kiện giảm dần theo tổng giá trị tồn kho bằng `sort(key=lambda ...)`.

**Bài 4.3: Lọc tín hiệu bằng bộ lọc trung bình trượt (Moving Average) trên `list` (60 phút)**
Viết hàm `trung_binh_truot(ds_mau, cua_so=3)` nhận vào một `list` các mẫu đo có nhiễu và kích thước cửa sổ $k$, trả về `list` mới mà phần tử thứ $i$ là trung bình của $k$ mẫu gần nhất bằng kỹ thuật slicing `ds_mau[i - k + 1 : i + 1]`. Kiểm thử trên 20 mẫu tín hiệu sin có cộng nhiễu ngẫu nhiên.

---

### LAB 5: Xử lý tệp dữ liệu đo đạc `.txt`, `.csv`, `.json` (3 giờ)

**Bài 5.1: Chuyển đổi tệp log văn bản sang CSV chuẩn (60 phút)**
Sử dụng tệp [`data/sensor_log.txt`](./data/sensor_log.txt):
1. Đọc từng dòng tệp, bỏ qua dòng bình luận (`#`) và dòng lỗi (dùng `try / except ValueError`).
2. Lưu toàn bộ bản ghi hợp lệ sang tệp `sensor_clean.csv` với các cột: `timestamp,channel,voltage_v,current_a,power_w`.
3. Ghi riêng các dòng lỗi vào tệp `sensor_errors.log` kèm số thứ tự dòng gốc.

**Bài 5.2: Phân tích dữ liệu đo điện áp lưới từ CSV và xuất báo cáo JSON (60 phút)**
Sử dụng tệp [`data/do_dien_ap.csv`](./data/do_dien_ap.csv):
1. Đọc toàn bộ dữ liệu bằng `csv.DictReader`.
2. Tính điện áp trung bình, cực đại, cực tiểu, tổng số mẫu vượt ngưỡng an toàn ($U < 209\text{ V}$ hoặc $U > 231\text{ V}$) và tổng điện năng tiêu thụ xấp xỉ $W = \sum P_i \cdot \Delta t$ (Wh, biết $\Delta t = 1\text{ phút}$).
3. Xuất toàn bộ kết quả thống kê ra tệp `bao_cao_dien_ap.json` có định dạng đẹp (`indent=2`, `ensure_ascii=False`).

**Bài 5.3: Tự động gộp nhiều tệp đo bằng `pathlib` (60 phút)**
Tạo thư mục `logs_ngay/` chứa 3 tệp CSV nhỏ (`ngay1.csv`, `ngay2.csv`, `ngay3.csv`) có cùng tiêu đề cột. Viết script dùng `Path("logs_ngay").glob("*.csv")` tự động đọc và gộp toàn bộ dữ liệu vào một tệp duy nhất `tong_hop_3_ngay.csv` (chỉ giữ 1 dòng tiêu đề cột ở đầu tệp), đồng thời in số bản ghi đọc được từ từng tệp.
