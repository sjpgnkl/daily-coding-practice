# Day 6: 词频统计（word frequency）

## 做法

`word_frequency(text)` 用字典统计单词出现次数：

1. 按空白切分文本得到单词；
2. 全部转小写，让 `Hello` 和 `hello` 算同一个词；
3. `counts.get(word, 0) + 1` 累计每个单词的次数。

`top_words(text, n)` 取出现次数最多的前 `n` 个单词：先按次数降序排，次数相同时按单词字母顺序排，保证结果稳定。

## 运行方法

```bash
python3 day-06/word_count.py
```

脚本先运行少量 `assert` 自测，通过后输出示例文本里出现最多的 3 个单词。
