"""Worked solutions: graph representation and traversal (BFS and DFS).

A graph is stored as an adjacency list: a dictionary mapping each vertex to a
list of its neighbours, in the order they should be explored.
"""
from collections import deque


def to_adjacency_matrix(graph):
    """Return (vertices, matrix) where matrix[i][j] is 1 if there is an edge i -> j."""
    vertices = sorted(graph)
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[0] * len(vertices) for _ in vertices]
    for v, neighbours in graph.items():
        for n in neighbours:
            matrix[index[v]][index[n]] = 1
    return vertices, matrix


def bfs(graph, start):
    """Breadth-first search: visit everything one edge away, then two, and so on. Uses a QUEUE."""
    visited = [start]
    queue = deque([start])
    while queue:
        current = queue.popleft()            # take from the FRONT
        for n in graph[current]:
            if n not in visited:             # mark when discovered, so nothing is queued twice
                visited.append(n)
                queue.append(n)
    return visited


def dfs(graph, start, visited=None):
    """Depth-first search: go as deep as possible before backtracking. Uses recursion (the call stack)."""
    if visited is None:
        visited = []
    visited.append(start)
    for n in graph[start]:
        if n not in visited:
            dfs(graph, n, visited)
    return visited


def shortest_path(graph, start, goal):
    """Fewest-edges path in an UNWEIGHTED graph, found with BFS. Returns a list of vertices, or None."""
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
