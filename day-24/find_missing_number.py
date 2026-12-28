"""Day 24: find missing number.

Find the one number missing from 0..n in a list of n distinct values.
Run: python3 day-24/find_missing_number.py
"""


def find_missing_number(numbers: list[int]) -> int:
    """Return the missing value from the range 0..len(numbers)."""
    n = len(numbers)
    expected = n * (n + 1) // 2
    return expected - sum(numbers)


def _self_test() -> None:
    assert find_missing_number([3, 0, 1]) == 2
    assert find_missing_number([0, 1]) == 2
    assert find_missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert find_missing_number([]) == 0


if __name__ == "__main__":
    _self_test()
    print(f"find_missing_number([3, 0, 1]) = {find_missing_number([3, 0, 1])}")
    print("All self-tests passed.")
