"""Topic 18: Graphs and graph traversal  (AQA 7517 spec 4.2.4, 4.3.1)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "18-graphs".
"""

from collections import deque

# A graph is an adjacency list: a dictionary mapping each vertex to a list of its neighbours,
# e.g. {"A": ["B", "C"], "B": ["A"], "C": ["A"]}. Always explore neighbours in the order listed.


# ★ WARM-UP ─────────────────────────────────────────────

def degree(graph, vertex):
    """Return the number of edges at a vertex: how many neighbours it has."""
    raise NotImplementedError  # TODO: replace this line with your code


def count_edges(graph):
    """Return how many edges an UNDIRECTED graph has. Each edge appears twice in the adjacency
    list (A lists B, and B lists A), so add up all the degrees and halve it."""
    raise NotImplementedError  # TODO: replace this line with your code


def to_adjacency_matrix(graph):
    """Return (vertices, matrix). vertices is the sorted list of vertices. matrix[i][j] is 1 if
    there's an edge from vertices[i] to vertices[j], otherwise 0."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def bfs(graph, start):
    """Breadth-first search from start. Return the vertices in the order they're visited.
    Use a QUEUE. Mark a vertex as visited when you first discover it, so it's never queued twice."""
    raise NotImplementedError  # TODO: replace this line with your code


def dfs(graph, start, visited=None):
    """Depth-first search from start, written RECURSIVELY (the call stack is your stack).
    Return the vertices in the order they're visited."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def shortest_path(graph, start, goal):
    """Return the path with the fewest edges from start to goal as a list of vertices, or None if
    there isn't one. Use BFS, remembering which vertex you reached each new vertex from."""
    raise NotImplementedError  # TODO: replace this line with your code


def is_connected(graph):
    """Return True if you can get from any vertex to every other one. (An empty graph counts as
    connected.) Hint: one traversal from any vertex should reach them all."""
    raise NotImplementedError  # TODO: replace this line with your code
