"""Day 6: word frequency.

Count how often each word appears in a piece of text. Words are
lowercased and stripped of surrounding punctuation, so "Cat," and
"cat" count as the same word.
"""

import string


def word_frequency(text: str) -> dict[str, int]:
    """Return a dict mapping each word to its occurrence count."""
    counts: dict[str, int] = {}
    for raw in text.split():
        word = raw.strip(string.punctuation).lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    samples = [
        "the cat sat on the mat",
        "Cat, cat! CAT?",
        "one two two three three three",
        "",
    ]
    for sample in samples:
        print(f"word_frequency({sample!r}) = {word_frequency(sample)}")


if __name__ == "__main__":
    assert word_frequency("the cat sat on the mat") == {
        "the": 2,
        "cat": 1,
        "sat": 1,
        "on": 1,
        "mat": 1,
    }
    assert word_frequency("Cat, cat! CAT?") == {"cat": 3}
    assert word_frequency("one two two three three three") == {
        "one": 1,
        "two": 2,
        "three": 3,
    }
    assert word_frequency("") == {}
    main()
