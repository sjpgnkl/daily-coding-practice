# Day 8: 斐波那契数列（Fibonacci）

## 做法

`fibonacci(n)` 用递归实现：

- 基准情形：F(0) = 0，F(1) = 1；
- 递推情形：F(n) = F(n - 1) + F(n - 2)；
- 负数输入抛 `ValueError`。

直接递归会把同一项算很多遍，复杂度是指数级的，所以用 `functools.lru_cache` 做记忆化：每个 `n` 只算一次，之后直接从缓存取，复杂度降到 O(n)。`fibonacci_sequence(count)` 生成前 `count` 项。

## 运行方法

```bash
python3 day-08/fibonacci.py
```

脚本先运行少量 `assert` 自测，通过后输出前 15 项。
