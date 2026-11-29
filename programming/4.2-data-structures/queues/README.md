# Queues

**AQA 7517 spec: 4.2.2 Queues**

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

Complete `queues.py`, then run:

```
pytest programming/4.2-data-structures/queues
```

Each failing test says whether it looks like a **process error** or a **knowledge gap**. The worked solution is in `programming/solutions/queues.py`.
