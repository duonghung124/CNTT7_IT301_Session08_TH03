"""Giao diện dòng lệnh CellphoneS Pre-order CLI."""

from dat_coc import PreorderList, make_list


def read_position(prompt, minimum, maximum):
    """Đọc vị trí nguyên; trả None nếu sai và in thông báo thống nhất."""
    raw = input(prompt).strip()
    try:
        position = int(raw)
    except ValueError:
        print(f"Vị trí không hợp lệ. Vui lòng nhập từ {minimum} đến {maximum}.")
        return None
    if position < minimum or position > maximum:
        print(f"Vị trí không hợp lệ. Vui lòng nhập từ {minimum} đến {maximum}.")
        return None
    return position


def view_menu(preorders):
    while True:
        print("1. Toàn bộ  2. Một trang 3 khách")
        choice = input("Chọn cách xem: ").strip()
        if choice == "1":
            print(preorders.to_text())
            print(f"Tổng: {len(preorders)} khách")
            return
        if choice == "2":
            if len(preorders) == 0:
                print("Danh sách trống.")
                return
            position = read_position("Từ vị trí: ", 1, len(preorders))
            if position is None:
                return
            for line in preorders.page(position, 3):
                print(line)
            return
        print("Lựa chọn không hợp lệ.")
        return


def add_customer(preorders):
    code = input("Mã khách: ").strip().upper()
    if not PreorderList.valid_code(code):
        print("Mã khách không hợp lệ.")
        return
    if preorders.contains(code):
        print(f"Mã khách {code} đã tồn tại.")
        return
    position = preorders.append(code)
    print(f"Đã nhận cọc của {code}, vị trí {position}.")


def insert_priority(preorders):
    code = input("Mã khách: ").strip().upper()
    if not PreorderList.valid_code(code):
        print("Mã khách không hợp lệ.")
        return
    if preorders.contains(code):
        print(f"Mã khách {code} đã tồn tại.")
        return
    position = read_position("Vị trí chèn: ", 1, len(preorders) + 1)
    if position is None:
        return
    preorders.insert_at(position, code)
    print(f"Đã chèn khách {code} vào vị trí {position}.")


def cancel_customer(preorders):
    if len(preorders) == 0:
        print("Danh sách trống, không có suất để hủy.")
        return
    position = read_position("Vị trí cần hủy: ", 1, len(preorders))
    if position is None:
        return
    code = preorders.remove_at(position)
    print(f"Đã hủy suất của {code} tại vị trí {position}.")


def main():
    preorders = make_list()
    while True:
        print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
        print("1. Xem danh sách")
        print("2. Khách đặt cọc")
        print("3. Chèn khách ưu tiên")
        print("4. Hủy suất theo vị trí")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(preorders)
        elif choice == "2":
            add_customer(preorders)
        elif choice == "3":
            insert_priority(preorders)
        elif choice == "4":
            cancel_customer(preorders)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
