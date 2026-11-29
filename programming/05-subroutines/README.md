# 05 Subroutines, parameters and scope

**AQA 7517 spec:** 4.1.1.10 to 4.1.1.15

Topic 5 of 19. Before this: [04 String handling](../04-strings). Next: [06 Arrays (1D and 2D) and records](../06-arrays-and-records).

## The idea in plain English

A **subroutine** is a named block of code you can run whenever you want by calling its name. In Python they're all written with `def`. A subroutine that hands back a value is a **function**. One that just does something is a **procedure**.

```python
def area(width, height):     # width and height are PARAMETERS
    result = width * height  # result is a LOCAL variable
    return result            # hand the answer back

a = area(3, 4)               # 3 and 4 are the ARGUMENTS. a is now 12
```

Why bother? You write the code once and use it many times, you can test each piece on its own, and a big problem becomes lots of small ones (**decomposition**).

## Key words

- **Parameter**: the name in the brackets of `def`, a placeholder for the value passed in.
- **Return value**: what `return` hands back. `print` shows something on screen. It does not return it.
- **Local variable**: made inside a subroutine. It only exists while that subroutine runs, and can't be seen from outside. This stops different parts of a program interfering with each other.
- **Global variable**: made outside every subroutine, so everything can see it. Convenient, but risky: any subroutine can change it, which makes bugs hard to track down. Use them sparingly.
- **Stack frame**: every time a subroutine is called, the computer pushes a frame onto the **call stack** holding its return address, its parameters and its local variables. When it returns, the frame is popped off. (This is why recursion, in topic 08, works.)

## Worked example

```python
def is_vowel(ch):
    return ch.lower() in "aeiou"

def count_vowels(text):
    count = 0
    for ch in text:
        if is_vowel(ch):        # one subroutine calling another
            count = count + 1
    return count
```

## Passing lists: a trap

Numbers and strings are copied when you pass them in. Lists are passed **by reference**: the function gets the same list, not a copy. If it changes the list, the caller's list changes too. To be safe, build a new list and return it.

## Your turn

Open `subroutines.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `square` | n times n |
| ★ Warm-up | `hypotenuse` | call `square` from inside another function |
| ★ Warm-up | `describe` | use two parameters to build a sentence |
| ★★ Core | `has_digit` / `has_capital` | small helper functions |
| ★★ Core | `record_visit` | change a global variable |
| ★★ Core | `apply_discount` | return a new list, leave the old one alone |
| ★★★ Stretch | `password_problems` | build a bigger function from the helpers |
| ★★★ Stretch | `min_max_mean` | return three values from one loop |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`hypotenuse` is one line: `return (square(a) + square(b)) ** 0.5`. For `describe`, numbers must become strings before joining: `str(age)`.

</details>

<details>
<summary>★★ Core hints</summary>

- `has_digit`: loop over the characters and `return True` as soon as one is a digit. Only after the loop finishes, `return False`.
- `record_visit`: the first line is `global VISITS`. Then add 1 to it and return it.
- `apply_discount`: start `new_prices = []`. For each price, append `round(p * (100 - percent) / 100, 2)`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `password_problems`: start with an empty list and use three separate `if` statements (not `elif`), so every problem gets added.
- `min_max_mean`: set `smallest` and `largest` to `numbers[0]` and `total = 0`. One loop updates all three. The mean is `total / len(numbers)`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **05-subroutines**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/subroutines.py`](../solutions/subroutines.py). Try first: you learn far more from a checker message than from reading an answer.
