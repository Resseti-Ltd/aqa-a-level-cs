"""Worked solution for topic 13: Queues: linear, circular and priority  (AQA 7517 spec 4.2.2)

Try the exercise in programming/13-queues/queues.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

class QueueFullError(Exception):
    pass


class QueueEmptyError(Exception):
    pass


# ★ WARM-UP ─────────────────────────────────────────────

class LinearQueue:
    """front and rear only ever move forward, so space at the start is never reused."""

    def __init__(self, size):
        """Already written for you."""
        self.size = size
        self.items = [None] * size
        self.front = 0
        self.rear = -1

    def is_empty(self):
        """Empty means rear is behind front: rear < front."""
        return self.rear < self.front

    def is_full(self):
        """Full when rear has reached the last index. Space freed at the front is NOT reused."""
        return self.rear == self.size - 1

    def enqueue(self, item):
        """Raise QueueFullError if full. Otherwise move rear up one, then store the item there."""
        if self.is_full():
            raise QueueFullError("no space at the rear")
        self.rear += 1
        self.items[self.rear] = item

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise read items[front], move front up one, and return the item."""
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        item = self.items[self.front]
        self.front += 1
        return item


# ★★ CORE ───────────────────────────────────────────────

class CircularQueue:
    """rear and front wrap back to index 0 with MOD, so freed space is reused."""

    def __init__(self, size):
        """Already written for you. count is how many items are in the queue."""
        self.size = size
        self.items = [None] * size
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_empty(self):
        """Use the count: empty when count is 0."""
        return self.count == 0

    def is_full(self):
        """Full when count equals size."""
        return self.count == self.size

    def enqueue(self, item):
        """Raise QueueFullError if full. Otherwise rear moves to (rear + 1) MOD size, store the item, add 1 to count."""
        if self.is_full():
            raise QueueFullError("queue is full")
        self.rear = (self.rear + 1) % self.size
        self.items[self.rear] = item
        self.count += 1

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise read items[front], front moves to (front + 1) MOD size, take 1 off count, return the item."""
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        item = self.items[self.front]
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return item


# ★★★ EXAM STRETCH ──────────────────────────────────────

class PriorityQueue:
    """Items leave in priority order (lower number = higher priority).
    Equal priorities leave in the order they arrived."""

    def __init__(self, size):
        """Already written for you. items holds (priority, item) pairs, kept in the order they will leave."""
        self.size = size
        self.items = []  # list of (priority, item), kept in order

    def is_empty(self):
        """Empty when the list has no pairs in it."""
        return len(self.items) == 0

    def is_full(self):
        """Full when the list holds size pairs."""
        return len(self.items) == self.size

    def enqueue(self, item, priority):
        """Raise QueueFullError if full. Otherwise insert (priority, item) in the right place: behind everything with the same or a higher priority (same or lower number). Here you CAN use len, insert and pop."""
        if self.is_full():
            raise QueueFullError("queue is full")
        i = len(self.items)
        # Step back past anything with a LOWER priority (bigger number). Stop at equal ones,
        # so items with the same priority stay first come, first served.
        while i > 0 and self.items[i - 1][0] > priority:
            i -= 1
        self.items.insert(i, (priority, item))

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise remove the pair at the front and return just the item."""
        if self.is_empty():
            raise QueueEmptyError("nothing to remove")
        return self.items.pop(0)[1]
