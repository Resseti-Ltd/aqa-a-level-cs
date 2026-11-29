"""Topic 02: Selection (if, elif, else)  (AQA 7517 spec 4.1.1.2)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "02-selection".
"""

# ★ WARM-UP ─────────────────────────────────────────────

def bigger(a, b):
    """Return whichever of a and b is bigger (either one if they're equal). Don't use max()."""
    raise NotImplementedError  # TODO: replace this line with your code


def pass_or_fail(mark):
    """Return "Pass" if the mark is 40 or more, otherwise "Fail"."""
    raise NotImplementedError  # TODO: replace this line with your code


def sign(n):
    """Return "positive", "negative" or "zero" depending on n."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def grade(mark):
    """Return the grade for a mark out of 100:
    90+ "A*", 80+ "A", 70+ "B", 60+ "C", 50+ "D", 40+ "E", anything lower "U"."""
    raise NotImplementedError  # TODO: replace this line with your code


def ticket_price(age):
    """Cinema prices in pounds: under 5 free (0), 5 to 17 is 6, 18 to 64 is 10, 65 and over is 7."""
    raise NotImplementedError  # TODO: replace this line with your code


def largest_of_three(a, b, c):
    """Return the largest of three numbers. Don't use max()."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def triangle_type(a, b, c):
    """Given three side lengths, return "not a triangle" if any side is as long as the other two
    added together (or longer), otherwise "equilateral" (all equal), "isosceles" (exactly two equal)
    or "scalene" (none equal)."""
    raise NotImplementedError  # TODO: replace this line with your code


def rock_paper_scissors(player1, player2):
    """Each move is "rock", "paper" or "scissors". Return "player 1", "player 2" or "draw".
    Rock beats scissors, scissors beats paper, paper beats rock."""
    raise NotImplementedError  # TODO: replace this line with your code
