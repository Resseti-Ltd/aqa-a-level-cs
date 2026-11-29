"""Worked solution for topic 03: Iteration (loops) and random numbers  (AQA 7517 spec 4.1.1.2, 4.1.1.8)

Try the exercise in programming/03-iteration/iteration.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

import random


# ★ WARM-UP ─────────────────────────────────────────────

def count_up(n):
    """Return a list of the numbers 1 to n. count_up(4) should give [1, 2, 3, 4]."""
    numbers = []
    for i in range(1, n + 1):
        numbers.append(i)
    return numbers


def sum_to(n):
    """Return 1 + 2 + ... + n using a loop. sum_to(4) should give 10."""
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total


def times_table(n):
    """Return the n times table from n x 1 to n x 12 as a list. times_table(3) starts [3, 6, 9, ...]."""
    table = []
    for i in range(1, 13):
        table.append(n * i)
    return table


# ★★ CORE ───────────────────────────────────────────────

def factorial(n):
    """Return n! = 1 x 2 x 3 x ... x n, using a loop. factorial(0) is 1."""
    result = 1
    for i in range(2, n + 1):
        result = result * i
    return result


def digit_sum(n):
    """Return the sum of the digits of a whole number n (0 or more). digit_sum(472) should give 13.
    Use a WHILE loop with % 10 (the last digit) and // 10 (remove the last digit)."""
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10
    return total


def dice_rolls(count, seed):
    """Return a list of `count` dice rolls (whole numbers 1 to 6).
    Call random.seed(seed) first, then use random.randint for each roll.
    (The seed makes the 'random' numbers the same every run, so the checker can test them.)"""
    random.seed(seed)
    rolls = []
    for _ in range(count):
        rolls.append(random.randint(1, 6))
    return rolls


# ★★★ EXAM STRETCH ──────────────────────────────────────

def is_prime(n):
    """Return True if n is prime (exactly two factors: 1 and itself). 1 is NOT prime.
    Only check divisors while divisor * divisor <= n."""
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor = divisor + 1
    return True


def multiplication_grid(n):
    """Return an n by n grid (a list of lists) where row r, column c holds (r + 1) * (c + 1).
    multiplication_grid(3) is [[1, 2, 3], [2, 4, 6], [3, 6, 9]]. Use a loop inside a loop."""
    grid = []
    for r in range(n):
        row = []
        for c in range(n):
            row.append((r + 1) * (c + 1))
        grid.append(row)
    return grid


def rolls_until_six(seed):
    """Call random.seed(seed), then keep rolling a dice (random.randint(1, 6)) until you get a 6.
    Return how many rolls it took, counting the 6. You don't know in advance how many: use WHILE."""
    random.seed(seed)
    rolls = 1
    while random.randint(1, 6) != 6:
        rolls = rolls + 1
    return rolls
