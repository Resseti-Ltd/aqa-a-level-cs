# 18 Graphs and graph traversal

**AQA 7517 spec:** 4.2.4, 4.3.1

Topic 18 of 19. Before this: [17 Binary trees and tree traversal](../17-trees). Next: [19 Dijkstra's shortest path algorithm](../19-dijkstra).

## The idea in plain English

A **graph** is a set of **vertices** (also called nodes: the dots) joined by **edges** (also called arcs: the lines). Think of towns joined by roads, or people joined by friendships.

- **Undirected**: edges work both ways (a road you can drive either way).
- **Directed**: edges have arrows (a one-way street, or "follows" on social media).
- **Weighted**: each edge has a number, like a distance or cost (used in topic 19).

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

**Adjacency list**: each vertex lists its neighbours. Good for **sparse** graphs (few edges): it only stores edges that exist.

```python
{"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "E"],
 "D": ["B", "F"], "E": ["C", "F"], "F": ["D", "E"]}
```

**Adjacency matrix**: a grid with a 1 where there's an edge (or the weight, for a weighted graph). Good for **dense** graphs, and checking whether one particular edge exists is instant, but it uses space for every possible edge. An undirected graph's matrix is symmetric.

## Breadth-first search (BFS)

Visit every neighbour of the start, then every neighbour of those, and so on, in rings spreading out. **Uses a queue.**

From A: `A, B, C, D, E, F`. **Use it to** find the shortest path in an **unweighted** graph: the first time BFS reaches a vertex, it has used the fewest edges possible.

## Depth-first search (DFS)

Follow one path as far as it goes, then backtrack and try the next. **Uses a stack**, or recursion, which uses the call stack.

From A: `A, B, D, F, E, C`. **Use it to** navigate a maze, or to explore every route from a point.

## The one rule both need

Keep a record of **visited** vertices and check it before visiting. Without it, any cycle (like A, B, D, F, E, C, A above) means the search never ends.

## Your turn

Open `graphs.py` in IDLE. These are functions, not methods, so there's no `self` this time.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `degree` | how many neighbours |
| ★ Warm-up | `count_edges` | careful: each edge is listed twice |
| ★ Warm-up | `to_adjacency_matrix` | list to matrix |
| ★★ Core | `bfs` | spread out using a queue |
| ★★ Core | `dfs` | go deep, recursively |
| ★★★ Stretch | `shortest_path` | BFS that remembers the route |
| ★★★ Stretch | `is_connected` | does one traversal reach everything? |

## Hints

<details>
<summary>★ Warm-up hints</summary>

- `count_edges`: add up `len(graph[v])` for every vertex, then `// 2`.
- `to_adjacency_matrix`: `vertices = sorted(graph)`, a grid of 0s with `[[0] * len(vertices) for _ in vertices]`, then set `matrix[vertices.index(v)][vertices.index(n)] = 1` for every vertex `v` and neighbour `n`.

</details>

<details>
<summary>★★ Core hints</summary>

- `bfs`: `visited = [start]`, `queue = [start]`. While the queue isn't empty, `current = queue.pop(0)` (from the front). For each neighbour not yet visited, add it to `visited` and to the back of the queue.
- `dfs`: `if visited is None: visited = []`. Append `start`, then for each neighbour not yet visited, call `dfs(graph, neighbour, visited)`. Return `visited`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `shortest_path`: BFS with a dictionary `previous = {start: None}`. When you discover `n` from `current`, set `previous[n] = current`. When you reach the goal, follow `previous` back to `None` and reverse the list.
- `is_connected`: BFS from any one vertex (`next(iter(graph))` gives the first key) and check it visits `len(graph)` vertices.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **18-graphs**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/graphs.py`](../solutions/graphs.py). Try first: you learn far more from a checker message than from reading an answer.
