# Graph traversal

**AQA 7517 spec: 4.2.4 Graphs and 4.3.1 Graph-traversal**

Exercise 3 of 3. Do [stacks](../../4.2-data-structures/stacks) and [queues](../../4.2-data-structures/queues) first.

A **graph** is a set of **vertices** (the dots, here A to F) joined by **edges** (the lines). Think of towns joined by roads. **Traversal** means visiting every vertex, in a sensible order.

## Storing a graph

```
     A
    / \
   B   C
   |   |
   D   E
    \ /
     F
```

**Adjacency list**: each vertex lists its neighbours. Good for sparse graphs (few edges): it only stores edges that exist.

```python
{'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'E'],
 'D': ['B', 'F'], 'E': ['C', 'F'], 'F': ['D', 'E']}
```

**Adjacency matrix**: a grid with a 1 where there is an edge. Good for dense graphs, and checking whether one edge exists is instant, but it uses space for every possible edge.

## Breadth-first search (BFS)

Visit every neighbour of the start, then every neighbour of those, and so on. **Uses a queue.**

From A: `A, B, C, D, E, F`

**Use it to** find the shortest path in an **unweighted** graph: the first time BFS reaches a vertex, it has used the fewest edges possible.

## Depth-first search (DFS)

Follow one path as far as it goes, then backtrack. **Uses a stack**, or recursion, which uses the call stack.

From A: `A, B, D, F, E, C`

**Use it to** navigate a maze, or to explore every route from a point.

## The one rule both need

Keep a list of **visited** vertices and check it before visiting. Without it, any cycle (like A, B, D, F, E, C, A above) means the search never ends.

## Your turn

Open `graphs.py` in IDLE. Here the graph is a Python **dictionary**: each vertex is a key, and its value is the list of its neighbours. `graph['A']` gives `['B', 'C']`. Always look at neighbours in the order they're listed.

| Function | In plain English |
|---|---|
| `to_adjacency_matrix` | Turn the list into a grid of 1s and 0s. |
| `bfs` | Visit the start, then everything one edge away, then two, and so on. Use a queue. |
| `dfs` | Go as deep as you can, then backtrack. Write it recursively (the function calls itself). |
| `shortest_path` | Find the route with the fewest edges, using BFS. |

These are functions, not methods, so there's no `self` this time.

## Hints

Stuck? Open one hint at a time. Each one gives away a little more.

<details>
<summary>Hint 1: adjacency matrix</summary>

`vertices = sorted(graph)` gives the vertices in order, like `['A', 'B', 'C']`. Make a grid of 0s with one row and one column per vertex:

```python
matrix = [[0] * len(vertices) for v in vertices]
```

Then for each vertex and each of its neighbours, set the right box to 1. `vertices.index('B')` tells you which row or column B is.

</details>

<details>
<summary>Hint 2: BFS</summary>

Start with `visited = [start]` and `queue = [start]`. Then, while the queue isn't empty:

1. Take the item at the **front** of the queue: `current = queue.pop(0)`.
2. For each neighbour of `current` that isn't in `visited` yet, add it to `visited` and to the **back** of the queue.

Return `visited`. Marking a vertex as visited when you **first find it**, not when you take it off the queue, stops it being queued twice.

</details>

<details>
<summary>Hint 3: DFS</summary>

The function receives `visited` so every call shares one list. The first time, it's `None`, so start with:

```python
if visited is None:
    visited = []
```

Then add `start` to `visited`. For each neighbour not yet visited, call `dfs(graph, neighbour, visited)`. Finally return `visited`.

</details>

<details>
<summary>Hint 4: shortest path</summary>

Do BFS, but keep a dictionary saying where you came from: `previous = {start: None}`. When you find a new neighbour `n` from `current`, set `previous[n] = current`.

When you reach `goal`, walk backwards: start at `goal`, keep doing `current = previous[current]` until you reach `None`, collecting each vertex. Reverse that list and return it. If the queue runs out first, return `None`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **graph-traversal**. Each line tells you PASS, NOT YET, ERROR or NOT STARTED. A NOT YET message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page). Fix, save, check again.

Not set up yet? Follow the [step-by-step guide on the main page](../../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/graphs.py`](../../solutions/graphs.py).
