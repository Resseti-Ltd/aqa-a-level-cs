"""Worked solution for topic 01: Variables, data types and operators  (AQA 7517 spec 4.1.1.1 to 4.1.1.6)

Try the exercise in programming/01-variables-and-operators/variables.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

VAT_RATE = 0.2   # a constant: a value with a meaningful name that never changes


# ★ WARM-UP ─────────────────────────────────────────────

def rectangle_area(width, height):
    """Return the area of a rectangle (width times height)."""
    return width * height


def price_with_vat(price):
    """Return the price with VAT added. Use the constant VAT_RATE, not 0.2 typed out."""
    return price + price * VAT_RATE


def mean_of_three(a, b, c):
    """Return the mean (average) of three numbers. mean_of_three(1, 2, 2) should be 1.666..."""
    return (a + b + c) / 3


# ★★ CORE ───────────────────────────────────────────────

def split_minutes(total_minutes):
    """Turn a number of minutes into (hours, minutes). split_minutes(135) should give (2, 15).
    Use integer division (// in Python, DIV in pseudocode) and remainder (% in Python, MOD)."""
    return total_minutes // 60, total_minutes % 60


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def round_and_truncate(x):
    """Return (x rounded to the nearest whole number, x truncated).
    Truncating chops off everything after the decimal point: 3.7 becomes 3, -3.7 becomes -3."""
    return round(x), int(x)


# ★★★ EXAM STRETCH ──────────────────────────────────────

def is_leap_year(year):
    """A year is a leap year if it divides by 4, except years dividing by 100 are not,
    unless they also divide by 400. Write it as ONE Boolean expression using and, or, not."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def xor(a, b):
    """Return a XOR b (True when exactly one is True) using only and, or, not.
    Don't use != or the ^ operator."""
    return (a and not b) or (b and not a)


def coins(pence):
    """Return how many of each coin make up an amount, using the fewest coins, as a list
    in this order: [50p, 20p, 10p, 5p, 2p, 1p]. coins(88) should be [1, 1, 1, 1, 1, 1].
    Use DIV and MOD: no loops needed."""
    fifties = pence // 50
    pence = pence % 50
    twenties = pence // 20
    pence = pence % 20
    tens = pence // 10
    pence = pence % 10
    fives = pence // 5
    pence = pence % 5
    twos = pence // 2
    ones = pence % 2
    return [fifties, twenties, tens, fives, twos, ones]
