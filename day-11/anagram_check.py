"""Day 11: anagram check.

Decide whether two strings are anagrams of each other: the same
letters with the same counts, in a different order.
Run: python3 day-11/anagram_check.py
"""

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """Return True when both strings use exactly the same letters."""
    first_clean = first.replace(" ", "").lower()
    second_clean = second.replace(" ", "").lower()
    if len(first_clean) != len(second_clean):
        return False
    return Counter(first_clean) == Counter(second_clean)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other, keeping input order."""
    groups: dict[tuple[tuple[str, int], ...], list[str]] = {}
    for word in words:
        key = tuple(sorted(Counter(word.lower()).items()))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def _self_test() -> None:
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("triangle", "integral")
    assert not is_anagram("hello", "world")
    assert not is_anagram("abc", "abcc")
    assert is_anagram("", "")

    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    assert group_anagrams(words) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert group_anagrams([]) == []


if __name__ == "__main__":
    _self_test()
    print(f"is_anagram('listen', 'silent') = {is_anagram('listen', 'silent')}")
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    print("All self-tests passed.")
