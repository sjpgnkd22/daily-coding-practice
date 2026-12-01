"""Day 1: FizzBuzz.

Print numbers 1 to 30, replacing multiples of 3 with Fizz,
multiples of 5 with Buzz, and multiples of both with FizzBuzz.
"""


def fizzbuzz(n: int) -> str:
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def main() -> None:
    for i in range(1, 31):
        print(fizzbuzz(i))


if __name__ == "__main__":
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(7) == "7"
    main()
