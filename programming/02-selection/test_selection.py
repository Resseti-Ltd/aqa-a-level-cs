import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "selection.py")


def test_1_bigger():
    assert m.bigger(3, 9) == 9 and m.bigger(9, 3) == 9, PE + "bigger should return the larger number whichever order they come in."
    assert m.bigger(4, 4) == 4


def test_1_pass_or_fail():
    assert m.pass_or_fail(75) == "Pass" and m.pass_or_fail(12) == "Fail"
    assert m.pass_or_fail(40) == "Pass", PE + "a mark of exactly 40 should pass. Check > against >=."
    assert m.pass_or_fail(39) == "Fail"


def test_1_sign():
    assert m.sign(5) == "positive" and m.sign(-2) == "negative"
    assert m.sign(0) == "zero", PE + "0 is neither positive nor negative. You need a third branch (else) for it."


def test_2_grade():
    assert m.grade(95) != "E", KG + "conditions are checked from the top, and the first True one wins. Check the HIGHEST boundary first, or a mark of 95 hits 'mark >= 40' straight away."
    for mark, want in [(95, "A*"), (85, "A"), (72, "B"), (61, "C"), (55, "D"), (45, "E"), (10, "U")]:
        assert m.grade(mark) == want, PE + f"a mark of {mark} should be {want}, you gave {m.grade(mark)}."
    for mark, want in [(90, "A*"), (80, "A"), (40, "E"), (39, "U")]:
        assert m.grade(mark) == want, PE + f"boundary marks matter: {mark} should be {want}, you gave {m.grade(mark)}. Check >= against >."


def test_2_ticket_price():
    for age, want in [(3, 0), (10, 6), (30, 10), (70, 7)]:
        assert m.ticket_price(age) == want, PE + f"age {age} should cost {want}, you gave {m.ticket_price(age)}."
    for age, want in [(5, 6), (17, 6), (18, 10), (64, 10), (65, 7)]:
        assert m.ticket_price(age) == want, PE + f"edge case: age {age} should cost {want}, you gave {m.ticket_price(age)}. Check where each range starts and ends."


def test_2_largest_of_three():
    for args in [(1, 2, 3), (3, 2, 1), (2, 3, 1), (5, 5, 1), (1, 5, 5), (7, 7, 7)]:
        assert m.largest_of_three(*args) == max(args), PE + f"largest_of_three{args} should be {max(args)}, you gave {m.largest_of_three(*args)}. Check what happens when two numbers are equal."


def test_3_triangle_type():
    assert m.triangle_type(3, 3, 3) == "equilateral"
    assert m.triangle_type(3, 3, 5) == "isosceles" and m.triangle_type(5, 3, 3) == "isosceles" and m.triangle_type(3, 5, 3) == "isosceles", \
        PE + "isosceles means ANY two sides are equal: check all three pairs."
    assert m.triangle_type(3, 4, 5) == "scalene"
    assert m.triangle_type(1, 2, 10) == "not a triangle", KG + "check whether it's a triangle FIRST, before deciding which kind."
    assert m.triangle_type(1, 2, 3) == "not a triangle", PE + "1 + 2 = 3, so these sides lie flat: not a triangle. Use >= not >."


def test_3_rock_paper_scissors():
    wins = [("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")]
    for a, b in wins:
        assert m.rock_paper_scissors(a, b) == "player 1", PE + f"{a} beats {b}, so player 1 should win."
        assert m.rock_paper_scissors(b, a) == "player 2", PE + f"{a} beats {b}, so with the moves swapped player 2 should win."
    for move in ["rock", "paper", "scissors"]:
        assert m.rock_paper_scissors(move, move) == "draw"
