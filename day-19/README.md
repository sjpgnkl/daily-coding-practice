# Day 19: Union-find

用并查集（路径压缩 + 按大小合并）维护连通分量，判断两个节点是否已连通。
接 Day 17/18 的图：BFS/Dijkstra 回答「怎么走」，并查集只回答「通不通」，且合并后查询近乎 O(1)。

运行：

```bash
python3 day-19/union_find.py
```
