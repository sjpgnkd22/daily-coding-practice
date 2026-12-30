# Day 26: Roman to Integer

## 题目

把罗马数字字符串转换成整数。例如 `"MCMXCIV"` 是 1994，`"LVIII"` 是 58。

## 做法

罗马数字的减法规则：小数字写在大数字左边时表示相减（如 `IV = 4`）。从右往左扫描最方便：

1. 记住右边相邻字符的值 `previous`。
2. 当前值小于 `previous` 时从总和里减去它，否则加上它。
3. 更新 `previous`，继续向左。

时间复杂度 O(n)，空间复杂度 O(1)。

## 运行

```bash
python3 day-26/roman_to_integer.py
```

脚本包含少量 `assert` 自测，全部通过后会打印示例结果。
