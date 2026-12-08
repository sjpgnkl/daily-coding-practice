"""Day 7: 括号匹配（balanced brackets）。

规则：用栈检查一串括号是否配对正确。
遇到左括号就入栈，遇到右括号就看栈顶是不是对应的左括号：
是就出栈，不是或栈已空就不匹配；最后栈为空才算全部配对。
支持 ()、[]、{} 三种括号，其他字符忽略。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def main() -> None:
    for sample in ["()[]{}", "([)]", "{[()]}", "(((", "a + (b * [c - d])"]:
        print(sample, is_balanced(sample))


def _self_test() -> None:
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("([)]") is False
    assert is_balanced("((") is False
    assert is_balanced("))") is False
    assert is_balanced("{[}") is False
    assert is_balanced("a + (b * [c - d])") is True
    assert is_balanced("a + (b * [c - d)}") is False


if __name__ == "__main__":
    _self_test()
    main()
