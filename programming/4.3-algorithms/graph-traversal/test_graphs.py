"""Tests for graphs.py. Each failure says what kind of mistake it looks like."""
import importlib.util, os, pathlib

_here = pathlib.Path(__file__).parent
_path = (_here.parents[1] / 'solutions' / 'graphs.py') if os.environ.get('SOLUTIONS') else (_here / 'graphs.py')
_spec = importlib.util.spec_from_file_location('graphs_under_test', _path)
g = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(g)

PE = "Process error: "
KG = "Knowledge gap: "

#      A
#     / \
#    B   C
#    |   |
#    D   E
#     \ /
#      F
GRAPH = {
    'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'E'],
    'D': ['B', 'F'], 'E': ['C', 'F'], 'F': ['D', 'E'],
}
BFS_ORDER = ['A', 'B', 'C', 'D', 'E', 'F']
DFS_ORDER = ['A', 'B', 'D', 'F', 'E', 'C']


def test_adjacency_matrix():
    vertices, m = g.to_adjacency_matrix({'A': ['B'], 'B': ['A', 'C'], 'C': []})
    assert vertices == ['A', 'B', 'C']
    assert m[0][1] == 1 and m[1][0] == 1, KG + "an edge A -> B goes in row A, column B."
    assert m[2] == [0, 0, 0], PE + "C has no outgoing edges, so its row should be all 0s."
    assert m == [[0, 1, 0], [1, 0, 1], [0, 0, 0]]


def test_bfs_order():
    got = g.bfs(GRAPH, 'A')
    assert len(got) == len(set(got)), PE + f"a vertex was visited twice: {got}. Keep a visited list and check it before adding."
    assert got != DFS_ORDER, KG + "that is depth-first order. Breadth-first uses a QUEUE (take from the front), not a stack."
    assert got == BFS_ORDER, PE + f"expected {BFS_ORDER}, got {got}. Visit every neighbour of a vertex before going deeper."


def test_dfs_order():
    got = g.dfs(GRAPH, 'A')
    assert len(got) == len(set(got)), PE + f"a vertex was visited twice: {got}. Check visited before recursing."
    assert got != BFS_ORDER, KG + "that is breadth-first order. Depth-first follows one path as far as it can before backtracking."
    assert got == DFS_ORDER, PE + f"expected {DFS_ORDER}, got {got}. Explore neighbours in the order they are listed."


def test_traversal_reaches_only_connected_vertices():
    graph = {'A': ['B'], 'B': ['A'], 'X': ['Y'], 'Y': ['X']}
    assert sorted(g.bfs(graph, 'A')) == ['A', 'B'], KG + "a traversal only reaches vertices connected to the start."
    assert sorted(g.dfs(graph, 'A')) == ['A', 'B'], KG + "a traversal only reaches vertices connected to the start."


def test_dfs_handles_cycles():
    cyclic = {'A': ['B'], 'B': ['C'], 'C': ['A']}
    assert g.dfs(cyclic, 'A') == ['A', 'B', 'C'], PE + "with a cycle, DFS must skip visited vertices or it never stops."


def test_shortest_path_unweighted():
    path = g.shortest_path(GRAPH, 'A', 'F')
    assert path is not None, PE + "there is a path from A to F."
    assert path[0] == 'A' and path[-1] == 'F', PE + "the path should start at A and end at F. Did you build it backwards?"
    assert len(path) == 4, KG + f"BFS finds the path with the fewest edges: A to F takes 3 edges (4 vertices). You gave {path}."
    assert path in (['A', 'B', 'D', 'F'], ['A', 'C', 'E', 'F'])


def test_shortest_path_none():
    assert g.shortest_path({'A': [], 'B': []}, 'A', 'B') is None, PE + "return None when the goal can't be reached."
