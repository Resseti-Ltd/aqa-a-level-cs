import math
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "subroutines.py")


def test_1_square():
    assert m.square(7) == 49 and m.square(-3) == 9
    assert m.square(0) == 0


def test_1_hypotenuse():
    got = m.hypotenuse(3, 4)
    assert got is not None, KG + "your function didn't RETURN anything (it gave None). Printing isn't the same as returning."
    assert math.isclose(got, 5), PE + f"the 3-4-5 triangle has hypotenuse 5, you gave {got}. Square root the TOTAL: (a² + b²) ** 0.5."


def test_1_describe():
    got = m.describe("Sam", 16)
    assert got == "Sam is 16 years old.", PE + f"you gave {got!r}. Use str(age) to join a number onto a string, and check the spaces and full stop."


def test_2_has_digit():
    assert m.has_digit("abc1") is True and m.has_digit("abc") is False
    assert m.has_digit("9abc") is True
    assert m.has_digit("ab9c") is True, KG + "don't return False inside the loop on the first non-digit: only return False after checking EVERY character."


def test_2_has_capital():
    assert m.has_capital("helloWorld") is True and m.has_capital("hello") is False
    assert m.has_capital("") is False


def test_2_record_visit():
    m.VISITS = 0
    first = m.record_visit()
    second = m.record_visit()
    assert (first, second) == (1, 2), PE + f"two visits should return 1 then 2, you gave {first} then {second}."
    assert m.VISITS == 2, KG + "the global VISITS didn't change. Put `global VISITS` at the start of the function, so it updates the global one instead of making a local copy."


def test_2_apply_discount():
    original = [10.0, 25.0, 3.99]
    got = m.apply_discount(original, 20)
    assert original == [10.0, 25.0, 3.99], KG + "you changed the original list. Lists are passed by reference, so the caller's list changed too. Build a new list instead."
    assert got == [8.0, 20.0, 3.19], PE + f"20% off [10, 25, 3.99] is [8.0, 20.0, 3.19], you gave {got}."


def test_3_password_problems():
    assert m.password_problems("Secret123") == []
    assert m.password_problems("abc") == ["too short", "no digit", "no capital"], PE + f"you gave {m.password_problems('abc')}. Use separate ifs (not elif) so every problem gets reported."
    assert m.password_problems("longpassword1") == ["no capital"]
    assert m.password_problems("Abcdefg1") == [], PE + "exactly 8 characters is long enough."


def test_3_min_max_mean():
    assert m.min_max_mean([4, 9, 1, 6]) == (1, 9, 5.0), PE + f"[4, 9, 1, 6] gives (1, 9, 5.0), you gave {m.min_max_mean([4, 9, 1, 6])}."
    assert m.min_max_mean([-5, -2, -9]) == (-9, -2, -16 / 3), KG + "start smallest and largest at the FIRST item, not at 0. Otherwise a list of negative numbers gives a largest of 0."
    assert m.min_max_mean([7]) == (7, 7, 7.0)
