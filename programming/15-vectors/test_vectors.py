import math
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, expect_error, PE, KG

m = load(__file__, "vectors.py")


def test_1_dimension():
    assert m.dimension([2, 3, 5]) == 3 and m.dimension([7]) == 1


def test_1_add():
    got = m.add([1, 2], [3, 4])
    assert got != [1, 2, 3, 4], KG + "vector addition adds MATCHING components: [1+3, 2+4]. Joining the lists with + is something else."
    assert got == [4, 6], PE + f"you gave {got}."
    assert m.add([1, -2, 0.5], [0, 2, 0.5]) == [1, 0, 1.0]
    with expect_error(ValueError):
        m.add([1, 2], [1, 2, 3])


def test_1_scale():
    got = m.scale(3, [1, -2])
    assert got != [1, -2, 1, -2, 1, -2], KG + "3 * [1, -2] in Python repeats the list. Scaling a vector multiplies EACH component: loop through them."
    assert got == [3, -6], PE + f"you gave {got}."
    assert m.scale(0, [5, 6]) == [0, 0]


def test_2_dot():
    assert m.dot([1, 2, 3], [4, 5, 6]) == 32, PE + f"1x4 + 2x5 + 3x6 = 32, you gave {m.dot([1, 2, 3], [4, 5, 6])}."
    got = m.dot([1, 2], [3, 4])
    assert not isinstance(got, list), KG + "the dot product is a single NUMBER (a scalar), not a vector. Add the products up."
    assert m.dot([1, 0], [0, 1]) == 0
    with expect_error(ValueError):
        m.dot([1], [1, 2])


def test_2_as_dictionary():
    assert m.as_dictionary([2.0, 3.14, -1.0]) == {0: 2.0, 1: 3.14, 2: -1.0}, PE + f"you gave {m.as_dictionary([2.0, 3.14, -1.0])}. Keys are positions from 0."
    assert m.as_dictionary([]) == {}


def test_2_convex_combination():
    u, v = [0, 0], [10, 20]
    assert m.convex_combination(u, v, 1) == [0, 0], PE + "alpha = 1 means all of u and none of v."
    assert m.convex_combination(u, v, 0) == [10, 20]
    assert m.convex_combination(u, v, 0.5) == [5, 10], PE + "alpha = 0.5 is halfway between u and v."
    assert m.convex_combination(u, v, 0.25) == [7.5, 15], KG + "the result is alpha*u + (1 - alpha)*v. With alpha = 0.25 it's 3/4 of the way towards v."
    with expect_error(ValueError, PE + "alpha must be between 0 and 1: alpha = 1.5 should raise ValueError."):
        m.convex_combination(u, v, 1.5)


def test_3_magnitude():
    assert math.isclose(m.magnitude([3, 4]), 5), PE + f"the 3-4-5 triangle: |[3, 4]| = 5, you gave {m.magnitude([3, 4])}."
    assert math.isclose(m.magnitude([1, 2, 2]), 3)


def test_3_angle_between():
    assert m.angle_between([1, 0], [0, 1]) == 90.0, PE + "[1, 0] and [0, 1] are at right angles: 90 degrees."
    assert m.angle_between([1, 0], [1, 1]) == 45.0
    got = m.angle_between([1, 0], [-1, 0])
    assert got != math.pi and got != 3.1, KG + "math.acos gives RADIANS. Convert with math.degrees()."
    assert got == 180.0
    assert m.angle_between([2, 0], [5, 0]) == 0.0, PE + "parallel vectors have angle 0. If you got an error, rounding pushed the cosine just over 1: clamp it into -1..1."


def test_3_are_perpendicular():
    assert m.are_perpendicular([1, 0], [0, 5]) is True
    assert m.are_perpendicular([1, 2], [2, -1]) is True
    assert m.are_perpendicular([1, 1], [1, 0]) is False
    assert m.are_perpendicular([0.1, 0.2], [0.2, -0.1]) is True, KG + "0.1 x 0.2 + 0.2 x (-0.1) should be 0 but floating point gives a tiny number. Compare abs(dot) with a small tolerance, not == 0."
