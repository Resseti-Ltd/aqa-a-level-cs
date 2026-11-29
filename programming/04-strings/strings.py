"""Topic 04: String handling  (AQA 7517 spec 4.1.1.7)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "04-strings".
"""

from datetime import datetime


# ★ WARM-UP ─────────────────────────────────────────────

def full_name(first, last):
    """Join two names with a space between. full_name("Ada", "Lovelace") gives "Ada Lovelace"."""
    raise NotImplementedError  # TODO: replace this line with your code


def first_and_last(text):
    """Return the first character and the last character joined together. "Python" gives "Pn"."""
    raise NotImplementedError  # TODO: replace this line with your code


def count_letter(text, letter):
    """Count how many times a letter appears in text, using a loop (not text.count)."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def initials(name):
    """Return the initials of a full name in capitals with dots. "ada king lovelace" gives "A.K.L."
    Hint: name.split() breaks a string into a list of words."""
    raise NotImplementedError  # TODO: replace this line with your code


def parse_score(score):
    """A score looks like "12-7". Return the two numbers as integers: (12, 7).
    Find the position of "-", take the parts either side, and convert them with int()."""
    raise NotImplementedError  # TODO: replace this line with your code


def price_label(pounds):
    """Turn a number of pounds into a label with a £ sign and exactly 2 decimal places.
    price_label(3.5) gives "£3.50". price_label(12) gives "£12.00"."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def caesar(text, shift):
    """Caesar cipher: move each CAPITAL letter `shift` places along the alphabet, wrapping Z round
    to A. Leave anything that isn't a capital letter unchanged. caesar("HELLO, ZOE", 3) gives
    "KHOOR, CRH". Use ord() to get a character's code and chr() to turn a code back into a character."""
    raise NotImplementedError  # TODO: replace this line with your code


def is_palindrome(text):
    """Return True if text reads the same backwards, ignoring capitals and anything that isn't a
    letter. "Never odd or even" is a palindrome."""
    raise NotImplementedError  # TODO: replace this line with your code


def days_between(start, end):
    """Dates are strings like "29/11/2026" (day/month/year). Return the number of days from start
    to end. Convert each string to a date with datetime.strptime(text, "%d/%m/%Y"), subtract,
    and use .days on the result."""
    raise NotImplementedError  # TODO: replace this line with your code
