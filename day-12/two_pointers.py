"""Day 12: two pointers.

Remove duplicates from a sorted list in place with a slow pointer
(the write position) and a fast pointer (the read position).
Run: python3 day-12/two_pointers.py
"""


def remove_duplicates(numbers: list[int]) -> int:
    """Compact a sorted list in place; return the new length.

    The first ``k`` elements of ``numbers`` hold the unique values in
    order, where ``k`` is the returned length.
    """
    if not numbers:
        return 0
    slow = 0
    for fast in range(1, len(numbers)):
        if numbers[fast] != numbers[slow]:
            slow += 1
            numbers[slow] = numbers[fast]
    return slow + 1


def unique_values(numbers: list[int]) -> list[int]:
    """Return the unique values of a sorted list, in order."""
    values = list(numbers)
    length = remove_duplicates(values)
    return values[:length]


def _self_test() -> None:
    data = [1, 1, 2, 2, 3, 4, 4, 4, 5]
    length = remove_duplicates(data)
    assert length == 5
    assert data[:length] == [1, 2, 3, 4, 5]

    assert unique_values([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) == [0, 1, 2, 3, 4]
    assert unique_values([7]) == [7]
    assert unique_values([]) == []
    assert unique_values([5, 5, 5]) == [5]


if __name__ == "__main__":
    _self_test()
    print(f"unique_values([1, 1, 2, 2, 3, 4, 4, 4, 5]) = {unique_values([1, 1, 2, 2, 3, 4, 4, 4, 5])}")
    print("All self-tests passed.")
