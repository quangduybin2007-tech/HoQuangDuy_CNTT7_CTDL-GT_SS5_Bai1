# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | `bills`: list[int], không cần nhập thêm | In từng hóa đơn theo thứ tự, ví dụ `1. 45.000đ`; cuối danh sách in `Điểm: 51 - Hạng: Bạc` | Lịch sử rỗng: `Chưa có hóa đơn nào.`; hóa đơn dưới 10.000đ được 0 điểm, đúng 10.000đ được 1 điểm. |
| 2. Thêm hóa đơn | `bills`: list[int]; `amount_text`: str, chuyển thành int trong khoảng 1.000–5.000.000 | Ví dụ `Đã thêm hóa đơn 95.000đ. Điểm mới: 60.` | `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; không thêm hóa đơn khi dữ liệu sai. |
| 3. Đếm hóa đơn lớn | `bills`: list[int]; ngưỡng nhập dạng str, chuyển thành int dương | Ví dụ sau khi thêm 95.000đ: `Có 4 hóa đơn từ 60.000đ trở lên.`; bằng ngưỡng cũng tính | `Lỗi: Ngưỡng phải là số nguyên dương`; lịch sử rỗng đếm được 0. |
| 4. Hóa đơn lớn nhất | `bills`: list[int], không cần nhập thêm | `Hóa đơn lớn nhất: 210.000đ`; nếu chỉ có một hóa đơn thì lấy chính hóa đơn đó | Lịch sử rỗng: `Chưa có hóa đơn nào.` (`largest` trả về `None`). |
| 5. Thoát | Lựa chọn `5` (str) | `Cảm ơn quý khách. Hẹn gặp lại!` | Kết thúc vòng lặp menu. |
| Menu chính | Lựa chọn dạng str từ `1` đến `5` | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; hiển thị lại menu. |

## 2. Luồng chương trình

```text
Bắt đầu
    bills = make_bills()
    Lặp:
        Hiển thị menu và đọc lựa chọn
        Nếu chọn 1:
            Nếu lịch sử rỗng: thông báo chưa có hóa đơn
            Ngược lại: in lịch sử, total_points và tier
        Nếu chọn 2:
            Nhập số tiền
            Kiểm tra và thêm bằng add_bill
            In số tiền và tổng điểm mới
            Nếu sai: in thông báo lỗi
        Nếu chọn 3:
            Nhập ngưỡng, kiểm tra là số nguyên dương
            Nếu hợp lệ: gọi count_big và in kết quả
            Nếu sai: in thông báo lỗi
        Nếu chọn 4:
            Gọi largest
            Nếu kết quả là None: thông báo chưa có hóa đơn
            Ngược lại: in hóa đơn lớn nhất
        Nếu chọn 5:
            In lời cảm ơn và thoát vòng lặp
        Nếu lựa chọn khác: in thông báo không hợp lệ
Kết thúc
```

Các hàm trong `tich_diem.py` nhận dữ liệu qua tham số, trả kết quả hoặc phát sinh `ValueError` khi số tiền sai. Việc nhập và in dữ liệu thuộc về `main.py`. Ba hàm tính toán không thay đổi lịch sử; chỉ `add_bill` thêm vào cuối sau khi kiểm tra thành công.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | List rỗng trả `0` | Lấy `bills[0] // 10000` cộng với `total_points(bills[1:])` | Mỗi lời gọi bỏ đi một phần tử; sau n lần list rỗng. |
| count_big | List rỗng trả `0` | Nếu phần tử đầu đạt ngưỡng thì lấy 1, nếu không lấy 0; cộng với `count_big(bills[1:], threshold)` | Kích thước list giảm 1 sau mỗi lời gọi. |
| largest | List rỗng trả `None` | Gọi `largest(bills[1:])`; nếu kết quả là `None` hoặc phần tử đầu lớn hơn kết quả thì trả phần tử đầu, ngược lại trả kết quả phần còn lại. | Sau khi loại lần lượt các phần tử, hàm gặp list rỗng. |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

```text
total_points([45000, 120000, 59000])
  4 + total_points([120000, 59000])
        12 + total_points([59000])
               5 + total_points([])
                     trả về 0
               trả về 5 + 0 = 5
        trả về 12 + 5 = 17
  trả về 4 + 17 = 21
```

Tổng điểm là **21**. Có 4 lời gọi, gồm 3 lời gọi xử lý hóa đơn và 1 lời gọi cơ sở. Mỗi hóa đơn được chia nguyên riêng, không cộng tiền trước rồi mới chia.

Với dữ liệu mẫu đầy đủ: `4 + 12 + 5 + 3 + 21 + 6 = 51` (Bạc). Thêm 95.000đ được thêm 9 điểm, tổng 60. Số hóa đơn từ 60.000đ sau khi thêm là 4.

## 4. Hội viên có 5.000 hóa đơn

Mỗi hàm gọi đệ quy trên `bills[1:]`, giảm một phần tử mỗi lần. Với n hóa đơn, cần n + 1 lời gọi (kể cả list rỗng), độ sâu call stack là n + 1 khung của hàm nghiệp vụ. Với 5.000 hóa đơn cần 5.001 khung, vượt giới hạn đệ quy mặc định thường khoảng 1.000 của Python (kiểm tra bằng `sys.getrecursionlimit()`). Vì vậy có thể gặp `RecursionError` trước khi tới trường hợp cơ sở.

Ngoài ra, mỗi phép cắt list tạo một bản sao nông mới. Tổng số phần tử tham chiếu được sao chép khi hoàn thành phép tính là:

```text
(n - 1) + (n - 2) + ... + 1 + 0 = n(n - 1)/2
Với n = 5.000: 12.497.500 tham chiếu phần tử.
```

Với cách cắt list đang triển khai, thời gian xấu nhất của cả ba hàm là O(n²), bộ nhớ phụ xấu nhất O(n²) do các list con cùng tồn tại trên stack; riêng call stack là O(n). Nếu truyền chỉ số thay vì cắt list, thời gian và bộ nhớ phụ giảm xuống O(n), nhưng vẫn có nguy cơ vượt giới hạn đệ quy. Trong hệ thống thực tế nên dùng vòng lặp (O(n) thời gian, O(1) bộ nhớ phụ) hoặc đệ quy chia đôi theo chỉ số (O(n) thời gian, O(log n) stack). Bài này giữ cách tách phần tử đầu và phần còn lại để đáp ứng yêu cầu luyện đệ quy. Menu có bắt `RecursionError` để không bị thoát đột ngột; đó không phải cách làm cho phép tính 5.000 hóa đơn hoàn thành.
