"""Day 19: disjoint set union (union-find)."""


class UnionFind:
    """Track connected components with path compression and union by size."""

    def __init__(self, items):
        self.parent = {item: item for item in items}
        self.size = {item: 1 for item in items}

    def find(self, item):
        """Return the representative of item's component, compressing the path."""
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:
            self.parent[item], item = root, self.parent[item]
        return root

    def union(self, a, b):
        """Merge the components of a and b. Return True if they were separate."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(range(6))
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.union(3, 4)
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert not uf.union(0, 2)  # already in the same component
    assert uf.union(2, 3)
    assert uf.connected(0, 4)
    assert not uf.connected(0, 5)
    print("All tests passed.")
