"""Worked solution for topic 07: Text files and exception handling  (AQA 7517 spec 4.1.1.9, 4.2.1)

Try the exercise in programming/07-files-and-exceptions/files.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def safe_int(text):
    """Convert text to an integer. If it isn't a valid whole number, return None instead of
    crashing. Use try / except ValueError."""
    try:
        return int(text)
    except ValueError:
        return None


def safe_divide(a, b):
    """Return a / b, or None if b is 0. Use try / except ZeroDivisionError (don't check b with an if)."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def write_lines(path, lines):
    """Write each string in `lines` to a text file at `path`, one per line (each ending with "\\n").
    Use: with open(path, "w") as f:"""
    with open(path, "w") as f:
        for line in lines:
            f.write(line + "\n")


# ★★ CORE ───────────────────────────────────────────────

def read_lines(path):
    """Read a text file and return its lines as a list of strings WITHOUT the "\\n" on the end.
    If the file doesn't exist, return an empty list (except FileNotFoundError)."""
    try:
        with open(path, "r") as f:
            lines = []
            for line in f:
                lines.append(line.rstrip("\n"))
            return lines
    except FileNotFoundError:
        return []


def count_words(path):
    """Return how many words are in a text file (words are separated by spaces or new lines)."""
    count = 0
    for line in read_lines(path):
        count = count + len(line.split())
    return count


def average_from_file(path):
    """Each line of the file should hold a number. Return the mean of the valid numbers, skipping
    any line that isn't a number. Return None if there are no valid numbers."""
    total = 0
    count = 0
    for line in read_lines(path):
        try:
            total = total + float(line)
            count = count + 1
        except ValueError:
            pass
    if count == 0:
        return None
    return total / count


# ★★★ EXAM STRETCH ──────────────────────────────────────

def save_scores(path, records):
    """records is a list of (name, score) pairs. Save them as a CSV text file: one line per record,
    like "Priya,82"."""
    with open(path, "w") as f:
        for name, score in records:
            f.write(name + "," + str(score) + "\n")


def load_scores(path):
    """Read a CSV file made by save_scores and return a list of (name, score) pairs, with score as
    an int. Skip any line that's broken (wrong number of commas, or a score that isn't a number)."""
    records = []
    for line in read_lines(path):
        parts = line.split(",")
        if len(parts) != 2:
            continue
        try:
            records.append((parts[0], int(parts[1])))
        except ValueError:
            continue
    return records


def save_binary(path, values):
    """Save a list of whole numbers, each from 0 to 255, to a BINARY file: one byte per number.
    Open with "wb" and write bytes(values)."""
    with open(path, "wb") as f:
        f.write(bytes(values))


def load_binary(path):
    """Read a binary file made by save_binary and return the numbers as a list. Open with "rb"."""
    with open(path, "rb") as f:
        return list(f.read())
