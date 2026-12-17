"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            phone_text = input("Số điện thoại: ")
            items_text = input("Thuốc: ")
            try:
                order_code = add_order(book, phone_text, items_text)
                print(f"Đã tạo đơn {order_code}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            phone_text = input("Số điện thoại: ")
            print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
            sub_choice = input("Chọn: ").strip()
            if sub_choice == "1":
                try:
                    order_codes = orders_of(book, phone_text)
                    print(f"Các đơn: {', '.join(order_codes)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            elif sub_choice == "2":
                try:
                    med_code, total_qty = top_medicine(book, phone_text)
                    print(f"Mua nhiều nhất: {med_code} ({total_qty})")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "3":
            order_text = input("Mã đơn: ")
            try:
                phone = cancel_order(book, order_text)
                print(f"Đã hủy đơn của khách {phone}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()