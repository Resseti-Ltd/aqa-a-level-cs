# 12 Stacks

**AQA 7517 spec:** 4.2.3

Topic 12 of 19. Before this: [11 Sorting: bubble sort and merge sort](../11-sorting). Next: [13 Queues: linear, circular and priority](../13-queues).

## The idea in plain English

A **stack** is a **last in, first out (LIFO)** structure. The last item you push is the first one you pop, like a pile of plates.

```
push 5      push 8      push 3      pop → 3
                         [3] ← top
             [8] ← top   [8]          [8] ← top
 [5] ← top   [5]         [5]          [5]
```

| Operation | What it does |
|---|---|
| `push(item)` | Adds an item to the top. Fails if the stack is full (**stack overflow**). |
| `pop()` | Removes and returns the top item. Fails if the stack is empty (**stack underflow**). |
| `peek()` | Returns the top item **without** removing it. |
| `is_empty()` | True if there are no items. |
| `is_full()` | True if a fixed-size stack has no space left. |

## How a stack is stored

A **static** stack has a fixed size, set when it's made. At A-level you implement it with a **fixed-size array** and a **top pointer**:

```
index:   0    1    2    3    4
items: [ 5 ][ 8 ][ 3 ][   ][   ]
                    ↑
                   top = 2
```

- An empty stack has `top = -1`.
- `push` adds 1 to `top`, **then** writes to `items[top]`.
- `pop` reads `items[top]`, **then** takes 1 off `top`. (The old value stays in the array, but it's no longer part of the stack.)
- The stack is full when `top == size - 1`.

A **dynamic** stack can grow and shrink as needed, using memory from the heap. It never fills up unless the computer runs out of memory.

## Where stacks are used

- Undo in an editor, the back button in a browser
- The call stack: return addresses and local variables for subroutine calls, including recursion (topic 08)
- Evaluating Reverse Polish notation (topic 14)
- Depth-first search (topic 18)
- Checking brackets match, which you'll do below

## Your turn

Open `stack.py` in IDLE. `__init__` is already written. Use `self.items` and `self.top` only: don't use Python's `append` or `pop`. The exam expects you to understand the pointer, and those hide it.

| Level | Method / function | In plain English |
|---|---|---|
| ★ Warm-up | `is_empty` | is top still -1? |
| ★ Warm-up | `is_full` | is top at the last index? |
| ★★ Core | `push` | check, move top up, store |
| ★★ Core | `pop` | check, read, move top down |
| ★★ Core | `peek` | check, read, don't move |
| ★★★ Stretch | `reverse_with_stack` | use your stack to reverse a string |
| ★★★ Stretch | `brackets_balanced` | the classic stack application |

## Hints

<details>
<summary>★ Warm-up hints</summary>

The array has `self.size` boxes numbered from 0, so the last box is `self.size - 1`. `is_full` is `return self.top == self.size - 1`.

</details>

<details>
<summary>★★ Core hints</summary>

```python
def pop(self):
    if self.is_empty():
        raise StackEmptyError()
    item = self.items[self.top]
    self.top = self.top - 1
    return item
```

`push` is the mirror image: check `is_full`, add 1 to `top`, then `self.items[self.top] = item`. `peek` is `pop` without moving `top`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `reverse_with_stack`: make `Stack(len(text))`, push every character, then pop until empty, adding each to a result string.
- `brackets_balanced`: push every opening bracket. On a closing bracket, if the stack is empty or what you pop isn't the matching opener, return False. After the loop, return whether the stack is empty.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **12-stacks**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/stack.py`](../solutions/stack.py). Try first: you learn far more from a checker message than from reading an answer.
