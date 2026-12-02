"""Các thao tác xử lý lịch sử hóa đơn hội viên."""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> '120.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tính điểm bằng đệ quy trên phần còn lại."""
    # Cơ sở: lịch sử rỗng không có điểm.
    if not bills:
        return 0
    # Ghép điểm hóa đơn đầu với tổng điểm phần còn lại.
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn đạt ngưỡng bằng đệ quy."""
    # Cơ sở: không có hóa đơn để đếm.
    if not bills:
        return 0
    # Ghép kết quả của hóa đơn đầu với số lượt ở phần còn lại.
    current = 1 if bills[0] >= threshold else 0
    return current + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy."""
    # Cơ sở: lịch sử rỗng không có giá trị lớn nhất.
    if not bills:
        return None
    # Ghép bằng cách so sánh hóa đơn đầu với kết quả phần còn lại.
    rest_largest = largest(bills[1:])
    if rest_largest is None or bills[0] > rest_largest:
        return bills[0]
    return rest_largest


def add_bill(bills, amount_text):
    """Chỉ thêm hóa đơn sau khi kiểm tra số tiền hợp lệ."""
    message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    try:
        if not isinstance(amount_text, (str, int)) or isinstance(amount_text, bool):
            raise ValueError
        amount = int(amount_text)
    except (TypeError, ValueError):
        raise ValueError(message) from None
    if not 1000 <= amount <= 5000000:
        raise ValueError(message)
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Xác định hạng thẻ từ tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
