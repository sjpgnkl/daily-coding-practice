"""Day 5: 二分查找（binary search）。

规则：在已排序的列表里查找目标值：每次取中间元素比较，
目标更小就去左半边，目标更大就去右半边，直到找到或范围为空。
返回目标的下标，找不到返回 -1。
"""


def binary_search(values: list[int], target: int) -> int:
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(binary_search(numbers, 23))
    print(binary_search(numbers, 7))


def _self_test() -> None:
    assert binary_search([], 1) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5


if __name__ == "__main__":
    _self_test()
    main()
