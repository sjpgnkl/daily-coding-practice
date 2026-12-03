"""Day 2: 回文判断（palindrome check）。

规则：忽略大小写和非字母数字字符后，正读反读相同的字符串为回文。
例如 "A man, a plan, a canal: Panama" 是回文，"hello" 不是。
"""


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "A man, a plan, a canal: Panama",
        "racecar",
        "hello",
        "No 'x' in Nixon",
        "",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


def _self_test() -> None:
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True


if __name__ == "__main__":
    _self_test()
    main()
