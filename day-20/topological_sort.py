"""Day 20: topological sort (Kahn's algorithm)."""

from collections import deque


def topological_sort(graph):
    """Return nodes in dependency order, or None if the graph has a cycle.

    graph maps each node to the nodes that depend on it (edges node -> next),
    so every node appears before the nodes it points to.
    """
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for nxt in neighbours:
            indegree.setdefault(nxt, 0)
            indegree[nxt] += 1

    queue = deque(node for node, deg in indegree.items() if deg == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == len(indegree) else None


if __name__ == "__main__":
    # Course prerequisites: take "math" before "physics" and "cs", etc.
    graph = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering", "ai"],
        "engineering": [],
        "ai": [],
    }
    order = topological_sort(graph)
    assert order is not None and len(order) == 5
    pos = {node: i for i, node in enumerate(order)}
    for node, neighbours in graph.items():
        for nxt in neighbours:
            assert pos[node] < pos[nxt]

    # A cycle has no valid order.
    assert topological_sort({"a": ["b"], "b": ["a"]}) is None
    assert topological_sort({}) == []
    print("All tests passed.")
