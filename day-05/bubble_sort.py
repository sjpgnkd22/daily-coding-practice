"""Day 5: bubble sort.

Sort a list by repeatedly swapping adjacent out-of-order items.
Each pass bubbles the largest remaining value to the end; a pass with
no swaps means the list is already sorted, so we stop early.
"""


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    samples = [
        [5, 2, 9, 1, 7],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [3, 3, 1, 2],
        [],
    ]
    for sample in samples:
        print(f"bubble_sort({sample}) = {bubble_sort(sample)}")


if __name__ == "__main__":
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert bubble_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]
    main()
