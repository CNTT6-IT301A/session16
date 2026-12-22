"""Bảng giá rau củ Bách Hóa Xanh."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000],
            ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Đổi giá sang số nguyên hợp lệ."""
    message = "Giá phải là số nguyên từ 1000 đến 500000"
    if isinstance(text, bool) or isinstance(text, float):
        raise ValueError(message)
    try:
        price = int(text)
    except (TypeError, ValueError):
        raise ValueError(message)
    if not 1000 <= price <= 500000:
        raise ValueError(message)
    return price


def find_index(items, name):
    """Tìm theo tên không phân biệt hoa thường."""
    normalized_name = name.strip().casefold() if isinstance(name, str) else ""
    for index, item in enumerate(items):
        if item[0].strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối danh sách."""
    item_name = name.strip() if isinstance(name, str) else ""
    if not item_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, item_name) != -1:
        raise ValueError("Mặt hàng đã có: " + item_name)
    price = check_price(price_text)
    items.append([item_name, price])
    return item_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng và trả tên, giá cũ, giá mới."""
    item_name = name.strip() if isinstance(name, str) else ""
    index = find_index(items, item_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + item_name)
    price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = price
    return items[index][0], old_price, price


def _comes_before(first, second):
    """So sánh theo giá, rồi theo tên không phân biệt hoa thường."""
    return (first[1] < second[1]
            or (first[1] == second[1]
                and first[0].casefold() < second[0].casefold()))


def sort_by_price(items):
    """Selection sort trên bản chép độc lập cả list con."""
    ordered_items = [item[:] for item in items]
    for start in range(len(ordered_items) - 1):
        smallest = start
        for index in range(start + 1, len(ordered_items)):
            if _comes_before(ordered_items[index], ordered_items[smallest]):
                smallest = index
        if smallest != start:
            ordered_items[start], ordered_items[smallest] = (
                ordered_items[smallest], ordered_items[start])
    return ordered_items


def cheapest(items, k_text):
    """Trả k mặt hàng rẻ nhất theo thứ tự giá."""
    try:
        count = int(k_text)
    except (TypeError, ValueError):
        count = 0
    if not 1 <= count <= len(items):
        raise ValueError("Số mặt hàng phải từ 1 đến %d" % len(items))
    return sort_by_price(items)[:count]
