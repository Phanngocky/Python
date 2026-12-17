# CHƯƠNG 8: LỌC, TÌM KIẾM, THỐNG KÊ VÀ SẮP XẾP DỮ LIỆU BẰNG PYTHON THUẦN

> **Phần II:** Tổ chức và xử lý dữ liệu bằng Python  
> **Liên kết thực hành:** Buổi 07 ([`Buoi_07`](../Thuc_Hanh/Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md))  
> **Ngữ cảnh xuyên suốt:** Kết hợp `List`, `Dictionary`, hàm và tệp `CSV` bằng Python thuần để lọc, tìm cực trị, sắp xếp giữ nguyên quan hệ giữa các trường dữ liệu đo của 12 trạm, đồng thời giải bài toán **tuyến cáp ngang tối ưu** ($L(a) = \sum_{i=1}^{n} |y_i - a|$) làm mốc đối chiếu trước khi chuyển sang `NumPy` (Chương 9) và `Pandas` (Chương 11).

---

## 8.1. Giới thiệu chương

Trước khi sử dụng các thư viện chuyên dụng như `NumPy` và `Pandas`, người lập trình cần hiểu tường minh **bản chất bên trong** của các phép toán lọc, tìm kiếm, sắp xếp và tổng hợp theo nhóm. Khi tự cài đặt toàn bộ quy trình này bằng Python thuần (`list` các `dict` + hàm tự định nghĩa), sinh viên vừa củng cố toàn bộ kiến thức Chương 1–7, vừa trực tiếp cảm nhận giới hạn về độ dài mã nguồn và tốc độ thực thi của Python thuần — từ đó hiểu rõ lý do phải dùng `NumPy` và `Pandas` ở Phần III và Phần IV.

---

## 8.2. Mục tiêu học tập

**Năng lực cốt lõi:**
Sau khi hoàn thành Chương 8, sinh viên có khả năng:
1. Tổ chức dữ liệu đo đọc từ `CSV` thành `List of Dictionaries` (mỗi phần tử trong `records` là một `dict` đại diện cho một lần đo tại một trạm và thời điểm) và duy trì liên kết chặt giữa `Sample_ID`, `Timestamp`, `Station_ID`, `Temperature_C`, `SoilMoisture_pct`, `Pump_Command`, `Pump_Voltage_V`, `Pump_Current_A`.
2. Lọc dữ liệu theo một hoặc nhiều điều kiện bằng vòng lặp và list comprehension.
3. Tìm giá trị cực trị (`min()`, `max()`) và xác định bản ghi tương ứng (có lưu ý trường hợp đồng hạng).
4. Sử dụng `sorted(..., key=lambda r: r[...], reverse=...)` để sắp xếp bản ghi mà **không làm lệch quan hệ giữa các trường**.
5. Tổng hợp dữ liệu theo nhóm (`Station_ID`) bằng `Dictionary` tích lũy.
6. Kiểm tra dữ liệu rỗng, thiếu trường, lỗi chuyển kiểu và trường hợp không có mẫu thỏa điều kiện (`0` mẫu `ON`).

**Năng lực vận dụng mở rộng:**
- Mô hình hóa và giải bài toán tối ưu vị trí tuyến cáp ngang theo tổng chiều dài nhánh cáp vuông góc $L(a) = \sum_{i=1}^{n} |y_i - a|$ (nghiệm là trung vị tọa độ $y_i$).

---

## 8.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Vòng lặp, `List`, hàm `def`, đọc/ghi `CSV` (`csv.DictReader`), `Dictionary` và `Nested Dictionary` (`stations_db` ở Chương 7 / Buổi 06).
- **Cấu trúc đầu vào kế thừa từ Chương 7:** Chương 8 sử dụng lại cấu trúc `stations_db` (không dạy lại từ đầu) và biết cách chuyển sang danh sách phẳng `all_records` khi cần lọc trên toàn hệ thống:

```python
stations_db = {
    "S01": {
        "X_m": 10, "Y_m": 10, "Pump_ID": "P01",
        "records": [
            {
                "Timestamp": "2026-01-01 00:00:00",
                "Temperature_C": 26.5, "SoilMoisture_pct": 36.0,
                "Pump_Command": "OFF", "Pump_Voltage_V": 0.0, "Pump_Current_A": 0.0,
            }
        ],
    }
}

# Chuyển từ dữ liệu phân nhóm theo trạm (stations_db) sang danh sách phẳng (all_records)
all_records = []
for sid, station in stations_db.items():
    for record in station["records"]:
        all_records.append(record)
```

- **Trọng tâm:** Toàn bộ thao tác thực hiện bằng **Python chuẩn** (chưa dùng `NumPy` hay `Pandas`), làm mốc chuẩn để đối chiếu kết quả ở Chương 9.

---

## 8.4. Quy trình xử lý dữ liệu bằng Python thuần

Một chương trình xử lý dữ liệu bằng Python thuần có cấu trúc 4 tầng rõ ràng:
1. **Đọc & chuẩn hóa:** Đọc `CSV` bằng **`csv.DictReader()`** (phương pháp chính thức cho dữ liệu `CSV` chuẩn; không dùng `split(",")` ngang hàng vì không xử lý được trường có dấu phẩy nằm trong ngoặc kép), kiểm tra trường bắt buộc, chuyển kiểu số (bắt `ValueError`, phân biệt thiếu dữ liệu với `0`) và lưu mỗi bản ghi thành một `dict` trong `records`.
2. **Lọc & tìm kiếm:** Duyệt `records`, chọn các bản ghi thỏa một hoặc nhiều điều kiện.
3. **Sắp xếp có bảo toàn liên kết:** Dùng `sorted(records, key=...)` để mọi trường của cùng một bản ghi luôn đi cùng nhau.
4. **Tổng hợp theo nhóm & xuất báo cáo:** Gom nhóm vào `Dictionary` theo `Station_ID` rồi tính trung bình, cực đại, cực tiểu.

```python
# Minh họa hàm chuyển kiểu và kiểm tra bản ghi đầu vào an toàn
def convert_record(row):
    required_fields = [
        "Sample_ID", "Timestamp", "Station_ID", "Temperature_C",
        "SoilMoisture_pct", "Pump_Command", "Pump_Voltage_V", "Pump_Current_A"
    ]
    for field in required_fields:
        if field not in row or row[field].strip() == "":
            raise ValueError(f"Thiếu trường {field}")
    try:
        return {
            "Sample_ID": int(row["Sample_ID"]),
            "Timestamp": row["Timestamp"].strip(),
            "Station_ID": row["Station_ID"].strip(),
            "Temperature_C": float(row["Temperature_C"]),
            "SoilMoisture_pct": float(row["SoilMoisture_pct"]),
            "Pump_Command": row["Pump_Command"].strip(),
            "Pump_Voltage_V": float(row["Pump_Voltage_V"]),
            "Pump_Current_A": float(row["Pump_Current_A"]),
        }
    except ValueError as exc:
        raise ValueError("Dữ liệu số không hợp lệ") from exc
```

### Ví dụ 8.1: Đọc `CSV` chuẩn (`measurements.csv`), lọc đa điều kiện và tìm cực trị

*(Ví dụ dưới đây giả định tệp `measurements.csv` đã được kiểm định sạch ở bước trước; với dữ liệu có khả năng lỗi, gọi `convert_record(row)` trong khối `try-except ValueError`).*

```python
import csv

records = []
with open("data/He_12_Tram/measurements.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        records.append({
            "Sample_ID": int(row["Sample_ID"]),
            "Timestamp": row["Timestamp"],
            "Station_ID": row["Station_ID"],
            "Temperature_C": float(row["Temperature_C"]),
            "SoilMoisture_pct": float(row["SoilMoisture_pct"]),
            "Pump_Command": row["Pump_Command"],
            "Pump_Voltage_V": float(row["Pump_Voltage_V"]),
            "Pump_Current_A": float(row["Pump_Current_A"]),
        })

# 1. Lọc đa điều kiện: T > 30.0 °C và có lệnh điều khiển ON
hot_on_records = [r for r in records if r["Temperature_C"] > 30.0 and r["Pump_Command"] == "ON"]

# 2. Tìm bản ghi có nhiệt độ cao nhất (bảo toàn đầy đủ Timestamp & Station_ID)
if len(records) > 0:
    max_rec = max(records, key=lambda r: r["Temperature_C"])
    print(f"Tổng bản ghi: {len(records)} | Thỏa lọc: {len(hot_on_records)}")
    print("Bản ghi nóng nhất:", max_rec["Station_ID"], max_rec["Timestamp"], f"{max_rec['Temperature_C']:.2f} °C")
```

> **Lưu ý cực trị đồng hạng:** `max()` và `min()` trả về bản ghi **đầu tiên** gặp có giá trị cực trị. Nếu có nhiều bản ghi cùng đạt cực đại/cực tiểu và cần lấy tất cả, ta tìm `max_val` trước rồi lọc `[r for r in records if r["Temperature_C"] == max_val]`.

### Ví dụ 8.2: Sắp xếp `sorted()` với `key=lambda` và thống kê theo từng trạm

```python
# Sắp xếp 5 bản ghi có nhiệt độ cao nhất (giữ nguyên liên kết Timestamp, Station_ID, Pump_Voltage_V, Pump_Current_A)
top5 = sorted(records, key=lambda r: r["Temperature_C"], reverse=True)[:5]
for r in top5:
    print(f"{r['Station_ID']} | {r['Timestamp']} | {r['Temperature_C']:.1f} °C | {r['Pump_Voltage_V']:.2f} V")

# Tích lũy nhiệt độ theo từng trạm bằng Dictionary (kiểm tra khóa trước khi append)
groups = {}
for r in records:
    sid = r["Station_ID"]
    if sid not in groups:
        groups[sid] = []
    groups[sid].append(r["Temperature_C"])
    # (Cách rút gọn mở rộng tương đương: groups.setdefault(sid, []).append(r["Temperature_C"]))

summary = []
for sid, temps in groups.items():
    summary.append({
        "Station_ID": sid,
        "Temp_Mean": round(sum(temps) / len(temps), 2),
        "Temp_Max": max(temps),
    })

summary_sorted = sorted(summary, key=lambda item: item["Temp_Mean"], reverse=True)
print("Top 3 trạm nóng nhất:", summary_sorted[:3])
```

Bảng minh họa quá trình tích lũy `groups` qua 3 bản ghi đầu:

| Bản ghi đang xử lý | `sid` | Nội dung `groups` sau khi thêm |
| :--- | :-: | :--- |
| Bản ghi 1 (`26.5`) | `S01` | `{"S01": [26.5]}` |
| Bản ghi 2 (`27.1`) | `S02` | `{"S01": [26.5], "S02": [27.1]}` |
| Bản ghi 3 (`26.8`) | `S01` | `{"S01": [26.5, 26.8], "S02": [27.1]}` |

**Phân tích kỹ thuật:** Khác với `list.sort()` (sửa trực tiếp danh sách gốc), `sorted()` trả về danh sách mới đã sắp xếp và **giữ nguyên danh sách `records` ban đầu**. Việc lưu mỗi dòng `summary` bằng `dict` (`item["Temp_Mean"]`) giúp mã nguồn dễ đọc và đồng nhất với `records`.

---


### Biểu thức `lambda`, tập hợp `set()` và hàm kiểm chứng `all()`

- **Biểu thức `lambda`:** Định nghĩa nhanh một hàm ẩn danh một dòng để truyền vào tham số `key` của `sorted()`, `min()`, `max()`. Ví dụ `key=lambda r: r["SoilMoisture_pct"]` chỉ định so sánh các bản ghi theo độ ẩm đất.
- **Tập hợp `set()`:** Trích nhanh các mã trạm duy nhất không trùng lặp, ví dụ `dry_stations = sorted({r["Station_ID"] for r in dry_records})`.
- **Hàm `all()`:** Trả về `True` nếu **mọi** phần tử đều thỏa điều kiện (ví dụ `all(r["Pump_Command"] == "ON" for r in dry_records)`). Lưu ý đặc biệt: `all([])` trả về `True` theo quy ước logic rỗng, nên cần kiểm tra `len(dry_records) > 0` trước khi kết luận.

> **Phân biệt bài toán tuyến cáp (Phương án B):** Bài toán tìm trục cáp ngang tối ưu theo trung vị $L(a) = \sum |y_i - a|$ trong chương này là **nội dung mở rộng độc lập** về tối ưu hóa hình học; khác với bài tập `BT_VN_7.2` (tính chiều dài tuyến dây `110.00 m` theo một cấu hình kết nối lưới xác định).

## 8.5. Bài toán kỹ thuật mở rộng: Xác định tuyến cáp ngang tối ưu cho 12 trạm

### 8.5.1. Mô hình toán học và điều kiện tối ưu

Xét $n = 12$ trạm cảm biến có tọa độ $(x_i, y_i)$ ($i = 1, \dots, n$) bố trí trong một khu vực hình chữ nhật. Ta cần kéo một **tuyến cáp chính nằm ngang** theo đường thẳng $y = a$, và từ mỗi trạm kéo một **nhánh cáp vuông góc** xuống tuyến cáp chính. Tổng chiều dài toàn bộ các nhánh cáp vuông góc là:

$$L(a) = \sum_{i=1}^{n} |y_i - a|$$

Cần tìm vị trí tối ưu:

$$a^* \in \arg\min_{a} \sum_{i=1}^{n} |y_i - a|$$

**Kết quả toán học quan trọng:**
- Nghiệm $a^*$ làm cực tiểu tổng sai lệch tuyệt đối $L(a)$ chính là **trung vị (*median*)** của tập tọa độ $\{y_1, y_2, \dots, y_n\}$.
- Nếu $n$ là **số chẵn** (ví dụ $n = 12$) và sau khi sắp xếp tăng dần có hai phần tử giữa là $y_{(n/2)}$ và $y_{(n/2 + 1)}$, thì **mọi giá trị $a \in [y_{(n/2)}, y_{(n/2 + 1)}]$** đều cho cùng tổng chiều dài nhánh cáp nhỏ nhất $L(a^*)$.
- **Phân biệt bắt buộc:** Hàm mục tiêu $L(a)$ **chưa tính chiều dài của tuyến cáp chính nằm ngang**, và đây là **bài toán tối thiểu hóa tổng sai lệch tuyệt đối**, hoàn toàn khác với bài toán tìm đường đi ngắn nhất giữa hai nút trên đồ thị (`Dijkstra` ở Chương 12) hay bài toán đi qua tất cả các trạm (`TSP`).

### Ví dụ 8.3: Cài đặt bài toán tuyến cáp ngang tối ưu bằng Python thuần

```python
# Tọa độ Y (mét) lấy từ stations.csv của 12 trạm (4 trạm ở Y=10, 4 trạm ở Y=20, 4 trạm ở Y=30)
y_coords = [10, 10, 10, 10, 20, 20, 20, 20, 30, 30, 30, 30]

def total_branch_length(ys, a):
    return sum(abs(y - a) for y in ys)

ys_sorted = sorted(y_coords)
n = len(ys_sorted)
if n % 2 == 1:
    a_opt = ys_sorted[n // 2]
else:
    a_opt = (ys_sorted[n // 2 - 1] + ys_sorted[n // 2]) / 2.0

print(f"Vị trí tuyến cáp ngang tối ưu (trung vị): a* = {a_opt:.1f} m")
print(f"Tổng chiều dài các nhánh cáp vuông góc : L(a*) = {total_branch_length(y_coords, a_opt):.1f} m")
print(f"Đối chiếu tại a = 10 m -> L(10) = {total_branch_length(y_coords, 10):.1f} m")
```

**Kết quả thực thi:**
```text
Vị trí tuyến cáp ngang tối ưu (trung vị): a* = 20.0 m
Tổng chiều dài các nhánh cáp vuông góc : L(a*) = 80.0 m
Đối chiếu tại a = 10 m -> L(10) = 120.0 m
```

---

## 8.6. Giới hạn của Python thuần và cầu nối sang `NumPy` – `Pandas`

| Tiêu chí | Python thuần (Chương 8) | `NumPy` (Chương 9) & `Pandas` (Chương 11) |
| :--- | :--- | :--- |
| **Lọc & tính toán trên mảng lớn** | Phải tự viết vòng lặp `for` + `if` dài dòng | 1 dòng phép toán vectơ hóa / `Boolean Mask` |
| **Tốc độ xử lý tập dữ liệu lớn** | Chậm hơn khi lặp tuần tự qua hàng trăm nghìn bản ghi | `NumPy` thường có lợi thế tốc độ nhờ phép toán mảng tối ưu ở mức thấp (mức chênh lệch phụ thuộc kích thước dữ liệu, loại phép toán, phần cứng; sẽ thực nghiệm đo bằng `timeit` ở Chương 9) |
| **Tổng hợp nhiều cột, xử lý `NaN`** | Tự xây `Dictionary` tích lũy dễ sai sót | `df.groupby().agg()`, `dropna(subset=...)` chuẩn hóa |

---

## 8.7. Lỗi thường gặp, câu hỏi ôn tập và bài tập thực hành

- **Lỗi thường gặp:** (1) Sắp xếp riêng danh sách `temps` mà không sắp xếp kèm `station_ids` khiến lệch cặp dữ liệu; (2) Quên kiểm tra danh sách rỗng / nhóm rỗng / `0` mẫu `ON` trước khi gọi `max()`, `min()` hoặc chia trung bình; (3) Dùng `all()` trên danh sách rỗng mà không kiểm tra `len(...) > 0`; (4) Nhầm điều kiện `Pump_Command == "ON"` với `Pump_Current_A > 0`; (5) Thiếu khóa trong `dict` hoặc chưa kiểm tra dữ liệu số trước khi tính; (6) Nhầm trung bình cộng (*mean*) với trung vị (*median*) trong bài toán tuyến cáp ngang tối ưu.
- **Câu hỏi ôn tập:** (1) Vì sao dùng `List of Dictionaries` an toàn hơn 3 danh sách song song khi sắp xếp? (2) Phân biệt `list.sort()` và `sorted()`? (3) Vì sao nghiệm tối ưu của $L(a) = \sum |y_i - a|$ là trung vị chứ không phải trung bình cộng?
- **Thực hành tương ứng:** [**Buổi 07 – Xử lý dữ liệu bằng Python thuần**](../Thuc_Hanh/Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) (`BT_TL_7.1` → `BT_TL_7.5` và `BT_VN_7.1` → `BT_VN_7.3`).
