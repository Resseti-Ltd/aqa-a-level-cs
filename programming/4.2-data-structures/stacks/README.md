# Stacks

**AQA 7517 spec: 4.2.3 Stacks**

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

1. Open `stack.py` and complete each method. Don't use Python's `list.append` or `list.pop`: use the array and the top pointer.
2. Run the tests from the repo root:

```
pytest programming/4.2-data-structures/stacks
```

When a test fails, read the message. It tells you whether it looks like a **process error** (you know the idea but slipped when applying it) or a **knowledge gap** (the idea itself needs another look).

The worked solution is in `programming/solutions/stack.py`. Try it yourself first.
