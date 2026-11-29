# Programming exercises

Practice for the data structures and algorithms in the AQA spec. You write the code, then `check.py` tells you which parts work and, when something doesn't, what kind of mistake it looks like.

**New to this?** Follow the [step-by-step setup on the main page](../README.md#i-want-to-try-the-programming-exercises) first. It takes about 10 minutes and you only do it once.

## Which exercise first?

Do them in this order. Each one builds on the one before.

| Order | Topic | Spec | Folder |
|---|---|---|---|
| 1 | Stacks | 4.2.3 | [`4.2-data-structures/stacks`](4.2-data-structures/stacks) |
| 2 | Queues: linear, circular, priority | 4.2.2 | [`4.2-data-structures/queues`](4.2-data-structures/queues) |
| 3 | Graphs and graph traversal (BFS, DFS) | 4.2.4, 4.3.1 | [`4.3-algorithms/graph-traversal`](4.3-algorithms/graph-traversal) |

More topics are on the way: trees and tree traversal, hash tables, searching and sorting, Reverse Polish notation, recursion and OOP.

## What's in each folder

| File | What it is | Do you change it? |
|---|---|---|
| `README.md` | The explanation, with diagrams and hints. GitHub shows it below the file list. | No, just read it |
| `stack.py` (or `queues.py`, `graphs.py`) | The exercise. The outline is there; you fill in the gaps. | **Yes, this is where you write** |
| `test_stack.py` (and so on) | The checks that `check.py` runs. | No |

Worked solutions are in [`solutions`](solutions). Try the exercise first.

## Your first method, step by step

Open `4.2-data-structures/stacks/stack.py` in IDLE. Near the top you'll see this:

```python
class Stack:
    def __init__(self, size):
        self.size = size
        self.items = [None] * size   # the fixed-size array
        self.top = -1                # -1 means the stack is empty

    def is_empty(self):
        # TODO: return True if the stack has no items
        raise NotImplementedError
```

What it means, line by line:

- `class Stack:` describes what every stack is like. Think of it as a blueprint.
- `__init__` runs once, when a new stack is made. It's already written for you. It sets up three things every stack keeps: its `size`, an array of `items`, and a `top` pointer.
- `self` means "this particular stack". So `self.top` is this stack's top pointer. Inside a method you always write `self.` in front of these.
- `def is_empty(self):` is a **method**: something a stack can do. This one should answer True or False.
- `raise NotImplementedError` is a placeholder. It means "not written yet". Your job is to replace it.

The comment says to return True if the stack has no items. From the topic page, an empty stack has `top = -1`. So the whole method is:

```python
    def is_empty(self):
        return self.top == -1
```

`self.top == -1` is a comparison: it works out as True or False, and `return` hands that answer back.

Delete the `raise NotImplementedError` line, type the `return` line in its place, keeping the same indentation (the spaces at the start), and save. Now run `check.py` (press F5 in it, then pick stacks). The check called **new stack is empty** should now say PASS. That's the loop for every exercise: write a bit, save, check, repeat.

## How the feedback works

Most tests just say pass or fail. These say **what kind of mistake** a failure looks like, because the fix is different:

- **Process error**: you know the idea, but something slipped when you used it. For example, a pointer moved one place too far, or moved before checking whether there was space. **Fix:** check your working, line by line.
- **Knowledge gap**: the idea itself needs another look. For example, writing a stack (last in, first out) when a queue (first in, first out) was asked for. **Fix:** reread the topic page.

## Words you might see

| Word | What it means |
|---|---|
| **Repository (repo)** | A folder of files kept on GitHub. This whole site is one. |
| **Array** | A fixed number of numbered boxes. In Python we use a list made at a fixed size, like `[None] * 5`. |
| **Index** | A box's number in an array. It starts at 0, so a 5-box array has indexes 0 to 4. |
| **Pointer** | A variable holding an index, like `top` or `front`, so you know where to read or write next. |
| **Method** | A function that belongs to a class, like `push` or `pop`. |
| **`self`** | Inside a method, "the object this method was called on". |
| **`return`** | Hands an answer back from a function or method. |
| **`raise`** | Stops with an error on purpose. For example, `raise StackFullError` when pushing onto a full stack. |
| **`None`** | Python's word for "nothing here". |
| **Test** | A small piece of code that tries yours out and checks the answer. `check.py` runs them for you. |
| **Terminal** | A window where you type commands instead of clicking. You don't need one if you use IDLE. |

## For teachers

`python check.py --all --solutions` checks every worked solution; this also runs automatically through GitHub Actions on every change. The test files are ordinary pytest files too, so `pytest programming` works, and they fit GitHub Classroom autograding. Students only need Python itself: no packages to install.
