# PHÂN TÍCH – CELLPHONES PRE-ORDER CLI

## 1. Mục tiêu và cấu trúc dữ liệu

Chương trình quản lý thứ tự khách đặt cọc bằng **danh sách liên kết đơn**. Mỗi `Node` lưu mã khách (`ma_khach`) và con trỏ `next`. `PreorderList` quản lý hai đầu `head`, `tail` cùng biến `size`. Không dùng list Python để lưu dữ liệu nghiệp vụ.

- `head`: node đầu tiên; `None` khi danh sách rỗng.
- `tail`: node cuối cùng; `None` khi danh sách rỗng.
- `tail.next` luôn là `None`.
- Vị trí người dùng nhập bắt đầu từ 1.

## 2. Input / Output từng chức năng

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| Xem toàn bộ | Chọn `1` ở menu phụ | Chuỗi `KH101 -> ... -> None` và `Tổng: n khách` | Danh sách rỗng hiển thị `None`, tổng 0 |
| Xem một trang | Chọn `2`, nhập vị trí bắt đầu | Tối đa 3 dòng `vị trí. mã khách` | Vị trí không phải số nguyên hoặc ngoài `1..n`: thông báo vị trí không hợp lệ |
| Khách đặt cọc | Mã khách dạng `KH` + 3 chữ số | Thêm cuối, thông báo vị trí `n+1` | Mã sai dạng hoặc trùng mã: báo lỗi, không thay đổi danh sách |
| Chèn ưu tiên | Mã khách, vị trí `1..n+1` | Chèn đúng vị trí và thông báo | Kiểm tra mã trước vị trí; mã sai/trùng được báo trước. Vị trí sai không đổi danh sách |
| Hủy suất | Vị trí `1..n` | Báo mã khách đã hủy | Danh sách rỗng hoặc vị trí sai: báo lỗi, không đổi danh sách |
| Thoát | Chọn `5` | In thông báo thoát và kết thúc | Lựa chọn menu khác `1..5`: báo không hợp lệ, quay lại menu |

## 3. Luồng chương trình

1. Tạo danh sách mẫu `KH101` đến `KH105`.
2. Lặp menu chính cho đến khi chọn `5`.
3. Chức năng xem mở menu phụ; lựa chọn `1` xem toàn bộ, `2` xem tối đa 3 khách từ vị trí nhập.
4. Chức năng thêm: chuẩn hóa mã thành chữ hoa, kiểm tra định dạng, kiểm tra trùng, sau đó thêm cuối.
5. Chức năng chèn: kiểm tra mã và mã trùng trước; sau đó kiểm tra vị trí từ 1 đến `n+1`.
6. Chức năng hủy: kiểm tra danh sách rỗng trước, sau đó kiểm tra vị trí từ 1 đến `n`.
7. Mọi lỗi nhập liệu đều được xử lý tại menu, không làm dừng chương trình.

## 4. Sơ đồ con trỏ

Ký hiệu `A -> B` là `A.next` trỏ đến `B`.

### 4.1. Chèn vào vị trí 1

Trước:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
                  ^
                 tail
```

Thao tác: `new.next = head`, sau đó `head = new`.

Sau:

```text
head
 |
 v
[N] -> [A] -> [B] -> [C] -> None
                         ^
                        tail
```

Nếu danh sách rỗng, `new.next = None`, đồng thời `head = tail = new`.

### 4.2. Chèn vào giữa (ví dụ vị trí 2)

Trước:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
                  ^
                 tail
```

Tìm node đứng trước vị trí chèn (`A`), rồi thực hiện:
`new.next = A.next`; `A.next = new`.

Sau:

```text
head
 |
 v
[A] -> [N] -> [B] -> [C] -> None
                         ^
                        tail
```

`head` và `tail` không đổi.

### 4.3. Chèn vào vị trí n + 1

Trước:

```text
head
 |
 v
[A] -> [B] -> None
       ^
      tail
```

Thao tác: `tail.next = new`; `tail = new`.

Sau:

```text
head
 |
 v
[A] -> [B] -> [N] -> None
              ^
             tail
```

### 4.4. Hủy vị trí n

Trước:

```text
head
 |
 v
[A] -> [B] -> [C] -> None
              ^
             tail
```

Tìm node đứng trước (`B`), gán `B.next = C.next` (là `None`), rồi `tail = B`.

Sau:

```text
head
 |
 v
[A] -> [B] -> None
       ^
      tail
```

Nếu hủy node duy nhất, cả `head` và `tail` đều phải trở về `None`.

## 5. Số node phải đi qua và độ phức tạp

Với vị trí `k` tính từ 1:

- `get(k)`: đi qua `k-1` liên kết để đến node thứ k.
- `insert_at(k)`: chèn đầu cần 0 node; chèn giữa/cuối cần tìm node trước vị trí, tối đa `k-2` bước (trường hợp cuối có thể dùng trực tiếp `tail`).
- `remove_at(k)`: hủy đầu cần 0 node; trường hợp khác cần tìm node `k-1`, tối đa `k-2` bước.
- `page(start)`: đi qua `start-1` liên kết để đến đầu trang, sau đó duyệt tối đa 3 node.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `get(k)` | O(n) | O(1) |
| `insert_at(k)` | O(n) | O(1) |
| `remove_at(k)` | O(n) | O(1) |
| `page(start)` | O(n) | O(1) ngoài tối đa 3 dòng kết quả |

Chèn cuối bằng `tail` là O(1); thêm cuối bằng danh sách liên kết đơn không có `tail` phải duyệt O(n).

### So sánh chèn vị trí 1 với list Python

- Danh sách liên kết đơn: tạo node mới, nối `new.next = head`, cập nhật `head`; O(1), không phải dời node cũ.
- Python `list`: `insert(0, value)` phải dịch chuyển các phần tử hiện có sang phải; O(n).

## 6. Bất biến cần duy trì

1. Danh sách rỗng khi và chỉ khi `head is None` và `tail is None`, `size == 0`.
2. Danh sách không rỗng thì `head` và `tail` đều khác `None`.
3. `tail.next is None`.
4. `size` bằng số node có thể duyệt từ `head`.
5. Mỗi mã khách xuất hiện tối đa một lần.
