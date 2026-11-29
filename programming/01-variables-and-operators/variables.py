"""Topic 01: Variables, data types and operators  (AQA 7517 spec 4.1.1.1 to 4.1.1.6)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "01-variables-and-operators".
"""

VAT_RATE = 0.2   # a constant: a value with a meaningful name that never changes


# ★ WARM-UP ─────────────────────────────────────────────

def rectangle_area(width, height):
    """Return the area of a rectangle (width times height)."""
    raise NotImplementedError  # TODO: replace this line with your code


def price_with_vat(price):
    """Return the price with VAT added. Use the constant VAT_RATE, not 0.2 typed out."""
    raise NotImplementedError  # TODO: replace this line with your code


def mean_of_three(a, b, c):
    """Return the mean (average) of three numbers. mean_of_three(1, 2, 2) should be 1.666..."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def split_minutes(total_minutes):
    """Turn a number of minutes into (hours, minutes). split_minutes(135) should give (2, 15).
    Use integer division (// in Python, DIV in pseudocode) and remainder (% in Python, MOD)."""
    raise NotImplementedError  # TODO: replace this line with your code


def is_even(n):
    """Return True if n is even, otherwise False."""
    raise NotImplementedError  # TODO: replace this line with your code


def round_and_truncate(x):
    """Return (x rounded to the nearest whole number, x truncated).
    Truncating chops off everything after the decimal point: 3.7 becomes 3, -3.7 becomes -3."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def is_leap_year(year):
    """A year is a leap year if it divides by 4, except years dividing by 100 are not,
    unless they also divide by 400. Write it as ONE Boolean expression using and, or, not."""
    raise NotImplementedError  # TODO: replace this line with your code


def xor(a, b):
    """Return a XOR b (True when exactly one is True) using only and, or, not.
    Don't use != or the ^ operator."""
    raise NotImplementedError  # TODO: replace this line with your code


def coins(pence):
    """Return how many of each coin make up an amount, using the fewest coins, as a list
    in this order: [50p, 20p, 10p, 5p, 2p, 1p]. coins(88) should be [1, 1, 1, 1, 1, 1].
    Use DIV and MOD: no loops needed."""
    raise NotImplementedError  # TODO: replace this line with your code
