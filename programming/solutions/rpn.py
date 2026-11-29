"""Worked solution for topic 14: Reverse Polish notation  (AQA 7517 spec 4.3.3)

Try the exercise in programming/14-reverse-polish/rpn.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# Expressions in this topic always have a space between every token, e.g. "3 4 + 2 *" or "( 3 + 4 ) * 2".
# The operators are + - * / and ^ (power). You may use a Python list as your stack here:
# append() is push and pop() is pop. (You built a proper stack class in topic 12.)

PRECEDENCE = {"^": 3, "*": 2, "/": 2, "+": 1, "-": 1}


# ★ WARM-UP ─────────────────────────────────────────────

def tokenise(expression):
    """Split an expression into a list of tokens. "3 4 +" gives ["3", "4", "+"]."""
    return expression.split()


def is_operator(token):
    """Return True if token is one of + - * / ^."""
    return token in PRECEDENCE


def apply(operator, left, right):
    """Return the result of `left operator right`. apply("-", 10, 4) gives 6. Use ** for ^."""
    if operator == "+":
        return left + right
    elif operator == "-":
        return left - right
    elif operator == "*":
        return left * right
    elif operator == "/":
        return left / right
    else:
        return left ** right


# ★★ CORE ───────────────────────────────────────────────

def evaluate_rpn(expression):
    """Work out the value of an RPN expression using a stack. Numbers are whole numbers.
    Number: push it (as an int). Operator: pop the RIGHT operand first, then the LEFT, apply the
    operator, push the result. At the end the answer is the only thing on the stack."""
    stack = []
    for token in tokenise(expression):
        if is_operator(token):
            right = stack.pop()
            left = stack.pop()
            stack.append(apply(token, left, right))
        else:
            stack.append(int(token))
    return stack.pop()


def stack_trace(expression):
    """Evaluate an RPN expression, but return a list showing the stack (as a list) after EVERY
    token. stack_trace("3 4 +") gives [[3], [3, 4], [7]]. This is what exam trace tables ask for."""
    stack = []
    trace = []
    for token in tokenise(expression):
        if is_operator(token):
            right = stack.pop()
            left = stack.pop()
            stack.append(apply(token, left, right))
        else:
            stack.append(int(token))
        trace.append(list(stack))
    return trace


# ★★★ EXAM STRETCH ──────────────────────────────────────

def infix_to_rpn(expression):
    """Convert infix (normal maths) to RPN with the shunting-yard algorithm.
    "( 3 + 4 ) * 2" gives "3 4 + 2 *". "3 + 4 * 2" gives "3 4 2 * +".
    Numbers go straight to the output. For an operator, first pop to the output any operators on
    the stack with HIGHER precedence, or EQUAL precedence unless the new one is ^. Then push it.
    "(" is pushed. ")" pops to the output until "(", which is thrown away. At the end, pop everything."""
    output = []
    stack = []
    for token in tokenise(expression):
        if token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()
        elif is_operator(token):
            while stack and stack[-1] != "(" and (
                PRECEDENCE[stack[-1]] > PRECEDENCE[token]
                or (PRECEDENCE[stack[-1]] == PRECEDENCE[token] and token != "^")
            ):
                output.append(stack.pop())
            stack.append(token)
        else:
            output.append(token)
    while stack:
        output.append(stack.pop())
    return " ".join(output)


def rpn_to_infix(expression):
    """Convert RPN back to infix with brackets round every operation.
    "3 4 + 2 *" gives "((3 + 4) * 2)". Use a stack of strings instead of numbers."""
    stack = []
    for token in tokenise(expression):
        if is_operator(token):
            right = stack.pop()
            left = stack.pop()
            stack.append("(" + left + " " + token + " " + right + ")")
        else:
            stack.append(token)
    return stack.pop()
