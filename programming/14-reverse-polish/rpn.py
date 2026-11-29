"""Topic 14: Reverse Polish notation  (AQA 7517 spec 4.3.3)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "14-reverse-polish".
"""

# Expressions in this topic always have a space between every token, e.g. "3 4 + 2 *" or "( 3 + 4 ) * 2".
# The operators are + - * / and ^ (power). You may use a Python list as your stack here:
# append() is push and pop() is pop. (You built a proper stack class in topic 12.)

PRECEDENCE = {"^": 3, "*": 2, "/": 2, "+": 1, "-": 1}


# ★ WARM-UP ─────────────────────────────────────────────

def tokenise(expression):
    """Split an expression into a list of tokens. "3 4 +" gives ["3", "4", "+"]."""
    raise NotImplementedError  # TODO: replace this line with your code


def is_operator(token):
    """Return True if token is one of + - * / ^."""
    raise NotImplementedError  # TODO: replace this line with your code


def apply(operator, left, right):
    """Return the result of `left operator right`. apply("-", 10, 4) gives 6. Use ** for ^."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

def evaluate_rpn(expression):
    """Work out the value of an RPN expression using a stack. Numbers are whole numbers.
    Number: push it (as an int). Operator: pop the RIGHT operand first, then the LEFT, apply the
    operator, push the result. At the end the answer is the only thing on the stack."""
    raise NotImplementedError  # TODO: replace this line with your code


def stack_trace(expression):
    """Evaluate an RPN expression, but return a list showing the stack (as a list) after EVERY
    token. stack_trace("3 4 +") gives [[3], [3, 4], [7]]. This is what exam trace tables ask for."""
    raise NotImplementedError  # TODO: replace this line with your code


# ★★★ EXAM STRETCH ──────────────────────────────────────

def infix_to_rpn(expression):
    """Convert infix (normal maths) to RPN with the shunting-yard algorithm.
    "( 3 + 4 ) * 2" gives "3 4 + 2 *". "3 + 4 * 2" gives "3 4 2 * +".
    Numbers go straight to the output. For an operator, first pop to the output any operators on
    the stack with HIGHER precedence, or EQUAL precedence unless the new one is ^. Then push it.
    "(" is pushed. ")" pops to the output until "(", which is thrown away. At the end, pop everything."""
    raise NotImplementedError  # TODO: replace this line with your code


def rpn_to_infix(expression):
    """Convert RPN back to infix with brackets round every operation.
    "3 4 + 2 *" gives "((3 + 4) * 2)". Use a stack of strings instead of numbers."""
    raise NotImplementedError  # TODO: replace this line with your code
