# 19 Dijkstra's shortest path algorithm

**AQA 7517 spec:** 4.3.6

Topic 19 of 19. Before this: [18 Graphs and graph traversal](../18-graphs). Next: you've reached the end of the path.

## The idea in plain English

**Dijkstra's algorithm** finds the shortest route from one starting vertex to every other vertex in a **weighted** graph, where each edge has a cost such as a distance or a time. The weights must not be negative.

**Uses:** sat navs and route planners, routing data across the internet (routers find the cheapest path for packets), and any problem that's "cheapest way from here to there".

You need to be able to **trace** it by hand in the exam. Coding it is the stretch.

## How it works

Keep a table of the **best distance found so far** to each vertex. Start with 0 for the start vertex and infinity (∞) for the rest.

1. Pick the **unvisited** vertex with the **smallest** distance, and mark it **visited**. Its distance is now final: nothing can beat it.
2. For each of its neighbours: is going **via this vertex** shorter than the neighbour's current best? If so, update it (and note where you came from).
3. Repeat until every reachable vertex is visited.

```
        4         3
    A ----- B ------- E
    |       |         |
  2 |     1 |         | 1
    |   5   |    8    |
    C ----- D ------- F
```

| Step | Visit | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| start | | **0** | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | A | 0 | 4 | **2** | ∞ | ∞ | ∞ |
| 2 | C | 0 | **4** | 2 | 7 | ∞ | ∞ |
| 3 | B | 0 | 4 | 2 | **5** | 7 | ∞ |
| 4 | D | 0 | 4 | 2 | 5 | **7** | 13 |
| 5 | E | 0 | 4 | 2 | 5 | 7 | **8** |
| 6 | F | 0 | 4 | 2 | 5 | 7 | 8 |

Bold is the next vertex to visit. Notice D starts at 7 (via C) and **improves** to 5 (via B), and F improves from 13 to 8. That updating is the whole point.

The shortest route to F is 8, along A → B → E → F.

## Your turn

Open `dijkstra.py` in IDLE. The graph is a dictionary of dictionaries: `graph["A"]["B"]` is the weight of the edge from A to B. `math.inf` stands for infinity.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `edge_weight` | look up one edge |
| ★ Warm-up | `path_length` | add up a route |
| ★★ Core | `closest_unvisited` | step 1 of the algorithm |
| ★★ Core | `dijkstra` | the whole algorithm: shortest distances |
| ★★★ Stretch | `shortest_route` | distance AND the actual route |
| ★★★ Stretch | `visit_order` | what the exam trace asks for |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`edge_weight`: `if b in graph[a]: return graph[a][b]`, otherwise None. `path_length`: loop over neighbouring pairs `path[i]`, `path[i + 1]`, adding each weight, and return None straight away if one is missing.

</details>

<details>
<summary>★★ Core hints</summary>

- `closest_unvisited`: loop over `sorted(distances)` (that handles ties), skipping visited ones and ones at `math.inf`, and keep the smallest.
- `dijkstra`: `distances = {v: math.inf for v in graph}`, then `distances[start] = 0` and `visited = []`. Loop while `closest_unvisited` gives you a vertex: mark it visited, then for each `n, w in graph[current].items()`, if `distances[current] + w < distances[n]`, update `distances[n]`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `shortest_route`: the same loop, plus a `previous` dictionary. Every time you update `distances[n]`, also set `previous[n] = current`. At the end, follow `previous` back from the goal to `None`, then reverse.
- `visit_order`: the same loop again, returning the `visited` list.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **19-dijkstra**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/dijkstra.py`](../solutions/dijkstra.py). Try first: you learn far more from a checker message than from reading an answer.
