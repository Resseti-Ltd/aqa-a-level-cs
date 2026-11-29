"""Worked solution for topic 12: Stacks  (AQA 7517 spec 4.2.3)

Try the exercise in programming/12-stacks/stack.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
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
        return self.top == -1

    def is_full(self):
        """Return True if there is no space left (top is at the last index)."""
        return self.top == self.size - 1

    # ★★ CORE ───────────────────────────────────────────

    def push(self, item):
        """Raise StackFullError if full. Otherwise move top up one, THEN store the item there.
        Use self.items and self.top only: no append."""
        if self.is_full():
            raise StackFullError("stack overflow")
        self.top = self.top + 1
        self.items[self.top] = item

    def pop(self):
        """Raise StackEmptyError if empty. Otherwise read the top item, THEN move top down one,
        then return the item. No list.pop."""
        if self.is_empty():
            raise StackEmptyError("stack underflow")
        item = self.items[self.top]
        self.top = self.top - 1
        return item

    def peek(self):
        """Raise StackEmptyError if empty. Otherwise return the top item WITHOUT removing it."""
        if self.is_empty():
            raise StackEmptyError("nothing to peek at")
        return self.items[self.top]


# ★★★ EXAM STRETCH ──────────────────────────────────────

def reverse_with_stack(text):
    """Reverse a string by pushing every character onto a Stack, then popping them all off."""
    s = Stack(len(text))
    for ch in text:
        s.push(ch)
    result = ""
    while not s.is_empty():
        result = result + s.pop()
    return result


def brackets_balanced(text):
    """Return True if every ( [ { in text is closed by the matching ) ] } in the right order.
    "([]{})" is balanced, "([)]" is not. Push each opening bracket. For a closing bracket, the
    stack must not be empty and the popped bracket must match. At the end the stack must be empty."""
    pairs = {")": "(", "]": "[", "}": "{"}
    s = Stack(len(text))
    for ch in text:
        if ch in "([{":
            s.push(ch)
        elif ch in ")]}":
            if s.is_empty() or s.pop() != pairs[ch]:
                return False
    return s.is_empty()
