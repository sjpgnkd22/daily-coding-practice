"""Day 27: matrix transpose.

Transpose a matrix: rows become columns and columns become rows.
Run: python3 day-27/matrix_transpose.py
"""


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Return the transpose of a rectangular matrix."""
    if not matrix:
        return []
    return [list(column) for column in zip(*matrix)]


def _self_test() -> None:
    assert transpose([]) == []
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1]]) == [[1]]
    assert transpose([[1, 2], [3, 4], [5, 6]]) == [[1, 3, 5], [2, 4, 6]]


if __name__ == "__main__":
    _self_test()
    print(f"transpose([[1, 2, 3], [4, 5, 6]]) = {transpose([[1, 2, 3], [4, 5, 6]])}")
    print("All self-tests passed.")
