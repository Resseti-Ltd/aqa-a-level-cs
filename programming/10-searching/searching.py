"""Topic 10: Searching: linear and binary search  (AQA 7517 spec 4.3.4)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "10-searching".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def linear_search(items, target):
    """Check each item in turn from the start. Return the index of the first match, or -1 if the
    target isn't there. Works on ANY list, sorted or not."""
    raise NotImplementedError  # TODO: replace this line with your code


def find_all(items, target):
    """Return a list of EVERY index where target appears. find_all([3, 1, 3], 3) gives [0, 2]."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def binary_search(items, target):
    """items is SORTED. Look at the middle item. If it's the target, done. If the target is
    smaller, throw away the top half, otherwise the bottom half. Repeat. Return the index, or -1."""
    raise NotImplementedError  # TODO: replace this line with your code


def binary_search_steps(items, target):
    """Do the same binary search, but return HOW MANY middle items you looked at before finding
    the target or giving up."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def binary_search_recursive(items, target, low=0, high=None):
    """Binary search written RECURSIVELY. The first call leaves out low and high, so set high to
    len(items) - 1 when it is None. Base case: low > high means not found (-1)."""
    raise NotImplementedError  # TODO: replace this line with your code


def first_position(items, target):
    """items is sorted and may contain repeats. Use a binary search to return the index of the
    FIRST copy of target (or -1). When you find a match, remember it and keep searching LEFT."""
    raise NotImplementedError  # TODO: replace this line with your code
