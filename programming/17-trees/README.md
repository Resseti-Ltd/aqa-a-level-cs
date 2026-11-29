# 17 Binary trees and tree traversal

**AQA 7517 spec:** 4.2.5, 4.3.2, 4.3.4

Topic 17 of 19. Before this: [16 Hash tables and dictionaries](../16-hash-tables-and-dictionaries). Next: [18 Graphs and graph traversal](../18-graphs).

## The idea in plain English

A **tree** is a structure of **nodes** joined by **edges**, with no loops (cycles). A **rooted tree** has one node at the top, the **root**. Every other node has exactly one **parent**, and nodes with no children are **leaves**.

A **binary tree** is a rooted tree where each node has at most two children: **left** and **right**.

A **binary search tree (BST)** keeps them in order: everything in a node's left subtree is **smaller**, everything in its right subtree is **bigger**.

```
        8                 insert 5:  5 < 8, go left
      /   \                          5 > 3, go right
     3     10                        5 < 6, go left
    / \      \                       empty: put 5 here (left of 6)
   1   6      14
      / \    /
     4   7  13
```

**Searching** works the same way (that's **binary tree search**): go left if smaller, right if bigger, until you find it or hit an empty spot. On a balanced tree that's **O(log n)**.

In exams a tree is often stored in **arrays**: one for the data, one for each node's left pointer and one for its right pointer, with -1 or 0 meaning "no child". Here we use a `Node` class with `left` and `right` attributes instead, but the idea is the same.

## The three traversals

**Traversal** means visiting every node. They're all recursive, and the only difference is **when** you visit the node itself:

| Traversal | Order | Sample tree gives | Used for |
|---|---|---|---|
| **Pre-order** | node, left, right | 8 3 1 6 4 7 10 14 13 | copying a tree |
| **In-order** | left, node, right | 1 3 4 6 7 8 10 13 14 | getting a BST's values **in sorted order** |
| **Post-order** | left, right, node | 1 4 7 6 3 13 14 10 8 | emptying (deleting) a tree, and turning an expression tree into **Reverse Polish notation** |

A trick for drawing exams: trace round the outside of the tree anticlockwise from the root. Pre-order lists each node as you pass its **left** side, in-order as you pass **underneath**, post-order as you pass its **right** side.

## Your turn

Open `trees.py` in IDLE. `Node` is already written. Almost everything here is recursive, and the base case is nearly always "if node is None".

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `count_nodes` | 1 + left count + right count |
| ★ Warm-up | `height` | 1 + the taller subtree |
| ★★ Core | `insert` | build a binary search tree |
| ★★ Core | `search` | binary tree search |
| ★★ Core | `pre_order`, `in_order`, `post_order` | the three traversals |
| ★★★ Stretch | `tree_sort` | sorting with a BST |
| ★★★ Stretch | `is_bst` | is it really a valid BST? |
| ★★★ Stretch | `expression_to_rpn` | expression trees and RPN |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`count_nodes`: `if node is None: return 0`, otherwise `return 1 + count_nodes(node.left) + count_nodes(node.right)`. `height` is the same shape, with `max(...)` of the two sides instead of adding them.

</details>

<details>
<summary>★★ Core hints</summary>

- `insert`: if `root is None`, return `Node(value)`. If smaller, `root.left = insert(root.left, value)`; if bigger, the same on the right. Return `root`.
- `search`: a loop works well: start at the root, and move `node = node.left` or `node.right` until you find it or reach None.
- Traversals: `return [node.data] + pre_order(node.left) + pre_order(node.right)` for pre-order. Move `[node.data]` to the middle or end for the others.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `tree_sort`: start with `root = None`, insert every value, then return `in_order(root)`.
- `is_bst`: a node must be bigger than `low` and smaller than `high`. Going left, the node's value becomes the new `high`. Going right, it becomes the new `low`.
- `expression_to_rpn`: post-order, then join with spaces: `" ".join(str(x) for x in post_order(node))`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **17-trees**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/trees.py`](../solutions/trees.py). Try first: you learn far more from a checker message than from reading an answer.
