"""Topic 05: Subroutines, parameters and scope  (AQA 7517 spec 4.1.1.10 to 4.1.1.15)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "05-subroutines".
"""

VISITS = 0   # a GLOBAL variable: it lives outside every function


# ★ WARM-UP ─────────────────────────────────────────────

def square(n):
    """Return n squared (n times n)."""
    raise NotImplementedError  # TODO: replace this line with your code


def hypotenuse(a, b):
    """Return the longest side of a right-angled triangle: the square root of (a squared + b squared).
    CALL your square function rather than repeating the code. ** 0.5 gives a square root."""
    raise NotImplementedError  # TODO: replace this line with your code


def describe(name, age):
    """Return a sentence like "Sam is 16 years old." using the two parameters."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def has_digit(text):
    """Return True if text contains at least one digit (0 to 9). ch.isdigit() tells you about one character."""
    raise NotImplementedError  # TODO: replace this line with your code


def has_capital(text):
    """Return True if text contains at least one capital letter. ch.isupper() tells you about one character."""
    raise NotImplementedError  # TODO: replace this line with your code


def record_visit():
    """Add 1 to the GLOBAL variable VISITS and return its new value.
    Inside a function you must write `global VISITS` first, or Python treats VISITS as a new local variable."""
    raise NotImplementedError  # TODO: replace this line with your code


def apply_discount(prices, percent):
    """Return a NEW list with every price reduced by `percent` per cent, rounded to 2 decimal places.
    Don't change the original list: it was passed by reference, so changes would leak out."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def password_problems(password):
    """Return a list of what's wrong with a password, in this order, using your helper functions:
    "too short" (fewer than 8 characters), "no digit", "no capital". A good password gives []."""
    raise NotImplementedError  # TODO: replace this line with your code


def min_max_mean(numbers):
    """Return (smallest, largest, mean) of a non-empty list, in ONE pass through the list.
    Don't use min(), max(), sum() or sorted()."""
    raise NotImplementedError  # TODO: replace this line with your code
