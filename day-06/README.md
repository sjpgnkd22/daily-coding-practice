# Day 6: word frequency

## 题目

统计一段文本中每个单词出现的次数（字典统计词频）。

## 做法

1. 按空白把文本切成单词。
2. 每个单词去掉首尾标点并转成小写，让 `Cat,` 和 `cat` 算同一个词。
3. 用字典累加计数：`counts[word] = counts.get(word, 0) + 1`。

## 运行

```bash
python3 day-06/word_frequency.py
```

脚本包含少量 `assert` 自测，全部通过后会打印几个示例的统计结果。
