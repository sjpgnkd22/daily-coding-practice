"""Day 15: caesar cipher.

Encrypt and decrypt text by shifting each letter by a fixed amount
in the alphabet; non-letters are left unchanged.
Run: python3 day-15/caesar_cipher.py
"""


def shift_text(text: str, shift: int) -> str:
    """Shift every ASCII letter in ``text`` by ``shift`` positions."""
    shift %= 26
    result: list[str] = []
    for char in text:
        if "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(char)
    return "".join(result)


def encrypt(text: str, shift: int) -> str:
    """Encrypt ``text`` with a Caesar shift."""
    return shift_text(text, shift)


def decrypt(text: str, shift: int) -> str:
    """Decrypt a Caesar-encrypted ``text``."""
    return shift_text(text, -shift)


def _self_test() -> None:
    assert encrypt("hello", 3) == "khoor"
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"
    assert encrypt("xyz", 3) == "abc"
    assert decrypt("khoor", 3) == "hello"
    assert decrypt(encrypt("Attack at dawn!", 7), 7) == "Attack at dawn!"
    assert encrypt("abc", 26) == "abc"


if __name__ == "__main__":
    _self_test()
    print(f"encrypt('Hello, World!', 3) = {encrypt('Hello, World!', 3)}")
    print("All self-tests passed.")
