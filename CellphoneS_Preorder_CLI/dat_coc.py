"""Cấu trúc dữ liệu và nghiệp vụ đặt cọc CellphoneS: danh sách liên kết đơn."""

import re


class Node:
    """Một node lưu mã khách và con trỏ đến node kế tiếp."""

    def __init__(self, ma_khach):
        self.ma_khach = ma_khach
        self.data = ma_khach
        self.next = None


def to_text(head):
    """Chuyển danh sách bắt đầu từ head thành chuỗi có đuôi None."""
    parts = []
    current = head
    while current is not None:
        parts.append(current.ma_khach)
        current = current.next
    return " -> ".join(parts + ["None"])


def make_list():
    """Tạo danh sách mẫu KH101 đến KH105."""
    preorder_list = PreorderList()
    for number in range(101, 106):
        preorder_list.append(f"KH{number}")
    return preorder_list


class PreorderList:
    """Danh sách liên kết đơn, quản lý đồng thời head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.head is None

    @staticmethod
    def valid_code(ma_khach):
        return isinstance(ma_khach, str) and re.fullmatch(r"KH\d{3}", ma_khach) is not None

    def contains(self, ma_khach):
        current = self.head
        while current is not None:
            if current.ma_khach == ma_khach:
                return True
            current = current.next
        return False

    def get(self, position):
        """Lấy node ở vị trí đếm từ 1; trả None nếu vị trí không hợp lệ."""
        if not isinstance(position, int) or isinstance(position, bool):
            return None
        if position < 1 or position > self.size:
            return None
        current = self.head
        for _ in range(position - 1):
            current = current.next
        return current

    def append(self, ma_khach):
        """Thêm cuối danh sách; trả về vị trí mới hoặc None nếu mã không hợp lệ/trùng."""
        if not self.valid_code(ma_khach) or self.contains(ma_khach):
            return None
        new_node = Node(ma_khach)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return self.size

    def insert_at(self, position, ma_khach):
        """Chèn tại vị trí 1..n+1; trả True nếu thành công."""
        if not self.valid_code(ma_khach) or self.contains(ma_khach):
            return False
        if not isinstance(position, int) or isinstance(position, bool):
            return False
        if position < 1 or position > self.size + 1:
            return False

        new_node = Node(ma_khach)
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
        elif position == self.size + 1:
            self.tail.next = new_node
            self.tail = new_node
        else:
            previous = self.get(position - 1)
            new_node.next = previous.next
            previous.next = new_node

        self.size += 1
        return True

    def remove_at(self, position):
        """Hủy node ở vị trí 1..n; trả mã khách bị hủy hoặc None."""
        if not isinstance(position, int) or isinstance(position, bool):
            return None
        if position < 1 or position > self.size:
            return None

        if position == 1:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
        else:
            previous = self.get(position - 1)
            removed = previous.next
            previous.next = removed.next
            if removed is self.tail:
                self.tail = previous

        self.size -= 1
        removed.next = None
        return removed.ma_khach

    def page(self, start, page_size=3):
        """Trả về các node dạng chuỗi 'vị trí. mã khách' của một trang."""
        if not isinstance(start, int) or isinstance(start, bool):
            return []
        if start < 1 or start > self.size or page_size < 1:
            return []
        current = self.get(start)
        result = []
        position = start
        while current is not None and len(result) < page_size:
            result.append(f"{position}. {current.ma_khach}")
            current = current.next
            position += 1
        return result

    def to_text(self):
        return to_text(self.head)
