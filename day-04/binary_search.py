"""Day 4: binary search.

Find a target value in a sorted list by repeatedly halving the search
range. Returns the index of the target, or -1 when it is not present.
Runs in O(log n) time and O(1) extra space.
"""


def binary_search(values: list[int], target: int) -> int:
    """Return the index of target in the sorted list, or -1."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def main() -> None:
    values = [1, 3, 5, 7, 9, 11, 13, 15]
    for target in (1, 7, 15, 8, 0, 99):
        print(f"binary_search({values}, {target}) = {binary_search(values, target)}")


if __name__ == "__main__":
    values = [1, 3, 5, 7, 9, 11, 13, 15]
    assert binary_search(values, 1) == 0
    assert binary_search(values, 7) == 3
    assert binary_search(values, 15) == 7
    assert binary_search(values, 8) == -1
    assert binary_search(values, 0) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    main()
