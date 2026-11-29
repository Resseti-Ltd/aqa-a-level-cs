# Queues

**AQA 7517 spec: 4.2.2 Queues**

Exercise 2 of 3. Do [stacks](../stacks) first.

A queue is **first in, first out (FIFO)**. Items join at the **rear** and leave from the **front**, like a queue at a till.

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
- Full when `rear == size - 1`. **The space freed at the front is never reused**, so a linear queue can be "full" while half empty.

## Circular queue

The same array, but `rear` and `front` **wrap round** to index 0 using MOD:

```
rear  = (rear + 1)  MOD size
front = (front + 1) MOD size
```

Keeping a `count` of items is the simplest way to tell empty (`count == 0`) from full (`count == size`).

## Priority queue

Each item has a priority. Items leave **highest priority first**. Items with the **same** priority leave in the order they joined. In this repo a **lower number means a higher priority**, as with "priority 1".

## Where queues are used

- Print queues and keyboard buffers
- Scheduling processes on a CPU (priority queues)
- Breadth-first search (see `4.3-algorithms/graph-traversal`)

## Your turn

Open `queues.py` in IDLE. It has three classes. Do them in order: each one is a small step on from the last.

| Class | Methods to write | The key idea |
|---|---|---|
| `LinearQueue` | `is_empty`, `is_full`, `enqueue`, `dequeue` | Like a stack, but items leave from the **front**, so there are two pointers. |
| `CircularQueue` | the same four | The same again, but pointers wrap back to 0 using MOD (`%` in Python). There's a `count` to help. |
| `PriorityQueue` | the same four | Put each new item in the right place, so `dequeue` can always take the first one. |

`MOD` in pseudocode is `%` in Python. For example `7 % 3` is `1` (the remainder when 7 is divided by 3).

## Hints

Stuck? Open one hint at a time. Each one gives away a little more.

<details>
<summary>Hint 1: linear queue, empty and full</summary>

A new queue has `front = 0` and `rear = -1`. Empty means rear is behind front: `self.rear < self.front`. Full means rear has reached the last box: `self.rear == self.size - 1`.

</details>

<details>
<summary>Hint 2: linear queue, enqueue and dequeue</summary>

They follow the same pattern as a stack's push and pop:

- **enqueue:** if full, raise `QueueFullError()`. Otherwise move `rear` up one, then store at `self.items[self.rear]`.
- **dequeue:** if empty, raise `QueueEmptyError()`. Otherwise read `self.items[self.front]`, move `front` up one, then return what you read.

</details>

<details>
<summary>Hint 3: circular queue</summary>

Use `self.count` for empty (`count == 0`) and full (`count == size`). The pointers move with MOD so they wrap back to 0:

```python
self.rear = (self.rear + 1) % self.size
```

Do the same for `front` in `dequeue`. Remember to add 1 to `count` in `enqueue` and take 1 off in `dequeue`.

</details>

<details>
<summary>Hint 4: priority queue</summary>

`self.items` is a normal Python list of `(priority, item)` pairs, kept in the order they will leave. Here you **can** use `len`, `insert` and `pop(0)`.

To enqueue, start at the end of the list and step backwards past anything with a **bigger** priority number. Stop at an equal one, so equal priorities stay first come, first served. Then `self.items.insert(position, (priority, item))`.

To dequeue, `self.items.pop(0)` gives the first pair; return the item part of it, which is `[1]`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **queues**. Each line tells you PASS, NOT YET, ERROR or NOT STARTED. A NOT YET message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page). Fix, save, check again.

Not set up yet? Follow the [step-by-step guide on the main page](../../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/queues.py`](../../solutions/queues.py).
