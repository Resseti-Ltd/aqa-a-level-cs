"""Topic 19: Dijkstra's shortest path algorithm  (AQA 7517 spec 4.3.6)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "19-dijkstra".
"""

import math

# A WEIGHTED graph is a dictionary of dictionaries: graph["A"]["B"] is the weight of the edge A to B.
# {"A": {"B": 4, "C": 2}, "B": {"A": 4}, "C": {"A": 2}}
# math.inf (infinity) means "no route found yet".


# ★ WARM-UP ─────────────────────────────────────────────

def edge_weight(graph, a, b):
    """Return the weight of the edge from a to b, or None if there's no such edge."""
    raise NotImplementedError  # TODO: replace this line with your code


def path_length(graph, path):
    """Return the total weight of a path given as a list of vertices, e.g. ["A", "C", "D"].
    If any step isn't an edge, return None. A path of one vertex has length 0."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def closest_unvisited(distances, visited):
    """distances maps each vertex to its current best distance. Return the vertex NOT in visited
    with the smallest distance. Break ties alphabetically. If every unvisited vertex is at
    math.inf (unreachable) or everything is visited, return None."""
    raise NotImplementedError  # TODO: replace this line with your code


def dijkstra(graph, start):
    """Return a dictionary of the shortest distance from start to every vertex (math.inf if it
    can't be reached). The algorithm:
      1. Every distance is math.inf, except start, which is 0. Nothing is visited.
      2. Pick the closest unvisited vertex and mark it visited (its distance is now final).
      3. For each of its neighbours, if going via this vertex is shorter, update the neighbour's distance.
      4. Repeat from 2 until closest_unvisited returns None."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def shortest_route(graph, start, goal):
    """Return (distance, path) for the shortest route from start to goal, e.g. (7, ["A", "C", "D"]).
    Run Dijkstra, but whenever you improve a neighbour's distance, record which vertex you came
    from. Then follow those records back from goal. If goal can't be reached, return (math.inf, None)."""
    raise NotImplementedError  # TODO: replace this line with your code


def visit_order(graph, start):
    """Return the order in which Dijkstra marks vertices as visited (finalised). Exam trace
    questions often ask for exactly this. Unreachable vertices are never visited."""
    raise NotImplementedError  # TODO: replace this line with your code
