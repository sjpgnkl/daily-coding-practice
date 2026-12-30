"""Day 17: shortest path in an unweighted graph (BFS)."""

from collections import deque


def shortest_path(graph, start, goal):
    """Return the fewest-edges path from start to goal, or None.

    graph maps a node to an iterable of its neighbours.
    BFS expands layer by layer, so the first time goal is reached
    the path found uses the minimum number of edges.
    """
    if start == goal:
        return [start]
    queue = deque([start])
    parent = {start: None}
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour in parent:
                continue
            parent[neighbour] = node
            if neighbour == goal:
                path = [goal]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                return path[::-1]
            queue.append(neighbour)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D", "E"],
        "D": ["B", "C", "F"],
        "E": ["C", "F"],
        "F": ["D", "E"],
        "G": [],  # isolated node
    }
    assert shortest_path(graph, "A", "F") == ["A", "B", "D", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None
    assert shortest_path(graph, "E", "B") == ["E", "C", "A", "B"]
    print("All tests passed.")
