"""Worked solution for topic 17: Binary trees and tree traversal  (AQA 7517 spec 4.2.5, 4.3.2, 4.3.4)

Try the exercise in programming/17-trees/trees.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

class Node:
    def __init__(self, data, left=None, right=None):
        """Already written for you. A node holds data and pointers to a left and right child.
        None means there's no child on that side."""
        self.data = data
        self.left = left
        self.right = right


# ★ WARM-UP ─────────────────────────────────────────────

def count_nodes(node):
    """Return how many nodes are in the tree that starts at node. An empty tree (None) has 0.
    Recursively: 1 for this node, plus the count of the left subtree, plus the count of the right."""
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def height(node):
    """Return the number of LEVELS in the tree. An empty tree has height 0, a single node has 1."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


# ★★ CORE ───────────────────────────────────────────────

def insert(root, value):
    """Insert value into a binary SEARCH tree and return the root. Smaller values go left, bigger
    go right. If the value is already there, don't add it again. Inserting into None makes a new Node."""
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root


def search(root, value):
    """Binary tree search: return True if value is in the binary search tree. At each node, go left
    if the value is smaller, right if bigger. Reaching None means it isn't there."""
    node = root
    while node is not None:
        if value == node.data:
            return True
        elif value < node.data:
            node = node.left
        else:
            node = node.right
    return False


def pre_order(node):
    """Return a list of the data in PRE-ORDER: this node, then the left subtree, then the right."""
    if node is None:
        return []
    return [node.data] + pre_order(node.left) + pre_order(node.right)


def in_order(node):
    """Return a list of the data IN ORDER: the left subtree, then this node, then the right."""
    if node is None:
        return []
    return in_order(node.left) + [node.data] + in_order(node.right)


def post_order(node):
    """Return a list of the data in POST-ORDER: the left subtree, then the right, then this node."""
    if node is None:
        return []
    return post_order(node.left) + post_order(node.right) + [node.data]


# ★★★ EXAM STRETCH ──────────────────────────────────────

def tree_sort(values):
    """Sort a list by inserting every value into a binary search tree, then reading it back with
    an in-order traversal. (Repeated values only appear once.)"""
    root = None
    for v in values:
        root = insert(root, v)
    return in_order(root)


def is_bst(node, low=None, high=None):
    """Return True if the tree is a valid binary search tree: EVERY value in a node's left subtree
    is smaller than it and every value in its right subtree is bigger, not just its children.
    Pass down the range each subtree must fit in (low and high, None meaning no limit)."""
    if node is None:
        return True
    if (low is not None and node.data <= low) or (high is not None and node.data >= high):
        return False
    return is_bst(node.left, low, node.data) and is_bst(node.right, node.data, high)


def expression_to_rpn(node):
    """An expression tree has operators at the inner nodes and numbers at the leaves. A post-order
    traversal gives the expression in Reverse Polish notation. Return it as a string with spaces:
    the tree for (3 + 4) * 2 gives "3 4 + 2 *"."""
    return " ".join(str(x) for x in post_order(node))
