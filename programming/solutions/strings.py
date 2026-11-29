"""Worked solution for topic 04: String handling  (AQA 7517 spec 4.1.1.7)

Try the exercise in programming/04-strings/strings.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

from datetime import datetime


# ★ WARM-UP ─────────────────────────────────────────────

def full_name(first, last):
    """Join two names with a space between. full_name("Ada", "Lovelace") gives "Ada Lovelace"."""
    return first + " " + last


def first_and_last(text):
    """Return the first character and the last character joined together. "Python" gives "Pn"."""
    return text[0] + text[len(text) - 1]


def count_letter(text, letter):
    """Count how many times a letter appears in text, using a loop (not text.count)."""
    count = 0
    for ch in text:
        if ch == letter:
            count = count + 1
    return count


# ★★ CORE ───────────────────────────────────────────────

def initials(name):
    """Return the initials of a full name in capitals with dots. "ada king lovelace" gives "A.K.L."
    Hint: name.split() breaks a string into a list of words."""
    result = ""
    for word in name.split():
        result = result + word[0].upper() + "."
    return result


def parse_score(score):
    """A score looks like "12-7". Return the two numbers as integers: (12, 7).
    Find the position of "-", take the parts either side, and convert them with int()."""
    dash = score.find("-")
    return int(score[:dash]), int(score[dash + 1:])


def price_label(pounds):
    """Turn a number of pounds into a label with a £ sign and exactly 2 decimal places.
    price_label(3.5) gives "£3.50". price_label(12) gives "£12.00"."""
    return "£" + format(pounds, ".2f")


# ★★★ EXAM STRETCH ──────────────────────────────────────

def caesar(text, shift):
    """Caesar cipher: move each CAPITAL letter `shift` places along the alphabet, wrapping Z round
    to A. Leave anything that isn't a capital letter unchanged. caesar("HELLO, ZOE", 3) gives
    "KHOOR, CRH". Use ord() to get a character's code and chr() to turn a code back into a character."""
    result = ""
    for ch in text:
        if "A" <= ch <= "Z":
            position = ord(ch) - ord("A")
            new_position = (position + shift) % 26
            result = result + chr(ord("A") + new_position)
        else:
            result = result + ch
    return result


def is_palindrome(text):
    """Return True if text reads the same backwards, ignoring capitals and anything that isn't a
    letter. "Never odd or even" is a palindrome."""
    letters = ""
    for ch in text.lower():
        if ch.isalpha():
            letters = letters + ch
    return letters == letters[::-1]


def days_between(start, end):
    """Dates are strings like "29/11/2026" (day/month/year). Return the number of days from start
    to end. Convert each string to a date with datetime.strptime(text, "%d/%m/%Y"), subtract,
    and use .days on the result."""
    a = datetime.strptime(start, "%d/%m/%Y")
    b = datetime.strptime(end, "%d/%m/%Y")
    return (b - a).days
