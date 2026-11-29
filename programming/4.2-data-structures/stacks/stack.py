"""Exercise: a fixed-size stack using an array and a top pointer.

Complete each method. Use self.items and self.top only:
don't use list.append or list.pop.
What to do: replace each line that says `raise NotImplementedError` with your own code.
Don't rename anything (classes, functions, self.items and so on), or the checker can't find your work.
Save the file (Ctrl+S, or Cmd+S on a Mac) before you check it.
How to check your work: open check.py (in the main folder) in IDLE and press F5.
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
