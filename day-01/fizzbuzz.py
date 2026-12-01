"""Day 1: FizzBuzz.

规则：能被 3 整除输出 Fizz，能被 5 整除输出 Buzz，
同时能被 3 和 5 整除输出 FizzBuzz，其余输出数字本身。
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
    for n in range(1, 101):
        print(fizzbuzz(n))


def _self_test() -> None:
    assert fizzbuzz(1) == "1"
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(30) == "FizzBuzz"
    assert fizzbuzz(7) == "7"
    assert [fizzbuzz(n) for n in range(1, 16)] == [
        "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
        "11", "Fizz", "13", "14", "FizzBuzz",
    ]


if __name__ == "__main__":
    _self_test()
    main()
