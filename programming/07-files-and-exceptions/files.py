"""Topic 07: Text files and exception handling  (AQA 7517 spec 4.1.1.9, 4.2.1)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "07-files-and-exceptions".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def safe_int(text):
    """Convert text to an integer. If it isn't a valid whole number, return None instead of
    crashing. Use try / except ValueError."""
    raise NotImplementedError  # TODO: replace this line with your code


def safe_divide(a, b):
    """Return a / b, or None if b is 0. Use try / except ZeroDivisionError (don't check b with an if)."""
    raise NotImplementedError  # TODO: replace this line with your code


def write_lines(path, lines):
    """Write each string in `lines` to a text file at `path`, one per line (each ending with "\\n").
    Use: with open(path, "w") as f:"""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def read_lines(path):
    """Read a text file and return its lines as a list of strings WITHOUT the "\\n" on the end.
    If the file doesn't exist, return an empty list (except FileNotFoundError)."""
    raise NotImplementedError  # TODO: replace this line with your code


def count_words(path):
    """Return how many words are in a text file (words are separated by spaces or new lines)."""
    raise NotImplementedError  # TODO: replace this line with your code


def average_from_file(path):
    """Each line of the file should hold a number. Return the mean of the valid numbers, skipping
    any line that isn't a number. Return None if there are no valid numbers."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def save_scores(path, records):
    """records is a list of (name, score) pairs. Save them as a CSV text file: one line per record,
    like "Priya,82"."""
    raise NotImplementedError  # TODO: replace this line with your code


def load_scores(path):
    """Read a CSV file made by save_scores and return a list of (name, score) pairs, with score as
    an int. Skip any line that's broken (wrong number of commas, or a score that isn't a number)."""
    raise NotImplementedError  # TODO: replace this line with your code


def save_binary(path, values):
    """Save a list of whole numbers, each from 0 to 255, to a BINARY file: one byte per number.
    Open with "wb" and write bytes(values)."""
    raise NotImplementedError  # TODO: replace this line with your code


def load_binary(path):
    """Read a binary file made by save_binary and return the numbers as a list. Open with "rb"."""
    raise NotImplementedError  # TODO: replace this line with your code
