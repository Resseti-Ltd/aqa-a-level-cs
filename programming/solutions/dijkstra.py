"""Worked solution for topic 19: Dijkstra's shortest path algorithm  (AQA 7517 spec 4.3.6)

Try the exercise in programming/19-dijkstra/dijkstra.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

import math

# A WEIGHTED graph is a dictionary of dictionaries: graph["A"]["B"] is the weight of the edge A to B.
# {"A": {"B": 4, "C": 2}, "B": {"A": 4}, "C": {"A": 2}}
# math.inf (infinity) means "no route found yet".


# ★ WARM-UP ─────────────────────────────────────────────

def edge_weight(graph, a, b):
    """Return the weight of the edge from a to b, or None if there's no such edge."""
    if b in graph[a]:
        return graph[a][b]
    return None


def path_length(graph, path):
    """Return the total weight of a path given as a list of vertices, e.g. ["A", "C", "D"].
    If any step isn't an edge, return None. A path of one vertex has length 0."""
    total = 0
    for i in range(len(path) - 1):
        w = edge_weight(graph, path[i], path[i + 1])
        if w is None:
            return None
        total = total + w
    return total


# ★★ CORE ───────────────────────────────────────────────

def closest_unvisited(distances, visited):
    """distances maps each vertex to its current best distance. Return the vertex NOT in visited
    with the smallest distance. Break ties alphabetically. If every unvisited vertex is at
    math.inf (unreachable) or everything is visited, return None."""
    best = None
    for v in sorted(distances):
        if v not in visited and distances[v] != math.inf:
            if best is None or distances[v] < distances[best]:
                best = v
    return best


def dijkstra(graph, start):
    """Return a dictionary of the shortest distance from start to every vertex (math.inf if it
    can't be reached). The algorithm:
      1. Every distance is math.inf, except start, which is 0. Nothing is visited.
      2. Pick the closest unvisited vertex and mark it visited (its distance is now final).
      3. For each of its neighbours, if going via this vertex is shorter, update the neighbour's distance.
      4. Repeat from 2 until closest_unvisited returns None."""
    distances = {v: math.inf for v in graph}
    distances[start] = 0
    visited = []
    current = closest_unvisited(distances, visited)
    while current is not None:
        visited.append(current)
        for n, w in graph[current].items():
            if distances[current] + w < distances[n]:
                distances[n] = distances[current] + w
        current = closest_unvisited(distances, visited)
    return distances


# ★★★ EXAM STRETCH ──────────────────────────────────────

def shortest_route(graph, start, goal):
    """Return (distance, path) for the shortest route from start to goal, e.g. (7, ["A", "C", "D"]).
    Run Dijkstra, but whenever you improve a neighbour's distance, record which vertex you came
    from. Then follow those records back from goal. If goal can't be reached, return (math.inf, None)."""
    distances = {v: math.inf for v in graph}
    distances[start] = 0
    previous = {start: None}
    visited = []
    current = closest_unvisited(distances, visited)
    while current is not None:
        visited.append(current)
        for n, w in graph[current].items():
            if distances[current] + w < distances[n]:
                distances[n] = distances[current] + w
                previous[n] = current
        current = closest_unvisited(distances, visited)
    if distances[goal] == math.inf:
        return math.inf, None
    path = []
    v = goal
    while v is not None:
        path.append(v)
        v = previous[v]
    return distances[goal], path[::-1]


def visit_order(graph, start):
    """Return the order in which Dijkstra marks vertices as visited (finalised). Exam trace
    questions often ask for exactly this. Unreachable vertices are never visited."""
    distances = {v: math.inf for v in graph}
    distances[start] = 0
    visited = []
    current = closest_unvisited(distances, visited)
    while current is not None:
        visited.append(current)
        for n, w in graph[current].items():
            if distances[current] + w < distances[n]:
                distances[n] = distances[current] + w
        current = closest_unvisited(distances, visited)
    return visited
