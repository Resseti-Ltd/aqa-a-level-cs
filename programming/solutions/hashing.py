"""Worked solution for topic 16: Hash tables and dictionaries  (AQA 7517 spec 4.2.6, 4.2.7)

Try the exercise in programming/16-hash-tables-and-dictionaries/hashing.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP: DICTIONARIES ───────────────────────────────

def word_counts(text):
    """Return a dictionary mapping each word (in lower case) to how many times it appears.
    word_counts("the cat and the hat") gives {"the": 2, "cat": 1, "and": 1, "hat": 1}."""
    counts = {}
    for word in text.lower().split():
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts


def most_common(text):
    """Return the word that appears most often (use word_counts). If there's a tie, return the one
    that appears first in the text."""
    counts = word_counts(text)
    best = None
    for word in text.lower().split():
        if best is None or counts[word] > counts[best]:
            best = word
    return best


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
        total = 0
        for ch in key:
            total = total + ord(ch)
        return total % self.size

    def put(self, key, value):
        """Store value under key. Start at hash(key). If that slot holds a DIFFERENT key (a
        collision), try the next slot, wrapping round to 0 at the end (linear probing). If you find
        the same key, replace its value. If the table is completely full, raise OverflowError."""
        index = self.hash(key)
        for _ in range(self.size):
            if self.keys[index] is None:
                self.keys[index] = key
                self.values[index] = value
                self.count = self.count + 1
                return
            if self.keys[index] == key:
                self.values[index] = value
                return
            index = (index + 1) % self.size
        raise OverflowError("hash table is full")

    def get(self, key):
        """Return the value stored under key. Start at hash(key) and probe the same way put does.
        If you reach an empty slot (or have checked every slot) the key isn't there: raise KeyError."""
        index = self.hash(key)
        for _ in range(self.size):
            if self.keys[index] is None:
                raise KeyError(key)
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.size
        raise KeyError(key)


# ★★★ EXAM STRETCH: REHASHING ───────────────────────────

def load_factor(table):
    """Return how full a HashTable is: count divided by size."""
    return table.count / table.size


def rehash(table, new_size):
    """Return a NEW HashTable of new_size holding every key and value from the old one.
    You can't just copy the arrays: each key's hash depends on the table size, so every key
    must be put in again."""
    new_table = HashTable(new_size)
    for i in range(table.size):
        if table.keys[i] is not None:
            new_table.put(table.keys[i], table.values[i])
    return new_table
