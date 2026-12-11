# CHƯƠNG 8: LỌC, TÌM KIẾM, THỐNG KÊ VÀ SẮP XẾP DỮ LIỆU BẰNG PYTHON THUẦN

> **Phần II:** Tổ chức và xử lý dữ liệu bằng Python  
> **Liên kết thực hành:** Buổi 07 ([`Buoi_07`](../Thuc_Hanh/Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md))  
> **Ngữ cảnh xuyên suốt:** Kết hợp `List`, `Dictionary`, hàm và tệp `CSV` bằng Python thuần để lọc, tìm cực trị, sắp xếp giữ nguyên quan hệ giữa các trường dữ liệu đo của 12 trạm, đồng thời giải bài toán **tuyến cáp ngang tối ưu** ($L(a) = \sum_{i=1}^{n} |y_i - a|$) làm mốc đối chiếu trước khi chuyển sang `NumPy` (Chương 9) và `Pandas` (Chương 11).

---

## 8.1. Giới thiệu chương

Trước khi sử dụng các thư viện chuyên dụng như `NumPy` và `Pandas`, người lập trình cần hiểu tường minh **bản chất bên trong** của các phép toán lọc, tìm kiếm, sắp xếp và tổng hợp theo nhóm. Khi tự cài đặt toàn bộ quy trình này bằng Python thuần (`list` các `dict` + hàm tự định nghĩa), sinh viên vừa củng cố toàn bộ kiến thức Chương 1–7, vừa trực tiếp cảm nhận giới hạn về độ dài mã nguồn và tốc độ thực thi của Python thuần — từ đó hiểu rõ lý do phải dùng `NumPy` và `Pandas` ở Phần III và Phần IV.

---

## 8.2. Mục tiêu học tập

Sau khi hoàn thành Chương 8, sinh viên có khả năng:
1. Tổ chức dữ liệu đo đọc từ `CSV` thành `List of Dictionaries` để duy trì liên kết chặt giữa `Timestamp`, `Station_ID`, `Temperature_C`, `Pump_Voltage_V`, `Pump_Current_A`, `Pump_Command`.
2. Cài đặt quy trình lọc đơn điều kiện, đa điều kiện, tìm giá trị cực trị kèm vị trí/thời điểm xuất hiện bằng Python thuần.
3. Sử dụng thành thạo `sorted(..., key=lambda r: r[...], reverse=...)` để sắp xếp bản ghi mà **không làm lệch quan hệ giữa các trường**.
4. Tính thống kê theo nhóm (`Station_ID`) bằng `Dictionary` tích lũy và kiểm thử các trường hợp biên (danh sách rỗng, dữ liệu thiếu).
5. Mô hình hóa và giải chính xác **bài toán tuyến cáp ngang tối ưu** theo tiêu chí tổng chiều dài nhánh cáp vuông góc $L(a) = \sum_{i=1}^{n} |y_i - a|$ (nghiệm là trung vị tọa độ $y_i$).

---

## 8.3. Kiến thức tiên quyết và Phạm vi kiến thức

- **Kiến thức tiên quyết:** Vòng lặp, `List`, hàm `def`, đọc/ghi `CSV`, `Dictionary` và `Nested Dictionary` (Chương 3–7).
- **Trọng tâm:** Toàn bộ thao tác thực hiện bằng **Python chuẩn** (chưa dùng `NumPy` hay `Pandas`), làm mốc chuẩn để đối chiếu kết quả và đo tốc độ ở Chương 9.

---

## 8.4. Quy trình xử lý dữ liệu bằng Python thuần

Một chương trình xử lý dữ liệu bằng Python thuần có cấu trúc 4 tầng rõ ràng:
1. **Đọc & chuẩn hóa:** Đọc `CSV` bằng `csv.reader()` (hoặc `split(",")`), chuyển kiểu số và lưu mỗi bản ghi thành một `dict` trong danh sách `records`.
2. **Lọc & tìm kiếm:** Duyệt `records`, chọn các bản ghi thỏa một hoặc nhiều điều kiện.
3. **Sắp xếp có bảo toàn liên kết:** Dùng `sorted(records, key=...)` để mọi trường của cùng một bản ghi luôn đi cùng nhau.
4. **Tổng hợp theo nhóm & xuất báo cáo:** Gom nhóm vào `Dictionary` theo `Station_ID` rồi tính trung bình, cực đại, cực tiểu.

### Ví dụ 8.1: Đọc `CSV` bằng `csv.DictReader`, lọc đa điều kiện và tìm cực trị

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

### Ví dụ 8.2: Sắp xếp `sorted()` với `key=lambda` và thống kê theo từng trạm

```python
# Sắp xếp 5 bản ghi có nhiệt độ cao nhất (giữ nguyên liên kết Timestamp, Station_ID, Pump_Voltage_V, Pump_Current_A)
top5 = sorted(records, key=lambda r: r["Temperature_C"], reverse=True)[:5]
for r in top5:
    print(f"{r['Station_ID']} | {r['Timestamp']} | {r['Temperature_C']:.1f} °C | {r['Pump_Voltage_V']:.2f} V")

# Thống kê nhiệt độ trung bình theo từng trạm bằng Dictionary
groups = {}
for r in records:
    sid = r["Station_ID"]
    groups.setdefault(sid, []).append(r["Temperature_C"])

summary = []
for sid, temps in groups.items():
    summary.append((sid, round(sum(temps) / len(temps), 2), max(temps)))

summary_sorted = sorted(summary, key=lambda item: item[1], reverse=True)
print("Top 3 trạm nóng nhất:", summary_sorted[:3])
```

**Phân tích kỹ thuật:** Khác với `list.sort()` (sửa trực tiếp danh sách gốc), `sorted()` trả về danh sách mới đã sắp xếp và **giữ nguyên danh sách `records` ban đầu**. Tham số `key=lambda r: r["Temperature_C"]` quy định tiêu chí so sánh theo trường nhiệt độ mà vẫn giữ trọn bộ khóa `Time`, `Station_ID`, `Pump_Voltage_V` của từng bản ghi.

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
# Tọa độ Y (mét) của 12 trạm cảm biến (4 trạm ở Y=10, 4 trạm ở Y=20, 4 trạm ở Y=30)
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
| **Tốc độ xử lý ($10^5$–$10^6$ mẫu)** | Chậm do vòng lặp thông dịch từng phần tử | Nhanh gấp hàng chục lần nhờ lõi C |
| **Tổng hợp nhiều cột, xử lý `NaN`** | Tự xây `Dictionary` tích lũy dễ sai sót | `df.groupby().agg()`, `dropna(subset=...)` chuẩn hóa |

---

## 8.7. Lỗi thường gặp, câu hỏi ôn tập và bài tập thực hành

- **Lỗi thường gặp:** (1) Sắp xếp riêng danh sách `temps` mà không sắp xếp kèm `station_ids` khiến lệch cặp dữ liệu; (2) Quên kiểm tra `len(records) > 0` trước khi gọi `max()` hoặc chia trung bình; (3) Nhầm trung bình cộng (*mean*) với trung vị (*median*) trong bài toán tuyến cáp ngang tối ưu.
- **Câu hỏi ôn tập:** (1) Vì sao dùng `List of Dictionaries` an toàn hơn 3 danh sách song song khi sắp xếp? (2) Phân biệt `list.sort()` và `sorted()`? (3) Vì sao nghiệm tối ưu của $L(a) = \sum |y_i - a|$ là trung vị chứ không phải trung bình cộng?
- **Thực hành tương ứng:** [**Buổi 07 – Xử lý dữ liệu bằng Python thuần**](../Thuc_Hanh/Buoi_07_Xu_Ly_Du_Lieu_Bang_Python_Thuan.md) (`BT_TL_7.1` → `BT_TL_7.5` và `BT_VN_7.1` → `BT_VN_7.3`).
