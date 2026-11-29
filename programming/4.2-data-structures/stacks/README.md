# Stacks

**AQA 7517 spec: 4.2.3 Stacks**

Exercise 1 of 3. Start here if you're new.

A stack is a **last in, first out (LIFO)** structure. The last item you push is the first one you pop, like a pile of plates.

```
push 5      push 8      push 3      pop → 3
                         [3] ← top
             [8] ← top   [8]          [8] ← top
 [5] ← top   [5]         [5]          [5]
```

## The operations you need to know

| Operation | What it does |
|---|---|
| `push(item)` | Adds an item to the top. Fails if the stack is full. |
| `pop()` | Removes and returns the top item. Fails if the stack is empty. |
| `peek()` | Returns the top item **without** removing it. |
| `is_empty()` | True if there are no items. |
| `is_full()` | True if a fixed-size stack has no space left. |

## How a stack is stored

At A-level you are expected to implement a stack with a **fixed-size array** and a **top pointer**:

```
index:   0    1    2    3    4
items: [ 5 ][ 8 ][ 3 ][   ][   ]
                    ↑
                   top = 2
```

- An empty stack has `top = -1`.
- `push` adds 1 to `top`, then writes to `items[top]`.
- `pop` reads `items[top]`, then takes 1 off `top`.
- The stack is full when `top == size - 1`.

## Where stacks are used

- Undo in an editor, the back button in a browser
- The call stack: storing return addresses and local variables for subroutine calls, including recursion
- Evaluating Reverse Polish notation
- Depth-first search (see `4.3-algorithms/graph-traversal`)

## Your turn

Open `stack.py` in IDLE. Replace each `raise NotImplementedError` with your own code, in this order:

| Method | In plain English | Roughly how long |
|---|---|---|
| `is_empty` | Is the top pointer still at -1? | 1 line |
| `is_full` | Is the top pointer at the last index? | 1 line |
| `push` | If full, raise `StackFullError`. Otherwise move `top` up one, then put the item there. | 4 lines |
| `pop` | If empty, raise `StackEmptyError`. Otherwise take the item at `top`, move `top` down one, then return the item. | 5 lines |
| `peek` | If empty, raise `StackEmptyError`. Otherwise return the item at `top` without moving anything. | 3 lines |

Use `self.items` and `self.top` only: don't use Python's built-in `append` or `pop`. The exam expects you to understand the pointer, and these built-ins hide it.

Never written a method before? The [first one is walked through here](../../README.md#your-first-method-step-by-step).

## Hints

Stuck? Open one hint at a time. Each one gives away a little more.

<details>
<summary>Hint 1: is_full</summary>

The array has `self.size` boxes, numbered from 0. So the last box is number `self.size - 1`, not `self.size`. The stack is full when `top` is pointing at that last box.

</details>

<details>
<summary>Hint 2: raising an error</summary>

To stop with an error, write `raise StackFullError()`. Put the check first, so nothing changes if the stack is full:

```python
if self.is_full():
    raise StackFullError()
```

You can call your own methods with `self.` in front, like `self.is_full()`.

</details>

<details>
<summary>Hint 3: the order in push and pop</summary>

Order matters, and it's the most common slip:

- **push:** move first, then store. `self.top = self.top + 1`, then `self.items[self.top] = item`.
- **pop:** read first, then move. Save `self.items[self.top]` in a variable, take 1 off `self.top`, then return the variable.

</details>

<details>
<summary>Hint 4: pop in full</summary>

```python
def pop(self):
    if self.is_empty():
        raise StackEmptyError()
    item = self.items[self.top]
    self.top = self.top - 1
    return item
```

`peek` is the same without the line that moves `top`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **stacks**. Each line tells you PASS, NOT YET, ERROR or NOT STARTED. A NOT YET message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page). Fix, save, check again.

Not set up yet? Follow the [step-by-step guide on the main page](../../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/stack.py`](../../solutions/stack.py).
