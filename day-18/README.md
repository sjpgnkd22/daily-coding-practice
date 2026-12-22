# Day 18: Greatest Common Divisor

## 题目

用欧几里得算法求两个整数的最大公约数（GCD），并在此基础上求最小公倍数（LCM）。例如 `gcd(12, 18) = 6`，`lcm(4, 6) = 12`。

## 做法

欧几里得算法的核心是 `gcd(a, b) = gcd(b, a mod b)`：

1. 先取绝对值，让负数也能得到非负结果。
2. 不断把 `(a, b)` 换成 `(b, a % b)`，直到余数为 0，此时的 `a` 就是最大公约数。
3. 最小公倍数用公式 `|a * b| / gcd(a, b)` 计算；任一数为 0 时结果为 0。

每一步余数都至少减半，时间复杂度 O(log min(a, b))。

## 运行

```bash
python3 day-18/greatest_common_divisor.py
```

脚本包含少量 `assert` 自测，全部通过后会打印示例结果。
