# CHƯƠNG 5: NHẬP MÔN THỊ GIÁC MÁY TÍNH (COMPUTER VISION ỨNG DỤNG)

**Thời lượng:** 8 giờ Lý thuyết + 6 giờ Thực hành (Tuần 13–16)  
**Mục tiêu chương:** Sau khi hoàn thành chương này, sinh viên có khả năng:
* Hiểu bản chất ảnh số dưới dạng mảng `NumPy` (`uint8`) và sử dụng thành thạo thư viện **OpenCV (`cv2`)** kết hợp `Matplotlib`.
* Thực hiện các phép biến đổi hình học, chuyển đổi không gian màu (`BGR`, `RGB`, `Grayscale`, `HSV`), lọc nhiễu, phân ngưỡng và phép toán hình thái học.
* Phát hiện biên (`Canny`), tìm đường bao (`findContours`), tính diện tích/tọa độ tâm/khung bao để giải bài toán kỹ thuật thực tế: **đếm sản phẩm/linh kiện, phân loại theo màu sắc và kích thước**.
* Đọc và xử lý luồng khung hình từ tệp video/camera (`VideoCapture`), ứng dụng nhận diện cơ bản bằng công cụ/mô hình có sẵn và xuất nhật ký kết quả ra tệp CSV.

---

## 5.1. Ảnh số và làm quen thư viện OpenCV *(LT: 2)*

### 5.1.1. Biểu diễn ảnh số bằng mảng NumPy
Trong máy tính, một bức ảnh số kích thước chiều cao $H$ (số hàng), chiều rộng $W$ (số cột) thực chất là một mảng **NumPy** kiểu số nguyên không dấu 8-bit (`uint8`, giá trị từ `0` đến `255`):

| Loại ảnh | Kích thước mảng (`shape`) | Ý nghĩa giá trị điểm ảnh (pixel) |
| :--- | :---: | :--- |
| **Ảnh nhị phân** | `(H, W)` | Chỉ gồm `0` (đen – nền) và `255` (trắng – đối tượng) |
| **Ảnh mức xám (Grayscale)** | `(H, W)` | `0` (đen tuyệt đối) → `255` (trắng tuyệt đối) |
| **Ảnh màu (BGR / RGB)** | `(H, W, 3)` | 3 kênh màu ứng với mỗi pixel `(x, y)` |

> **Lưu ý kinh điển khi dùng OpenCV + Matplotlib:**
> OpenCV đọc ảnh màu theo thứ tự kênh **`BGR`** (Blue–Green–Red), trong khi Matplotlib hiển thị theo thứ tự **`RGB`** (Red–Green–Blue). Do đó, trước khi đưa ảnh OpenCV vào `plt.imshow()`, luôn chuyển đổi bằng `cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)` để không bị sai màu!

### 5.1.2. Đọc, ghi, hiển thị và thao tác cơ bản với OpenCV
```python
import cv2
import matplotlib.pyplot as plt

# Đọc ảnh màu (BGR)
img_bgr = cv2.imread("data/ban_mach_linh_kien.png")
if img_bgr is None:
    raise FileNotFoundError("Không tìm thấy tệp ảnh!")

H, W, C = img_bgr.shape
print(f"Kích thước ảnh: {W}x{H}, số kênh: {C}, dtype: {img_bgr.dtype}")

# Chuyển sang RGB để hiển thị đúng màu trên Matplotlib
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

# Cắt vùng quan tâm (ROI) bằng slicing NumPy: img[y1:y2, x1:x2]
roi = img_bgr[50:250, 100:350]

# Thay đổi kích thước và lưu ảnh
img_small = cv2.resize(img_bgr, (320, 240))
cv2.imwrite("anh_nho.png", img_small)
```

### 5.1.3. Vẽ hình học và ghi nhãn lên ảnh
Trong thị giác máy tính công nghiệp, sau khi phát hiện đối tượng, ta vẽ khung bao và ghi nhãn trực tiếp lên ảnh:
* `cv2.rectangle(img, (x, y), (x + w, y + h), color=(0, 255, 0), thickness=2)`
* `cv2.circle(img, (cx, cy), radius=4, color=(0, 0, 255), thickness=-1)` *(tô đặc)*
* `cv2.putText(img, "OK #1", (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)`

---

## 5.2. Tiền xử lý ảnh, lọc nhiễu và phân ngưỡng *(LT: 2)*

### 5.2.1. Không gian màu HSV và tách đối tượng theo màu sắc
Không gian `BGR/RGB` rất nhạy với thay đổi cường độ ánh sáng trong nhà xưởng. Không gian **`HSV`** tách riêng 3 thành phần:
* **H (Hue – sắc độ màu):** `0–179` trong OpenCV (đỏ quanh `0–10` & `170–179`, xanh lá quanh `35–85`, xanh dương quanh `100–130`).
* **S (Saturation – độ bão hòa màu):** `0–255`.
* **V (Value – độ sáng):** `0–255`.

Hàm `cv2.inRange(img_hsv, lower, upper)` tạo mặt nạ nhị phân tách riêng mọi vật thể có màu nằm trong dải mong muốn:
```python
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
# Tách đối tượng màu xanh lá
mask_green = cv2.inRange(img_hsv, (35, 60, 50), (85, 255, 255))
```

### 5.2.2. Lược đồ mức xám (Histogram) và lọc khử nhiễu
* **Histogram & cân bằng độ tương phản:** Dùng `cv2.calcHist` hoặc `plt.hist(img_gray.ravel(), bins=256)` để kiểm tra ảnh bị thiếu sáng/chói sáng; cân bằng bằng `cv2.equalizeHist(img_gray)`.
* **Các bộ lọc làm mượt & khử nhiễu phổ biến:**
  * `cv2.blur(img, (5, 5))`: Lọc trung bình đơn giản.
  * `cv2.GaussianBlur(img, (5, 5), 0)`: Lọc Gaussian — chuẩn để giảm nhiễu trước khi phát hiện biên hoặc phân ngưỡng.
  * `cv2.medianBlur(img, 5)`: Lọc trung vị — cực kỳ hiệu quả với **nhiễu muối tiêu** (các chấm trắng/đen rời rạc).

### 5.2.3. Phân ngưỡng ảnh (Thresholding) và Phép toán hình thái học
**Phân ngưỡng** chuyển ảnh xám thành ảnh nhị phân để tách đối tượng khỏi nền:
```python
# 1) Phân ngưỡng cố định
_, th_fixed = cv2.threshold(gray_blur, 127, 255, cv2.THRESH_BINARY)

# 2) Phân ngưỡng tự động Otsu (tự tìm ngưỡng tối ưu)
nguong_otsu, th_otsu = cv2.threshold(gray_blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 3) Phân ngưỡng thích nghi (khi ánh sáng không đều trên bề mặt)
th_adapt = cv2.adaptiveThreshold(
    gray_blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 15, 3
)
```

**Phép toán hình thái học (Morphological Operations)** dùng phần tử cấu trúc `kernel` để dọn sạch mặt nạ nhị phân:
* **Co (`cv2.erode`) / Giãn (`cv2.dilate`):** Thu nhỏ hoặc mở rộng vùng trắng.
* **Mở (`cv2.MORPH_OPEN` = co rồi giãn):** Xóa các đốm nhiễu trắng nhỏ ngoài nền.
* **Đóng (`cv2.MORPH_CLOSE` = giãn rồi co):** Lấp đầy các lỗ đen nhỏ bên trong đối tượng.

```python
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
mask_clean = cv2.morphologyEx(th_otsu, cv2.MORPH_OPEN, kernel)
mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_CLOSE, kernel)
```

---

## 5.3. Phát hiện biên, đường bao và đo đạc đối tượng *(LT: 2)*

### 5.3.1. Phát hiện biên ảnh (Edge Detection)
Biên ảnh là nơi cường độ sáng biến đổi đột ngột (đạo hàm không gian lớn).
* **Sobel (`cv2.Sobel`):** Tính gradient theo hướng ngang $G_x$ và dọc $G_y$.
* **Canny (`cv2.Canny`):** Thuật toán phát hiện biên mạnh, cho đường biên mảnh 1 pixel và ít nhiễu:
  ```python
  edges = cv2.Canny(gray_blur, threshold1=50, threshold2=150)
  ```

### 5.3.2. Tìm đường bao (`findContours`) và đo thông số đối tượng
Từ ảnh nhị phân sạch (hoặc ảnh biên), `cv2.findContours` trả về danh sách các đường bao đối tượng. Từ mỗi đường bao `cnt`, ta trích xuất ngay các đại lượng hình học phục vụ **đếm linh kiện, phân loại kích thước và định vị cho robot gắp vật**:

```python
contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

so_vat_the = 0
for cnt in contours:
    area = cv2.contourArea(cnt)
    if area < 300:          # Lọc bỏ nhiễu diện tích quá nhỏ
        continue
    so_vat_the += 1
    x, y, w, h = cv2.boundingRect(cnt)
    M = cv2.moments(cnt)
    cx = int(M["m10"] / M["m00"])  # Tọa độ tâm X (pixel)
    cy = int(M["m01"] / M["m00"])  # Tọa độ tâm Y (pixel)
```

* Nếu biết tỷ lệ hiệu chuẩn camera (ví dụ `mm_per_pixel = 0.25`), kích thước thực của linh kiện là `w_mm = w * mm_per_pixel`, `h_mm = h * mm_per_pixel`.

---

## 5.4. Xử lý Video/Camera và ứng dụng nhận diện cơ bản *(LT: 2)*

### 5.4.1. Vòng lặp đọc luồng khung hình với `cv2.VideoCapture`
Video thực chất là chuỗi ảnh tĩnh (frame) liên tiếp (thường 24–60 khung hình/giây).
* `cv2.VideoCapture(0)`: Mở webcam mặc định trên máy tính.
* `cv2.VideoCapture("bang_tai.mp4")`: Mở tệp video có sẵn.

```python
import cv2

cap = cv2.VideoCapture(0)  # Hoặc đường dẫn file .mp4
if not cap.isOpened():
    print("Không thể mở camera/video!")
else:
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            # Thực hiện xử lý trên từng khung hình 'frame' ở đây
            edges = cv2.Canny(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 60, 150)
            cv2.imshow("Camera - Nhan q de thoat", edges)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
```

### 5.4.2. Ứng dụng nhận diện cơ bản bằng mô hình có sẵn (không cần OOP)
OpenCV và hệ sinh thái Python cung cấp sẵn nhiều bộ phát hiện tin cậy, chỉ cần vài dòng gọi hàm:
1. **Đọc mã QR công nghiệp (`cv2.QRCodeDetector`):**
   ```python
   qr_detector = cv2.QRCodeDetector()
   data, bbox, _ = qr_detector.detectAndDecode(frame)
   if data:
       print("Nội dung mã QR:", data)
   ```
2. **Phát hiện khuôn mặt/đối tượng với Haar Cascade có sẵn trong OpenCV:**
   ```python
   cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
   face_cascade = cv2.CascadeClassifier(cascade_path)
   faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))
   ```
3. **Mở rộng sang mô hình Học sâu tiền huấn luyện (Pre-trained Deep Learning):**
   * Dùng `cv2.dnn.readNet(...)` của OpenCV hoặc thư viện `ultralytics` (YOLOv8) chỉ cần nạp trọng số có sẵn để nhận diện vật thể thời gian thực mà không cần xây dựng kiến trúc mạng từ đầu.

---

## 5.5. Ví dụ tổng hợp Chương 5

Xem và chạy bộ mã nguồn hoàn chỉnh (tự sinh ảnh băng tải mẫu, không cần tải ảnh ngoài):
1. [`code/chuong_05/tao_anh_mau_linh_kien.py`](./code/chuong_05/tao_anh_mau_linh_kien.py): Tự động tạo ảnh mẫu `data/ban_mach_linh_kien.png` mô phỏng băng tải chứa nhiều linh kiện màu sắc và kích thước khác nhau có nhiễu nhẹ.
2. [`code/chuong_05/vd01_tien_xu_ly_va_loc_mau_hsv.py`](./code/chuong_05/vd01_tien_xu_ly_va_loc_mau_hsv.py): So sánh 6 bước tiền xử lý (ảnh gốc, ảnh xám, Gaussian blur, Otsu, hình thái học và lọc màu HSV) trên cùng một hình Matplotlib.
3. [`code/chuong_05/vd02_dem_va_do_linh_kien_contours.py`](./code/chuong_05/vd02_dem_va_do_linh_kien_contours.py): Pipeline hoàn chỉnh đếm linh kiện, đo kích thước (mm), phân loại màu sắc bằng HSV, vẽ khung bao/tâm đối tượng và xuất báo cáo `bao_cao_linh_kien.csv`.
4. [`code/chuong_05/vd03_video_va_nhan_dien_co_ban.py`](./code/chuong_05/vd03_video_va_nhan_dien_co_ban.py): Minh họa vòng lặp đọc video/webcam và nhận diện đối tượng (tích hợp sẵn chế độ chạy offline trên video giả lập nếu máy không có webcam).

---

## Tóm tắt Chương 5
* Ảnh số trong OpenCV là mảng `NumPy` kiểu `uint8` theo hệ màu `BGR`; cần chuyển sang `RGB` trước khi hiển thị bằng Matplotlib.
* Quy trình xử lý ảnh công nghiệp kinh điển gồm: **Làm mượt khử nhiễu (`GaussianBlur`/`medianBlur`) → Tách nền (`inRange` HSV hoặc `threshold` Otsu) → Dọn nhiễu hình thái học (`MORPH_OPEN`/`CLOSE`) → Tìm đường bao (`findContours`) → Đo đạc, vẽ nhãn & lưu log CSV**.
* `cv2.VideoCapture` cho phép mở rộng cùng thuật toán xử lý ảnh lên luồng video và webcam thời gian thực.

---

## Câu hỏi ôn tập lý thuyết
1. Tại sao ảnh đọc bằng `cv2.imread()` khi hiển thị trực tiếp bằng `plt.imshow()` lại bị đảo màu xanh dương và đỏ? Viết lệnh khắc phục.
2. Giải thích vì sao lọc đối tượng theo màu sắc nên thực hiện trên không gian màu `HSV` thay vì `BGR`.
3. So sánh tác dụng của phép toán hình thái học `MORPH_OPEN` và `MORPH_CLOSE` trên ảnh nhị phân.
4. Tại sao trước khi đếm đối tượng bằng `cv2.findContours()`, ta thường phải lọc theo ngưỡng `cv2.contourArea(cnt) >= min_area`?

---

## HƯỚNG DẪN THỰC HÀNH — LAB 9 & LAB 10 (6 giờ)

### LAB 9: Tiền xử lý ảnh, lọc màu HSV và phân ngưỡng (3 giờ)

**Bài 9.1: Thao tác mảng ảnh và biểu đồ Histogram (60 phút)**
1. Chạy [`code/chuong_05/tao_anh_mau_linh_kien.py`](./code/chuong_05/tao_anh_mau_linh_kien.py) để tạo ảnh mẫu `data/ban_mach_linh_kien.png`.
2. Đọc ảnh, in kích thước `(H, W, C)`, cắt một vùng ROI chứa 1 linh kiện và lưu thành tệp mới.
3. Chuyển sang ảnh xám, áp dụng tăng/giảm độ sáng và cân bằng Histogram (`cv2.equalizeHist`). Vẽ hình Matplotlib `2x2` hiển thị ảnh xám gốc, ảnh sau cân bằng và 2 biểu đồ histogram tương ứng.

**Bài 9.2: So sánh các bộ lọc khử nhiễu và phân ngưỡng (60 phút)**
1. Tạo ảnh xám có cộng thêm nhiễu muối tiêu ngẫu nhiên (đặt ngẫu nhiên 2% pixel thành `0` và 2% thành `255`).
2. Áp dụng 3 bộ lọc: `blur`, `GaussianBlur`, `medianBlur` (kích thước nhân $5 \times 5$) và so sánh trực quan bằng `subplots` của Matplotlib để thấy ưu thế của `medianBlur` với nhiễu muối tiêu.
3. Thử nghiệm phân ngưỡng cố định, phân ngưỡng Otsu và làm sạch mặt nạ bằng `MORPH_OPEN` + `MORPH_CLOSE`.

**Bài 9.3: Phân tách linh kiện theo màu sắc bằng không gian HSV (60 phút)**
Từ ảnh `data/ban_mach_linh_kien.png`, chuyển sang `HSV` và dùng `cv2.inRange` tạo riêng 3 mặt nạ nhị phân cho nhóm đối tượng **màu đỏ**, **màu xanh lá** và **màu xanh dương**. Hiển thị cả 3 mặt nạ và ảnh kết quả trích xuất màu (`cv2.bitwise_and`) trên một khung hình Matplotlib.

---

### LAB 10: Phát hiện biên, đếm/đo linh kiện và xử lý Video (3 giờ)

**Bài 10.1: Hệ thống đếm và phân loại linh kiện theo kích thước & màu sắc (90 phút)**
Viết chương trình hoàn chỉnh đọc ảnh `data/ban_mach_linh_kien.png` (giả sử tỷ lệ hiệu chuẩn `0.2 mm/pixel`):
1. Tiền xử lý ảnh (lọc Gaussian → chuyển xám/tách nền → hình thái học) và tìm toàn bộ đường bao bằng `cv2.findContours`.
2. Loại bỏ nhiễu có diện tích $< 300\text{ pixel}^2$.
3. Với mỗi linh kiện hợp lệ:
   * Tính diện tích ($\text{mm}^2$), chiều rộng $W$ (mm), chiều cao $H$ (mm) và tọa độ tâm $(c_x, c_y)$.
   * Xác định hình dạng gần đúng bằng `cv2.approxPolyDP` (hình chữ nhật nếu 4 đỉnh, hình tròn nếu $> 6$ đỉnh) và xác định màu chủ đạo tại tâm.
   * Phân loại đạt/lỗi: ví dụ quy định linh kiện đạt chuẩn khi diện tích nằm trong $[150, 600]\text{ mm}^2$ (vẽ khung màu xanh lá `PASS`, ngược lại màu đỏ `NG`).
4. Lưu ảnh kết quả đã đánh nhãn (`lab10_ket_qua.png`) và xuất bảng thống kê từng linh kiện ra tệp `lab10_thong_ke.csv`.

**Bài 10.2: Xử lý khung hình Video/Webcam thời gian thực (90 phút)**
1. Viết chương trình dùng `cv2.VideoCapture` đọc luồng từ webcam (hoặc tệp video mẫu tạo bằng `cv2.VideoWriter` nếu máy phòng Lab không có webcam).
2. Trên mỗi khung hình: thực hiện lọc một màu chọn trước bằng HSV (ví dụ nắp chai màu xanh/đỏ), tìm đường bao lớn nhất, vẽ khung bao và tâm di chuyển theo thời gian thực, đồng thời hiển thị tốc độ khung hình (FPS) lên góc trái màn hình bằng `time.perf_counter()`.
3. Ghi lại tọa độ tâm `(frame_id, cx, cy)` của vật thể đang di chuyển ra tệp CSV, sau khi nhấn `q` kết thúc thì dùng **Matplotlib vẽ quỹ đạo chuyển động** $(c_x, c_y)$ của vật thể.
