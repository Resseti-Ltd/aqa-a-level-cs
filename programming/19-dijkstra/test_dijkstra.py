import math
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "dijkstra.py")

#        4         3
#    A ----- B ------- E
#    |       |         |
#  2 |     1 |         | 1
#    |   5   |    8    |
#    C ----- D ------- F
#
GRAPH = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "D": 1, "E": 3},
    "C": {"A": 2, "D": 5},
    "D": {"B": 1, "C": 5, "F": 8},
    "E": {"B": 3, "F": 1},
    "F": {"D": 8, "E": 1},
}


def test_1_edge_weight():
    assert m.edge_weight(GRAPH, "A", "B") == 4 and m.edge_weight(GRAPH, "D", "F") == 8
    assert m.edge_weight(GRAPH, "A", "F") is None, PE + "there's no edge from A to F, so return None (check `b in graph[a]` before looking it up)."


def test_1_path_length():
    assert m.path_length(GRAPH, ["A", "B", "E"]) == 7
    assert m.path_length(GRAPH, ["A"]) == 0
    assert m.path_length(GRAPH, ["A", "F"]) is None, PE + "A to F isn't an edge, so the path is invalid: return None."


def test_2_closest_unvisited():
    d = {"A": 0, "B": 4, "C": 2, "D": math.inf}
    assert m.closest_unvisited(d, []) == "A"
    assert m.closest_unvisited(d, ["A"]) == "C", KG + "pick the smallest distance among vertices NOT yet visited."
    assert m.closest_unvisited({"X": 3, "Y": 3}, []) == "X", PE + "break ties alphabetically."
    assert m.closest_unvisited(d, ["A", "B", "C"]) is None, PE + "D is unreachable (infinity), so there's nothing left to visit: return None."


def test_2_dijkstra():
    got = m.dijkstra(GRAPH, "A")
    want = {"A": 0, "B": 4, "C": 2, "D": 5, "E": 7, "F": 8}
    assert got["D"] != 7, KG + "A-C-D costs 7 but A-B-D costs only 5. Keep UPDATING a distance whenever you find a shorter route, don't fix it the first time you see it."
    assert got["F"] != 13, KG + "the shortest route to F is A-B-E-F (8), not via D (13). A distance only becomes final when its vertex is visited."
    assert got == want, PE + f"you gave {got}."
    g = {"A": {"B": 1}, "B": {"A": 1}, "Z": {}}
    assert m.dijkstra(g, "A")["Z"] == math.inf, PE + "a vertex you can't reach should stay at math.inf."


def test_3_shortest_route():
    assert m.shortest_route(GRAPH, "A", "F") == (8, ["A", "B", "E", "F"]), PE + f"you gave {m.shortest_route(GRAPH, 'A', 'F')}."
    assert m.shortest_route(GRAPH, "A", "D") == (5, ["A", "B", "D"]), PE + "D is first reached via C (7), then improved via B (5). Record where each vertex's BEST distance came from: update the record every time the distance improves."
    assert m.shortest_route(GRAPH, "A", "A") == (0, ["A"])
    assert m.shortest_route({"A": {}, "B": {}}, "A", "B") == (math.inf, None)


def test_3_visit_order():
    assert m.visit_order(GRAPH, "A") == ["A", "C", "B", "D", "E", "F"], PE + f"you gave {m.visit_order(GRAPH, 'A')}. Vertices are visited in order of their final distance: A 0, C 2, B 4, D 5, E 7, F 8."
    assert m.visit_order({"A": {"B": 1}, "B": {"A": 1}, "Z": {}}, "A") == ["A", "B"]
