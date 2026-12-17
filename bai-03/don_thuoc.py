"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


_ITEM_PATTERN = re.compile(r"^([A-Za-z0-9]{2,8})\s+x([1-9]\d*)$")


def _normalize_phone(phone_text):
    """Chuẩn hóa và kiểm tra số điện thoại: 10 chữ số, bắt đầu bằng 0."""
    cleaned_phone = "".join(phone_text.split())
    if len(cleaned_phone) != 10 or not cleaned_phone.isdigit() or not cleaned_phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return cleaned_phone


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"Dòng thuốc sai dạng: {text.strip() if isinstance(text, str) else ''}")

    parsed = []
    seen_codes = set()

    for raw_part in text.split(","):
        part = raw_part.strip()
        match = _ITEM_PATTERN.fullmatch(part)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        med_code = match.group(1).upper()
        quantity = int(match.group(2))
        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if med_code in seen_codes:
            raise ValueError(f"Thuốc lặp trong đơn: {med_code}")

        seen_codes.add(med_code)
        parsed.append((med_code, quantity))

    return parsed


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Kiểm tra toàn bộ dữ liệu đầu vào trước khi sinh mã đơn và ghi sổ
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    order_num = book["next"]
    order_code = f"DT{order_num:04d}"
    book["next"] = order_num + 1

    book["orders"][order_code] = {
        "phone": phone,
        "items": items,
    }
    book["by_phone"].setdefault(phone, []).append(order_code)
    return order_code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_codes = book["by_phone"].get(phone)
    if not order_codes:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_codes)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_codes = orders_of(book, phone_text)
    totals = {}

    for order_code in order_codes:
        order = book["orders"].get(order_code)
        if order:
            for med_code, quantity in order["items"]:
                totals[med_code] = totals.get(med_code, 0) + quantity

    if not totals:
        raise ValueError(f"Khách {phone_text.strip()} chưa có đơn")

    best_code = ""
    best_qty = -1
    # Duyệt theo thứ tự thuốc xuất hiện lần đầu trong totals (insertion order của dict)
    for med_code, total_qty in totals.items():
        if total_qty > best_qty:
            best_qty = total_qty
            best_code = med_code

    return best_code, best_qty


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_code = order_text.strip().upper()
    order = book["orders"].pop(order_code, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_code}")

    phone = order["phone"]
    customer_orders = book["by_phone"].get(phone, [])
    if order_code in customer_orders:
        customer_orders.remove(order_code)
    if not customer_orders:
        book["by_phone"].pop(phone, None)

    return phone