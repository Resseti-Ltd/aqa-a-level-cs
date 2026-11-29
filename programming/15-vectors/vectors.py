"""Topic 15: Vectors  (AQA 7517 spec 4.2.8)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "15-vectors".
"""

import math

# A vector here is a Python list of numbers: [2, 3] is the 2-vector with components 2 and 3.


# ★ WARM-UP ─────────────────────────────────────────────

def dimension(v):
    """Return how many components the vector has. [2, 3, 5] is a 3-vector."""
    raise NotImplementedError  # TODO: replace this line with your code


def add(u, v):
    """Vector addition: add matching components. add([1, 2], [3, 4]) gives [4, 6].
    If the vectors have different dimensions, raise ValueError."""
    raise NotImplementedError  # TODO: replace this line with your code


def scale(k, v):
    """Scalar-vector multiplication: multiply every component by k. scale(3, [1, -2]) gives [3, -6]."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def dot(u, v):
    """The dot product: multiply matching components and add them all up.
    dot([1, 2, 3], [4, 5, 6]) is 1x4 + 2x5 + 3x6 = 32. Raise ValueError if dimensions differ."""
    raise NotImplementedError  # TODO: replace this line with your code


def as_dictionary(v):
    """Represent a vector as a dictionary from position to value. [2.0, 3.14, -1.0] becomes
    {0: 2.0, 1: 3.14, 2: -1.0}."""
    raise NotImplementedError  # TODO: replace this line with your code


def convex_combination(u, v, alpha):
    """Return alpha*u + beta*v where beta = 1 - alpha. alpha must be between 0 and 1 inclusive,
    otherwise raise ValueError. The result always lies on the straight line between u and v."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def magnitude(v):
    """The length of a vector: the square root of the sum of the squares of its components.
    Hint: that's the square root of v dot v."""
    raise NotImplementedError  # TODO: replace this line with your code


def angle_between(u, v):
    """Return the angle between two non-zero vectors in DEGREES, rounded to 1 decimal place.
    u . v = |u| |v| cos(angle), so angle = acos(u . v / (|u| |v|)). Use math.acos and math.degrees."""
    raise NotImplementedError  # TODO: replace this line with your code


def are_perpendicular(u, v):
    """Return True if the vectors are at right angles: that's when their dot product is 0.
    Treat anything within 1e-9 of 0 as 0, because real numbers aren't stored exactly."""
    raise NotImplementedError  # TODO: replace this line with your code
