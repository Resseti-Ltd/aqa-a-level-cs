# 03 Iteration (loops) and random numbers

**AQA 7517 spec:** 4.1.1.2, 4.1.1.8

Topic 3 of 19. Before this: [02 Selection (if, elif, else)](../02-selection). Next: [04 String handling](../04-strings).

## The idea in plain English

**Iteration** means repeating. There are two kinds:

- **Definite** iteration: you know how many times before you start. "Do this 10 times." In Python: a `for` loop.
- **Indefinite** iteration: you keep going until something happens. "Keep rolling until you get a 6." In Python: a `while` loop.

```python
for i in range(1, 6):      # i is 1, 2, 3, 4, 5  (stops BEFORE 6)
    print(i)

n = 1
while n < 100:             # keeps going as long as this is True
    n = n * 2
```

`range(a, b)` counts from `a` up to **but not including** `b`. `range(5)` means 0, 1, 2, 3, 4. This catches everyone out at first.

A **running total** is a variable you add to each time round the loop. Start it at 0 for adding, or at 1 for multiplying.

A **nested loop** is a loop inside a loop. The inner one runs all the way through for each single step of the outer one, like the minutes going all the way round for each hour.

## Random numbers

```python
import random
random.seed(42)                 # optional: makes the "random" sequence repeatable
roll = random.randint(1, 6)     # a whole number from 1 to 6, both ends included
```

Real programs usually don't set a seed. Here we do, so the checker knows which numbers you should get.

## Worked example

```python
def count_evens(numbers):
    """How many even numbers are in a list?"""
    count = 0                    # running total starts at 0
    for n in numbers:            # a for loop can go straight through a list
        if n % 2 == 0:
            count = count + 1
    return count                 # return AFTER the loop, not inside it
```

A very common slip is putting `return` inside the loop by indenting it too far. Then the function stops after the first go round.

## Your turn

Open `iteration.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `count_up` | list 1 to n |
| ★ Warm-up | `sum_to` | running total |
| ★ Warm-up | `times_table` | n x 1 up to n x 12 |
| ★★ Core | `factorial` | running product |
| ★★ Core | `digit_sum` | while loop with % and // |
| ★★ Core | `dice_rolls` | random numbers in a loop |
| ★★★ Stretch | `is_prime` | stop as soon as you find a factor |
| ★★★ Stretch | `multiplication_grid` | nested loops make a 2D list |
| ★★★ Stretch | `rolls_until_six` | indefinite iteration |

## Hints

<details>
<summary>★ Warm-up hints</summary>

Start with an empty list `numbers = []` (or a total of 0), loop with `for i in range(1, n + 1):`, and inside the loop do `numbers.append(i)` (or `total = total + i`). Return after the loop.

</details>

<details>
<summary>★★ Core hints</summary>

- `factorial`: like `sum_to` but multiply, and start `result` at 1.
- `digit_sum`: `n % 10` is the last digit (472 % 10 is 2) and `n // 10` removes it (472 // 10 is 47). Loop `while n > 0:`.
- `dice_rolls`: `random.seed(seed)` once, before the loop. Then append `random.randint(1, 6)` each time round.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `is_prime`: numbers below 2 aren't prime. Then try `divisor = 2, 3, 4, ...` while `divisor * divisor <= n`. If any divides exactly, return False straight away. If the loop finishes, return True.
- `multiplication_grid`: outer loop makes each `row = []`, inner loop appends to it, then append the row to `grid`.
- `rolls_until_six`: seed first. Count starts at 1, and `while random.randint(1, 6) != 6:` add 1.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **03-iteration**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/iteration.py`](../solutions/iteration.py). Try first: you learn far more from a checker message than from reading an answer.
