# Day 2: 回文判断（palindrome check）

## 做法

忽略大小写和非字母数字字符（空格、标点等），把字符串清洗后与它的反转比较；
相等即为回文。清洗用 `str.isalnum()` 过滤字符，`str.lower()` 统一大小写，
反转用切片 `[::-1]`。

## 运行方法

```bash
python3 day-02/palindrome.py
```

脚本先运行少量 `assert` 自测，通过后输出几个示例的判断结果。
