"""Day 28: quicksort.

Sort a list with the quicksort divide-and-conquer algorithm.
Run: python3 day-28/quicksort.py
"""


def quicksort(numbers: list[int]) -> list[int]:
    """Return a new list with ``numbers`` sorted ascending."""
    if len(numbers) <= 1:
        return list(numbers)
    pivot = numbers[len(numbers) // 2]
    smaller = [value for value in numbers if value < pivot]
    equal = [value for value in numbers if value == pivot]
    larger = [value for value in numbers if value > pivot]
    return quicksort(smaller) + equal + quicksort(larger)


def _self_test() -> None:
    assert quicksort([]) == []
    assert quicksort([1]) == [1]
    assert quicksort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
    assert quicksort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


if __name__ == "__main__":
    _self_test()
    print(f"quicksort([3, 6, 8, 10, 1, 2, 1]) = {quicksort([3, 6, 8, 10, 1, 2, 1])}")
    print("All self-tests passed.")
