"""Xếp sản phẩm Điện Máy Xanh và đo ba thuật toán."""
import random
import re
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290],
            ["DMX101", "Quạt đứng", 690],
            ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690],
            ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm sau khi kiểm tra mã, tên, giá."""
    product_code = code.strip().upper() if isinstance(code, str) else ""
    if not re.fullmatch(r"DMX[0-9]{3}", product_code):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for product in products:
        if product[0].upper() == product_code:
            raise ValueError("Mã đã có: " + product_code)

    product_name = name.strip() if isinstance(name, str) else ""
    if not product_name:
        raise ValueError("Tên sản phẩm không được để trống")
    message = "Giá phải là số nguyên từ 10 đến 100000"
    if isinstance(price_text, bool) or isinstance(price_text, float):
        raise ValueError(message)
    try:
        price = int(price_text)
    except (TypeError, ValueError):
        raise ValueError(message)
    if not 10 <= price <= 100000:
        raise ValueError(message)

    products.append([product_code, product_name, price])
    return product_code


def _comes_before(first, second):
    """So sánh giá tăng dần, cùng giá theo mã."""
    return first[2] < second[2] or (
        first[2] == second[2] and first[0] < second[0])


def sort_products(products, algorithm):
    """Trả bản chép đã xếp và số lần so sánh hai sản phẩm."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    rows = [product[:] for product in products]
    comparisons = 0

    if algorithm == "selection":
        for start in range(len(rows) - 1):
            smallest = start
            for index in range(start + 1, len(rows)):
                comparisons += 1
                if _comes_before(rows[index], rows[smallest]):
                    smallest = index
            if smallest != start:
                rows[start], rows[smallest] = rows[smallest], rows[start]

    elif algorithm == "bubble":
        for end in range(len(rows) - 1, 0, -1):
            swapped = False
            for index in range(end):
                comparisons += 1
                if _comes_before(rows[index + 1], rows[index]):
                    rows[index], rows[index + 1] = rows[index + 1], rows[index]
                    swapped = True
            if not swapped:
                break

    else:
        for index in range(1, len(rows)):
            current = rows[index]
            position = index - 1
            while position >= 0:
                comparisons += 1
                if not _comes_before(current, rows[position]):
                    break
                rows[position + 1] = rows[position]
                position -= 1
            rows[position + 1] = current

    return rows, comparisons


def bench(sizes):
    """Đo thời gian xếp bản chép với dữ liệu ngẫu nhiên dựng sẵn."""
    rng = random.Random(5)
    datasets = []
    for size in sizes:
        products = [
            ["DMX%03d" % (index % 1000), "Sản phẩm", rng.randint(10, 100000)]
            for index in range(size)
        ]
        datasets.append((size, products))

    results = []
    for size, products in datasets:
        timings = []
        for algorithm in ALGORITHMS:
            elapsed = timeit.timeit(
                lambda p=products, a=algorithm: sort_products(p, a),
                number=1)
            timings.append(elapsed * 1000)
        results.append((size, timings[0], timings[1], timings[2]))
    return results
