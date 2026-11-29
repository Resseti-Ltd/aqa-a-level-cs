"""Worked solution for topic 08: Recursion  (AQA 7517 spec 4.1.1.15, 4.1.1.16)

Try the exercise in programming/08-recursion/recursion.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def factorial(n):
    """Return n! RECURSIVELY. Base case: factorial(0) is 1. General case: n * factorial(n - 1)."""
    if n == 0:
        return 1
    return n * factorial(n - 1)


def countdown(n):
    """Return the list [n, n-1, ..., 1] recursively. countdown(0) is []."""
    if n == 0:
        return []
    return [n] + countdown(n - 1)


def sum_list(numbers):
    """Return the total of a list recursively: the first item plus the sum of the rest.
    An empty list adds up to 0. numbers[1:] is the list without its first item."""
    if len(numbers) == 0:
        return 0
    return numbers[0] + sum_list(numbers[1:])


# ★★ CORE ───────────────────────────────────────────────

def power(base, exponent):
    """Return base to the power of exponent (a whole number, 0 or more) recursively. No ** allowed."""
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


def fibonacci(n):
    """Return the nth Fibonacci number recursively: 0, 1, 1, 2, 3, 5, 8, ...
    fibonacci(0) is 0, fibonacci(1) is 1, and each one after is the sum of the two before."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def reverse(text):
    """Reverse a string recursively: the reverse of the rest, then the first character."""
    if text == "":
        return ""
    return reverse(text[1:]) + text[0]


# ★★★ EXAM STRETCH ──────────────────────────────────────

def to_binary(n):
    """Return the binary form of a whole number n as a string, recursively. to_binary(6) is "110".
    to_binary(0) is "0". Idea: the binary of n // 2, followed by the digit n % 2."""
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


def flatten(items):
    """Return a flat list of everything in a list that may contain lists inside lists.
    flatten([1, [2, [3, 4]], 5]) gives [1, 2, 3, 4, 5]. isinstance(x, list) tells you if x is a list."""
    result = []
    for x in items:
        if isinstance(x, list):
            result = result + flatten(x)
        else:
            result.append(x)
    return result


def hanoi(n, source, target, spare):
    """Towers of Hanoi: return the list of moves to take n discs from `source` to `target`.
    Each move is a pair like ("A", "C"). To move n discs: move n-1 out of the way onto the spare,
    move the biggest disc, then move the n-1 back on top of it."""
    if n == 0:
        return []
    return hanoi(n - 1, source, spare, target) + [(source, target)] + hanoi(n - 1, spare, target, source)
