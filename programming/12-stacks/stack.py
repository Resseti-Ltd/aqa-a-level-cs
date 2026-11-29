"""Topic 12: Stacks  (AQA 7517 spec 4.2.3)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "12-stacks".
"""

class StackFullError(Exception):
    pass


class StackEmptyError(Exception):
    pass


class Stack:
    def __init__(self, size):
        """Already written for you. A fixed-size array and a top pointer (-1 means empty)."""
        self.size = size
        self.items = [None] * size
        self.top = -1

    # ★ WARM-UP ─────────────────────────────────────────

    def is_empty(self):
        """Return True if the stack has no items (the top pointer is -1)."""
        raise NotImplementedError  # TODO: replace this line with your code

    def is_full(self):
        """Return True if there is no space left (top is at the last index)."""
        raise NotImplementedError  # TODO: replace this line with your code

    # ★★ CORE ───────────────────────────────────────────

    def push(self, item):
        """Raise StackFullError if full. Otherwise move top up one, THEN store the item there.
        Use self.items and self.top only: no append."""
        raise NotImplementedError  # TODO: replace this line with your code

    def pop(self):
        """Raise StackEmptyError if empty. Otherwise read the top item, THEN move top down one,
        then return the item. No list.pop."""
        raise NotImplementedError  # TODO: replace this line with your code

    def peek(self):
        """Raise StackEmptyError if empty. Otherwise return the top item WITHOUT removing it."""
        raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def reverse_with_stack(text):
    """Reverse a string by pushing every character onto a Stack, then popping them all off."""
    raise NotImplementedError  # TODO: replace this line with your code


def brackets_balanced(text):
    """Return True if every ( [ { in text is closed by the matching ) ] } in the right order.
    "([]{})" is balanced, "([)]" is not. Push each opening bracket. For a closing bracket, the
    stack must not be empty and the popped bracket must match. At the end the stack must be empty."""
    raise NotImplementedError  # TODO: replace this line with your code
