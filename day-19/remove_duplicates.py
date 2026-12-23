"""Day 19: remove duplicates.

Remove duplicate values from a list while keeping the order in
which each value first appears.
Run: python3 day-19/remove_duplicates.py
"""


def remove_duplicates(items: list[int]) -> list[int]:
    """Return ``items`` with later duplicates dropped, order preserved."""
    seen: set[int] = set()
    result: list[int] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def _self_test() -> None:
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates([]) == []
    assert remove_duplicates([5, 5, 5]) == [5]
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


if __name__ == "__main__":
    _self_test()
    print(f"remove_duplicates([1, 2, 2, 3, 1]) = {remove_duplicates([1, 2, 2, 3, 1])}")
    print("All self-tests passed.")
