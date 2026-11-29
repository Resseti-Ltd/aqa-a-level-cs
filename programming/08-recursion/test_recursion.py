import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "recursion.py")
NOT_RECURSIVE = KG + "this works, but it isn't recursive: the function should call ITSELF. Use a base case and a general case instead of a loop."


def calls(fn, *args):
    """Count how many times fn runs (including calls to itself) for one top-level call."""
    count = 0
    def tracer(frame, event, arg):
        nonlocal count
        if event == "call" and frame.f_code is fn.__code__:
            count += 1
        return None
    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        fn(*args)
    finally:
        sys.settrace(old)
    return count


def test_1_factorial():
    assert m.factorial(0) == 1, PE + "the base case factorial(0) should return 1."
    assert m.factorial(5) == 120, PE + f"5! = 120, you gave {m.factorial(5)}."
    assert calls(m.factorial, 5) > 1, NOT_RECURSIVE


def test_1_countdown():
    assert m.countdown(0) == [], PE + "base case: countdown(0) should be []."
    assert m.countdown(3) == [3, 2, 1], PE + f"countdown(3) should be [3, 2, 1], you gave {m.countdown(3)}. Put [n] FIRST, then the rest."
    assert calls(m.countdown, 3) > 1, NOT_RECURSIVE


def test_1_sum_list():
    assert m.sum_list([]) == 0
    assert m.sum_list([4, 5, 6]) == 15
    assert calls(m.sum_list, [4, 5, 6]) > 1, NOT_RECURSIVE


def test_2_power():
    assert m.power(2, 0) == 1, PE + "anything to the power 0 is 1: that's your base case."
    assert m.power(2, 10) == 1024 and m.power(5, 3) == 125
    assert calls(m.power, 2, 5) > 1, NOT_RECURSIVE


def test_2_fibonacci():
    got = [m.fibonacci(i) for i in range(8)]
    assert got[:2] == [0, 1], PE + f"fibonacci(0) is 0 and fibonacci(1) is 1. You need BOTH as base cases. You gave {got[:2]}."
    assert got == [0, 1, 1, 2, 3, 5, 8, 13], PE + f"you gave {got}."
    assert calls(m.fibonacci, 6) > 1, NOT_RECURSIVE


def test_2_reverse():
    assert m.reverse("") == ""
    assert m.reverse("stack") == "kcats", PE + f"you gave {m.reverse('stack')!r}. Reverse the rest (text[1:]) and put the first character on the END."
    assert calls(m.reverse, "abc") > 1, NOT_RECURSIVE


def test_3_to_binary():
    assert m.to_binary(0) == "0" and m.to_binary(1) == "1"
    assert m.to_binary(6) == "110", PE + f"6 is 110 in binary, you gave {m.to_binary(6)!r}. The last digit is n % 2: put it at the END."
    assert m.to_binary(37) == "100101"
    assert calls(m.to_binary, 37) > 1, NOT_RECURSIVE


def test_3_flatten():
    assert m.flatten([1, 2]) == [1, 2]
    assert m.flatten([1, [2, 3]]) == [1, 2, 3]
    assert m.flatten([1, [2, [3, [4]]], 5]) == [1, 2, 3, 4, 5], KG + "lists can be nested to ANY depth. When an item is itself a list, flatten it with a recursive call."
    assert m.flatten([]) == []


def test_3_hanoi():
    assert m.hanoi(1, "A", "C", "B") == [("A", "C")]
    moves = m.hanoi(3, "A", "C", "B")
    assert len(moves) == 7, KG + f"n discs take 2^n - 1 moves, so 3 discs take 7. You gave {len(moves)}."
    pegs = {"A": [3, 2, 1], "B": [], "C": []}
    for src, dst in moves:
        assert pegs[src], PE + f"move {src}->{dst} takes a disc from an empty peg."
        disc = pegs[src].pop()
        assert not pegs[dst] or pegs[dst][-1] > disc, PE + f"move {src}->{dst} puts a bigger disc on a smaller one."
        pegs[dst].append(disc)
    assert pegs["C"] == [3, 2, 1], PE + "after all the moves, every disc should be on the target peg."
