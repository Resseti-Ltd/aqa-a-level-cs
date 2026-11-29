# Programming exercises

Everything you need to be able to program for AQA A-level Computer Science, from your very first variable up to Dijkstra's algorithm. You write the code, then `check.py` tells you which parts work and, when something doesn't, what kind of mistake it looks like.

**New to this?** Follow the [step-by-step setup on the main page](../README.md#i-want-to-try-the-programming-exercises) first. It takes about 10 minutes and you only do it once.

## The learning path

Work through the topics in order. Each one builds on the ones before, so if you're new to programming, start at 01. If you're already confident, jump to whatever you need.

| # | Topic | AQA spec | What you'll practise |
|---|---|---|---|
| **Fundamentals** | | | |
| 01 | [Variables, data types and operators](01-variables-and-operators) | 4.1.1.1 to 4.1.1.6 | DIV, MOD, rounding vs truncating, Boolean logic, constants |
| 02 | [Selection](02-selection) | 4.1.1.2 | if, elif, else, boundaries, the order of conditions |
| 03 | [Iteration and random numbers](03-iteration) | 4.1.1.2, 4.1.1.8 | for and while loops, running totals, nested loops |
| 04 | [String handling](04-strings) | 4.1.1.7 | indexing, slicing, character codes, type conversions, dates |
| 05 | [Subroutines and scope](05-subroutines) | 4.1.1.10 to 4.1.1.15 | parameters, return values, local and global variables |
| 06 | [Arrays and records](06-arrays-and-records) | 4.1.1.1, 4.2.1 | 1D and 2D arrays, records |
| 07 | [Files and exceptions](07-files-and-exceptions) | 4.1.1.9, 4.2.1 | text files, binary files, try and except |
| 08 | [Recursion](08-recursion) | 4.1.1.15, 4.1.1.16 | base cases, the call stack |
| 09 | [Object-oriented programming](09-object-oriented-programming) | 4.1.2.3 | classes, encapsulation, inheritance, polymorphism, composition |
| **Algorithms and data structures** | | | |
| 10 | [Searching](10-searching) | 4.3.4 | linear and binary search |
| 11 | [Sorting](11-sorting) | 4.3.5 | bubble sort and merge sort |
| 12 | [Stacks](12-stacks) | 4.2.3 | push, pop, peek with an array and a pointer |
| 13 | [Queues](13-queues) | 4.2.2 | linear, circular and priority queues |
| 14 | [Reverse Polish notation](14-reverse-polish) | 4.3.3 | evaluating with a stack, converting from infix |
| 15 | [Vectors](15-vectors) | 4.2.8 | addition, scaling, dot product, convex combinations |
| 16 | [Hash tables and dictionaries](16-hash-tables-and-dictionaries) | 4.2.6, 4.2.7 | hashing, collisions, rehashing |
| 17 | [Binary trees](17-trees) | 4.2.5, 4.3.2, 4.3.4 | binary search trees, pre-, in- and post-order traversal |
| 18 | [Graphs](18-graphs) | 4.2.4, 4.3.1 | adjacency lists and matrices, BFS, DFS |
| 19 | [Dijkstra's algorithm](19-dijkstra) | 4.3.6 | shortest paths in weighted graphs |

## Three levels in every topic

Every topic has exercises at three levels, so you can start easy and stop wherever you need to:

| Level | What it's for |
|---|---|
| **★ Warm-up** | The basic idea, one small step at a time. Everyone should get these. |
| **★★ Core** | What the spec expects you to be able to do. |
| **★★★ Exam stretch** | The level of the harder exam questions, often with a twist. |

`check.py` groups its results by level, so you can see exactly where you're up to.

## What's in each topic folder

| File | What it is | Do you change it? |
|---|---|---|
| `README.md` | The explanation, a worked example and hints. GitHub shows it below the file list. | No, just read it |
| The exercise, e.g. `variables.py` | Functions with a description of what each should do. You fill them in. | **Yes, this is where you write** |
| `test_variables.py` and so on | The checks that `check.py` runs. | No |

Worked solutions are in [`solutions`](solutions). `checking.py` in this folder is a helper the checks use: you never need to open it.

## Your first function, step by step

Open `01-variables-and-operators/variables.py` in IDLE. Below the instructions at the top you'll see this:

```python
def rectangle_area(width, height):
    """Return the area of a rectangle (width times height)."""
    raise NotImplementedError  # TODO: replace this line with your code
```

What it means, line by line:

- `def rectangle_area(width, height):` starts a **function** called `rectangle_area`. Whoever uses it gives it two values, which arrive in `width` and `height`.
- The line in triple quotes describes what the function should do. It's a note for you: Python ignores it.
- `raise NotImplementedError` is a placeholder meaning "not written yet". Your job is to replace it.

The area is width times height, and `return` hands the answer back. So delete the `raise` line and type, with the same indentation (4 spaces in):

```python
    return width * height
```

Save (Ctrl+S, or Cmd+S on a Mac). Now open `check.py` in IDLE, press F5 and type `1`. The check called **rectangle area** should say PASS. That's the loop for every exercise: write a bit, save, check, repeat.

## How the feedback works

Most tests just say pass or fail. These say **what kind of mistake** a failure looks like, because the fix is different:

- **Process error**: you know the idea, but something slipped when you used it. For example, a loop that stops one too early, or a pointer moved before checking there was space. **Fix:** check your working, line by line.
- **Knowledge gap**: the idea itself needs another look. For example, writing a stack (last in, first out) when a queue (first in, first out) was asked for, or a "binary search" that actually checks every item. **Fix:** reread the topic page.

Some checks look at **how** you solved it, not just the answer: the recursion topic checks your functions really call themselves, and the searching and sorting topics count how many steps your algorithm takes.

## Words you might see

| Word | What it means |
|---|---|
| **Variable** | A named box holding a value, like `age = 16`. |
| **Function** | A named block of code that takes inputs (parameters) and gives back an answer (`return`). |
| **Parameter** | The name in the brackets of `def`, for a value passed in. |
| **`return`** | Hands an answer back from a function. Not the same as `print`, which just shows it. |
| **Array / list** | A numbered row of boxes. Numbering starts at 0. |
| **Index** | A box's number in an array or a character's position in a string, starting at 0. |
| **Class / object** | A class is a blueprint; an object is one thing made from it (topic 09). |
| **`self`** | Inside a class, "this particular object". |
| **`raise`** | Stops with an error on purpose, like `raise ValueError()`. |
| **`None`** | Python's word for "nothing here". |
| **Test** | A small piece of code that tries yours out and checks the answer. `check.py` runs them for you. |
| **Terminal** | A window where you type commands instead of clicking. You don't need one if you use IDLE. |

## Using another language?

AQA lets schools use C#, Java, Pascal, VB.NET or Python. These exercises are in Python, but the ideas are identical, so the explanations and hints still help whichever language you use.

## For teachers

`python check.py --all --solutions` checks every worked solution; this also runs automatically through GitHub Actions on every change. The test files are ordinary pytest files too, so `pytest programming` works, and they suit GitHub Classroom autograding. Test names start with `test_1_`, `test_2_` or `test_3_` for the three levels, so you can set just one level (for example `pytest -k test_1_`). Students only need Python itself: no packages to install.
