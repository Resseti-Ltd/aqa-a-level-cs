"""Topic 17: Binary trees and tree traversal  (AQA 7517 spec 4.2.5, 4.3.2, 4.3.4)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "17-trees".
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
    raise NotImplementedError  # TODO: replace this line with your code


def height(node):
    """Return the number of LEVELS in the tree. An empty tree has height 0, a single node has 1."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def insert(root, value):
    """Insert value into a binary SEARCH tree and return the root. Smaller values go left, bigger
    go right. If the value is already there, don't add it again. Inserting into None makes a new Node."""
    raise NotImplementedError  # TODO: replace this line with your code


def search(root, value):
    """Binary tree search: return True if value is in the binary search tree. At each node, go left
    if the value is smaller, right if bigger. Reaching None means it isn't there."""
    raise NotImplementedError  # TODO: replace this line with your code


def pre_order(node):
    """Return a list of the data in PRE-ORDER: this node, then the left subtree, then the right."""
    raise NotImplementedError  # TODO: replace this line with your code


def in_order(node):
    """Return a list of the data IN ORDER: the left subtree, then this node, then the right."""
    raise NotImplementedError  # TODO: replace this line with your code


def post_order(node):
    """Return a list of the data in POST-ORDER: the left subtree, then the right, then this node."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def tree_sort(values):
    """Sort a list by inserting every value into a binary search tree, then reading it back with
    an in-order traversal. (Repeated values only appear once.)"""
    raise NotImplementedError  # TODO: replace this line with your code


def is_bst(node, low=None, high=None):
    """Return True if the tree is a valid binary search tree: EVERY value in a node's left subtree
    is smaller than it and every value in its right subtree is bigger, not just its children.
    Pass down the range each subtree must fit in (low and high, None meaning no limit)."""
    raise NotImplementedError  # TODO: replace this line with your code


def expression_to_rpn(node):
    """An expression tree has operators at the inner nodes and numbers at the leaves. A post-order
    traversal gives the expression in Reverse Polish notation. Return it as a string with spaces:
    the tree for (3 + 4) * 2 gives "3 4 + 2 *"."""
    raise NotImplementedError  # TODO: replace this line with your code
