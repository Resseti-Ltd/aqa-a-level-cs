"""Worked solution: a fixed-size stack using an array and a top pointer."""


class StackFullError(Exception):
    pass


class StackEmptyError(Exception):
    pass


class Stack:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        # The last index is size - 1, not size.
        return self.top == self.size - 1

    def push(self, item):
        if self.is_full():
            raise StackFullError("stack overflow: no space to push")
        self.top += 1               # move the pointer first...
        self.items[self.top] = item  # ...then store

    def pop(self):
        if self.is_empty():
            raise StackEmptyError("stack underflow: nothing to pop")
        item = self.items[self.top]  # read first...
        self.top -= 1                # ...then move the pointer
        return item

    def peek(self):
        if self.is_empty():
            raise StackEmptyError("nothing to peek at")
        return self.items[self.top]
