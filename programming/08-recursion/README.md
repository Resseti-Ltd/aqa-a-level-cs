# 08 Recursion

**AQA 7517 spec:** 4.1.1.15, 4.1.1.16

Topic 8 of 19. Before this: [07 Text files and exception handling](../07-files-and-exceptions). Next: [09 Object-oriented programming](../09-object-oriented-programming).

## The idea in plain English

A **recursive** subroutine is one that **calls itself**. It solves a big problem by solving a slightly smaller version of the same problem, until it reaches a version so small the answer is obvious.

Every recursive subroutine needs:

1. A **base case**: the smallest version, answered directly with no recursive call. This is what stops it.
2. A **general case**: calls itself on a smaller version, and builds the answer from that.

```python
def factorial(n):
    if n == 0:                     # base case
        return 1
    return n * factorial(n - 1)    # general case: a smaller problem
```

## What actually happens

Each call gets its own **stack frame** on the call stack, holding its own copy of `n` and where to return to.

```
factorial(3)                 waits for factorial(2), then does 3 * that
  factorial(2)               waits for factorial(1), then does 2 * that
    factorial(1)             waits for factorial(0), then does 1 * that
      factorial(0) = 1       base case: no more calls
    1 * 1 = 1
  2 * 1 = 2
3 * 2 = 6
```

The calls go **down** until they hit the base case, then the answers come back **up**. No base case, or a general case that doesn't get closer to it, means the stack keeps growing until Python stops it with a `RecursionError` (a **stack overflow**).

**Recursion or a loop?** Anything recursive can be written with a loop. Recursion is often shorter and more natural for things that are recursive by nature, like trees and nested lists, but each call uses memory for its stack frame.

## Your turn

Open `recursion.py` in IDLE. The checker also checks your functions really do call themselves.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `factorial` | the classic |
| ★ Warm-up | `countdown` | build a list recursively |
| ★ Warm-up | `sum_list` | first item plus the sum of the rest |
| ★★ Core | `power` | base times base to one less |
| ★★ Core | `fibonacci` | two base cases, two recursive calls |
| ★★ Core | `reverse` | recursion on strings |
| ★★★ Stretch | `to_binary` | denary to binary |
| ★★★ Stretch | `flatten` | lists inside lists, any depth |
| ★★★ Stretch | `hanoi` | the Towers of Hanoi puzzle |

## Hints

<details>
<summary>★ Warm-up hints</summary>

Always write the base case first. `countdown`: if `n == 0` return `[]`, otherwise `return [n] + countdown(n - 1)`. `sum_list`: if the list is empty return 0, otherwise `return numbers[0] + sum_list(numbers[1:])`.

</details>

<details>
<summary>★★ Core hints</summary>

- `power`: base case `exponent == 0` gives 1. General: `base * power(base, exponent - 1)`.
- `fibonacci`: if `n < 2`, return `n` (that covers both 0 and 1). Otherwise add the two previous ones.
- `reverse`: empty string is the base case. Otherwise `reverse(text[1:]) + text[0]`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `to_binary`: if `n < 2`, return `str(n)`. Otherwise `to_binary(n // 2) + str(n % 2)`.
- `flatten`: loop through the items. If an item is a list, add `flatten(item)` to the result. Otherwise append the item.
- `hanoi`: with no discs there are no moves. Otherwise: the moves for n-1 discs from source to **spare**, then the move `(source, target)`, then the moves for n-1 discs from spare to target.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **08-recursion**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/recursion.py`](../solutions/recursion.py). Try first: you learn far more from a checker message than from reading an answer.
