"""Day 9: Two-sum.

Given a list of integers and a target, return the indices of the two
numbers that add up to the target. Each input has exactly one solution,
and the same element may not be used twice.
"""


def two_sum(nums, target):
    """Return [i, j] such that nums[i] + nums[j] == target, with i < j.

    Uses a hash map from value to index, so it runs in O(n) time.
    Raises ValueError if no pair adds up to the target.
    """
    seen = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    raise ValueError("no two numbers add up to the target")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    try:
        two_sum([1, 2, 3], 100)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError when there is no solution")
    print("two_sum([2, 7, 11, 15], 9) =", two_sum([2, 7, 11, 15], 9))
    print("All tests passed.")
