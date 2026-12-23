"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    ghe = text.strip().upper()
    if len(ghe) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    hang_text = ghe[:-1]
    chu = ghe[-1]
    if chu not in "ABCDEF" or not hang_text.isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")

    hang = int(hang_text)
    if not 1 <= hang <= 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return hang, chu


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    ten_nhom = name.strip().lower()
    for hang, nhom in enumerate(GROUPS):
        if nhom.lower() == ten_nhom:
            return hang
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def _ticket_hop_le(ticket):
    """Mã vé hợp lệ: VJ và đúng 4 chữ số."""
    return len(ticket) == 6 and ticket[:2] == "VJ" and ticket[2:].isdigit()


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if not _ticket_hop_le(ticket):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for khach in passengers:
        if khach[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    hang_nhom = group_rank(group)
    nhom_chuan = GROUPS[hang_nhom]

    hang, chu = parse_seat(seat)
    ghe_chuan = f"{hang}{chu}"
    for khach in passengers:
        if khach[2].upper() == ghe_chuan:
            raise ValueError(f"Ghế {ghe_chuan} đã có người")

    passengers.append([ticket, nhom_chuan, ghe_chuan])
    return ticket


def _boarding_before(a, b):
    """Khách a lên trước khách b: nhóm ưu tiên, hàng lớn hơn, rồi chữ ghế nhỏ hơn."""
    hang_nhom_a = group_rank(a[1])
    hang_nhom_b = group_rank(b[1])
    if hang_nhom_a != hang_nhom_b:
        return hang_nhom_a < hang_nhom_b

    hang_a, chu_a = parse_seat(a[2])
    hang_b, chu_b = parse_seat(b[2])
    if hang_a != hang_b:
        return hang_a > hang_b
    return chu_a < chu_b


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    ket_qua = [khach[:] for khach in passengers]   # bản chép, không sửa danh sách gốc
    for i in range(1, len(ket_qua)):
        khoa = ket_qua[i]
        j = i - 1
        while j >= 0 and _boarding_before(khoa, ket_qua[j]):
            ket_qua[j + 1] = ket_qua[j]
            j -= 1
        ket_qua[j + 1] = khoa
    return ket_qua


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    so_khach = len(passengers)
    k_text = k_text.strip()
    if not k_text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {so_khach}")
    k = int(k_text)
    if not 1 <= k <= so_khach:
        raise ValueError(f"Số khách phải từ 1 đến {so_khach}")

    thu_tu = boarding_order(passengers)
    ma_ve_da_moi = [khach[0] for khach in thu_tu[:k]]
    tap_ma = set(ma_ve_da_moi)
    passengers[:] = [khach for khach in passengers if khach[0] not in tap_ma]
    return ma_ve_da_moi
