"""Day 14: stack and queue using collections.deque."""

from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def __len__(self):
        return len(self._items)


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    stack = Stack()
    for value in [1, 2, 3]:
        stack.push(value)
    assert [stack.pop() for _ in range(3)] == [3, 2, 1]

    queue = Queue()
    for value in [1, 2, 3]:
        queue.enqueue(value)
    assert [queue.dequeue() for _ in range(3)] == [1, 2, 3]
    print("All tests passed.")
