"""Menu bảng giá rau củ Bách Hóa Xanh."""
from bang_gia import add_item, cheapest, make_items, sort_by_price, update_price


def show_menu():
    """In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """In các mặt hàng kèm số thứ tự."""
    for index, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ/kg" % (index, name, price))


def main():
    """Chạy menu cho đến khi chọn thoát."""
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(sort_by_price(items))
            elif choice == "2":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                try:
                    item_name = add_item(items, name, price_text)
                    print("Đã thêm " + item_name)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "3":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá mới (đồng/kg): ")
                try:
                    item_name, old_price, new_price = update_price(
                        items, name, price_text)
                    print("Đã đổi giá %s: %d -> %d" %
                          (item_name, old_price, new_price))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "4":
                count_text = input("Số mặt hàng muốn xem: ")
                try:
                    rows = cheapest(items, count_text)
                    show_rows(rows)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "5":
                print("Đang có %d mặt hàng. Tạm biệt!" % len(items))
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            return


if __name__ == "__main__":
    main()
