import random
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "iteration.py")


def test_1_count_up():
    got = m.count_up(4)
    assert got != [0, 1, 2, 3], KG + "range(n) starts at 0 and stops BEFORE n. To get 1 to n use range(1, n + 1)."
    assert got != [1, 2, 3], PE + "you stopped one short. range stops before its second number, so use range(1, n + 1)."
    assert got == [1, 2, 3, 4], PE + f"count_up(4) should be [1, 2, 3, 4], you gave {got}."
    assert m.count_up(0) == []


def test_1_sum_to():
    assert m.sum_to(4) == 10, PE + f"1 + 2 + 3 + 4 = 10, you gave {m.sum_to(4)}. Did the loop include n itself?"
    assert m.sum_to(1) == 1 and m.sum_to(0) == 0
    assert m.sum_to(100) == 5050


def test_1_times_table():
    got = m.times_table(3)
    assert len(got) == 12, PE + f"the table should have 12 entries (x1 to x12), you gave {len(got)}."
    assert got[0] == 3 and got[-1] == 36, PE + f"3 x 1 = 3 should be first and 3 x 12 = 36 last, you gave {got}."


def test_2_factorial():
    assert m.factorial(5) == 120, PE + f"5! = 1x2x3x4x5 = 120, you gave {m.factorial(5)}."
    assert m.factorial(1) == 1
    assert m.factorial(0) == 1, PE + "0! is defined as 1. If you got 0, your running total probably started at 0: start it at 1 for multiplying."


def test_2_digit_sum():
    assert m.digit_sum(472) == 13, PE + f"4 + 7 + 2 = 13, you gave {m.digit_sum(472)}."
    assert m.digit_sum(5) == 5 and m.digit_sum(0) == 0
    assert m.digit_sum(1001) == 2, PE + "zeros in the middle shouldn't stop the loop. Keep going while n > 0."


def test_2_dice_rolls():
    got = m.dice_rolls(50, 7)
    assert len(got) == 50, PE + f"you should return 50 rolls, you gave {len(got)}."
    assert all(1 <= r <= 6 for r in got), KG + "random.randint(1, 6) includes BOTH ends, so rolls are 1 to 6. Check your range."
    random.seed(7)
    want = [random.randint(1, 6) for _ in range(50)]
    assert got == want, PE + "the rolls don't match. Call random.seed(seed) once at the start, then random.randint(1, 6) for each roll."


def test_3_is_prime():
    primes = [2, 3, 5, 7, 11, 13, 97]
    not_primes = [4, 9, 15, 25, 49, 100]
    assert m.is_prime(1) is False and m.is_prime(0) is False, KG + "1 is not prime: a prime has exactly two factors, and 1 only has one."
    for p in primes:
        assert m.is_prime(p) is True, PE + f"{p} is prime, you said it isn't. Check your loop doesn't divide {p} by itself."
    for n in not_primes:
        assert m.is_prime(n) is False, PE + f"{n} is not prime, you said it is. Square numbers like 9, 25, 49 catch out loops that stop too early: use divisor * divisor <= n."


def test_3_multiplication_grid():
    assert m.multiplication_grid(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]], PE + f"you gave {m.multiplication_grid(3)}."
    g = m.multiplication_grid(5)
    assert len(g) == 5 and all(len(row) == 5 for row in g), KG + "you need a NEW row list for each row: create it inside the outer loop, before the inner loop."
    assert g[4][2] == 15


def test_3_rolls_until_six():
    for seed in [1, 2, 3, 10, 42]:
        random.seed(seed)
        want = 1
        while random.randint(1, 6) != 6:
            want += 1
        got = m.rolls_until_six(seed)
        assert got != want - 1, PE + "you're one short: count the roll that gave the 6 as well."
        assert got == want, PE + f"with seed {seed} it takes {want} rolls to get a 6, you gave {got}."
