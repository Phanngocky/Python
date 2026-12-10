# CHƯƠNG 3: CẤU TRÚC ĐIỀU KHIỂN – ĐIỀU KIỆN, VÒNG LẶP VÀ XỬ LÝ NGOẠI LỆ

> **Phần I:** Nền tảng lập trình Python  
> **Liên kết thực hành:** Buổi 02 (`Thuc_Hanh/Buoi_02/`) và Buổi 03 (`Thuc_Hanh/Buoi_03/`)  
> **Ngữ cảnh xuyên suốt:** Kiểm tra miền hợp lệ điện áp/ADC, phân loại trạng thái cảm biến theo ngưỡng kỹ thuật (Buổi 02), xử lý chuỗi nhiều mẫu đo bằng `for`/`while`, giá trị kết thúc (*sentinel*) và bắt lỗi nhập liệu `try-except ValueError` (Buổi 03).

---

## 3.1. Giới thiệu chương

Chương trình tính toán tuần tự ở Chương 2 chỉ thực thi một luồng cố định trên một bộ số liệu đơn lẻ. Trong thực tế đo lường, hệ thống cần tự động **rẽ nhánh cảnh báo** khi đại lượng đo vượt ngưỡng (cấu trúc điều kiện `if/elif/else`) và **xử lý lặp lại** trên hàng chục đến hàng nghìn mẫu đo liên tiếp kèm bắt lỗi nhập liệu an toàn (vòng lặp `for`, `while`, `try-except ValueError`). Chương 3 hệ thống hóa trọn vẹn nhóm cấu trúc điều khiển (*Control Flow*) phục vụ trực tiếp cho Buổi 02 và Buổi 03.

## 3.2. Mục tiêu học tập

Sau khi hoàn thành Chương 3, sinh viên có khả năng:
1. Xây dựng đúng biểu thức so sánh và kết hợp điều kiện bằng `and`, `or`, `not`.
2. Sử dụng chính xác `if`, `if-else`, `if-elif-else`, điều kiện lồng nhau và kiểm thử đầy đủ các giá trị biên.
3. Chọn đúng giữa `for ... in range(...)` và `while` tùy theo số lượng mẫu đã biết hay chưa biết trước.
4. Sử dụng biến đếm/tích lũy, `break`, `continue`, giá trị kết thúc (*sentinel*) và `try-except ValueError` để tính tổng, trung bình, cực trị và xử lý ca rỗng.

## 3.3. Kiến thức tiên quyết

- Biến, kiểu dữ liệu `int`/`float`/`bool`, chuyển đổi kiểu và `f-string` (Chương 2).

---

## 3.4.Toán tử so sánh và toán tử logic

#

---

## 3.6.Vòng lặp `for`, hàm `range()`, biến đếm và biến tích lũy

#
