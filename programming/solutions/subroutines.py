"""Worked solution for topic 05: Subroutines, parameters and scope  (AQA 7517 spec 4.1.1.10 to 4.1.1.15)

Try the exercise in programming/05-subroutines/subroutines.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

VISITS = 0   # a GLOBAL variable: it lives outside every function


# ★ WARM-UP ─────────────────────────────────────────────

def square(n):
    """Return n squared (n times n)."""
    return n * n


def hypotenuse(a, b):
    """Return the longest side of a right-angled triangle: the square root of (a squared + b squared).
    CALL your square function rather than repeating the code. ** 0.5 gives a square root."""
    return (square(a) + square(b)) ** 0.5


def describe(name, age):
    """Return a sentence like "Sam is 16 years old." using the two parameters."""
    return name + " is " + str(age) + " years old."


# ★★ CORE ───────────────────────────────────────────────

def has_digit(text):
    """Return True if text contains at least one digit (0 to 9). ch.isdigit() tells you about one character."""
    for ch in text:
        if ch.isdigit():
            return True
    return False


def has_capital(text):
    """Return True if text contains at least one capital letter. ch.isupper() tells you about one character."""
    for ch in text:
        if ch.isupper():
            return True
    return False


def record_visit():
    """Add 1 to the GLOBAL variable VISITS and return its new value.
    Inside a function you must write `global VISITS` first, or Python treats VISITS as a new local variable."""
    global VISITS
    VISITS = VISITS + 1
    return VISITS


def apply_discount(prices, percent):
    """Return a NEW list with every price reduced by `percent` per cent, rounded to 2 decimal places.
    Don't change the original list: it was passed by reference, so changes would leak out."""
    new_prices = []
    for p in prices:
        new_prices.append(round(p * (100 - percent) / 100, 2))
    return new_prices


# ★★★ EXAM STRETCH ──────────────────────────────────────

def password_problems(password):
    """Return a list of what's wrong with a password, in this order, using your helper functions:
    "too short" (fewer than 8 characters), "no digit", "no capital". A good password gives []."""
    problems = []
    if len(password) < 8:
        problems.append("too short")
    if not has_digit(password):
        problems.append("no digit")
    if not has_capital(password):
        problems.append("no capital")
    return problems


def min_max_mean(numbers):
    """Return (smallest, largest, mean) of a non-empty list, in ONE pass through the list.
    Don't use min(), max(), sum() or sorted()."""
    smallest = numbers[0]
    largest = numbers[0]
    total = 0
    for n in numbers:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
        total = total + n
    return smallest, largest, total / len(numbers)
