"""Nghiên cứu so sánh cách lưu bảng 2D (200 x 50): list lồng nhau và list phẳng."""

import sys
import timeit

ROWS = 200
COLS = 50
TARGET_ROW = 123
TARGET_COL = 37


def measure_memory():
    """Đo bộ nhớ (byte) của list lồng nhau (list ngoài + 200 list hàng) và list phẳng."""
    nested = [[None] * COLS for _ in range(ROWS)]
    flat = [None] * (ROWS * COLS)

    nested_bytes = sys.getsizeof(nested) + sum(sys.getsizeof(row) for row in nested)
    flat_bytes = sys.getsizeof(flat)
    return nested, flat, nested_bytes, flat_bytes


def measure_reads(nested, flat, repeats=1_000_000):
    """Đo thời gian (giây) cho 1.000.000 lần đọc một ô ở mỗi cách lưu."""
    t_nested = min(
        timeit.repeat(
            lambda: nested[TARGET_ROW][TARGET_COL],
            repeat=3,
            number=repeats,
        )
    )
    t_flat = min(
        timeit.repeat(
            lambda: flat[TARGET_ROW * COLS + TARGET_COL],
            repeat=3,
            number=repeats,
        )
    )
    return t_nested, t_flat


if __name__ == "__main__":
    nested_lot, flat_lot, nested_mem, flat_mem = measure_memory()
    nested_time, flat_time = measure_reads(nested_lot, flat_lot)
    print(f"Bộ nhớ list lồng nhau (200x50): {nested_mem} byte")
    print(f"Bộ nhớ list phẳng (10.000 ô):   {flat_mem} byte")
    print(f"1.000.000 lần đọc lồng nhau:    {nested_time:.6f} giây")
    print(f"1.000.000 lần đọc phẳng:        {flat_time:.6f} giây")
