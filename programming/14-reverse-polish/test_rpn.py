import math
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "rpn.py")


def test_1_tokenise():
    assert m.tokenise("3 4 +") == ["3", "4", "+"]
    assert m.tokenise("( 12 + 7 )") == ["(", "12", "+", "7", ")"]


def test_1_is_operator():
    for op in "+-*/^":
        assert m.is_operator(op) is True, PE + f"{op!r} is an operator."
    assert m.is_operator("7") is False and m.is_operator("(") is False


def test_1_apply():
    assert m.apply("+", 10, 4) == 14 and m.apply("*", 10, 4) == 40
    assert m.apply("-", 10, 4) == 6, PE + "apply('-', 10, 4) is 10 - 4 = 6. Keep left and right the right way round."
    assert m.apply("/", 10, 4) == 2.5
    assert m.apply("^", 2, 5) == 32, PE + "^ means power: use ** in Python."


def test_2_evaluate_rpn():
    assert m.evaluate_rpn("3 4 +") == 7
    assert m.evaluate_rpn("3 4 + 2 *") == 14, PE + f"(3 + 4) x 2 = 14, you gave {m.evaluate_rpn('3 4 + 2 *')}."
    assert m.evaluate_rpn("10 4 -") == 6, KG + "'10 4 -' means 10 - 4. The first number popped is the RIGHT operand, so pop right first, then left."
    assert m.evaluate_rpn("8 2 /") == 4
    assert m.evaluate_rpn("5 1 2 + 4 * + 3 -") == 14
    assert m.evaluate_rpn("2 3 ^") == 8
    assert m.evaluate_rpn("42") == 42


def test_2_stack_trace():
    assert m.stack_trace("3 4 +") == [[3], [3, 4], [7]]
    got = m.stack_trace("5 1 2 + 4 * +")
    want = [[5], [5, 1], [5, 1, 2], [5, 3], [5, 3, 4], [5, 12], [17]]
    assert got == want, PE + f"you gave {got}. Record a COPY of the stack (list(stack)) after every token, or later changes will alter earlier rows."


def test_3_infix_to_rpn():
    assert m.infix_to_rpn("3 + 4") == "3 4 +"
    assert m.infix_to_rpn("( 3 + 4 ) * 2") == "3 4 + 2 *", PE + "brackets: push '(' and on ')' pop to the output until you reach '('."
    assert m.infix_to_rpn("3 + 4 * 2") == "3 4 2 * +", KG + "* has higher precedence than +, so 4 * 2 happens first: '3 4 2 * +'."
    assert m.infix_to_rpn("10 - 4 - 3") == "10 4 - 3 -", KG + "- is left-associative: 10 - 4 - 3 means (10 - 4) - 3. Pop operators of EQUAL precedence before pushing."
    assert m.infix_to_rpn("2 ^ 3 ^ 2") == "2 3 2 ^ ^", KG + "^ is right-associative: 2 ^ 3 ^ 2 means 2 ^ (3 ^ 2). Don't pop an equal-precedence ^."
    expr = "( 5 + 3 ) * ( 12 / 4 ) - 2"
    assert m.evaluate_rpn(m.infix_to_rpn(expr)) == 22


def test_3_rpn_to_infix():
    assert m.rpn_to_infix("3 4 +") == "(3 + 4)"
    assert m.rpn_to_infix("3 4 + 2 *") == "((3 + 4) * 2)", PE + f"you gave {m.rpn_to_infix('3 4 + 2 *')!r}."
    assert m.rpn_to_infix("10 4 -") == "(10 - 4)", KG + "pop the RIGHT operand first, then the LEFT, just like when evaluating."
    assert m.rpn_to_infix("7") == "7"
