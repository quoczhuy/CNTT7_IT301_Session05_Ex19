# Phân tích và thiết kế: bãi đỗ xe điện

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `make_lot(rows, cols)` | `rows`: `int`, `cols`: `int` | `list[list[None]]` kích thước `rows × cols`, mỗi hàng là một `list` riêng | **Bẫy 1**: mỗi hàng độc lập<br>**Bẫy 2 (`(0, 3)`, `(2, -1)`, `(2.0, 3)`, `("2", 3)`)**: ném `ValueError("Kích thước bãi không hợp lệ")` |
| `find(lot, code)` | `lot`: `list[list[str \| None]]`, `code`: `str` | `tuple[int, int]` `(hàng, cột)` đầu tiên chứa `code` | Không có xe trong bãi: `None` |
| `park(lot, code)` | `lot`: `list[list]`, `code`: `str` | Ghi `code` vào ô trống đầu tiên (hàng 0 trái sang phải, rồi hàng 1...) và trả `(hàng, cột)` | **Bẫy 3 (xe trùng hoặc bãi đầy)**: trả `None`, giữ nguyên bãi<br>**Bẫy 4 (ô trống ở giữa)**: chọn đúng ô trống sớm nhất (ví dụ `(0, 1)`) |
| `leave(lot, code)` | `lot`: `list[list]`, `code`: `str` | Đặt ô của xe về `None` và trả `True` | Xe không có trong bãi: trả `False` |
| `slot_number(lot, row, col)` | `lot`: `list[list]`, `row`: `int`, `col`: `int` | `int`: số thứ tự ô (đếm từ 1) | **Bẫy 5 (`row`, `col` ngoài bãi, ví dụ `(3, 0)` trên bãi `3×4`)**: ném `IndexError("Ô ngoài bãi")` |
| `occupancy(lot)` | `lot`: `list[list]` | `list[int]`: số xe đang đỗ ở từng hàng | Bãi trống hoàn toàn: `[0, 0, ...]` |

## 2. Sơ đồ tham chiếu; kiểm chứng bằng is

- **Cách sai `bad = [[None] * 3] * 2`:** Toán tử `* 2` nhân bản **cùng một tham chiếu** tới list hàng duy nhất:

```text
bad ──► [ ref_A , ref_A ]
             │       │
             ▼       ▼
          [ None, None, None ]   (chỉ có 1 list hàng trong bộ nhớ)
```

- **Cách đúng `good = [[None] * 3 for _ in range(2)]`:** Mỗi lần lặp tạo một list hàng mới độc lập:

```text
good ──► [ ref_0 , ref_1 ]
             │       │
             ▼       ▼
   [None, None, None]  [None, None, None]   (2 list hàng tách biệt)
```

Kiểm chứng trực tiếp bằng toán tử `is`:
- `bad[0] is bad[1]` → **`True`** (sửa `bad[0][0]` làm đổi cả `bad[1][0]`).
- `good[0] is good[1]` → **`False`** (sửa `good[0][0]` không ảnh hưởng `good[1][0]`).

## 3. Công thức số ô và công thức ngược

Với bãi có `cols` cột (`0 <= row < rows`, `0 <= col < cols`, số ô `slot` đếm từ `1`):
- **Từ `(row, col)` ra `slot`:**
  $$\text{slot} = \text{row} \times \text{cols} + \text{col} + 1$$
- **Công thức ngược từ `slot` ra `(row, col)`:**
  $$\text{row} = (\text{slot} - 1) \mathbin{//} \text{cols}, \qquad \text{col} = (\text{slot} - 1) \bmod \text{cols}$$

Kiểm tra trên bãi `3 × 4` (`cols = 4`):
- `(0, 0)`: `slot = 0 * 4 + 0 + 1 = 1`; ngược lại `(1 - 1) // 4 = 0`, `(1 - 1) % 4 = 0` → `(0, 0)`.
- `(1, 0)`: `slot = 1 * 4 + 0 + 1 = 5`; ngược lại `(5 - 1) // 4 = 1`, `(5 - 1) % 4 = 0` → `(1, 0)`.
- `(2, 3)`: `slot = 2 * 4 + 3 + 1 = 12`; ngược lại `(12 - 1) // 4 = 2`, `(12 - 1) % 4 = 3` → `(2, 3)`.

## 4. Số ô phải xét trong park; duyệt một lần

- Nếu tách làm 2 bước (gọi `find(lot, code)` rồi mới duyệt tìm ô `None` đầu tiên): trong trường hợp xấu nhất (bãi đầy hoặc ô trống ở cuối và xe chưa có), mỗi việc xét $R \cdot C$ ô → tổng cộng **$2 \cdot R \cdot C$ ô**.
- **Cách duyệt một lần:** Trong một vòng lặp duy nhất duyệt từ `(0, 0)` đến `(R - 1, C - 1)`, ta vừa kiểm tra `cell == code` (nếu trùng thì trả `None` ngay), vừa ghi nhớ `first_empty` ở ô `None` đầu tiên gặp được. Khi kết thúc vòng lặp, nếu `first_empty` khác `None` thì đặt xe vào đó. Cách này chỉ duyệt bãi **tối đa $R \cdot C$ ô**.

## 5. Độ phức tạp

Bộ nhớ của bản thân bãi đỗ `lot`: **$O(R \cdot C)$**.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `make_lot(rows, cols)` | $O(R \cdot C)$ | $O(R \cdot C)$ (tạo bãi mới) |
| `find(lot, code)` | $O(R \cdot C)$ | $O(1)$ |
| `park(lot, code)` | $O(R \cdot C)$ | $O(1)$ |
| `leave(lot, code)` | $O(R \cdot C)$ | $O(1)$ |
| `slot_number(lot, row, col)` | $O(1)$ | $O(1)$ |
| `occupancy(lot)` | $O(R \cdot C)$ | $O(R)$ (list kết quả theo từng hàng) |

## Nghiên cứu mở rộng

List lồng nhau và list phẳng:
- **List lồng nhau** (`[[None] * cols for _ in range(rows)]`): gồm 1 `list` ngoài chứa `rows` con trỏ tới `rows` `list` con rời rạc trong heap. Mỗi `list` con có phần đầu (PyObject/PyListObject header) riêng nên tốn thêm bộ nhớ, nhưng truy cập `lot[r][c]` chỉ cần 2 bước tra chỉ số mảng C trực tiếp.
- **List phẳng** (`[None] * (rows * cols)` với chỉ số `r * cols + c`): chỉ cấp phát **1** `list` duy nhất chứa toàn bộ `rows * cols` tham chiếu liền nhau, tiết kiệm được toàn bộ header của `rows` list con; tuy nhiên trong Python thuần, mỗi lần đọc `flat[r * cols + c]` phải thực hiện thêm phép nhân và phép cộng số nguyên Python.

Kết quả đo bằng `python3 nghien_cuu.py` trên bãi `200 × 50` (`10.000` ô):

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---|---|
| Lồng nhau | 92.856 | 0.019378 |
| Phẳng | 80.056 | 0.031354 |

Phiên bản Python và máy đo:
- Phiên bản Python: `Python 3.14.6`
- Máy đo: `Apple M3 Pro`, `macOS 26.7.3`

Lựa chọn cho trạm sạc:
Chọn **list lồng nhau** cho ứng dụng trạm sạc. Lý do: trong Python thuần, đọc `nested[r][c]` nhanh hơn (~`0.019s` so với `0.031s` cho 1 triệu lần đọc vì không tốn phép tính `r * cols + c`), mã nguồn trực quan theo từng hàng (đặc biệt khi tính `occupancy(lot)`), và mức chênh lệch `12.800` byte (~12,5 KB) cho bãi 10.000 ô là rất nhỏ so với RAM hiện đại. *(Chỉ khi lưu bảng số nguyên/thực khổng lồ với `array`/`numpy` ở tầng C thì lưu phẳng liền nhau mới vừa tiết kiệm RAM vừa tăng tốc độ nhờ CPU cache.)*

Nguồn đã đọc:

1. Tài liệu chính thức Python — *`sys.getsizeof`* và mô hình đối tượng `list`: https://docs.python.org/3/library/sys.html#sys.getsizeof
2. Trao đổi với trợ lý AI để hiểu cấu trúc bộ nhớ của `list` lồng nhau vs `list` phẳng trong CPython và tự viết `nghien_cuu.py` để kiểm chứng bằng `sys.getsizeof` và `timeit`.
