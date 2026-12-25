"""Day 12: anagram check.

Two strings are anagrams when they contain the same characters
with the same frequencies, ignoring case and spaces.
"""

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """Return True when first and second are anagrams."""
    def normalize(text: str) -> Counter:
        return Counter(ch for ch in text.lower() if not ch.isspace())

    return normalize(first) == normalize(second)


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert not is_anagram("hello", "world")
    assert not is_anagram("abc", "abcc")
    assert is_anagram("", "")
    print("All tests passed.")
