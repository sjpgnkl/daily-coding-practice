"""Day 11: Merge overlapping intervals."""


def merge_intervals(intervals):
    """Return a new list with overlapping or touching intervals merged."""
    if not intervals:
        return []
    ordered = sorted([list(pair) for pair in intervals], key=lambda p: p[0])
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([]) == []
    assert merge_intervals([[5, 7]]) == [[5, 7]]
    assert merge_intervals([[2, 3], [1, 10]]) == [[1, 10]]
    print("All tests passed.")
