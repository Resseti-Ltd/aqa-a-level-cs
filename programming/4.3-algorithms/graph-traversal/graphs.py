"""Exercise: graph representation and traversal.

Graphs are adjacency lists: {'A': ['B', 'C'], 'B': ['A'], ...}
Explore neighbours in the order they are listed.
Run: pytest programming/4.3-algorithms/graph-traversal
"""


def to_adjacency_matrix(graph):
    """Return (vertices, matrix). vertices is sorted; matrix[i][j] is 1 if there is an edge i -> j, else 0."""
    raise NotImplementedError  # TODO


def bfs(graph, start):
    """Breadth-first search from start. Return the vertices in the order they are visited.
    Hint: use a queue. Mark a vertex as visited when you first discover it."""
    raise NotImplementedError  # TODO


def dfs(graph, start, visited=None):
    """Depth-first search from start, written recursively. Return the vertices in visit order."""
    raise NotImplementedError  # TODO


def shortest_path(graph, start, goal):
    """Return the path with the fewest edges from start to goal as a list, or None if there isn't one.
    Hint: BFS, remembering which vertex you reached each one from."""
    raise NotImplementedError  # TODO
