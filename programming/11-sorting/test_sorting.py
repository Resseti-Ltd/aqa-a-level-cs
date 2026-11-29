import random
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "sorting.py")


class Num:
    """A number that counts how often it's compared."""
    comparisons = 0
    def __init__(self, v): self.v = v
    def _c(self, o):
        Num.comparisons += 1
        return o.v if isinstance(o, Num) else o
    def __lt__(self, o): return self.v < self._c(o)
    def __gt__(self, o): return self.v > self._c(o)
    def __le__(self, o): return self.v <= self._c(o)
    def __ge__(self, o): return self.v >= self._c(o)
    def __eq__(self, o): return self.v == (o.v if isinstance(o, Num) else o)
    def __hash__(self): return hash(self.v)


def comparisons(fn, values):
    Num.comparisons = 0
    result = fn([Num(v) for v in values])
    return [x.v for x in result], Num.comparisons


random.seed(1)
MESSY = [random.randint(0, 99) for _ in range(40)]


def test_1_is_sorted():
    assert m.is_sorted([1, 2, 2, 5]) is True and m.is_sorted([]) is True and m.is_sorted([4]) is True
    assert m.is_sorted([1, 3, 2]) is False, PE + "[1, 3, 2] isn't sorted: compare every neighbouring pair, all the way to the end."
    assert m.is_sorted([2, 1, 3]) is False


def test_1_swap():
    data = [10, 20, 30]
    m.swap(data, 0, 2)
    assert data != [30, 20, 30] and data != [10, 20, 10], KG + "you overwrote one value before saving it. Store one in a temporary variable first."
    assert data == [30, 20, 10], PE + f"you gave {data}."


def test_1_bubble_pass():
    original = [5, 1, 4, 2, 8]
    got = m.bubble_pass(original)
    assert original == [5, 1, 4, 2, 8], KG + "work on a copy: list(items). Don't change the list you were given."
    assert got == [1, 4, 2, 5, 8], PE + f"one pass of [5, 1, 4, 2, 8] gives [1, 4, 2, 5, 8], you gave {got}. Compare neighbours left to right and swap if the left one is bigger."


def test_2_bubble_sort():
    assert m.bubble_sort([5, 1, 4, 2, 8]) == [1, 2, 4, 5, 8]
    assert m.bubble_sort(MESSY) == sorted(MESSY), PE + "a longer list didn't come out sorted. One pass isn't enough: keep passing until nothing swaps."
    assert m.bubble_sort([]) == [] and m.bubble_sort([3]) == [3]
    _, n = comparisons(m.bubble_sort, list(range(30)))
    assert n <= 29, KG + f"on a list that's already sorted, bubble sort should stop after ONE pass (29 comparisons for 30 items), you made {n}. Track whether a pass swapped anything, and stop when it didn't."


def test_2_merge():
    assert m.merge([1, 4, 9], [2, 3, 10, 11]) == [1, 2, 3, 4, 9, 10, 11], PE + f"you gave {m.merge([1, 4, 9], [2, 3, 10, 11])}. After one list runs out, add everything left in the other."
    assert m.merge([], [1, 2]) == [1, 2] and m.merge([5], []) == [5]
    assert m.merge([1, 1], [1]) == [1, 1, 1]


def test_3_merge_sort():
    assert m.merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert m.merge_sort(MESSY) == sorted(MESSY)
    assert m.merge_sort([]) == [] and m.merge_sort([1]) == [1], PE + "a list of 0 or 1 items is the base case: it's already sorted."
    data = list(range(512))
    random.seed(2)
    random.shuffle(data)
    result, n = comparisons(m.merge_sort, data)
    assert result == sorted(data)
    assert n < 6000, KG + f"sorting 512 items took {n} comparisons. Merge sort is O(n log n), about 4,600 at most here. Bubble sort would take over 100,000. Split, sort each half recursively, then merge."


def test_3_rank_students():
    records = [("Ana", 70), ("Ben", 85), ("Cal", 70), ("Dev", 90), ("Eve", 85)]
    got = m.rank_students(records)
    assert got[0] == ("Dev", 90), PE + "the HIGHEST score should come first."
    assert [s for _, s in got] == [90, 85, 85, 70, 70], PE + f"scores should be in descending order, you gave {got}."
    assert got == [("Dev", 90), ("Ben", 85), ("Eve", 85), ("Ana", 70), ("Cal", 70)], KG + "equal scores must keep their original order (a STABLE sort). Only swap when strictly in the wrong order, never when equal."
