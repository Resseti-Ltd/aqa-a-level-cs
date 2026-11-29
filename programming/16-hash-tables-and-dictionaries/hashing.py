"""Topic 16: Hash tables and dictionaries  (AQA 7517 spec 4.2.6, 4.2.7)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "16-hash-tables-and-dictionaries".
"""

# ★ WARM-UP: DICTIONARIES ───────────────────────────────

def word_counts(text):
    """Return a dictionary mapping each word (in lower case) to how many times it appears.
    word_counts("the cat and the hat") gives {"the": 2, "cat": 1, "and": 1, "hat": 1}."""
    raise NotImplementedError  # TODO: replace this line with your code


def most_common(text):
    """Return the word that appears most often (use word_counts). If there's a tie, return the one
    that appears first in the text."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE: A HASH TABLE ─────────────────────────────────

class HashTable:
    def __init__(self, size):
        """Already written for you. Two parallel arrays: keys[i] and values[i] are one slot.
        None means the slot is empty. count is how many keys are stored."""
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.count = 0

    def hash(self, key):
        """The hashing algorithm: add up the character codes (ord) of every character in the key,
        then MOD by the table size. hash("cat") in a table of size 11 is (99 + 97 + 116) % 11 = 4."""
        raise NotImplementedError  # TODO: replace this line with your code

    def put(self, key, value):
        """Store value under key. Start at hash(key). If that slot holds a DIFFERENT key (a
        collision), try the next slot, wrapping round to 0 at the end (linear probing). If you find
        the same key, replace its value. If the table is completely full, raise OverflowError."""
        raise NotImplementedError  # TODO: replace this line with your code

    def get(self, key):
        """Return the value stored under key. Start at hash(key) and probe the same way put does.
        If you reach an empty slot (or have checked every slot) the key isn't there: raise KeyError."""
        raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH: REHASHING ───────────────────────────

def load_factor(table):
    """Return how full a HashTable is: count divided by size."""
    raise NotImplementedError  # TODO: replace this line with your code


def rehash(table, new_size):
    """Return a NEW HashTable of new_size holding every key and value from the old one.
    You can't just copy the arrays: each key's hash depends on the table size, so every key
    must be put in again."""
    raise NotImplementedError  # TODO: replace this line with your code
