"""Day 21: insertion sort.

Sort a list by growing a sorted prefix one element at a time.
Run: python3 day-21/insertion_sort.py
"""


def insertion_sort(numbers: list[int]) -> list[int]:
    """Return a new list with ``numbers`` sorted ascending."""
    result = list(numbers)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def _self_test() -> None:
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert insertion_sort([2, 2, 1]) == [1, 2, 2]


if __name__ == "__main__":
    _self_test()
    print(f"insertion_sort([3, 1, 2]) = {insertion_sort([3, 1, 2])}")
    print("All self-tests passed.")
