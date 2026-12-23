
"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""

    # Bỏ khoảng trắng ở đầu và cuối
    time_text = text.strip()

    # Kiểm tra định dạng HH:MM
    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour_text = time_text[:2]
    minute_text = time_text[3:]

    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(hour_text)
    minute = int(minute_text)

    # Kiểm tra phạm vi giờ và phút
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""

    # Chuẩn hóa mã suất
    code = code.strip().upper()

    # Tìm suất chiếu theo mã
    for show in shows:
        if show[0].upper() == code:
            return show

    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""

    # Chuẩn hóa mã suất
    code = code.strip().upper()

    # Kiểm tra mã suất trống hoặc trùng
    if not code:
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    for show in shows:
        if show[0].upper() == code:
            raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    # Kiểm tra tên phim
    film = film.strip()
    if not film:
        raise ValueError("Tên phim không được để trống")

    # Kiểm tra giờ chiếu
    time_text = check_time(time_text)

    # Kiểm tra số ghế
    try:
        seats = int(seats_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    # Thêm suất chiếu vào danh sách gốc
    shows.append([code, film, time_text, seats])

    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""

    # Tạo bản sao để không thay đổi danh sách gốc
    result = [show[:] for show in shows]

    # Danh sách rỗng không cần sắp xếp
    if len(result) < 2:
        return result, 0

    passes = 0
    n = len(result)

    # Bubble sort có cờ dừng sớm
    for i in range(n - 1):
        swapped = False
        passes += 1

        # Duyệt các cặp phần tử liền kề
        for j in range(n - 1 - i):

            a = result[j]
            b = result[j + 1]

            # Xếp theo giờ tăng dần, cùng giờ thì mã tăng dần
            if mode == "gio":
                if a[2] > b[2] or (a[2] == b[2] and a[0] > b[0]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

            # Xếp theo ghế trống giảm dần, cùng số ghế thì mã tăng dần
            elif mode == "ghe":
                if a[3] < b[3] or (a[3] == b[3] and a[0] > b[0]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

        # Nếu không có lần đổi chỗ nào thì dừng
        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""

    # Kiểm tra số vé
    try:
        qty = int(qty_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    # Tìm suất chiếu
    show = find_show(shows, code)

    # Kiểm tra số ghế còn lại
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    # Trừ số ghế sau khi đặt vé thành công
    show[3] -= qty

    return show[3]
