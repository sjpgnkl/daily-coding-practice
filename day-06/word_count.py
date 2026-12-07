"""Day 6: 词频统计（word frequency）。

规则：把一段文本按空白切成单词，全部转小写，
用字典统计每个单词出现次数；按次数从高到低排序，
次数相同时按单词字母顺序排。
"""


def word_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.split():
        word = word.lower()
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    counts = word_frequency(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    text = "the cat sat on the mat and the dog sat on the rug"
    print(top_words(text, 3))


def _self_test() -> None:
    assert word_frequency("") == {}
    assert word_frequency("hello hello world") == {"hello": 2, "world": 1}
    assert word_frequency("Hello hello") == {"hello": 2}
    assert top_words("a b a c b a", 2) == [("a", 3), ("b", 2)]
    assert top_words("the cat sat on the mat and the dog sat on the rug", 3) == [
        ("the", 4),
        ("on", 2),
        ("sat", 2),
    ]


if __name__ == "__main__":
    _self_test()
    main()
