"""Exercise: linear, circular and priority queues.

Complete each method marked TODO.
Run: pytest programming/4.2-data-structures/queues
"""


class QueueFullError(Exception):
    pass


class QueueEmptyError(Exception):
    pass


class LinearQueue:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = 0     # index of the next item to leave
        self.rear = -1     # index of the last item that joined

    def is_empty(self):
        raise NotImplementedError  # TODO

    def is_full(self):
        raise NotImplementedError  # TODO: full when rear reaches the end of the array

    def enqueue(self, item):
        raise NotImplementedError  # TODO: raise QueueFullError, else move rear and store

    def dequeue(self):
        raise NotImplementedError  # TODO: raise QueueEmptyError, else return items[front] and move front


class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.front = 0
        self.rear = -1
        self.count = 0     # how many items are in the queue

    def is_empty(self):
        raise NotImplementedError  # TODO

    def is_full(self):
        raise NotImplementedError  # TODO

    def enqueue(self, item):
        raise NotImplementedError  # TODO: rear moves to (rear + 1) MOD size

    def dequeue(self):
        raise NotImplementedError  # TODO: front moves to (front + 1) MOD size


class PriorityQueue:
    """Lower number = higher priority. Equal priorities leave in arrival order."""

    def __init__(self, size):
        self.size = size
        self.items = []    # (priority, item) pairs, kept in the order they will leave

    def is_empty(self):
        raise NotImplementedError  # TODO

    def is_full(self):
        raise NotImplementedError  # TODO

    def enqueue(self, item, priority):
        raise NotImplementedError  # TODO: insert in the right place, behind equal priorities

    def dequeue(self):
        raise NotImplementedError  # TODO: remove and return the item at the front
