"""Worked solution for topic 18: Graphs and graph traversal  (AQA 7517 spec 4.2.4, 4.3.1)

Try the exercise in programming/18-graphs/graphs.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

from collections import deque

# A graph is an adjacency list: a dictionary mapping each vertex to a list of its neighbours,
# e.g. {"A": ["B", "C"], "B": ["A"], "C": ["A"]}. Always explore neighbours in the order listed.


# ★ WARM-UP ─────────────────────────────────────────────

def degree(graph, vertex):
    """Return the number of edges at a vertex: how many neighbours it has."""
    return len(graph[vertex])


def count_edges(graph):
    """Return how many edges an UNDIRECTED graph has. Each edge appears twice in the adjacency
    list (A lists B, and B lists A), so add up all the degrees and halve it."""
    total = 0
    for vertex in graph:
        total = total + len(graph[vertex])
    return total // 2


def to_adjacency_matrix(graph):
    """Return (vertices, matrix). vertices is the sorted list of vertices. matrix[i][j] is 1 if
    there's an edge from vertices[i] to vertices[j], otherwise 0."""
    vertices = sorted(graph)
    matrix = [[0] * len(vertices) for _ in vertices]
    for v in graph:
        for n in graph[v]:
            matrix[vertices.index(v)][vertices.index(n)] = 1
    return vertices, matrix


# ★★ CORE ───────────────────────────────────────────────

def bfs(graph, start):
    """Breadth-first search from start. Return the vertices in the order they're visited.
    Use a QUEUE. Mark a vertex as visited when you first discover it, so it's never queued twice."""
    visited = [start]
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for n in graph[current]:
            if n not in visited:
                visited.append(n)
                queue.append(n)
    return visited


def dfs(graph, start, visited=None):
    """Depth-first search from start, written RECURSIVELY (the call stack is your stack).
    Return the vertices in the order they're visited."""
    if visited is None:
        visited = []
    visited.append(start)
    for n in graph[start]:
        if n not in visited:
            dfs(graph, n, visited)
    return visited


# ★★★ EXAM STRETCH ──────────────────────────────────────

def shortest_path(graph, start, goal):
    """Return the path with the fewest edges from start to goal as a list of vertices, or None if
    there isn't one. Use BFS, remembering which vertex you reached each new vertex from."""
    previous = {start: None}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = previous[current]
            return path[::-1]
        for n in graph[current]:
            if n not in previous:
                previous[n] = current
                queue.append(n)
    return None


def is_connected(graph):
    """Return True if you can get from any vertex to every other one. (An empty graph counts as
    connected.) Hint: one traversal from any vertex should reach them all."""
    if len(graph) == 0:
        return True
    first = next(iter(graph))
    return len(bfs(graph, first)) == len(graph)
