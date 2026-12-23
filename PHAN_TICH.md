# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

Mỗi hành khách là list `[mã vé, nhóm, ghế]`. Mã vé được chuẩn hóa thành chữ hoa; nhóm được chuẩn hóa về một trong ba nhóm; ghế được chuẩn hóa thành `<hàng><chữ>` (ví dụ `25d` → `25D`).

| Chức năng / hàm | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `parse_seat(text)` | `text: str` | Trả `(hàng, chữ)`, ví dụ `" 31f "` → `(31, "F")`; hàng 1–40, chữ A–F | Ghế không đúng dạng, hàng ngoài 1–40, chữ ngoài A–F: `ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")` |
| `group_rank(name)` | `name: str` | Trả hạng `0`, `1`, `2` tương ứng `Hỗ trợ đặc biệt`, `SkyBoss`, `Thường`; không phân biệt hoa thường | Sai nhóm: `ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")` |
| Check-in — `check_in(passengers, ticket, group, seat)` | `passengers`: list hành khách đang chờ; `ticket`, `group`, `seat`: `str` | Chuẩn hóa vé/nhóm/ghế, kiểm tra trùng, thêm `[mã, nhóm, ghế]` vào cuối `passengers`; trả mã vé đã viết hoa. Giao diện in `Đã check-in <mã>` | Mã sai: `Mã vé phải có dạng VJ và 4 chữ số`; vé đã check-in: `Hành khách đã check-in: <mã>`; nhóm sai: lỗi nhóm; ghế sai: lỗi ghế; ghế đã có người: `Ghế <ghế> đã có người`. Không thêm hành khách nếu có lỗi (Bẫy 2, 3) |
| `boarding_order(passengers)` | `passengers`: list hành khách | Trả **list mới** đã xếp theo thứ tự lên máy bay; `passengers` gốc không đổi (Bẫy 5) | Dữ liệu hành khách không hợp lệ sẽ làm `group_rank`/`parse_seat` ném lỗi; dữ liệu chuẩn không có lỗi |
| Xem thứ tự — chức năng 1 | Không nhập gì | In `1. <mã> | <nhóm> | ghế <ghế>`, ... theo thứ tự lên máy bay | Không còn khách: `Không còn khách chờ` |
| `board(passengers, k_text)` | `passengers`: list; `k_text: str` | Kiểm tra `k` trong khoảng 1–số khách đang chờ, lấy `k` khách đầu theo thứ tự lên máy bay, xóa họ khỏi `passengers`; trả list mã vé theo thứ tự mời. Giao diện in `Mời lên máy bay: <mã>, <mã>` | `k` không phải số nguyên 1–n hoặc chữ: `Số khách phải từ 1 đến <n>`. Không xóa khách nếu `k` sai (Bẫy 4) |
| Thoát — lựa chọn `4` | Lựa chọn menu `"4"` | In `Còn <n> khách chờ. Tạm biệt!` và kết thúc | Không có |
| Menu chính | Lựa chọn `str` từ bàn phím | `1` xem, `2` check-in, `3` mời khách, `4` thoát | Lựa chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Mọi lỗi nghiệp vụ được `main.py` bắt bằng `ValueError` và in `Lỗi: <thông báo>`. Các hàm trong `len_may_bay.py` không gọi `input()`/`print()`.

## 2. Luồng chương trình

```text
passengers = make_passengers()
lặp:
    in menu chính
    đọc lựa chọn 1-4
    nếu 1:
        thu_tu = boarding_order(passengers)      # bản chép, không sửa danh sách chờ
        nếu rỗng: in "Không còn khách chờ"
        nếu không: in từng dòng "i. mã | nhóm | ghế ghế"
    nếu 2:
        đọc mã vé, nhóm, ghế
        gọi check_in(passengers, mã, nhóm, ghế)
        nếu lỗi: in "Lỗi: ..." ; nếu thành công: in "Đã check-in <mã>"
    nếu 3:
        đọc số khách
        gọi board(passengers, số_khách)
        nếu lỗi: in "Lỗi: ..." ; nếu thành công: in "Mời lên máy bay: <danh sách mã>"
    nếu 4:
        in "Còn <n> khách chờ. Tạm biệt!"; dừng
    nếu khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Ghi chú dữ liệu:

- `check_in` chuẩn hóa vé về chữ hoa, nhóm về tên chuẩn, ghế về dạng hàng + chữ in hoa.
- `boarding_order` sao chép `passengers` rồi mới Insertion sort, nên chức năng xem không làm thay đổi danh sách check-in.
- `board` lấy thứ tự từ `boarding_order`, sau đó xóa đúng các mã vừa mời khỏi `passengers`.

## 3. Khóa so sánh ba tiêu chí

Với hành khách `p = [mã, nhóm, ghế]`, khóa cần so sánh theo thứ tự ưu tiên:

1. **Nhóm:** `Hỗ trợ đặc biệt` (0) trước `SkyBoss` (1) trước `Thường` (2) — tăng dần.
2. **Hàng:** hàng lớn hơn lên trước — giảm dần.
3. **Chữ ghế:** cùng hàng thì `A` trước `B`, ..., `F` — tăng dần.

Cách làm gọn là dùng bộ ba khóa:

```text
khóa(p) = (group_rank(p[1]), -parse_seat(p[2])[0], parse_seat(p[2])[1])
```

So sánh các bộ ba theo thứ tự từ điển (nhỏ hơn đứng trước). Dấu trừ ở hàng biến “hàng lớn trước” thành một tiêu chí tăng dần; nhóm và chữ ghế vẫn tăng dần.

Trong bài làm, em cài bằng hàm so sánh:

```text
hàm boarding_before(a, b):
    hạng_a = group_rank(a.nhóm)
    hạng_b = group_rank(b.nhóm)
    nếu hạng_a != hạng_b: trả hạng_a < hạng_b
    hàng_a, chữ_a = parse_seat(a.ghế)
    hàng_b, chữ_b = parse_seat(b.ghế)
    nếu hàng_a != hàng_b: trả hàng_a > hàng_b
    trả chữ_a < chữ_b
```

Hai cách cho cùng kết quả. Ví dụ: `VJ1002` (SkyBoss, 2A) đứng trước `VJ1006` (SkyBoss, 1C) vì hàng 2 lớn hơn hàng 1; `VJ1005` (Thường, 31A) đứng trước `VJ1003` (Thường, 31F) vì cùng hàng 31, chữ A nhỏ hơn F.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật

```text
hàm boarding_order(passengers):
    a = chép sâu passengers thành list mới
    với i = 1 .. len(a)-1:
        khóa = a[i]
        j = i - 1
        trong khi j >= 0 và boarding_before(khóa, a[j]):
            a[j+1] = a[j]
            j -= 1
        a[j+1] = khóa
    trả a
```

- Phần `a[0..i-1]` luôn đã xếp trước khi chèn `a[i]`.
- Chỉ dịch các khách đứng trước nhưng phải nhường chỗ cho khách mới; gặp khách không đứng sau khách mới thì dừng.
- Không dùng `sort()` hay `sorted()`; dùng vòng lặp dịch và gán thủ công.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    S([Bắt đầu boarding_order]) --> C[Chép passengers thành list mới a]
    C --> I[i = 1]
    I --> C1{i < len(a)?}
    C1 -- Không --> R([Trả a])
    C1 -- Có --> K["khóa = a[i], j = i - 1"]
    K --> C2{"j >= 0 và boarding_before(khóa, a[j])?"}
    C2 -- Đúng --> SH["a[j+1] = a[j], j -= 1"]
    SH --> C2
    C2 -- Sai --> P["a[j+1] = khóa"]
    P --> N[i += 1]
    N --> C1
```

### 4.3. Chạy tay trên 6 khách mẫu

Thứ tự check-in ban đầu là `VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006`. Khóa xếp: nhóm tăng dần, hàng giảm dần, chữ ghế tăng dần.

| Bước | Khách vừa chèn | Khách bị dịch sang phải | List sau bước |
|---:|---|---|---|
| 1 | `VJ1001` (Thường, 12C) | Không | `[VJ1001]` |
| 2 | `VJ1002` (SkyBoss, 2A) | `VJ1001` | `[VJ1002, VJ1001]` |
| 3 | `VJ1003` (Thường, 31F) | `VJ1001` | `[VJ1002, VJ1003, VJ1001]` |
| 4 | `VJ1004` (Hỗ trợ đặc biệt, 18B) | `VJ1001`, `VJ1003`, `VJ1002` | `[VJ1004, VJ1002, VJ1003, VJ1001]` |
| 5 | `VJ1005` (Thường, 31A) | `VJ1001`, `VJ1003` | `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001]` |
| 6 | `VJ1006` (SkyBoss, 1C) | `VJ1001`, `VJ1003`, `VJ1005` | `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]` |

Kết quả in thứ tự lên máy bay:

```text
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C
```

Ở bước 4, khách `VJ1004` thuộc nhóm ưu tiên 0 nên phải vượt qua toàn bộ phần đã xếp (3 khách bị dịch) để lên đầu. Ở bước 6, `VJ1006` là SkyBoss nên vượt qua ba khách Thường nhưng dừng sau `VJ1002` cùng nhóm: hàng 1 nhỏ hơn hàng 2 nên `VJ1002` (2A) vẫn đứng trước `VJ1006` (1C).

Kiểm tra: `python kiem_tra.py` đạt **4/4 mục**; `python main.py` chạy đúng kịch bản phím, kể cả dữ liệu sai và menu sai.
