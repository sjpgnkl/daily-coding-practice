# Day 13: linked list reverse

原地反转单链表：用 `previous`、`current`、`following` 三个指针遍历链表，逐个把每个节点的 `next` 指向前一个节点，最后 `previous` 即为新的头节点。时间复杂度 O(n)，额外空间 O(1)。

运行：

```bash
python3 day-13/linked_list_reverse.py
```
