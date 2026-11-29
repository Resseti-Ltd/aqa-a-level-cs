# 10 Searching: linear and binary search

**AQA 7517 spec:** 4.3.4

Topic 10 of 19. Before this: [09 Object-oriented programming](../09-object-oriented-programming). Next: [11 Sorting: bubble sort and merge sort](../11-sorting).

## The idea in plain English

**Searching** means finding where something is in a list.

### Linear search

Start at the beginning and check each item in turn until you find it or run out.

- Works on **any** list, sorted or not.
- Slow on big lists: 1,000,000 items might take 1,000,000 checks. Its time complexity is **O(n)**: double the list, double the time.

### Binary search

Only works on a **sorted** list. Look at the **middle** item:

- If it's the target, you're done.
- If the target is **smaller**, it must be in the left half, so throw away the right half.
- If it's **bigger**, throw away the left half.
- Repeat on what's left.

```
Find 23 in:  2  5  8  12  16  23  38  56  72  91
             low          mid                high     16 < 23: go right
                              23  38  56  72  91
                              low     mid    high     56 > 23: go left
                              23  38
                             low,mid high             found 23!
```

Each look halves what's left, so 1,000,000 items need only about 20 looks. Its time complexity is **O(log n)**.

### Binary tree search

Searching a binary search tree works the same way: go left if smaller, right if bigger. That's in topic 17.

## Worked example: the three variables

```python
low = 0
high = len(items) - 1
while low <= high:            # <= matters: when low == high there's still one item to check
    mid = (low + high) // 2
    ...
```

The two classic slips: writing `low < high` (misses the last item) and writing `high = mid` instead of `mid - 1` (can loop forever).

## Your turn

Open `searching.py` in IDLE. For the binary searches, the checker counts how many items you look at, so a linear search in disguise won't pass.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `linear_search` | check each in turn |
| ★ Warm-up | `find_all` | every position, not just the first |
| ★★ Core | `binary_search` | halve the search each time |
| ★★ Core | `binary_search_steps` | see how few looks it takes |
| ★★★ Stretch | `binary_search_recursive` | the same, recursively |
| ★★★ Stretch | `first_position` | binary search with repeated values |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`for i in range(len(items)):` and `if items[i] == target: return i`. After the loop (not inside it), `return -1`.

</details>

<details>
<summary>★★ Core hints</summary>

Use the three variables above. Inside the loop: if `items[mid] == target` return `mid`; `elif target < items[mid]`: `high = mid - 1`; else `low = mid + 1`. After the loop return -1. For the step count, add 1 each time you work out a new `mid`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- Recursive: instead of changing `low` or `high` and looping, return a call to yourself with the new `low` and `high`.
- `first_position`: when you find a match, don't return. Save `answer = mid` and set `high = mid - 1` to keep looking left. Return `answer` at the end.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **10-searching**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/searching.py`](../solutions/searching.py). Try first: you learn far more from a checker message than from reading an answer.
