# 13 Queues: linear, circular and priority

**AQA 7517 spec:** 4.2.2

Topic 13 of 19. Before this: [12 Stacks](../12-stacks). Next: [14 Reverse Polish notation](../14-reverse-polish).

## The idea in plain English

A **queue** is **first in, first out (FIFO)**. Items join at the **rear** and leave from the **front**, like a queue at a till.

You need to describe and apply **add (enqueue)**, **remove (dequeue)**, **test for empty** and **test for full** for three kinds of queue.

## Linear queue

```
index:   0    1    2    3    4
items: [ A ][ B ][ C ][   ][   ]
         ↑         ↑
       front      rear
```

- `enqueue`: move `rear` up one, then store.
- `dequeue`: read `items[front]`, then move `front` up one.
- Full when `rear == size - 1`. **The space freed at the front is never reused**, so a linear queue can be "full" while half empty. (A real linear queue might shuffle everything forward after each dequeue, but that's slow for long queues.)

## Circular queue

The same array, but `rear` and `front` **wrap round** to index 0 using MOD (`%` in Python):

```
rear  = (rear + 1)  MOD size
front = (front + 1) MOD size
```

```
size 5, after some enqueues and dequeues:
index:   0    1    2    3    4
items: [ F ][   ][ C ][ D ][ E ]
         ↑         ↑
        rear     front          the next item goes in index 1
```

Keeping a `count` of items is the simplest way to tell empty (`count == 0`) from full (`count == size`).

## Priority queue

Each item has a priority, and items leave **highest priority first**. Items with the **same** priority leave in the order they joined. Here a **lower number means a higher priority**, as with "priority 1". The simplest way: keep the list in leaving order, inserting each new item in the right place.

## Where queues are used

- Print queues and keyboard buffers
- Scheduling processes on a CPU (often priority queues)
- Breadth-first search (topic 18)

## Your turn

Open `queues.py` in IDLE. Each `__init__` is already written. Do the classes in order: each is a small step on from the last.

| Level | Class | The key idea |
|---|---|---|
| ★ Warm-up | `LinearQueue` | like a stack, but two pointers |
| ★★ Core | `CircularQueue` | pointers wrap round with MOD, plus a count |
| ★★★ Stretch | `PriorityQueue` | insert each new item in the right place |

## Hints

<details>
<summary>★ Warm-up hints</summary>

Empty: `self.rear < self.front`. Full: `self.rear == self.size - 1`. `enqueue`: check full, `self.rear = self.rear + 1`, store. `dequeue`: check empty, read `self.items[self.front]`, move `front` on, return what you read.

</details>

<details>
<summary>★★ Core hints</summary>

Use `self.count` for empty and full. In `enqueue`: `self.rear = (self.rear + 1) % self.size`, store, `self.count = self.count + 1`. `dequeue` is the same idea with `front`, and takes 1 off `count`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

To enqueue, start at the end of the list (`i = len(self.items)`) and step backwards while the pair before has a **bigger** priority number: `while i > 0 and self.items[i - 1][0] > priority: i = i - 1`. Then `self.items.insert(i, (priority, item))`. To dequeue, `self.items.pop(0)` gives the first pair, and `[1]` is the item.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **13-queues**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/queues.py`](../solutions/queues.py). Try first: you learn far more from a checker message than from reading an answer.
