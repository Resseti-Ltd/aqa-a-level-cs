# 02 Selection (if, elif, else)

**AQA 7517 spec:** 4.1.1.2

Topic 2 of 19. Before this: [01 Variables, data types and operators](../01-variables-and-operators). Next: [03 Iteration (loops) and random numbers](../03-iteration).

## The idea in plain English

**Selection** means the program chooses what to do based on a condition. In Python that's `if`, `elif` (else if) and `else`.

```python
if temperature > 25:
    advice = "shorts"
elif temperature > 15:
    advice = "jumper"
else:
    advice = "coat"
```

Python checks the conditions **from the top down** and runs the **first** one that's True. Then it skips the rest. `else` catches everything that didn't match.

The lines that belong to an `if` are **indented** (4 spaces in). That's how Python knows where the `if` block ends. Every `if`, `elif` and `else` line ends with a colon `:`.

**Nested selection** is an `if` inside another `if`. You can often avoid it by combining conditions with `and` / `or`.

## The mistake everyone makes once

Order matters. This is wrong:

```python
if mark >= 40:
    return "E"
elif mark >= 90:     # never reached: 95 is already >= 40
    return "A*"
```

A mark of 95 matches the first condition, so it gets an E. **Check the most specific (highest) case first.**

The other classic is the **boundary**: is 80 an A or a B? Read the question carefully and choose between `>` and `>=`.

## Your turn

Open `selection.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `bigger` | which of two is bigger |
| ★ Warm-up | `pass_or_fail` | 40 or more passes |
| ★ Warm-up | `sign` | positive, negative or zero |
| ★★ Core | `grade` | turn a mark into a grade |
| ★★ Core | `ticket_price` | price depends on age band |
| ★★ Core | `largest_of_three` | biggest of three, careful with ties |
| ★★★ Stretch | `triangle_type` | validate first, then classify |
| ★★★ Stretch | `rock_paper_scissors` | who wins? |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`sign` needs three branches: `if n > 0:` ... `elif n < 0:` ... `else:`. Each branch has its own `return`.

</details>

<details>
<summary>★★ Core hints</summary>

- `grade`: start with `if mark >= 90:` and work downwards. Each `elif` only runs if everything above it was False, so you don't need to say "and less than 90".
- `ticket_price`: same idea. Youngest first: `if age < 5`, then `elif age < 18`, and so on.
- `largest_of_three`: `a` is the largest if `a >= b and a >= c`. If not, it's whichever of `b` and `c` is bigger.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `triangle_type`: first rule out "not a triangle" with `a >= b + c or b >= a + c or c >= a + b`. Then equilateral (all three equal), then isosceles (any two equal), then scalene.
- `rock_paper_scissors`: handle the draw first. Then list the three ways player 1 can win, joined with `or`. Anything else means player 2 won.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **02-selection**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/selection.py`](../solutions/selection.py). Try first: you learn far more from a checker message than from reading an answer.
