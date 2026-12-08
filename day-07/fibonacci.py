"""Day 7: fibonacci recursion.

Compute Fibonacci numbers two ways: plain recursion, which repeats
the same subproblems exponentially, and a memoized version using
functools.lru_cache, which computes each value once. Both return the
same results; the memoized one stays fast for larger n.
"""

from functools import lru_cache


def fib_recursive(n: int) -> int:
    """Return the n-th Fibonacci number by plain recursion."""
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


@lru_cache(maxsize=None)
def fib_memoized(n: int) -> int:
    """Return the n-th Fibonacci number with memoization."""
    if n < 2:
        return n
    return fib_memoized(n - 1) + fib_memoized(n - 2)


def main() -> None:
    for n in (0, 1, 5, 10, 20, 50):
        print(f"fib({n}) = {fib_memoized(n)}")


if __name__ == "__main__":
    assert fib_recursive(0) == 0
    assert fib_recursive(1) == 1
    assert fib_recursive(10) == 55
    assert fib_memoized(10) == 55
    assert fib_memoized(20) == 6765
    assert fib_memoized(50) == 12586269025
    assert all(fib_recursive(n) == fib_memoized(n) for n in range(16))
    main()
