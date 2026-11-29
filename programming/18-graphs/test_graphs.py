import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "graphs.py")

#      A
#     / \
#    B   C
#    |   |
#    D   E
#     \ /
#      F
GRAPH = {
    "A": ["B", "C"], "B": ["A", "D"], "C": ["A", "E"],
    "D": ["B", "F"], "E": ["C", "F"], "F": ["D", "E"],
}


def test_1_degree():
    assert m.degree(GRAPH, "A") == 2 and m.degree({"X": ["Y", "Z", "W"]}, "X") == 3


def test_1_count_edges():
    got = m.count_edges(GRAPH)
    assert got != 12, KG + "in an undirected graph every edge is listed twice (A-B appears under A and under B). Halve the total."
    assert got == 6, PE + f"the sample graph has 6 edges, you gave {got}."


def test_1_adjacency_matrix():
    vertices, mat = m.to_adjacency_matrix({"A": ["B"], "B": ["A", "C"], "C": ["B"]})
    assert vertices == ["A", "B", "C"]
    assert mat == [[0, 1, 0], [1, 0, 1], [0, 1, 0]], PE + f"you gave {mat}. An edge A -> B goes in row A, column B."
    _, m2 = m.to_adjacency_matrix(GRAPH)
    assert all(m2[i][j] == m2[j][i] for i in range(6) for j in range(6)), KG + "an undirected graph's matrix is symmetric: if A-B is an edge, so is B-A."


def test_2_bfs():
    got = m.bfs(GRAPH, "A")
    assert got != ["A", "B", "D", "F", "E", "C"], KG + "that's depth-first order. BFS uses a QUEUE: visit ALL of A's neighbours (B, C) before going deeper."
    assert got == ["A", "B", "C", "D", "E", "F"], PE + f"BFS from A should be A, B, C, D, E, F, you gave {got}."
    assert m.bfs(GRAPH, "F") == ["F", "D", "E", "B", "C", "A"]
    assert m.bfs({"X": []}, "X") == ["X"]


def test_2_dfs():
    got = m.dfs(GRAPH, "A")
    assert got != ["A", "B", "C", "D", "E", "F"], KG + "that's breadth-first order. DFS goes as DEEP as it can first: A, B, D, F, ... before backtracking."
    assert got == ["A", "B", "D", "F", "E", "C"], PE + f"DFS from A should be A, B, D, F, E, C, you gave {got}."
    assert m.dfs(GRAPH, "A") == ["A", "B", "D", "F", "E", "C"], PE + "running DFS a second time gave a different answer. Don't use a list as a default argument (visited=[]): use None and create the list inside."


def test_3_shortest_path():
    assert m.shortest_path(GRAPH, "A", "F") in (["A", "B", "D", "F"], ["A", "C", "E", "F"])
    assert m.shortest_path(GRAPH, "A", "F") == ["A", "B", "D", "F"], PE + "follow neighbours in the order listed, so A-B-D-F is found first."
    assert m.shortest_path(GRAPH, "A", "A") == ["A"]
    g = {"A": ["B"], "B": ["A"], "C": []}
    assert m.shortest_path(g, "A", "C") is None, PE + "if the goal can't be reached, return None."
    path = m.shortest_path(GRAPH, "B", "E")
    assert path is not None and len(path) == 4, KG + "BFS finds the path with the FEWEST edges. DFS doesn't guarantee that."


def test_3_is_connected():
    assert m.is_connected(GRAPH) is True
    assert m.is_connected({"A": ["B"], "B": ["A"], "C": []}) is False, PE + "C can't be reached from A, so the graph isn't connected."
    assert m.is_connected({}) is True and m.is_connected({"A": []}) is True
