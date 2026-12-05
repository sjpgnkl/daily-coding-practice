"""Day 4: 冒泡排序（bubble sort）。

规则：从头到尾比较相邻元素，把大的往后换，一轮下来最大的沉到底；
重复多轮，直到某一轮没有任何交换，列表即有序。
"""


def bubble_sort(values: list[int]) -> list[int]:
    result = list(values)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    print(bubble_sort([5, 2, 9, 1, 7, 3]))


def _self_test() -> None:
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([4, 4, 1, 4]) == [1, 4, 4, 4]
    assert bubble_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]


if __name__ == "__main__":
    _self_test()
    main()
