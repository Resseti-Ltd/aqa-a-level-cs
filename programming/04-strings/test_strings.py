import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, PE, KG

m = load(__file__, "strings.py")


def test_1_full_name():
    got = m.full_name("Ada", "Lovelace")
    assert got != "AdaLovelace", PE + "you need a space between the names: first + \" \" + last."
    assert got == "Ada Lovelace", PE + f"you gave {got!r}."


def test_1_first_and_last():
    assert m.first_and_last("Python") == "Pn", PE + f"the first character is text[0] and the last is text[len(text) - 1] (or text[-1]). You gave {m.first_and_last('Python')!r}."
    assert m.first_and_last("a") == "aa"


def test_1_count_letter():
    assert m.count_letter("banana", "a") == 3
    assert m.count_letter("banana", "z") == 0
    assert m.count_letter("Aardvark", "a") == 2, KG + "'A' and 'a' are different characters, so 'Aardvark' has 2 lowercase a's."


def test_2_initials():
    got = m.initials("ada king lovelace")
    assert got != "a.k.l.", PE + "the initials should be capitals: use .upper()."
    assert got == "A.K.L.", PE + f"you gave {got!r}."
    assert m.initials("alan turing") == "A.T."


def test_2_parse_score():
    got = m.parse_score("12-7")
    assert got != ("12", "7"), KG + "those are still strings. Convert each part with int() so you can do maths with them."
    assert got == (12, 7), PE + f"you gave {got!r}. Slice before the dash with score[:dash] and after it with score[dash + 1:]."
    assert m.parse_score("3-104") == (3, 104)


def test_2_price_label():
    assert m.price_label(3.5) == "£3.50", PE + f"you gave {m.price_label(3.5)!r}. format(pounds, '.2f') always gives 2 decimal places."
    assert m.price_label(12) == "£12.00"
    assert m.price_label(0.1 + 0.2) == "£0.30", KG + "0.1 + 0.2 is stored as 0.30000000000000004 (floating point!). Formatting to 2 places fixes how it's shown."


def test_3_caesar():
    assert m.caesar("HELLO", 3) == "KHOOR", PE + f"HELLO shifted by 3 is KHOOR, you gave {m.caesar('HELLO', 3)!r}."
    assert m.caesar("XYZ", 3) == "ABC", PE + "letters near the end should wrap round: X+3 is A. Use % 26 on the position (0 to 25), not on the character code."
    assert m.caesar("HELLO, ZOE", 3) == "KHOOR, CRH", PE + "spaces and punctuation should stay as they are."
    assert m.caesar(m.caesar("ATTACK AT DAWN", 5), -5) == "ATTACK AT DAWN", KG + "shifting back by the same amount should decrypt the message."


def test_3_is_palindrome():
    assert m.is_palindrome("racecar") is True and m.is_palindrome("python") is False
    assert m.is_palindrome("Racecar") is True, PE + "ignore capitals: convert to lower case first."
    assert m.is_palindrome("Never odd or even") is True, PE + "ignore spaces and punctuation: keep only the letters (ch.isalpha())."


def test_3_days_between():
    assert m.days_between("1/1/2026", "11/1/2026") == 10
    assert m.days_between("28/2/2024", "1/3/2024") == 2, KG + "2024 is a leap year, so there's a 29 February. Let datetime do the maths rather than counting days yourself."
    assert m.days_between("29/11/2026", "25/12/2026") == 26
