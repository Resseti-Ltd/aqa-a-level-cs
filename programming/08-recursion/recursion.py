"""Topic 08: Recursion  (AQA 7517 spec 4.1.1.15, 4.1.1.16)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "08-recursion".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def factorial(n):
    """Return n! RECURSIVELY. Base case: factorial(0) is 1. General case: n * factorial(n - 1)."""
    raise NotImplementedError  # TODO: replace this line with your code


def countdown(n):
    """Return the list [n, n-1, ..., 1] recursively. countdown(0) is []."""
    raise NotImplementedError  # TODO: replace this line with your code


def sum_list(numbers):
    """Return the total of a list recursively: the first item plus the sum of the rest.
    An empty list adds up to 0. numbers[1:] is the list without its first item."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def power(base, exponent):
    """Return base to the power of exponent (a whole number, 0 or more) recursively. No ** allowed."""
    raise NotImplementedError  # TODO: replace this line with your code


def fibonacci(n):
    """Return the nth Fibonacci number recursively: 0, 1, 1, 2, 3, 5, 8, ...
    fibonacci(0) is 0, fibonacci(1) is 1, and each one after is the sum of the two before."""
    raise NotImplementedError  # TODO: replace this line with your code


def reverse(text):
    """Reverse a string recursively: the reverse of the rest, then the first character."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def to_binary(n):
    """Return the binary form of a whole number n as a string, recursively. to_binary(6) is "110".
    to_binary(0) is "0". Idea: the binary of n // 2, followed by the digit n % 2."""
    raise NotImplementedError  # TODO: replace this line with your code


def flatten(items):
    """Return a flat list of everything in a list that may contain lists inside lists.
    flatten([1, [2, [3, 4]], 5]) gives [1, 2, 3, 4, 5]. isinstance(x, list) tells you if x is a list."""
    raise NotImplementedError  # TODO: replace this line with your code


def hanoi(n, source, target, spare):
    """Towers of Hanoi: return the list of moves to take n discs from `source` to `target`.
    Each move is a pair like ("A", "C"). To move n discs: move n-1 out of the way onto the spare,
    move the biggest disc, then move the n-1 back on top of it."""
    raise NotImplementedError  # TODO: replace this line with your code
