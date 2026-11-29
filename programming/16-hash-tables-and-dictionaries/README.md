# 16 Hash tables and dictionaries

**AQA 7517 spec:** 4.2.6, 4.2.7

Topic 16 of 19. Before this: [15 Vectors](../15-vectors). Next: [17 Binary trees and tree traversal](../17-trees).

## The idea in plain English

### Dictionaries

A **dictionary** stores **key-value pairs**. You look things up by key, not by position:

```python
ages = {"Priya": 17, "Tom": 16}
ages["Priya"]          # 17
ages["Sam"] = 18       # add a new pair
"Tom" in ages          # True
```

Dictionaries are used for **information retrieval**: counting words in a document, a phone book, a cache. Looking up a key is fast however big the dictionary gets, because underneath it's a **hash table**.

### Hash tables

A **hash table** is an array where each key's position is worked out from the key itself, by a **hashing algorithm** (hash function):

```
hash("cat") = (99 + 97 + 116) MOD 11 = 312 MOD 11 = 4      ->  store "cat" in slot 4
```

To find "cat" later, work out the hash again and go straight to slot 4. No searching, so lookups are **O(1)** on average.

A **collision** happens when two keys hash to the same slot ("act" also hashes to 4). One fix is **linear probing**: try the next slot, and the next, wrapping round at the end, until you find a free one. To find a key, you probe the same way until you find it or hit an empty slot.

```
slot:   0     1     2     3     4      5      6 ...
       [   ][   ][   ][   ][ cat ][ act ][   ]
                              ↑ hash("act") is 4, taken, so it goes in 5
```

As a table fills up, collisions get more common and it slows down. The **load factor** is how full it is (`count / size`). When it gets too high, you **rehash**: make a bigger table and put every key in again (each key's slot depends on the size, so you can't just copy).

## Your turn

Open `hashing.py` in IDLE.

| Level | What | In plain English |
|---|---|---|
| ★ Warm-up | `word_counts`, `most_common` | use a Python dictionary |
| ★★ Core | `HashTable.hash` | the hashing algorithm |
| ★★ Core | `HashTable.put`, `HashTable.get` | store and find, with linear probing |
| ★★★ Stretch | `load_factor`, `rehash` | grow the table |

## Hints

<details>
<summary>★ Warm-up hints</summary>

```python
counts = {}
for word in text.lower().split():
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1
```

`most_common`: loop through the words in order and keep the one with the highest count, only replacing it when another is strictly higher.

</details>

<details>
<summary>★★ Core hints</summary>

- `hash`: total up `ord(ch)` for each character, then `return total % self.size`.
- `put`: `index = self.hash(key)`. Loop at most `self.size` times: if the slot's key is None, store here (and add 1 to count). If it's the same key, update the value. Otherwise `index = (index + 1) % self.size`. If the loop ends, raise OverflowError.
- `get`: the same probing. An empty slot means the key isn't there: `raise KeyError(key)`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

`rehash`: make `HashTable(new_size)`, loop over every slot of the old table, and `put` each key that isn't None into the new one.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **16-hash-tables-and-dictionaries**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/hashing.py`](../solutions/hashing.py). Try first: you learn far more from a checker message than from reading an answer.
