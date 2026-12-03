"""Day 2: palindrome check.

Check whether text reads the same forwards and backwards.
By default, case is ignored and only alphanumeric characters are kept,
so punctuation and spaces do not affect the result.
"""


def normalize(text: str) -> str:
    """Keep alphanumeric characters and lowercase them."""
    return "".join(ch.lower() for ch in text if ch.isalnum())


def is_palindrome(text: str) -> bool:
    """Return True when the normalized text is a palindrome."""
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]


def main() -> None:
    samples = [
        "racecar",
        "RaceCar",
        "A man, a plan, a canal: Panama",
        "hello",
        "Python",
        "",
    ]
    for sample in samples:
        print(f"{sample!r}: {is_palindrome(sample)}")


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("RaceCar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("")
    assert not is_palindrome("hello")
    assert not is_palindrome("Python")
    main()
