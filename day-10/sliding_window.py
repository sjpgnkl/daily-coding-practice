"""Day 10: sliding window - maximum sum of a fixed-size subarray."""


def max_subarray_sum(nums, k):
    """Return the maximum sum of any contiguous subarray of length k."""
    if k <= 0:
        raise ValueError("k must be positive")
    if k > len(nums):
        raise ValueError("k must not exceed len(nums)")

    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best = max(best, window_sum)
    return best


if __name__ == "__main__":
    assert max_subarray_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_subarray_sum([1, 2, 3, 4], 1) == 4
    assert max_subarray_sum([1, 2, 3, 4], 4) == 10
    assert max_subarray_sum([-1, -2, -3], 2) == -3
    print("All tests passed.")
