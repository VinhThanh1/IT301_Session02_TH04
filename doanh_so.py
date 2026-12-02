"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Tìm nhân viên theo mã, không phân biệt hoa thường và bỏ khoảng trắng."""
    normalized = code.strip().upper()
    for member in staff:
        if member[0].strip().upper() == normalized:
            return member
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên và trả về nhân viên đó."""
    member = find_staff(staff, code)
    normalized = code.strip().upper()
    if member is None:
        raise ValueError(f"Không có nhân viên {normalized}")
    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    member[2] += amount
    return member


def remove_staff(staff, code):
    """Xóa nhân viên theo mã và trả về nhân viên đã xóa."""
    member = find_staff(staff, code)
    normalized = code.strip().upper()
    if member is None:
        raise ValueError(f"Không có nhân viên {normalized}")
    staff.remove(member)
    return member


def ranking(staff):
    """Trả về list mới theo doanh số giảm dần, giữ thứ tự khi bằng điểm."""
    return sorted(staff, key=lambda member: member[2], reverse=True)


def best_and_worst(staff):
    """Tìm cao nhất và thấp nhất trong một lượt duyệt, hòa thì lấy người trước."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]
    for member in staff[1:]:
        if member[2] > best[2]:
            best = member
        if member[2] < worst[2]:
            worst = member
    return best, worst


def count_kpi(staff, threshold_text):
    """Đếm nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for member in staff:
        if member[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Trả về doanh số trung bình hoặc None nếu bảng rỗng."""
    if not staff:
        return None
    total = 0
    for member in staff:
        total += member[2]
    return total / len(staff)
