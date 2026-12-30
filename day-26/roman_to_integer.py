"""Day 26: roman to integer.

Convert a Roman numeral string to its integer value.
Run: python3 day-26/roman_to_integer.py
"""

_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_integer(numeral: str) -> int:
    """Return the integer value of a Roman numeral."""
    total = 0
    previous = 0
    for char in reversed(numeral):
        value = _VALUES[char]
        if value < previous:
            total -= value
        else:
            total += value
        previous = value
    return total


def _self_test() -> None:
    assert roman_to_integer("III") == 3
    assert roman_to_integer("IV") == 4
    assert roman_to_integer("IX") == 9
    assert roman_to_integer("LVIII") == 58
    assert roman_to_integer("MCMXCIV") == 1994


if __name__ == "__main__":
    _self_test()
    print(f'roman_to_integer("MCMXCIV") = {roman_to_integer("MCMXCIV")}')
    print("All self-tests passed.")
