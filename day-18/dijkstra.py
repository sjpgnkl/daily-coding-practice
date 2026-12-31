"""Day 18: shortest paths in a weighted graph (Dijkstra)."""

import heapq


def dijkstra(graph, start):
    """Return {node: shortest distance from start} for reachable nodes.

    graph maps a node to an iterable of (neighbour, weight) pairs,
    with non-negative weights. A min-heap always expands the
    currently closest unsettled node; once a node is popped with
    its smallest distance, that distance is final.
    """
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue  # stale heap entry, a shorter path already won
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("D", 8), ("E", 10)],
        "D": [("E", 2), ("F", 6)],
        "E": [("F", 3)],
        "F": [],
        "G": [],  # isolated node
    }
    result = dijkstra(graph, "A")
    assert result == {"A": 0, "B": 4, "C": 2, "D": 9, "E": 11, "F": 14}
    assert "G" not in result
    assert dijkstra(graph, "F") == {"F": 0}
    # A direct edge is not always cheapest: A->C->B beats A->B here.
    assert dijkstra({"A": [("B", 10), ("C", 1)], "C": [("B", 1)]}, "A")["B"] == 2
    print("All tests passed.")
