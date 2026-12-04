"""Day 3: prime check.

Check whether an integer is prime using trial division up to its
square root. Only odd divisors are tested after handling 2, which
keeps the check fast enough for everyday small inputs.
"""


def is_prime(n: int) -> bool:
    """Return True when n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def main() -> None:
    samples = [2, 3, 4, 17, 18, 97, 100, 1, 0, -7]
    for sample in samples:
        print(f"{sample}: {is_prime(sample)}")


if __name__ == "__main__":
    assert is_prime(2)
    assert is_prime(3)
    assert not is_prime(4)
    assert is_prime(17)
    assert not is_prime(18)
    assert is_prime(97)
    assert not is_prime(100)
    assert not is_prime(1)
    assert not is_prime(0)
    assert not is_prime(-7)
    assert is_prime(7919)  # the 1000th prime
    assert not is_prime(7920)
    main()
