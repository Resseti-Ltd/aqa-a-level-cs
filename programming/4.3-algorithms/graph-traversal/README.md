# Graph traversal

**AQA 7517 spec: 4.2.4 Graphs and 4.3.1 Graph-traversal**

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

Complete `graphs.py`: `to_adjacency_matrix`, `bfs`, `dfs` and `shortest_path`. Then run:

```
pytest programming/4.3-algorithms/graph-traversal
```

The worked solution is in `programming/solutions/graphs.py`.
