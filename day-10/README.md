# Day 10: Queue with Deque

## 题目

用 `collections.deque` 实现一个先进先出（FIFO）的队列，并用它模拟打印任务的排队处理：先提交的任务先打印完成。

## 做法

队列只在两端操作：

1. 入队（enqueue）：用 `deque.append` 把新元素加到队尾。
2. 出队（dequeue）：用 `deque.popleft` 取出队首元素；队列为空时抛出 `IndexError`。
3. 查看队首（peek）：直接读取 `deque[0]`，不移除元素。

`deque` 在两端的插入和删除都是 O(1)，比用普通列表在头部删除（O(n)）更适合做队列。

## 运行

```bash
python3 day-10/queue_with_deque.py
```

脚本包含少量 `assert` 自测，全部通过后会打印打印任务的完成顺序。
