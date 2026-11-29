"""Topic 03: Iteration (loops) and random numbers  (AQA 7517 spec 4.1.1.2, 4.1.1.8)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "03-iteration".
"""

import random


# ★ WARM-UP ─────────────────────────────────────────────

def count_up(n):
    """Return a list of the numbers 1 to n. count_up(4) should give [1, 2, 3, 4]."""
    raise NotImplementedError  # TODO: replace this line with your code


def sum_to(n):
    """Return 1 + 2 + ... + n using a loop. sum_to(4) should give 10."""
    raise NotImplementedError  # TODO: replace this line with your code


def times_table(n):
    """Return the n times table from n x 1 to n x 12 as a list. times_table(3) starts [3, 6, 9, ...]."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def factorial(n):
    """Return n! = 1 x 2 x 3 x ... x n, using a loop. factorial(0) is 1."""
    raise NotImplementedError  # TODO: replace this line with your code


def digit_sum(n):
    """Return the sum of the digits of a whole number n (0 or more). digit_sum(472) should give 13.
    Use a WHILE loop with % 10 (the last digit) and // 10 (remove the last digit)."""
    raise NotImplementedError  # TODO: replace this line with your code


def dice_rolls(count, seed):
    """Return a list of `count` dice rolls (whole numbers 1 to 6).
    Call random.seed(seed) first, then use random.randint for each roll.
    (The seed makes the 'random' numbers the same every run, so the checker can test them.)"""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def is_prime(n):
    """Return True if n is prime (exactly two factors: 1 and itself). 1 is NOT prime.
    Only check divisors while divisor * divisor <= n."""
    raise NotImplementedError  # TODO: replace this line with your code


def multiplication_grid(n):
    """Return an n by n grid (a list of lists) where row r, column c holds (r + 1) * (c + 1).
    multiplication_grid(3) is [[1, 2, 3], [2, 4, 6], [3, 6, 9]]. Use a loop inside a loop."""
    raise NotImplementedError  # TODO: replace this line with your code


def rolls_until_six(seed):
    """Call random.seed(seed), then keep rolling a dice (random.randint(1, 6)) until you get a 6.
    Return how many rolls it took, counting the 6. You don't know in advance how many: use WHILE."""
    raise NotImplementedError  # TODO: replace this line with your code
