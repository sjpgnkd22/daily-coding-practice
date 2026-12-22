"""Day 18: greatest common divisor.

Compute the GCD of two integers with the Euclidean algorithm,
and derive the least common multiple from it.
Run: python3 day-18/greatest_common_divisor.py
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of ``a`` and ``b`` (non-negative)."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of ``a`` and ``b`` (0 if either is 0)."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def _self_test() -> None:
    assert gcd(12, 18) == 6
    assert gcd(7, 5) == 1
    assert gcd(0, 9) == 9
    assert gcd(9, 0) == 9
    assert gcd(-12, 18) == 6
    assert gcd(270, 192) == 6
    assert lcm(4, 6) == 12
    assert lcm(3, 5) == 15
    assert lcm(0, 5) == 0


if __name__ == "__main__":
    _self_test()
    print(f"gcd(270, 192) = {gcd(270, 192)}, lcm(4, 6) = {lcm(4, 6)}")
    print("All self-tests passed.")
