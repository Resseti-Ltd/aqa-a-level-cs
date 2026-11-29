# 01 Variables, data types and operators

**AQA 7517 spec:** 4.1.1.1 to 4.1.1.6

Topic 1 of 19. Before this: nothing, start here. Next: [02 Selection (if, elif, else)](../02-selection).

## The idea in plain English

A **variable** is a container that holds a value. `age = 16` puts 16 in a box called `age`. You can change it's value later.

A **constant** is a container whose value never changes, like `VAT_RATE = 0.2`. Giving it a name makes code easier to read, and if VAT changes you only edit one line. Python writes constants in CAPITALS by habit.

Every value has a **data type**:

| Type | Example | In Python |
|---|---|---|
| Integer (whole number) | `16` | `int` |
| Real / float (decimal) | `3.75` | `float` |
| Boolean | `True` or `False` | `bool` |
| Character | `'A'` | a string of length 1 |
| String (text) | `"hello"` | `str` |

## The operators you need

| What | Pseudocode | Python | `17 ? 5` gives |
|---|---|---|---|
| Addition | `+` | `+` | `22` |
| Subtraction | `-` | `-` | `12` |
| Multiplication | `*` | `*` | `85` |
| "Real" division | `/` | `/` | `3.4` |
| Integer division (whole part) | `DIV` | `//` | `3` |
| Remainder | `MOD` | `%` | `2` |
| Power | `^` | `**` | `1419857` |

**Rounding** goes to the nearest whole number (3.7 becomes 4). **Truncating** just chops off the decimals (3.7 becomes 3, and -3.7 becomes -3). One Python quirk: `round(2.5)` gives `2`, because Python rounds exact halves to the even number. The checks here avoid exact halves.

**Relational operators** compare two values and give True or False: `==` (equal to), `!=` (not equal to), `<` (less than), `>` (greater than), `<=` (less than or equal to) and `>=` (greater than or equal to). Note that `==` compares, while `=` assigns.

**Boolean operators** combine True/False values: `and` is True when both sides are True, `or` is True when at least one side is True, and `not` flips a value, so `not False` is True. **XOR** (exclusive or) is True when exactly one side is True.

**Shortcut:** `n //= 5` means the same as `n = n // 5`. This works for every operator: `+=`, `-=`, `*=`, `/=`, `//=`, `%=` and `**=`. It's fine in your code, but in exam pseudocode write it out in full: `n ← n DIV 5`.

## Worked example

```python
def split_pounds(pence):
    """Turn 347 pence into (3, 47)."""
    pounds = pence // 100      # DIV: how many whole 100s
    left_over = pence % 100    # MOD: what's left after taking them out
    return pounds, left_over
```

`return pounds, left_over` hands back two values together (a "tuple"). That pattern, DIV for "how many whole lots" and MOD for "what's left", comes up all the time.

## Your turn

Open `variables.py` in IDLE. Each function has a description in triple quotes saying what it should do. Replace each `raise NotImplementedError` with your code.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `rectangle_area` | width times height |
| ★ Warm-up | `price_with_vat` | add 20% on, using the constant |
| ★ Warm-up | `mean_of_three` | add up, divide by 3 |
| ★★ Core | `split_minutes` | minutes into hours and minutes |
| ★★ Core | `is_even` | does it divide by 2 exactly? |
| ★★ Core | `round_and_truncate` | spot the difference between the two |
| ★★★ Stretch | `is_leap_year` | one Boolean expression, three rules |
| ★★★ Stretch | `xor` | build XOR from and, or, not |
| ★★★ Stretch | `coins` | fewest coins for an amount |

## Hints

<details>
<summary>★ Warm-up hints</summary>

Each of these is one line starting with `return`. For the mean, use brackets so the adding happens before the dividing: `(a + b + c) / 3`. Without them, Python divides `c` by 3 first.

</details>

<details>
<summary>★★ Core hints</summary>

- `split_minutes`: hours is `total_minutes // 60`, minutes left is `total_minutes % 60`. Return both: `return hours, minutes`.
- `is_even`: `n % 2 == 0` is already True or False, so you can return it directly. You don't need an `if`.
- `round_and_truncate`: Python has `round(x)` and `int(x)`. Try both on -3.7 in the IDLE shell to see the difference.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `is_leap_year`: "divides by 4" is `year % 4 == 0`. Build it in two parts: (divides by 4 **and** doesn't divide by 100) **or** divides by 400.
- `xor`: exactly one is True means "a and not b" or "b and not a".
- `coins`: work from the biggest coin down. How many 50s? `pence // 50`. What's left? `pence % 50`. Repeat for 20, 10, 5, 2, and whatever is left is 1p coins.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **01-variables-and-operators**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/variables.py`](../solutions/variables.py). Try first: you learn far more from a checker message than from reading an answer.
