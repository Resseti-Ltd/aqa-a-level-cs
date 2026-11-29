"""Exercise: graph representation and traversal.

Graphs are adjacency lists: {'A': ['B', 'C'], 'B': ['A'], ...}
Explore neighbours in the order they are listed.
What to do: replace each line that says `raise NotImplementedError` with your own code.
Don't rename anything (classes, functions, self.items and so on), or the checker can't find your work.
Save the file (Ctrl+S, or Cmd+S on a Mac) before you check it.
How to check your work: open check.py (in the main folder) in IDLE and press F5.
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
