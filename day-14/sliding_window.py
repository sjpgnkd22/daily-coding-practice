"""Day 14: sliding window.

Find the largest sum of any ``k`` consecutive numbers by sliding a
fixed-size window across the list, updating the sum in O(1) per step.
Run: python3 day-14/sliding_window.py
"""


def max_window_sum(numbers: list[int], k: int) -> int:
    """Return the maximum sum of ``k`` consecutive elements.

    Raises ValueError when ``k`` is not between 1 and len(numbers).
    """
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and len(numbers)")
    window_sum = sum(numbers[:k])
    best = window_sum
    for index in range(k, len(numbers)):
        window_sum += numbers[index] - numbers[index - k]
        if window_sum > best:
            best = window_sum
    return best


def _self_test() -> None:
    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_window_sum([1, 2, 3, 4, 5], 1) == 5
    assert max_window_sum([1, 2, 3, 4, 5], 5) == 15
    assert max_window_sum([-1, -2, -3, -4], 2) == -3
    try:
        max_window_sum([1, 2], 3)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for k > len(numbers)")


if __name__ == "__main__":
    _self_test()
    print(f"max_window_sum([2, 1, 5, 1, 3, 2], 3) = {max_window_sum([2, 1, 5, 1, 3, 2], 3)}")
    print("All self-tests passed.")
