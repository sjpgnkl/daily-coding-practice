# Day 20: Topological sort

用 Kahn 算法做拓扑排序：反复取出入度为 0 的节点并删掉它的出边，
得到一个满足全部依赖顺序的排列；若取不完所有节点，说明图中有环。
接 Day 17–19 的图主题：BFS/Dijkstra 处理路径，并查集处理连通性，
拓扑排序处理「先做哪个」的依赖顺序（如课程先修、构建顺序）。

运行：

```bash
python3 day-20/topological_sort.py
```
