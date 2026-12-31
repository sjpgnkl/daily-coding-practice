# Day 18: Dijkstra shortest path

用最小堆实现 Dijkstra 算法，求带权图里从起点到各节点的最短距离（权重非负）。
接 Day 17 的 BFS：无权图里队列逐层扩展就够了，边有权重时要按当前距离最小者优先扩展。

运行：

```bash
python3 day-18/dijkstra.py
```
