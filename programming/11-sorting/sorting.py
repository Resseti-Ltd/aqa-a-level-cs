"""Topic 11: Sorting: bubble sort and merge sort  (AQA 7517 spec 4.3.5)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "11-sorting".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def is_sorted(items):
    """Return True if every item is less than or equal to the one after it."""
    raise NotImplementedError  # TODO: replace this line with your code


def swap(items, i, j):
    """Swap the items at positions i and j IN the list (change it, return nothing).
    You need a temporary variable to hold one of them."""
    raise NotImplementedError  # TODO: replace this line with your code


def bubble_pass(items):
    """Do ONE pass of bubble sort on a copy of the list and return the copy: compare each pair of
    neighbours from left to right, and swap them if they're in the wrong order."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def bubble_sort(items):
    """Return a new sorted list using bubble sort (don't use sorted() or .sort()).
    Keep doing passes until a pass makes no swaps: then it's sorted and you can stop early."""
    raise NotImplementedError  # TODO: replace this line with your code


def merge(left, right):
    """left and right are each already sorted. Return ONE sorted list containing everything from
    both. Repeatedly take the smaller of the two front items."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def merge_sort(items):
    """Return a new sorted list using merge sort: a list of 0 or 1 items is already sorted (base
    case). Otherwise split it in half, merge_sort each half, then merge the two sorted halves."""
    raise NotImplementedError  # TODO: replace this line with your code


def rank_students(records):
    """records is a list of (name, score) pairs. Return them ordered by score, HIGHEST first.
    Students with equal scores stay in their original order. Use your own sorting code, not sorted()."""
    raise NotImplementedError  # TODO: replace this line with your code
