"""Day 8: 斐波那契数列（Fibonacci）。

规则：F(0) = 0，F(1) = 1，之后每一项是前两项之和。
用递归实现，并用字典做记忆化，避免重复计算同一项。
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_sequence(count: int) -> list[int]:
    return [fibonacci(n) for n in range(count)]


def main() -> None:
    print(fibonacci_sequence(15))


def _self_test() -> None:
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert fibonacci_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    try:
        fibonacci(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")


if __name__ == "__main__":
    _self_test()
    main()
