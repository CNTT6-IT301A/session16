"""Quản lý lịch suất chiếu Galaxy Cinema."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42],
            ["S2", "Lật Mặt 8", "09:15", 120],
            ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0],
            ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Kiểm tra giờ chiếu và trả về dạng đã bỏ khoảng trắng."""
    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if not isinstance(text, str):
        raise ValueError(message)
    time_text = text.strip()
    if (len(time_text) != 5 or time_text[2] != ":"
            or not time_text[:2].isdigit() or not time_text[3:].isdigit()):
        raise ValueError(message)
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(message)
    return time_text


def find_show(shows, code):
    """Tìm suất theo mã không phân biệt hoa thường."""
    show_code = code.strip().upper() if isinstance(code, str) else ""
    for show in shows:
        if show[0].upper() == show_code:
            return show
    raise ValueError("Không có suất " + show_code)


def add_show(shows, code, film, time_text, seats_text):
    """Kiểm tra dữ liệu rồi thêm suất vào cuối lịch."""
    show_code = code.strip().upper() if isinstance(code, str) else ""
    if not show_code or any(show[0].upper() == show_code for show in shows):
        raise ValueError("Mã suất trống hoặc đã có: " + show_code)

    film_name = film.strip() if isinstance(film, str) else ""
    if not film_name:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)

    if isinstance(seats_text, bool) or isinstance(seats_text, float):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    try:
        seats = int(seats_text)
    except (TypeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, show_time, seats])
    return show_code


def _should_swap(first, second, mode):
    """Báo có cần đổi chỗ một cặp suất liền nhau hay không."""
    if mode == "gio":
        return (first[2] > second[2]
                or (first[2] == second[2] and first[0] > second[0]))
    return (first[3] < second[3]
            or (first[3] == second[3] and first[0] > second[0]))


def sort_shows(shows, mode):
    """Xếp bản chép bằng Bubble sort có cờ dừng sớm."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Kiểu xếp không hợp lệ")

    ordered_shows = [show[:] for show in shows]
    passes = 0
    for end in range(len(ordered_shows) - 1, 0, -1):
        passes += 1
        swapped = False
        for index in range(end):
            if _should_swap(ordered_shows[index], ordered_shows[index + 1], mode):
                ordered_shows[index], ordered_shows[index + 1] = (
                    ordered_shows[index + 1], ordered_shows[index])
                swapped = True
        if not swapped:
            break
    return ordered_shows, passes


def book(shows, code, qty_text):
    """Đặt vé hợp lệ và trả số ghế còn lại."""
    show = find_show(shows, code)
    if isinstance(qty_text, bool) or isinstance(qty_text, float):
        raise ValueError("Số vé phải từ 1 đến 10")
    try:
        quantity = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if not 1 <= quantity <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError("Suất %s chỉ còn %d ghế" % (show[0], show[3]))
    show[3] -= quantity
    return show[3]
