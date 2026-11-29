"""Topic 13: Queues: linear, circular and priority  (AQA 7517 spec 4.2.2)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "13-queues".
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
        raise NotImplementedError  # TODO: replace this line with your code

    def is_full(self):
        """Full when rear has reached the last index. Space freed at the front is NOT reused."""
        raise NotImplementedError  # TODO: replace this line with your code

    def enqueue(self, item):
        """Raise QueueFullError if full. Otherwise move rear up one, then store the item there."""
        raise NotImplementedError  # TODO: replace this line with your code

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise read items[front], move front up one, and return the item."""
        raise NotImplementedError  # TODO: replace this line with your code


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
        raise NotImplementedError  # TODO: replace this line with your code

    def is_full(self):
        """Full when count equals size."""
        raise NotImplementedError  # TODO: replace this line with your code

    def enqueue(self, item):
        """Raise QueueFullError if full. Otherwise rear moves to (rear + 1) MOD size, store the item, add 1 to count."""
        raise NotImplementedError  # TODO: replace this line with your code

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise read items[front], front moves to (front + 1) MOD size, take 1 off count, return the item."""
        raise NotImplementedError  # TODO: replace this line with your code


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
        raise NotImplementedError  # TODO: replace this line with your code

    def is_full(self):
        """Full when the list holds size pairs."""
        raise NotImplementedError  # TODO: replace this line with your code

    def enqueue(self, item, priority):
        """Raise QueueFullError if full. Otherwise insert (priority, item) in the right place: behind everything with the same or a higher priority (same or lower number). Here you CAN use len, insert and pop."""
        raise NotImplementedError  # TODO: replace this line with your code

    def dequeue(self):
        """Raise QueueEmptyError if empty. Otherwise remove the pair at the front and return just the item."""
        raise NotImplementedError  # TODO: replace this line with your code
