"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """
    Ý tưởng: Tạo bãi đỗ rows hàng x cols cột bằng list comprehension để mỗi hàng là một list riêng biệt.
    Độ phức tạp thời gian: O(R * C); bộ nhớ: O(R * C).
    """
    valid_rows = isinstance(rows, int) and not isinstance(rows, bool) and rows > 0
    valid_cols = isinstance(cols, int) and not isinstance(cols, bool) and cols > 0
    if not (valid_rows and valid_cols):
        raise ValueError("Kích thước bãi không hợp lệ")
    return [[None] * cols for _ in range(rows)]


def find(lot, code):
    """
    Ý tưởng: Duyệt từng hàng từ trên xuống, từng cột từ trái sang phải để tìm xe có mã code.
    Độ phức tạp thời gian: O(R * C); bộ nhớ phụ: O(1).
    """
    for row_index, row in enumerate(lot):
        for col_index, cell in enumerate(row):
            if cell == code:
                return row_index, col_index
    return None


def park(lot, code):
    """
    Ý tưởng: Duyệt bãi đúng một lần để vừa kiểm tra xe trùng vừa ghi nhớ ô trống đầu tiên.
    Nếu xe đã có hoặc bãi đầy thì trả về None; ngược lại xếp xe vào ô trống đầu tiên.
    Độ phức tạp thời gian: O(R * C); bộ nhớ phụ: O(1).
    """
    first_empty = None
    for row_index, row in enumerate(lot):
        for col_index, cell in enumerate(row):
            if cell == code:
                return None
            if cell is None and first_empty is None:
                first_empty = (row_index, col_index)

    if first_empty is None:
        return None

    row_index, col_index = first_empty
    lot[row_index][col_index] = code
    return first_empty


def leave(lot, code):
    """
    Ý tưởng: Tìm vị trí xe bằng find(); nếu thấy thì đặt lại ô đó thành None và trả về True.
    Độ phức tạp thời gian: O(R * C); bộ nhớ phụ: O(1).
    """
    spot = find(lot, code)
    if spot is None:
        return False
    row_index, col_index = spot
    lot[row_index][col_index] = None
    return True


def slot_number(lot, row, col):
    """
    Ý tưởng: Tính số ô (đếm từ 1) theo công thức row * cols + col + 1 sau khi kiểm tra biên.
    Độ phức tạp thời gian: O(1); bộ nhớ phụ: O(1).
    """
    if not lot or not (0 <= row < len(lot)) or not (0 <= col < len(lot[0])):
        raise IndexError("Ô ngoài bãi")
    return row * len(lot[0]) + col + 1


def occupancy(lot):
    """
    Ý tưởng: Đếm số ô khác None trên từng hàng riêng lẻ (không gộp cả bãi thành list mới).
    Độ phức tạp thời gian: O(R * C); bộ nhớ phụ: O(R) cho list kết quả.
    """
    return [sum(1 for cell in row if cell is not None) for row in lot]


if __name__ == "__main__":
    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
