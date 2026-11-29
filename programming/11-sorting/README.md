# 11 Sorting: bubble sort and merge sort

**AQA 7517 spec:** 4.3.5

Topic 11 of 19. Before this: [10 Searching: linear and binary search](../10-searching). Next: [12 Stacks](../12-stacks).

## The idea in plain English

**Sorting** puts items in order. AQA asks for two algorithms.

### Bubble sort

Go along the list comparing each pair of **neighbours**. If they're the wrong way round, **swap** them. One pass pushes the biggest item to the end, like a bubble rising. Keep doing passes until a whole pass makes **no swaps**.

```
Pass 1:  [5 1] 4 2 8  ->  1 [5 4] 2 8  ->  1 4 [5 2] 8  ->  1 4 2 [5 8]  ->  1 4 2 5 8
Pass 2:  1 [4 2] 5 8  ->  1 2 4 5 8 ...
Pass 3:  no swaps, so stop.
```

- Simple, and uses no extra memory.
- Slow: **O(n²)**. Double the list, four times the work.
- Fast on a list that's already nearly sorted, **if** you stop early when a pass makes no swaps.

### Merge sort

A **divide and conquer** algorithm:

1. **Split** the list in half, again and again, until every piece has one item. One item is already sorted.
2. **Merge** pairs of sorted pieces back together. Merging is easy: keep taking the smaller of the two front items.

```
[38 27 43 3]
[38 27] [43 3]          split
[38] [27] [43] [3]      split
[27 38] [3 43]          merge
[3 27 38 43]            merge
```

- Fast: **O(n log n)**. Sorting 1,000,000 items takes about 20 million steps, against about a trillion for bubble sort.
- Needs extra memory for the merged lists.
- Naturally recursive.

A **stable** sort keeps equal items in their original order. Both of these can be stable if you're careful: only swap or take from the right when it's strictly smaller.

## Your turn

Open `sorting.py` in IDLE. Don't use Python's `sorted()` or `.sort()`: the point is to write the algorithm. The checker counts comparisons to make sure your algorithm does what it should.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `is_sorted` | check every neighbouring pair |
| ★ Warm-up | `swap` | the temporary variable trick |
| ★ Warm-up | `bubble_pass` | one pass of bubble sort |
| ★★ Core | `bubble_sort` | passes until no swaps |
| ★★ Core | `merge` | combine two sorted lists |
| ★★★ Stretch | `merge_sort` | split, sort halves, merge |
| ★★★ Stretch | `rank_students` | sort records, highest first, stable |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`swap`: `temp = items[i]`, `items[i] = items[j]`, `items[j] = temp`. `bubble_pass`: copy with `result = list(items)`, then `for i in range(len(result) - 1):` compare `result[i]` and `result[i + 1]`.

</details>

<details>
<summary>★★ Core hints</summary>

- `bubble_sort`: set `swapped = True`, then `while swapped:`. Inside, set `swapped = False` before the pass, and `True` whenever you swap.
- `merge`: keep an index into each list (`i` and `j`). While both have items left, append the smaller front item and move that index on. Then append whatever is left in either list.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `merge_sort`: if `len(items) <= 1`, return a copy. Otherwise `mid = len(items) // 2` and `return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))`.
- `rank_students`: bubble sort, but compare `result[i][1]` (the score) and swap when the left score is strictly **less** (we want highest first).

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **11-sorting**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/sorting.py`](../solutions/sorting.py). Try first: you learn far more from a checker message than from reading an answer.
