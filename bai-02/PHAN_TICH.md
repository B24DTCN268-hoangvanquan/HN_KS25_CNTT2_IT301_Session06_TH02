# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Nhập (`str`) | Hợp lệ | Bẫy / Lỗi |
|---|---|---|---|
| 1. Xem sơ đồ | Không | Sơ đồ + `Còn trống <a>/<n> ghế` | Phòng trống: đếm đúng số ghế trống |
| 2. Đặt ghế | Tên ghế (`C5`, `a5`) | `Đã đặt ghế <GHẾ>.` | Sai dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; đã đặt: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3. Hủy ghế | Tên ghế | `Đã hủy ghế <GHẾ>.` | Sai dạng / ngoài phòng như trên; ghế trống: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4. Tìm khối ghế | Số người `1..10` | `Gợi ý: <đầu> đến <cuối>` / `Không còn đủ ghế liền nhau.` | Ngoài `1..10` hoặc không phải số nguyên: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| 5. Thoát / Menu | `5` hoặc `1..5` | `Chúc quý khách xem phim vui vẻ!` | Sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

- Tạo phòng mẫu `hall = make_sample_hall()`, lặp menu `1..5` tới khi chọn `5`.
- `1`: in sơ đồ và số ghế trống (`free_count`).
- `2`, `3`: gọi `book()` hoặc `cancel()`, có lỗi thì bắt `ValueError` và in `Lỗi: ...`.
- `4`: kiểm tra `1..10`, gọi `find_block()` tìm khối ghế trống đầu tiên.
- `5`: in lời chúc và thoát; chọn sai thì báo lỗi và hỏi lại.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Cách sai `[["."] * 3] * 2`:
```text
hall_sai -> [ r0, r1 ] -> cùng trỏ tới một list [".", ".", "."]
```
`hall_sai[0] is hall_sai[1]` là `True` nên sửa 1 hàng làm đổi hết.

Cách đúng (mỗi hàng tạo một list riêng):
```text
hall_dung -> [ r0 ] -> [".", ".", "."]
             [ r1 ] -> [".", ".", "."]
```
`hall_dung[0] is hall_dung[1]` là `False`.

## 4. Công thức chỉ số và Big-O

Đổi `"C5"` sang chỉ số `(r, c)` từ `0`:
- `r = ord("C") - ord("A") = 2`
- `c = int("5") - 1 = 4`

| Thao tác | Big-O | Lý do |
|---|---|---|
| Đặt / hủy ghế | $O(1)$ | Truy cập trực tiếp `hall[r][c]` |
| Đếm ghế trống | $O(R \cdot C)$ | Duyệt hết các ô trong phòng |
| Tìm khối ghế | $O(R \cdot C)$ | Xấu nhất quét hết các ô, mỗi hàng 1 lượt |
