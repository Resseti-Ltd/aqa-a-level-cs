import math
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "variables.py")


def test_1_rectangle_area():
    assert m.rectangle_area(3, 4) == 12, PE + f"a 3 by 4 rectangle has area 12, you gave {m.rectangle_area(3, 4)}."
    assert m.rectangle_area(2.5, 2) == 5


def test_1_price_with_vat():
    got = m.price_with_vat(100)
    assert got != 20, KG + "you returned just the VAT. Add it on to the original price."
    assert math.isclose(got, 120), PE + f"£100 plus 20% VAT is £120, you gave {got}."


def test_1_mean_of_three():
    got = m.mean_of_three(1, 2, 2)
    assert got != 1, KG + "you used integer division, which throws the remainder away. Use / for real division."
    assert math.isclose(got, 5 / 3), PE + f"(1 + 2 + 2) / 3 is 1.666..., you gave {got}. Check your brackets: add first, then divide."


def test_2_split_minutes():
    assert m.split_minutes(135) == (2, 15), PE + f"135 minutes is 2 hours 15 minutes, you gave {m.split_minutes(135)}."
    assert m.split_minutes(59) == (0, 59)
    assert m.split_minutes(120) == (2, 0)
    hours, _ = m.split_minutes(135)
    assert isinstance(hours, int), KG + "hours should be a whole number. / gives a real number: use // (DIV)."


def test_2_is_even():
    assert m.is_even(4) is True and m.is_even(0) is True, KG + "a number is even when the remainder after dividing by 2 (n % 2) is 0."
    assert m.is_even(7) is False
    assert m.is_even(-3) is False


def test_2_round_and_truncate():
    assert m.round_and_truncate(3.7) == (4, 3), PE + f"3.7 rounds to 4 and truncates to 3, you gave {m.round_and_truncate(3.7)}."
    assert m.round_and_truncate(3.2) == (3, 3)
    assert m.round_and_truncate(-3.7) == (-4, -3), KG + "truncation chops off the decimal part, so -3.7 truncates to -3, not -4. That's different from rounding down."


def test_3_is_leap_year():
    assert m.is_leap_year(2024) is True
    assert m.is_leap_year(2023) is False
    assert m.is_leap_year(1900) is False, PE + "1900 divides by 100 (and not by 400), so it is NOT a leap year."
    assert m.is_leap_year(2000) is True, PE + "2000 divides by 400, so it IS a leap year."


def test_3_xor():
    table = {(False, False): False, (False, True): True, (True, False): True, (True, True): False}
    for (a, b), want in table.items():
        got = m.xor(a, b)
        assert got == want, (KG if (a, b) == (True, True) else PE) + f"xor({a}, {b}) should be {want}, you gave {got}. XOR is True when exactly one input is True."


def test_3_coins():
    assert m.coins(88) == [1, 1, 1, 1, 1, 1], PE + f"88p is 50+20+10+5+2+1, you gave {m.coins(88)}."
    assert m.coins(100) == [2, 0, 0, 0, 0, 0]
    assert m.coins(0) == [0, 0, 0, 0, 0, 0]
    assert m.coins(47) == [0, 2, 0, 1, 1, 0], PE + f"47p is 20+20+5+2, you gave {m.coins(47)}. After each coin, carry on with the remainder (MOD)."
