"""Day 22: merge intervals.

Merge overlapping intervals into a list of disjoint intervals.
Run: python3 day-22/merge_intervals.py
"""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Return the merged, disjoint intervals sorted by start."""
    if not intervals:
        return []
    ordered = sorted(intervals, key=lambda item: item[0])
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def _self_test() -> None:
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[5, 7], [1, 2]]) == [[1, 2], [5, 7]]


if __name__ == "__main__":
    _self_test()
    print(f"merge_intervals([[1, 3], [2, 6], [8, 10]]) = {merge_intervals([[1, 3], [2, 6], [8, 10]])}")
    print("All self-tests passed.")
