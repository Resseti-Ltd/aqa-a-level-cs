import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "trees.py")
N = m.Node

#        8
#      /   \
#     3     10
#    / \      \
#   1   6      14
#      / \    /
#     4   7  13
def sample():
    return N(8, N(3, N(1), N(6, N(4), N(7))), N(10, None, N(14, N(13))))


def test_1_count_nodes():
    assert m.count_nodes(None) == 0, PE + "an empty tree (None) has 0 nodes: that's your base case."
    assert m.count_nodes(N(5)) == 1
    assert m.count_nodes(sample()) == 9, PE + f"the sample tree has 9 nodes, you counted {m.count_nodes(sample())}. Count this node, plus BOTH subtrees."


def test_1_height():
    assert m.height(None) == 0 and m.height(N(5)) == 1
    assert m.height(sample()) == 4, PE + f"the sample tree has 4 levels, you gave {m.height(sample())}. Height is 1 plus the TALLER of the two subtrees (max)."


def test_2_insert():
    root = None
    for v in [8, 3, 10, 1, 6]:
        root = m.insert(root, v)
    assert root is not None and root.data == 8, PE + "insert should RETURN the root. When the tree is empty, return a new Node(value)."
    assert root.left.data == 3 and root.right.data == 10, KG + "smaller values go LEFT, bigger go RIGHT."
    assert root.left.left.data == 1 and root.left.right.data == 6, PE + "keep going down until you find an empty spot (None), then put the new node there."
    m.insert(root, 6)
    assert m.count_nodes(root) == 5, PE + "inserting a value that's already there shouldn't add a second copy."


def test_2_search():
    t = sample()
    for v in [8, 1, 7, 13, 14]:
        assert m.search(t, v) is True, PE + f"{v} is in the tree, you said it isn't."
    for v in [0, 5, 9, 11, 15]:
        assert m.search(t, v) is False, PE + f"{v} isn't in the tree, you said it is."
    assert m.search(None, 1) is False


def test_2_traversals():
    t = sample()
    assert m.pre_order(t) == [8, 3, 1, 6, 4, 7, 10, 14, 13], PE + f"pre-order is node, left, right. You gave {m.pre_order(t)}."
    got = m.in_order(t)
    assert got == [1, 3, 4, 6, 7, 8, 10, 13, 14], KG + f"in-order is left, node, right. On a binary search tree that gives the values in sorted order. You gave {got}."
    assert m.post_order(t) == [1, 4, 7, 6, 3, 13, 14, 10, 8], PE + f"post-order is left, right, node. You gave {m.post_order(t)}."


def test_3_tree_sort():
    assert m.tree_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert m.tree_sort([]) == []
    assert m.tree_sort([3, 3, 1]) == [1, 3]


def test_3_is_bst():
    assert m.is_bst(sample()) is True and m.is_bst(None) is True
    assert m.is_bst(N(5, N(7), N(9))) is False
    sneaky = N(8, N(3, None, N(9)), N(10))       # 9 is right of 3 (fine) but LEFT of 8 (not fine)
    assert m.is_bst(sneaky) is False, KG + "every value in the LEFT subtree must be smaller than the node, not just its own children. 9 is in 8's left subtree. Pass down the allowed range."


def test_3_expression_to_rpn():
    tree = N("*", N("+", N(3), N(4)), N(2))       # (3 + 4) * 2
    assert m.expression_to_rpn(tree) == "3 4 + 2 *", PE + f"you gave {m.expression_to_rpn(tree)!r}. Use a post-order traversal, joined with spaces."
    tree2 = N("-", N(10), N("/", N(6), N(3)))      # 10 - 6 / 3
    assert m.expression_to_rpn(tree2) == "10 6 3 / -"
