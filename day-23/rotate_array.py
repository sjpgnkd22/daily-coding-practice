"""Day 23: rotate array.

Rotate a list to the right by k positions.
Run: python3 day-23/rotate_array.py
"""


def rotate_array(numbers: list[int], k: int) -> list[int]:
    """Return ``numbers`` rotated right by ``k`` positions."""
    if not numbers:
        return []
    k %= len(numbers)
    if k == 0:
        return list(numbers)
    return numbers[-k:] + numbers[:-k]


def _self_test() -> None:
    assert rotate_array([], 3) == []
    assert rotate_array([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate_array([1, 2, 3], 3) == [1, 2, 3]
    assert rotate_array([1, 2, 3], 4) == [3, 1, 2]


if __name__ == "__main__":
    _self_test()
    print(f"rotate_array([1, 2, 3, 4, 5], 2) = {rotate_array([1, 2, 3, 4, 5], 2)}")
    print("All self-tests passed.")
