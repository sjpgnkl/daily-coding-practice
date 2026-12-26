"""Day 13: linked list reversal.

Reverse a singly linked list in place by rewiring each node's
``next`` pointer, using only a constant amount of extra space.
"""


class Node:
    """A single node of a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build(values):
    """Build a linked list from an iterable and return its head."""
    head = None
    for value in reversed(list(values)):
        head = Node(value, head)
    return head


def to_list(head):
    """Collect the values of a linked list into a Python list."""
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def reverse(head):
    """Reverse the list in place and return the new head."""
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


if __name__ == "__main__":
    assert to_list(reverse(build([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse(build([1]))) == [1]
    assert to_list(reverse(build([]))) == []
    assert to_list(reverse(build(["a", "b"]))) == ["b", "a"]
    print("All tests passed.")
