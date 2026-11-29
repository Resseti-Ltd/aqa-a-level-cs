"""Worked solutions: linear, circular and priority queues using fixed-size arrays."""


class QueueFullError(Exception):
    pass


class QueueEmptyError(Exception):
    pass


class LinearQueue:
    """front and rear only ever move forward, so space at the start is never reused."""

    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = 0
        self.rear = -1

    def is_empty(self):
        return self.rear < self.front

    def is_full(self):
        return self.rear == self.size - 1

    def enqueue(self, item):
        if self.is_full():
            raise QueueFullError("no space at the rear")
        self.rear += 1
        self.items[self.rear] = item

    def dequeue(self):
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        item = self.items[self.front]
        self.front += 1
        return item


class CircularQueue:
    """rear wraps back to index 0 with MOD, so freed space is reused."""

    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.size

    def enqueue(self, item):
        if self.is_full():
            raise QueueFullError("queue is full")
        self.rear = (self.rear + 1) % self.size
        self.items[self.rear] = item
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        item = self.items[self.front]
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return item


class PriorityQueue:
    """Items leave in priority order (lower number = higher priority).
    Equal priorities leave in the order they arrived."""

    def __init__(self, size):
        self.size = size
        self.items = []  # list of (priority, item), kept in order

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) == self.size

    def enqueue(self, item, priority):
        if self.is_full():
            raise QueueFullError("queue is full")
        i = len(self.items)
        # Step back past anything with a LOWER priority (bigger number). Stop at equal ones,
        # so items with the same priority stay first come, first served.
        while i > 0 and self.items[i - 1][0] > priority:
            i -= 1
        self.items.insert(i, (priority, item))

    def dequeue(self):
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        return self.items.pop(0)[1]
