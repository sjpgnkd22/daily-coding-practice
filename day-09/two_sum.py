"""Day 9: two sum (hash table).

Given a list of integers and a target, return the indices of the two
numbers that add up to the target.
Run: python3 day-09/two_sum.py
"""


def two_sum(numbers: list[int], target: int) -> list[int]:
    """Return indices [i, j] with numbers[i] + numbers[j] == target."""
    seen: dict[int, int] = {}
    for index, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return []


def _self_test() -> None:
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 7) == []
    assert two_sum([], 0) == []


if __name__ == "__main__":
    _self_test()
    print(f"two_sum([2, 7, 11, 15], 9) = {two_sum([2, 7, 11, 15], 9)}")
    print(f"two_sum([3, 2, 4], 6) = {two_sum([3, 2, 4], 6)}")
    print("All self-tests passed.")
