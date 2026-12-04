"""Day 3: 素数判断（prime check）。

规则：素数是大于 1 且只有 1 和自身两个正因数的整数。
"""

import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if n % d == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n)]


def main() -> None:
    print(primes_up_to(100))


def _self_test() -> None:
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(100) is False
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


if __name__ == "__main__":
    _self_test()
    main()
