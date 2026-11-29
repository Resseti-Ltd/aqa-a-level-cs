"""Worked solution for topic 15: Vectors  (AQA 7517 spec 4.2.8)

Try the exercise in programming/15-vectors/vectors.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

import math

# A vector here is a Python list of numbers: [2, 3] is the 2-vector with components 2 and 3.


# ★ WARM-UP ─────────────────────────────────────────────

def dimension(v):
    """Return how many components the vector has. [2, 3, 5] is a 3-vector."""
    return len(v)


def add(u, v):
    """Vector addition: add matching components. add([1, 2], [3, 4]) gives [4, 6].
    If the vectors have different dimensions, raise ValueError."""
    if len(u) != len(v):
        raise ValueError("vectors must have the same dimension")
    result = []
    for i in range(len(u)):
        result.append(u[i] + v[i])
    return result


def scale(k, v):
    """Scalar-vector multiplication: multiply every component by k. scale(3, [1, -2]) gives [3, -6]."""
    result = []
    for x in v:
        result.append(k * x)
    return result


# ★★ CORE ───────────────────────────────────────────────

def dot(u, v):
    """The dot product: multiply matching components and add them all up.
    dot([1, 2, 3], [4, 5, 6]) is 1x4 + 2x5 + 3x6 = 32. Raise ValueError if dimensions differ."""
    if len(u) != len(v):
        raise ValueError("vectors must have the same dimension")
    total = 0
    for i in range(len(u)):
        total = total + u[i] * v[i]
    return total


def as_dictionary(v):
    """Represent a vector as a dictionary from position to value. [2.0, 3.14, -1.0] becomes
    {0: 2.0, 1: 3.14, 2: -1.0}."""
    result = {}
    for i in range(len(v)):
        result[i] = v[i]
    return result


def convex_combination(u, v, alpha):
    """Return alpha*u + beta*v where beta = 1 - alpha. alpha must be between 0 and 1 inclusive,
    otherwise raise ValueError. The result always lies on the straight line between u and v."""
    if alpha < 0 or alpha > 1:
        raise ValueError("alpha must be between 0 and 1")
    return add(scale(alpha, u), scale(1 - alpha, v))


# ★★★ EXAM STRETCH ──────────────────────────────────────

def magnitude(v):
    """The length of a vector: the square root of the sum of the squares of its components.
    Hint: that's the square root of v dot v."""
    return math.sqrt(dot(v, v))


def angle_between(u, v):
    """Return the angle between two non-zero vectors in DEGREES, rounded to 1 decimal place.
    u . v = |u| |v| cos(angle), so angle = acos(u . v / (|u| |v|)). Use math.acos and math.degrees."""
    cosine = dot(u, v) / (magnitude(u) * magnitude(v))
    cosine = max(-1.0, min(1.0, cosine))   # guard against tiny rounding errors outside -1..1
    return round(math.degrees(math.acos(cosine)), 1)


def are_perpendicular(u, v):
    """Return True if the vectors are at right angles: that's when their dot product is 0.
    Treat anything within 1e-9 of 0 as 0, because real numbers aren't stored exactly."""
    return abs(dot(u, v)) < 1e-9
