import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, expect_error, PE, KG

m = load(__file__, "hashing.py")


def test_1_word_counts():
    got = m.word_counts("the cat and the hat")
    assert got == {"the": 2, "cat": 1, "and": 1, "hat": 1}, PE + f"you gave {got}. If a word is already a key add 1, otherwise set it to 1."
    assert m.word_counts("Go go GO") == {"go": 3}, PE + "count words in lower case so 'Go' and 'go' are the same word."
    assert m.word_counts("") == {}


def test_1_most_common():
    assert m.most_common("a b b c b a") == "b"
    assert m.most_common("x y y x") == "x", PE + "with a tie, return the word that appears FIRST in the text."


def test_2_hash_function():
    t = m.HashTable(11)
    assert t.hash("cat") == 4, PE + f"(99 + 97 + 116) % 11 = 4, you gave {t.hash('cat')}. Add up ord() of every character, then % self.size."
    assert t.hash("") == 0
    assert all(0 <= t.hash(w) < 11 for w in ["apple", "zebra", "Q", "hash table"]), KG + "a hash must always be a valid index: 0 to size - 1. That's what % size guarantees."


def test_2_put_and_get():
    t = m.HashTable(11)
    t.put("cat", "meow")
    t.put("dog", "woof")
    assert t.get("cat") == "meow" and t.get("dog") == "woof"
    assert t.keys[4] == "cat", PE + "'cat' should be stored in slot hash('cat') = 4."
    t.put("cat", "purr")
    assert t.get("cat") == "purr", PE + "putting an existing key again should UPDATE its value."
    assert t.count == 2, PE + "updating an existing key shouldn't add to count."
    with expect_error(KeyError, PE + "getting a key that isn't there should raise KeyError."):
        t.get("cow")


def test_2_collisions_use_linear_probing():
    t = m.HashTable(11)
    t.put("cat", 1)
    t.put("act", 2)          # same letters, same hash: a collision
    assert t.get("cat") == 1, KG + "'act' has the same hash as 'cat'. That's a COLLISION: don't overwrite, move on to the next free slot."
    assert t.keys[5] == "act", PE + "with linear probing, 'act' should go in the next slot along: 5."
    assert t.get("act") == 2, PE + "get must probe the same way put did: if the slot holds a different key, try the next one."
    t2 = m.HashTable(5)
    t2.put("c", 1)           # ord("c") = 99, 99 % 5 = 4: the last slot
    t2.put("h", 2)           # ord("h") = 104, 104 % 5 = 4 again: slot 4 is taken
    assert t2.keys[0] == "h", PE + "after the last slot, probing must wrap round to slot 0: index = (index + 1) % size."
    assert t2.get("h") == 2


def test_2_full_table():
    t = m.HashTable(2)
    t.put("a", 1); t.put("b", 2)
    with expect_error(OverflowError, PE + "when every slot is taken, put should raise OverflowError instead of looping forever."):
        t.put("c", 3)


def test_3_load_factor():
    t = m.HashTable(10)
    for w in ["one", "two", "three"]:
        t.put(w, len(w))
    assert m.load_factor(t) == 0.3, PE + f"3 keys in 10 slots is a load factor of 0.3, you gave {m.load_factor(t)}."


def test_3_rehash():
    t = m.HashTable(5)
    words = ["ant", "bee", "cat", "dog"]
    for w in words:
        t.put(w, w.upper())
    bigger = m.rehash(t, 13)
    assert isinstance(bigger, m.HashTable) and bigger.size == 13
    assert bigger is not t
    for w in words:
        assert bigger.get(w) == w.upper(), PE + f"'{w}' went missing in the new table."
    assert bigger.keys != t.keys + [None] * 8, KG + "you can't just copy the old array: each key's slot depends on the table size. put each key into the new table."
    assert bigger.count == 4
