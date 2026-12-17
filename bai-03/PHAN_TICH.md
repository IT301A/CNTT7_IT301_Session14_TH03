# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tạo đơn | `phone_text` (`str`), `items_text` (`str`) | `Đã tạo đơn DTxxxx.` | - SĐT sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- Dòng thuốc sai dạng (thiếu `x`, sl `< 1` hoặc `> 10`, mã ngắn/ký tự lạ/rỗng): `Lỗi: Dòng thuốc sai dạng: <phần sai>`<br>- Thuốc lặp (kể cả khác hoa/thường): `Lỗi: Thuốc lặp trong đơn: <MÃ>`<br>- Đơn lỗi không làm tăng `book["next"]` |
| 2. Tra cứu theo khách | `phone_text` (`str`), lựa chọn phụ `"1"` hoặc `"2"` (`str`) | - Chọn `1`: `Các đơn: DT0001, DT0003`<br>- Chọn `2`: `Mua nhiều nhất: VITC (4)` | - Khách chưa có đơn hoặc đã hủy hết đơn: `Lỗi: Khách <số> chưa có đơn`<br>- Chọn menu phụ khác `1`/`2`: `Lựa chọn không hợp lệ.` |
| 3. Hủy đơn | `order_text` (`str`) | `Đã hủy đơn của khách <số điện thoại>.` | - Mã đơn không tồn tại hoặc đã hủy trước đó: `Lỗi: Không có đơn <MÃ>` |
| 4. Thoát | Lựa chọn `"4"` (`str`) | `Đang lưu <số đơn> đơn. Tạm biệt!` và kết thúc | - Nhập sai lựa chọn menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo sổ đơn mẫu `book = make_book()` (chứa 3 đơn `DT0001`–`DT0003` và `next = 4`).
2. Vào vòng lặp chính:
   - Gọi `show_menu()` và đọc lựa chọn (`strip()`).
   - Nếu `"1"`: đọc số điện thoại và chuỗi thuốc, gọi `add_order(book, phone_text, items_text)`. Thành công thì in `Đã tạo đơn <mã>.`, lỗi `ValueError` thì in `Lỗi: <thông báo>`.
   - Nếu `"2"`: đọc số điện thoại, in menu phụ và đọc lựa chọn phụ:
     - `"1"`: gọi `orders_of(book, phone_text)` và in danh sách mã đơn (hoặc báo `Lỗi: ...`).
     - `"2"`: gọi `top_medicine(book, phone_text)` và in thuốc mua nhiều nhất kèm tổng số lượng (hoặc báo `Lỗi: ...`).
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Nếu `"3"`: đọc mã đơn, gọi `cancel_order(book, order_text)`. Thành công thì in `Đã hủy đơn của khách <số>.`, lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `"4"`: in `Đang lưu <len(book["orders"])> đơn. Tạm biệt!` rồi thoát vòng lặp.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Hai dict sau từng thao tác

Bắt đầu từ `make_book()`:
- `orders`: `{"DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]}, "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]}, "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]}}`
- `by_phone`: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}`
- `next`: `4`

| Thao tác | orders | by_phone |
|---|---|---|
| Tra cứu `0912345678` (chọn 1, chọn 2) | Không đổi (`DT0001`, `DT0002`, `DT0003`) | Không đổi (`0912345678 -> ["DT0001", "DT0003"]`, `0987654321 -> ["DT0002"]`) |
| Tạo đơn `0987654321` với `"PARA x1, VITC x2, para x3"` (lỗi thuốc lặp) | Không đổi (`next` vẫn là `4`) | Không đổi |
| Tạo đơn `0987654321` với `"AMOX 2"` (lỗi sai dạng) | Không đổi (`next` vẫn là `4`) | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- **Vì sao tạo mã đơn sau khi đã kiểm tra xong dữ liệu:** Nếu sinh mã đơn (`DTxxxx`) và tăng `book["next"]` trước khi kiểm tra số điện thoại, định dạng dòng thuốc hay thuốc lặp, thì khi đơn lỗi bị từ chối, bộ đếm mã đơn sẽ bị nhảy số, tạo lỗ hổng mã đơn (`DT0004` bị bỏ qua) và gây khó khăn khi đối soát đơn thực tế. Kiểm tra toàn bộ hợp lệ rồi mới cấp mã đảm bảo mã đơn luôn tăng liên tục cho các đơn hợp lệ.
- **Big-O của tra đơn theo khách so với duyệt list toàn bộ đơn:** Giả sử toàn hệ thống có $N$ đơn và khách hàng tra cứu có $c$ đơn ($c \ll N$ trong chuỗi nhiều khách):
  - **Duyệt list toàn bộ đơn:** Mỗi lần tra phải quét toàn bộ danh sách đơn nên tốn $O(N)$ thời gian; nếu có $Q$ lần tra sẽ tốn $O(Q \cdot N)$.
  - **Dùng `by_phone` (`dict` ánh xạ số điện thoại -> `list` mã đơn):** Tra cứu danh sách mã đơn của khách chỉ mất $O(1)$ tra cứu khóa và $O(c)$ lấy/duyệt các đơn của riêng khách đó; $Q$ lần tra tốn khoảng $O(Q \cdot c)$, nhanh hơn nhiều khi $N$ lớn (như 30.000 đơn của 3.000 khách).
```[cite: 7, 8, 9, 11, 12]