"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if not (1 <= rows <= 26) or not (1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")

    # Mỗi hàng tạo list riêng để không bị trùng tham chiếu
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")
    raw = text.strip().upper()
    if len(raw) < 2 or not ("A" <= raw[0] <= "Z") or not raw[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_idx = ord(raw[0]) - ord("A")
    seat_num = int(raw[1:])
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    if not (0 <= row_idx < num_rows) or not (1 <= seat_num <= num_cols):
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_idx, seat_num - 1)


def _set_seat(hall, text, target_state, err_template):
    """Hàm phụ đổi trạng thái ghế để tránh lặp code giữa đặt và hủy."""
    r_idx, c_idx = parse_seat(hall, text)
    seat_code = f"{chr(65 + r_idx)}{c_idx + 1}"
    # Đã ở trạng thái cần đổi nghĩa là đặt trùng hoặc hủy ghế trống
    if hall[r_idx][c_idx] == target_state:
        raise ValueError(err_template.format(seat=seat_code))
    hall[r_idx][c_idx] = target_state
    return seat_code


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    return _set_seat(hall, text, "X", "Ghế {seat} đã có người đặt")


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    return _set_seat(hall, text, ".", "Ghế {seat} chưa được đặt")


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    total = sum(len(row) for row in hall)
    empty = sum(cell == "." for row in hall for cell in row)
    return (empty, total)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if type(k) is not int or k <= 0:
        return None

    for r_idx, row in enumerate(hall):
        streak = 0
        for c_idx, cell in enumerate(row):
            streak = streak + 1 if cell == "." else 0
            if streak == k:
                row_label = chr(65 + r_idx)
                return (f"{row_label}{c_idx - k + 2}", f"{row_label}{c_idx + 1}")
    return None
