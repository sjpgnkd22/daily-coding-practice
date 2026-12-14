# Day 13: Reverse Linked List

## 题目

给定一个单链表的头节点，把链表原地反转并返回新的头节点。例如 `1 -> 2 -> 3 -> 4 -> 5` 反转后为 `5 -> 4 -> 3 -> 2 -> 1`。

## 做法

用三个指针一次遍历完成反转：

1. `previous` 指向已经反转好的部分（初始为空）。
2. `node` 指向当前节点；先把 `node.next` 存到 `following`，再把 `node.next` 改为指向 `previous`。
3. 然后 `previous` 前移到 `node`，`node` 前移到 `following`，继续下一轮。
4. 遍历结束时 `previous` 就是新的头节点。

每个节点只访问一次，时间复杂度 O(n)，额外空间 O(1)。脚本里还附了 `build_list` 和 `to_list` 两个小工具，方便用普通列表构造链表、检查结果。

## 运行

```bash
python3 day-13/reverse_linked_list.py
```

脚本包含少量 `assert` 自测，全部通过后会打印示例结果。
