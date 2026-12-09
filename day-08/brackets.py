"""Day 8: stack brackets.

Check whether the brackets in a string are balanced using a stack:
push every opening bracket, and when a closing bracket appears it
must match the most recent unmatched opening bracket on top of the
stack. The string is balanced when the stack ends up empty.
"""


def is_balanced(text: str) -> bool:
    """Return True when (), [] and {} in text are correctly matched."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def main() -> None:
    samples = ["()", "()[]{}", "(]", "([)]", "{[]}", "(((", ""]
    for s in samples:
        print(f"{s!r:10} -> {is_balanced(s)}")


if __name__ == "__main__":
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(((") is False
    assert is_balanced("") is True
    assert is_balanced("a(b[c]d)e") is True
    main()
