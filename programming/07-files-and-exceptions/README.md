# 07 Text files and exception handling

**AQA 7517 spec:** 4.1.1.9, 4.2.1

Topic 7 of 19. Before this: [06 Arrays (1D and 2D) and records](../06-arrays-and-records). Next: [08 Recursion](../08-recursion).

## The idea in plain English

Variables vanish when a program ends. To keep data, you save it in a **file**.

- A **text file** stores characters you could open in Notepad. Numbers are stored as digits, so `255` takes 3 characters.
- A **binary file** stores raw bytes. `255` fits in one byte. Smaller and faster, but not human-readable.

```python
with open("notes.txt", "w") as f:    # "w" = write (replaces the file), "a" = append, "r" = read
    f.write("hello\n")              # \n is a new line. write() doesn't add one for you

with open("notes.txt", "r") as f:
    for line in f:                  # each line still has its \n on the end
        print(line.rstrip("\n"))
```

`with` closes the file for you when the block ends, even if something goes wrong. For binary files, use `"wb"` and `"rb"`.

## Exceptions

An **exception** is an error that happens while the program runs: dividing by zero, converting `"abc"` to a number, opening a file that isn't there. Without handling, the program crashes. **Exception handling** catches the error and does something sensible instead:

```python
try:
    age = int(input("Age: "))
except ValueError:
    print("That wasn't a whole number")
```

Python tries the `try` block. If a `ValueError` happens, it jumps to the `except` block instead of crashing.

| Exception | Caused by |
|---|---|
| `ValueError` | `int("abc")` |
| `ZeroDivisionError` | `5 / 0` |
| `FileNotFoundError` | opening a file that doesn't exist |
| `IndexError` | `my_list[99]` on a short list |

## Your turn

Open `files.py` in IDLE. The checker creates its own test files in a temporary folder, so nothing on your computer gets changed.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `safe_int` / `safe_divide` | catch an exception, return None |
| ★ Warm-up | `write_lines` | write a text file |
| ★★ Core | `read_lines` | read a text file, cope if it's missing |
| ★★ Core | `count_words` | process a file line by line |
| ★★ Core | `average_from_file` | skip lines that aren't numbers |
| ★★★ Stretch | `save_scores` / `load_scores` | a CSV file, robust to broken lines |
| ★★★ Stretch | `save_binary` / `load_binary` | a binary file |

## Hints

<details>
<summary>★ Warm-up hints</summary>

```python
try:
    return int(text)
except ValueError:
    return None
```

`write_lines`: `with open(path, "w") as f:` then loop and `f.write(line + "\n")`.

</details>

<details>
<summary>★★ Core hints</summary>

- `read_lines`: put the whole `with open(...)` block inside `try:`, and `except FileNotFoundError: return []`.
- `count_words`: reuse `read_lines`, and add `len(line.split())` for each line.
- `average_from_file`: for each line, `try` adding `float(line)` to a total and 1 to a count. `except ValueError: pass` skips it. At the end, if the count is 0 return None.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `load_scores`: `parts = line.split(",")`. If `len(parts) != 2`, `continue` (skip to the next line). Otherwise try `int(parts[1])`, and skip the line on ValueError.
- Binary: `f.write(bytes(values))` to save, and `list(f.read())` to load.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **07-files-and-exceptions**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/files.py`](../solutions/files.py). Try first: you learn far more from a checker message than from reading an answer.
