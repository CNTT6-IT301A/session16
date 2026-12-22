"""Menu xếp sản phẩm theo giá Điện Máy Xanh."""
from xep_san_pham import ALGORITHMS, add_product, bench, make_products, sort_products


def show_menu():
    """In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def show_products(products):
    """In danh sách sản phẩm."""
    for code, name, price in products:
        print("%s | %s | %d nghìn" % (code, name, price))


def main():
    """Chạy menu đến khi chọn thoát."""
    products = make_products()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                print("1. Selection sort")
                print("2. Bubble sort")
                print("3. Insertion sort")
                algorithm_choice = input("Chọn thuật toán (1-3): ").strip()
                if algorithm_choice not in ("1", "2", "3"):
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                    continue
                algorithm = ALGORITHMS[int(algorithm_choice) - 1]
                rows, comparisons = sort_products(products, algorithm)
                show_products(rows)
                print("Số phép so sánh: %d" % comparisons)
            elif choice == "2":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
                try:
                    product_code = add_product(products, code, name, price_text)
                    print("Đã thêm " + product_code)
                except ValueError as error:
                    print("Lỗi: " + str(error))
            elif choice == "3":
                print("n | selection (ms) | bubble (ms) | insertion (ms)")
                for size, selection_ms, bubble_ms, insertion_ms in bench(
                        [500, 1000, 2000]):
                    print("%d | %.1f | %.1f | %.1f" %
                          (size, selection_ms, bubble_ms, insertion_ms))
            elif choice == "4":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except EOFError:
            return


if __name__ == "__main__":
    main()
