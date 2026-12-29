"""Day 25: longest common prefix.

Find the longest prefix shared by every string in a list.
Run: python3 day-25/longest_common_prefix.py
"""


def longest_common_prefix(words: list[str]) -> str:
    """Return the longest string that prefixes every word."""
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def _self_test() -> None:
    assert longest_common_prefix([]) == ""
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["abc", "abc"]) == "abc"


if __name__ == "__main__":
    _self_test()
    print(f'longest_common_prefix(["flower", "flow", "flight"]) = {longest_common_prefix(["flower", "flow", "flight"])!r}')
    print("All self-tests passed.")
