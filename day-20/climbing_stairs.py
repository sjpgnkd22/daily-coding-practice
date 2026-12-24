"""Day 20: climbing stairs.

Count the ways to climb ``n`` stairs when each step moves up
1 or 2 stairs, using dynamic programming with two variables.
Run: python3 day-20/climbing_stairs.py
"""


def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb ``n`` stairs."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    prev, curr = 1, 1  # ways(0), ways(1)
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def _self_test() -> None:
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89


if __name__ == "__main__":
    _self_test()
    print(f"climb_stairs(10) = {climb_stairs(10)}")
    print("All self-tests passed.")
