"""Day 16: merge sorted lists.

Merge two already-sorted lists into one sorted list with two pointers,
without sorting from scratch.
Run: python3 day-16/merge_sorted_lists.py
"""


def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    i = j = 0
    merged: list[int] = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged


def _self_test() -> None:
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge_sorted([], [1, 2]) == [1, 2]
    assert merge_sorted([1, 2], []) == [1, 2]
    assert merge_sorted([], []) == []
    assert merge_sorted([1, 1, 4], [1, 3]) == [1, 1, 1, 3, 4]
    assert merge_sorted([-5, 0], [-3, 7]) == [-5, -3, 0, 7]


if __name__ == "__main__":
    _self_test()
    print(f"merge_sorted([1, 3, 5], [2, 4, 6]) = {merge_sorted([1, 3, 5], [2, 4, 6])}")
    print("All self-tests passed.")
