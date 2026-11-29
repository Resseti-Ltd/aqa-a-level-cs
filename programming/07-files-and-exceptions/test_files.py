import os, tempfile
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "files.py")
TMP = tempfile.mkdtemp()


def path(name):
    return os.path.join(TMP, name)


def test_1_safe_int():
    assert m.safe_int("42") == 42, PE + "a valid number should come back as an int."
    assert m.safe_int("forty") is None, PE + "int('forty') raises ValueError. Catch it with try / except ValueError and return None."
    assert m.safe_int("3.5") is None
    assert m.safe_int("-7") == -7


def test_1_safe_divide():
    assert m.safe_divide(10, 4) == 2.5
    assert m.safe_divide(5, 0) is None, PE + "dividing by 0 raises ZeroDivisionError. Catch it and return None."


def test_1_write_lines():
    p = path("w.txt")
    m.write_lines(p, ["one", "two"])
    with open(p) as f:
        content = f.read()
    assert content != "onetwo", KG + "f.write doesn't add a new line for you. Write line + \"\\n\"."
    assert content == "one\ntwo\n", PE + f"the file should hold 'one\\ntwo\\n', yours holds {content!r}."


def test_2_read_lines():
    p = path("r.txt")
    with open(p, "w") as f:
        f.write("alpha\nbeta\n")
    got = m.read_lines(p)
    assert got != ["alpha\n", "beta\n"], PE + "remove the \"\\n\" from the end of each line: line.rstrip(\"\\n\")."
    assert got == ["alpha", "beta"], PE + f"you gave {got!r}."
    assert m.read_lines(path("does-not-exist.txt")) == [], KG + "opening a missing file raises FileNotFoundError. Catch it and return []."


def test_2_count_words():
    p = path("words.txt")
    with open(p, "w") as f:
        f.write("the cat sat\non the\nmat\n")
    assert m.count_words(p) == 6, PE + f"that file has 6 words, you counted {m.count_words(p)}. line.split() splits a line into words."


def test_2_average_from_file():
    p = path("nums.txt")
    with open(p, "w") as f:
        f.write("10\nbanana\n20\n\n30.5\n")
    got = m.average_from_file(p)
    assert got is not None, PE + "there are valid numbers in this file, so the answer shouldn't be None."
    assert abs(got - 60.5 / 3) < 1e-9, KG + f"skip the bad lines entirely: don't count them. The mean of 10, 20 and 30.5 is 20.1666..., you gave {got}."
    p2 = path("bad.txt")
    with open(p2, "w") as f:
        f.write("x\ny\n")
    assert m.average_from_file(p2) is None, PE + "with no valid numbers, return None (and don't divide by zero)."


def test_3_save_and_load_scores():
    p = path("scores.csv")
    m.save_scores(p, [("Priya", 82), ("Tom", 67)])
    with open(p) as f:
        assert f.read() == "Priya,82\nTom,67\n", PE + "each line should look like Priya,82 with no spaces."
    got = m.load_scores(p)
    assert got == [("Priya", 82), ("Tom", 67)], PE + f"you gave {got!r}. Remember int() on the score."


def test_3_load_scores_skips_broken_lines():
    p = path("messy.csv")
    with open(p, "w") as f:
        f.write("Ana,90\nbroken line\nBen,abc\nCal,7,8\nDev,55\n")
    got = m.load_scores(p)
    assert got == [("Ana", 90), ("Dev", 55)], KG + f"broken lines should be skipped, not crash the program or be half-added. You gave {got!r}."


def test_3_binary_round_trip():
    p = path("data.bin")
    values = [0, 1, 127, 128, 255]
    m.save_binary(p, values)
    assert os.path.getsize(p) == 5, KG + "a binary file stores each number as ONE byte, so 5 numbers make a 5-byte file. Did you write text instead?"
    assert m.load_binary(p) == values, PE + f"you gave {m.load_binary(p)!r}."
