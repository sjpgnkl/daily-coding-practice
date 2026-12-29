"""Day 16: binary tree level-order traversal (BFS with a queue)."""

from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_order(root):
    """Return node values grouped by depth, left to right."""
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels


if __name__ == "__main__":
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    assert level_order(root) == [[1], [2, 3], [4, 5]]
    assert level_order(None) == []
    assert level_order(TreeNode(7)) == [[7]]
    # Skewed tree: one node per level.
    skewed = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
    assert level_order(skewed) == [[1], [2], [3]]
    print("All tests passed.")
