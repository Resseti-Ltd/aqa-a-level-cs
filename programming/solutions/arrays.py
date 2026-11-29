"""Worked solution for topic 06: Arrays (1D and 2D) and records  (AQA 7517 spec 4.1.1.1, 4.2.1)

Try the exercise in programming/06-arrays-and-records/arrays.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def make_array(size, value):
    """Return a fixed-size array (a Python list) of `size` items, every one set to `value`.
    make_array(3, 0) gives [0, 0, 0]."""
    return [value] * size


def total(numbers):
    """Return the total of a list of numbers using a loop. Don't use sum()."""
    running = 0
    for n in numbers:
        running = running + n
    return running


def index_of_highest(numbers):
    """Return the INDEX (position) of the largest number in a non-empty list. If there's a tie,
    return the first one. index_of_highest([4, 9, 2]) gives 1."""
    best = 0
    for i in range(1, len(numbers)):
        if numbers[i] > numbers[best]:
            best = i
    return best


# ★★ CORE ───────────────────────────────────────────────

def row_total(grid, row):
    """grid is a 2D array (a list of rows). Return the total of one row."""
    running = 0
    for value in grid[row]:
        running = running + value
    return running


def column_total(grid, col):
    """Return the total of one COLUMN of a 2D array: grid[r][col] for every row r."""
    running = 0
    for r in range(len(grid)):
        running = running + grid[r][col]
    return running


def make_student(name, year, scores):
    """Return a record (a dictionary) for a student with the fields "name", "year" and "scores"."""
    return {"name": name, "year": year, "scores": scores}


def top_student(students):
    """students is a list of student records. Return the NAME of the one with the highest
    mean score. Assume nobody ties."""
    best_name = None
    best_mean = None
    for s in students:
        mean = total(s["scores"]) / len(s["scores"])
        if best_mean is None or mean > best_mean:
            best_mean = mean
            best_name = s["name"]
    return best_name


# ★★★ EXAM STRETCH ──────────────────────────────────────

def winner(board):
    """board is a 3 by 3 noughts and crosses grid of "X", "O" or " ". Return "X" or "O" if they
    have three in a row (across, down or diagonal), otherwise None."""
    lines = []
    for i in range(3):
        lines.append([board[i][0], board[i][1], board[i][2]])   # row i
        lines.append([board[0][i], board[1][i], board[2][i]])   # column i
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])
    for line in lines:
        if line[0] != " " and line[0] == line[1] == line[2]:
            return line[0]
    return None


def rotate_clockwise(grid):
    """Return a NEW 2D array that is `grid` turned 90 degrees clockwise. The grid can be any
    rectangle. [[1, 2, 3], [4, 5, 6]] becomes [[4, 1], [5, 2], [6, 3]]."""
    rows = len(grid)
    cols = len(grid[0])
    result = []
    for c in range(cols):
        new_row = []
        for r in range(rows - 1, -1, -1):
            new_row.append(grid[r][c])
        result.append(new_row)
    return result
