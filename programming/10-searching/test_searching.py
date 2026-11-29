import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "searching.py")


class CountingList(list):
    """A list that counts how many times you look inside it."""
    looks = 0
    def __getitem__(self, i):
        CountingList.looks += 1
        return list.__getitem__(self, i)
    def __iter__(self):
        for i in range(len(self)):
            yield self[i]


def looks(fn, items, *args):
    CountingList.looks = 0
    result = fn(CountingList(items), *args)
    return result, CountingList.looks


BIG = list(range(0, 2000, 2))   # 1000 sorted even numbers
LINEAR_MSG = KG + "this looked at far too many items for a binary search. Binary search halves the search area each time, so 1000 items need at most 10 looks. Don't go through them one by one."


def test_1_linear_search():
    data = [7, 3, 9, 3]
    assert m.linear_search(data, 9) == 2, PE + f"9 is at index 2, you gave {m.linear_search(data, 9)}."
    assert m.linear_search(data, 3) == 1, PE + "return the FIRST match: stop as soon as you find it."
    assert m.linear_search(data, 7) == 0
    assert m.linear_search(data, 5) == -1, PE + "if the target isn't there, return -1 AFTER checking everything, not inside the loop."
    assert m.linear_search([], 1) == -1


def test_1_find_all():
    assert m.find_all([3, 1, 3, 3], 3) == [0, 2, 3]
    assert m.find_all([1, 2], 9) == []


def test_2_binary_search():
    data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for i, v in enumerate(data):
        assert m.binary_search(data, v) == i, PE + f"{v} is at index {i}, you gave {m.binary_search(data, v)}. Check the first and last items especially: use low <= high."
    assert m.binary_search(data, 13) == -1
    assert m.binary_search(data, 1) == -1 and m.binary_search(data, 100) == -1, PE + "searching for something smaller or bigger than everything should return -1, not loop forever. Use high = mid - 1 and low = mid + 1."
    result, n = looks(m.binary_search, BIG, 1234)
    assert result == 617
    assert n <= 25, LINEAR_MSG


def test_2_binary_search_steps():
    data = list(range(1, 16))     # 15 items: the middle is 8
    assert m.binary_search_steps(data, 8) == 1, PE + "the middle item is found on the very first look."
    assert m.binary_search_steps(data, 4) == 2
    assert m.binary_search_steps(data, 1) == 4, PE + "finding 1 in 15 items takes 4 looks: 8, 4, 2, 1."
    assert m.binary_search_steps(list(range(1000)), -5) <= 10, KG + "even a failed binary search on 1000 items takes at most 10 looks. That's O(log n)."


def test_3_binary_search_recursive():
    data = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for i, v in enumerate(data):
        assert m.binary_search_recursive(data, v) == i, PE + f"{v} should be found at index {i}."
    assert m.binary_search_recursive(data, 3) == -1, PE + "the base case is low > high: return -1."
    assert m.binary_search_recursive([], 3) == -1
    result, n = looks(m.binary_search_recursive, BIG, 1998)
    assert result == 999 and n <= 25, LINEAR_MSG


def test_3_first_position():
    data = [1, 2, 2, 2, 2, 3, 5, 5, 9]
    assert m.first_position(data, 2) == 1, PE + f"the first 2 is at index 1, you gave {m.first_position(data, 2)}. After a match, keep searching to the LEFT (high = mid - 1)."
    assert m.first_position(data, 5) == 6
    assert m.first_position(data, 9) == 8 and m.first_position(data, 1) == 0
    assert m.first_position(data, 4) == -1
    result, n = looks(m.first_position, [7] * 1000, 7)
    assert result == 0, PE + "with 1000 copies the first is at index 0."
    assert n <= 25, KG + "this should still be a binary search (about 10 looks), not a walk to the left one step at a time."
