"""Menu dòng lệnh lịch suất chiếu Galaxy Cinema."""
from suat_chieu import add_show, book, make_shows, sort_shows


def show_menu():
    """In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def show_shows(shows):
    """In danh sách suất chiếu đã xếp."""
    for code, film, time_text, seats in shows:
        seat_text = "Hết vé" if seats == 0 else "%d ghế trống" % seats
        print("%s | %s | %s | %s" % (code, time_text, film, seat_text))


def main():
    """Chạy menu đến khi người dùng chọn thoát."""
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                mode_choice = input("Xếp theo (1-2): ").strip()
                if mode_choice == "1":
                    mode = "gio"
                elif mode_choice == "2":
                    mode = "ghe"
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                    continue
                ordered_shows, passes = sort_shows(shows, mode)
                show_shows(ordered_shows)
                print("(xếp xong sau %d lượt)" % passes)
            elif choice == "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats = input("Số ghế trống: ")
                try:
                    show_code = add_show(shows, code, film, time_text, seats)
                    print("Đã thêm suất " + show_code)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "3":
                code = input("Mã suất: ")
                quantity = input("Số vé: ")
                try:
                    seats_left = book(shows, code, quantity)
                    print("Đặt vé thành công. Còn %d ghế" % seats_left)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "4":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except EOFError:
            return


if __name__ == "__main__":
    main()
