# Day 1: FizzBuzz

## 做法

写一个 `fizzbuzz(n)` 函数，按顺序判断：

1. 能被 15 整除（即同时被 3 和 5 整除），返回 `FizzBuzz`；
2. 能被 3 整除，返回 `Fizz`；
3. 能被 5 整除，返回 `Buzz`；
4. 其余情况返回数字本身的字符串。

先判断 15 很关键，否则 15 会被 3 提前命中，只返回 `Fizz`。

## 运行方法

```bash
python3 day-01/fizzbuzz.py
```

程序先跑少量 `assert` 自测，通过后输出 1 到 100 的 FizzBuzz 结果。
