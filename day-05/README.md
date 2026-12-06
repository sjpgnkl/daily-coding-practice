# Day 5: 二分查找（binary search）

## 做法

`binary_search(values, target)` 要求列表已排序，用左右边界 `lo`、`hi` 维护查找范围：

1. 取中间下标 `mid`，中间值等于目标就返回下标；
2. 中间值小于目标，目标只能在右半边，`lo = mid + 1`；
3. 中间值大于目标，目标只能在左半边，`hi = mid - 1`；
4. 范围为空（`lo > hi`）还没找到，返回 `-1`。

每比较一次，查找范围缩小一半，时间复杂度是 O(log n)。

## 运行方法

```bash
python3 day-05/binary_search.py
```

脚本先运行少量 `assert` 自测，通过后输出在示例列表里查找 23 和 7 的结果。
