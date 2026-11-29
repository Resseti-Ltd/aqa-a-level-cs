"""Topic 06: Arrays (1D and 2D) and records  (AQA 7517 spec 4.1.1.1, 4.2.1)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "06-arrays-and-records".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def make_array(size, value):
    """Return a fixed-size array (a Python list) of `size` items, every one set to `value`.
    make_array(3, 0) gives [0, 0, 0]."""
    raise NotImplementedError  # TODO: replace this line with your code


def total(numbers):
    """Return the total of a list of numbers using a loop. Don't use sum()."""
    raise NotImplementedError  # TODO: replace this line with your code


def index_of_highest(numbers):
    """Return the INDEX (position) of the largest number in a non-empty list. If there's a tie,
    return the first one. index_of_highest([4, 9, 2]) gives 1."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def row_total(grid, row):
    """grid is a 2D array (a list of rows). Return the total of one row."""
    raise NotImplementedError  # TODO: replace this line with your code


def column_total(grid, col):
    """Return the total of one COLUMN of a 2D array: grid[r][col] for every row r."""
    raise NotImplementedError  # TODO: replace this line with your code


def make_student(name, year, scores):
    """Return a record (a dictionary) for a student with the fields "name", "year" and "scores"."""
    raise NotImplementedError  # TODO: replace this line with your code


def top_student(students):
    """students is a list of student records. Return the NAME of the one with the highest
    mean score. Assume nobody ties."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def winner(board):
    """board is a 3 by 3 noughts and crosses grid of "X", "O" or " ". Return "X" or "O" if they
    have three in a row (across, down or diagonal), otherwise None."""
    raise NotImplementedError  # TODO: replace this line with your code


def rotate_clockwise(grid):
    """Return a NEW 2D array that is `grid` turned 90 degrees clockwise. The grid can be any
    rectangle. [[1, 2, 3], [4, 5, 6]] becomes [[4, 1], [5, 2], [6, 3]]."""
    raise NotImplementedError  # TODO: replace this line with your code
