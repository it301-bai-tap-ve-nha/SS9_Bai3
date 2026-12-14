"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_menu(customers):
    """Menu phụ chức năng 1: xem toàn bộ hoặc một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    sub_choice = input("Chọn cách xem: ").strip()
    match sub_choice:
        case "1":
            print(customers.to_text())
            print(f"Tổng: {customers.count()} khách")
        case "2":
            start_text = input("Từ vị trí: ")
            try:
                items = page(customers, start_text)
                for pos, code in items:
                    print(f"{pos}. {code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                view_menu(customers)
            case "2":
                raw_code = input("Mã khách: ")
                try:
                    code, pos = deposit(customers, raw_code)
                    print(f"Đã nhận cọc của {code}, vị trí {pos}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                raw_code = input("Mã khách: ")
                raw_pos = input("Vị trí: ")
                try:
                    code, pos = prioritize(customers, raw_code, raw_pos)
                    print(f"Đã chèn {code} vào vị trí {pos}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                raw_pos = input("Vị trí hủy: ")
                try:
                    code, pos = cancel_at(customers, raw_pos)
                    print(f"Đã hủy suất của {code} (vị trí {pos}).")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()