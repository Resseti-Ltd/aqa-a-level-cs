"""Exercise: a fixed-size stack using an array and a top pointer.

Complete each method. Use self.items and self.top only:
don't use list.append or list.pop.
Run: pytest programming/4.2-data-structures/stacks
"""


class StackFullError(Exception):
    pass


class StackEmptyError(Exception):
    pass


class Stack:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size   # the fixed-size array
        self.top = -1                # -1 means the stack is empty

    def is_empty(self):
        # TODO: return True if the stack has no items
        raise NotImplementedError

    def is_full(self):
        # TODO: return True if there is no space left
        raise NotImplementedError

    def push(self, item):
        # TODO: raise StackFullError if full, otherwise move top up and store the item
        raise NotImplementedError

    def pop(self):
        # TODO: raise StackEmptyError if empty, otherwise return the top item and move top down
        raise NotImplementedError

    def peek(self):
        # TODO: raise StackEmptyError if empty, otherwise return the top item without removing it
        raise NotImplementedError
