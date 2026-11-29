# 04 String handling

**AQA 7517 spec:** 4.1.1.7

Topic 4 of 19. Before this: [03 Iteration (loops) and random numbers](../03-iteration). Next: [05 Subroutines, parameters and scope](../05-subroutines).

## The idea in plain English

A **string** is text: a sequence of characters. Each character has a **position** (an index), starting from 0.

```
text  =  " P   y   t   h   o   n "
index:    0   1   2   3   4   5
```

| What | Python | `text = "Python"` gives |
|---|---|---|
| Length | `len(text)` | `6` |
| One character | `text[0]` | `"P"` |
| Last character | `text[len(text) - 1]` or `text[-1]` | `"n"` |
| Substring (slice) | `text[1:4]` | `"yth"` (from 1, up to but not including 4) |
| Position of something | `text.find("h")` | `3` (or -1 if not found) |
| Concatenation (joining) | `"Py" + "thon"` | `"Python"` |
| Character to code | `ord("A")` | `65` |
| Code to character | `chr(66)` | `"B"` |
| Upper / lower case | `text.upper()` | `"PYTHON"` |

**Conversions** between types come up a lot, because input from a user or a file always arrives as a string:

| From → to | Python |
|---|---|
| string → integer | `int("42")` |
| string → real | `float("3.5")` |
| number → string | `str(42)` |
| string → date | `datetime.strptime("29/11/2026", "%d/%m/%Y")` |
| date → string | `date.strftime("%d/%m/%Y")` |

`"4" + "2"` is `"42"` (joining), but `4 + 2` is `6` (adding). If you get a weird answer, check the types.

## Worked example

```python
def reverse(text):
    """Reverse a string the long way, one character at a time."""
    result = ""
    for ch in text:
        result = ch + result     # put each new character at the FRONT
    return result
```

Strings can't be changed in place, so you build a new one up character by character.

## Your turn

Open `strings.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `full_name` | concatenation |
| ★ Warm-up | `first_and_last` | indexing |
| ★ Warm-up | `count_letter` | loop over a string |
| ★★ Core | `initials` | split into words, take the first letters |
| ★★ Core | `parse_score` | find, slice, convert to int |
| ★★ Core | `price_label` | number to a formatted string |
| ★★★ Stretch | `caesar` | character codes and MOD 26 |
| ★★★ Stretch | `is_palindrome` | clean up, then compare with the reverse |
| ★★★ Stretch | `days_between` | string to date conversion |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`count_letter`: start `count = 0`, then `for ch in text:` and add 1 whenever `ch == letter`.

</details>

<details>
<summary>★★ Core hints</summary>

- `initials`: `name.split()` gives `["ada", "king", "lovelace"]`. Loop through, adding `word[0].upper() + "."` to a result string.
- `parse_score`: `dash = score.find("-")`. The left part is `score[:dash]`, the right part is `score[dash + 1:]`. Wrap each in `int(...)`.
- `price_label`: `format(3.5, ".2f")` gives `"3.50"`. Put `"£"` in front.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `caesar`: for a capital letter, turn it into a position 0 to 25 with `ord(ch) - ord("A")`, add the shift, wrap with `% 26`, then turn back with `chr(ord("A") + new_position)`.
- `is_palindrome`: build a string of just the lower-case letters (`ch.isalpha()` tells you if it's a letter). `letters[::-1]` is that string reversed.
- `days_between`: convert both with `datetime.strptime(text, "%d/%m/%Y")`. Subtracting two dates gives a gap, and `gap.days` is the number of days.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **04-strings**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/strings.py`](../solutions/strings.py). Try first: you learn far more from a checker message than from reading an answer.
