"""Worked solution for topic 02: Selection (if, elif, else)  (AQA 7517 spec 4.1.1.2)

Try the exercise in programming/02-selection/selection.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def bigger(a, b):
    """Return whichever of a and b is bigger (either one if they're equal). Don't use max()."""
    if a > b:
        return a
    else:
        return b


def pass_or_fail(mark):
    """Return "Pass" if the mark is 40 or more, otherwise "Fail"."""
    if mark >= 40:
        return "Pass"
    else:
        return "Fail"


def sign(n):
    """Return "positive", "negative" or "zero" depending on n."""
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"


# ★★ CORE ───────────────────────────────────────────────

def grade(mark):
    """Return the grade for a mark out of 100:
    90+ "A*", 80+ "A", 70+ "B", 60+ "C", 50+ "D", 40+ "E", anything lower "U"."""
    if mark >= 90:
        return "A*"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    elif mark >= 40:
        return "E"
    else:
        return "U"


def ticket_price(age):
    """Cinema prices in pounds: under 5 free (0), 5 to 17 is 6, 18 to 64 is 10, 65 and over is 7."""
    if age < 5:
        return 0
    elif age < 18:
        return 6
    elif age < 65:
        return 10
    else:
        return 7


def largest_of_three(a, b, c):
    """Return the largest of three numbers. Don't use max()."""
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c


# ★★★ EXAM STRETCH ──────────────────────────────────────

def triangle_type(a, b, c):
    """Given three side lengths, return "not a triangle" if any side is as long as the other two
    added together (or longer), otherwise "equilateral" (all equal), "isosceles" (exactly two equal)
    or "scalene" (none equal)."""
    if a >= b + c or b >= a + c or c >= a + b:
        return "not a triangle"
    elif a == b and b == c:
        return "equilateral"
    elif a == b or b == c or a == c:
        return "isosceles"
    else:
        return "scalene"


def rock_paper_scissors(player1, player2):
    """Each move is "rock", "paper" or "scissors". Return "player 1", "player 2" or "draw".
    Rock beats scissors, scissors beats paper, paper beats rock."""
    if player1 == player2:
        return "draw"
    elif (player1 == "rock" and player2 == "scissors") or \
         (player1 == "scissors" and player2 == "paper") or \
         (player1 == "paper" and player2 == "rock"):
        return "player 1"
    else:
        return "player 2"
