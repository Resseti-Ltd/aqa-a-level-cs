import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "arrays.py")

GRID = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]


def test_1_make_array():
    assert m.make_array(3, 0) == [0, 0, 0]
    assert m.make_array(0, "x") == []
    assert len(m.make_array(10, None)) == 10


def test_1_total():
    assert m.total([3, 4, 5]) == 12, PE + f"3 + 4 + 5 = 12, you gave {m.total([3, 4, 5])}."
    assert m.total([]) == 0


def test_1_index_of_highest():
    got = m.index_of_highest([4, 9, 2])
    assert got != 9, KG + "you returned the biggest VALUE. The question asks for its INDEX (position), which is 1 here."
    assert got == 1, PE + f"you gave {got}."
    assert m.index_of_highest([9, 1, 2]) == 0, PE + "the largest can be the very first item. Start your 'best so far' at index 0."
    assert m.index_of_highest([1, 2, 7]) == 2, PE + "the largest can be the last item. Check your loop reaches the end."
    assert m.index_of_highest([5, 8, 8]) == 1, PE + "with a tie, return the first one: use > not >=."


def test_2_row_total():
    assert m.row_total(GRID, 0) == 6 and m.row_total(GRID, 2) == 24, PE + "rows are grid[row]: grid[0] is [1, 2, 3]."


def test_2_column_total():
    got = m.column_total(GRID, 0)
    assert got != 6, KG + "that's row 0, not column 0. A column is grid[r][col] for every row r: 1 + 4 + 7."
    assert got == 12, PE + f"column 0 is 1 + 4 + 7 = 12, you gave {got}."
    assert m.column_total([[1, 2], [3, 4], [5, 6]], 1) == 12, PE + "the grid may have more rows than columns. Loop over range(len(grid))."


def test_2_make_student():
    s = m.make_student("Priya", 12, [70, 80])
    assert s == {"name": "Priya", "year": 12, "scores": [70, 80]}, PE + f"you gave {s}. The field names must be exactly \"name\", \"year\" and \"scores\"."


def test_2_top_student():
    students = [m.make_student("Ana", 12, [60, 70]),
                m.make_student("Ben", 12, [90, 40, 95]),
                m.make_student("Cal", 13, [80, 81])]
    got = m.top_student(students)
    assert got != "Ben", KG + "Ben has the highest TOTAL but not the highest MEAN. Divide each total by how many scores there are."
    assert got == "Cal", PE + f"Cal's mean (80.5) is the highest, you gave {got!r}."


def test_3_winner():
    assert m.winner([["X", "X", "X"], [" ", "O", " "], ["O", " ", " "]]) == "X"
    assert m.winner([["O", "X", " "], ["O", "X", " "], ["O", " ", "X"]]) == "O", PE + "check the columns as well as the rows."
    assert m.winner([["X", "O", "O"], [" ", "X", " "], ["O", " ", "X"]]) == "X", PE + "check the diagonal from top left to bottom right."
    assert m.winner([["X", "X", "O"], [" ", "O", " "], ["O", " ", "X"]]) == "O", PE + "check the other diagonal too."
    assert m.winner([[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]) is None, KG + "three blank spaces in a row aren't a win. Check the first square isn't \" \"."
    assert m.winner([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]) is None


def test_3_rotate_clockwise():
    original = [[1, 2, 3], [4, 5, 6]]
    got = m.rotate_clockwise(original)
    assert original == [[1, 2, 3], [4, 5, 6]], KG + "don't change the original grid: build a new one."
    assert got != [[1, 4], [2, 5], [3, 6]], PE + "that's flipped along the diagonal (transposed), not rotated. Each new row should read upwards from the bottom of a column."
    assert got == [[4, 1], [5, 2], [6, 3]], PE + f"you gave {got}."
    assert m.rotate_clockwise(GRID) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
