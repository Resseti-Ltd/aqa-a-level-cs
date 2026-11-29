# 06 Arrays (1D and 2D) and records

**AQA 7517 spec:** 4.1.1.1, 4.2.1

Topic 6 of 19. Before this: [05 Subroutines, parameters and scope](../05-subroutines). Next: [07 Text files and exception handling](../07-files-and-exceptions).

## The idea in plain English

An **array** is a numbered row of boxes that all hold the same kind of thing. In exam pseudocode arrays have a **fixed size**. In Python we use a **list**, and to act like a fixed-size array we create it at full size up front.

```python
scores = [0] * 5          # an array of 5 boxes, all 0
scores[2] = 17            # put 17 in box number 2 (the THIRD box: we count from 0)
```

A **2D array** is an array of arrays: a grid. The first index picks the row, the second picks the column.

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
grid[1][0]     # row 1, column 0  ->  4
len(grid)      # number of rows    ->  2
len(grid[0])   # number of columns ->  3
```

A **record** groups related data of different types under field names: a student has a name (string), a year (integer) and some scores (array). Python doesn't have a "record" keyword, so we use a dictionary:

```python
student = {"name": "Priya", "year": 12, "scores": [70, 80]}
student["name"]     # "Priya"
```

## Worked example

```python
def count_above(grid, limit):
    """How many values in a 2D grid are above a limit?"""
    count = 0
    for row in grid:            # each row is itself a list
        for value in row:
            if value > limit:
                count = count + 1
    return count
```

Two loops, one inside the other: the outer goes down the rows, the inner goes along each row.

## Your turn

Open `arrays.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `make_array` | a fixed-size array |
| ★ Warm-up | `total` | add up an array |
| ★ Warm-up | `index_of_highest` | WHERE is the biggest? |
| ★★ Core | `row_total` / `column_total` | 2D arrays both ways |
| ★★ Core | `make_student` / `top_student` | records |
| ★★★ Stretch | `winner` | noughts and crosses: rows, columns, diagonals |
| ★★★ Stretch | `rotate_clockwise` | build a new 2D array from an old one |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`index_of_highest`: keep `best = 0` (an index, not a value). Loop `for i in range(1, len(numbers)):` and if `numbers[i] > numbers[best]`, set `best = i`.

</details>

<details>
<summary>★★ Core hints</summary>

- `column_total`: loop over every row number `r` and add `grid[r][col]`.
- `top_student`: for each record, the mean is `total(s["scores"]) / len(s["scores"])`. Keep track of the best mean so far and that student's name.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `winner`: make a list of all 8 lines (3 rows, 3 columns, 2 diagonals), each a list of 3 squares. Then check each line: same symbol three times, and not `" "`.
- `rotate_clockwise`: the new grid has one row for each old column. New row `c` is column `c` read from the **bottom** up: `for r in range(rows - 1, -1, -1)`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **06-arrays-and-records**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/arrays.py`](../solutions/arrays.py). Try first: you learn far more from a checker message than from reading an answer.
