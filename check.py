"""Check your answers to the programming exercises.

HOW TO USE THIS FILE
  1. Open this file in IDLE (in IDLE, choose File > Open).
  2. Press F5 (or choose Run > Run Module from the menu).
  3. Type the number of the exercise you want to check and press Enter.

You don't need to change anything in this file, or understand how it works.
Everything you need to write goes in the exercise files inside the "programming" folder.

(If you use a terminal instead, run:  python check.py   or   python check.py stacks)
"""
import importlib.util
import os
import pathlib
import sys
import traceback

ROOT = pathlib.Path(__file__).resolve().parent
PROGRAMMING = ROOT / "programming"

# What common Python errors usually mean, in plain English.
ERROR_HELP = {
    "NameError": "Python doesn't recognise a name. Check the spelling, and remember inside a class you need self. in front (self.top, not top).",
    "AttributeError": "You used something that doesn't exist on that object. Check the spelling after the dot, for example self.items not self.item.",
    "TypeError": "A value is the wrong type for what you did with it, or a function got the wrong number of inputs. Check you didn't forget self, or add a number to a word.",
    "IndexError": "You tried to use a position in a list that doesn't exist. Check your pointer is between 0 and size - 1 before you use it.",
    "KeyError": "You looked something up in a dictionary that isn't in it. Check the vertex or key name.",
    "RecursionError": "A function kept calling itself and never stopped. Check you have a base case, or that you mark vertices as visited.",
    "ZeroDivisionError": "You divided by zero somewhere.",
    "UnboundLocalError": "You used a variable before giving it a value. If it belongs to the object, write self. in front.",
}


def find_exercises():
    """Every folder in programming/ that has a test file in it."""
    start_with = ["stacks", "queues", "graph-traversal"]  # easiest first
    found = [(f.parent.name, f) for f in PROGRAMMING.glob("*/*/test_*.py")]
    return sorted(found, key=lambda e: (start_with.index(e[0]) if e[0] in start_with else len(start_with), e[0]))


def where_in_your_code(tb):
    """The line in an exercise file (not a test file) where things went wrong, if there is one."""
    for frame in reversed(traceback.extract_tb(tb)):
        name = pathlib.Path(frame.filename).name
        if not name.startswith("test_") and name != "check.py" and PROGRAMMING in pathlib.Path(frame.filename).resolve().parents:
            return f"{name}, line {frame.lineno}: {(frame.line or '').strip()}"
    return None


def load(test_file):
    spec = importlib.util.spec_from_file_location(test_file.stem, test_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(name, test_file):
    print()
    print("=" * 60)
    print(f"  Checking: {name}")
    print("=" * 60)

    try:
        tests = load(test_file)
    except SyntaxError as e:
        print(f"\n  Python can't read your code yet, so no tests could run.")
        print(f"  Problem in {pathlib.Path(e.filename).name}, line {e.lineno}: {e.msg}")
        if e.text:
            print(f"    {e.text.strip()}")
        print("  Usually this is a missing colon (:), a missing bracket, or the indentation (spaces at the start of the line) not lining up.")
        return 0, 1, 0
    except Exception as e:
        print(f"\n  Your file stopped with an error before any test could run: {type(e).__name__}: {e}")
        print("  " + ERROR_HELP.get(type(e).__name__, "Read the message above and look at the line it points to."))
        return 0, 1, 0

    passed = failed = not_started = 0
    for test_name in [n for n in vars(tests) if n.startswith("test_")]:  # in the order they are written
        test = getattr(tests, test_name)
        title = test_name[5:].replace("_", " ")
        try:
            test()
        except NotImplementedError:
            not_started += 1
            print(f"\n  [ NOT STARTED ]  {title}")
            print("      You haven't written this part yet (it still says raise NotImplementedError).")
            continue
        except AssertionError as e:
            failed += 1
            print(f"\n  [ NOT YET ]  {title}")
            message = str(e)
            if message:
                print(f"      {message}")
            else:
                line = traceback.extract_tb(e.__traceback__)[-1].line
                print(f"      Your code gave a different answer from the one expected. The check was: {line}")
            continue
        except Exception as e:
            failed += 1
            kind = type(e).__name__
            print(f"\n  [ ERROR ]  {title}")
            print(f"      Your code crashed with {kind}: {e}")
            spot = where_in_your_code(e.__traceback__)
            if spot:
                print(f"      Where: {spot}")
            print(f"      What it usually means: {ERROR_HELP.get(kind, 'read the message above and look at the line it points to.')}")
            continue
        passed += 1
        print(f"\n  [ PASS ]  {title}")

    total = passed + failed + not_started
    print("\n" + "-" * 60)
    print(f"  {passed} of {total} checks passed.")
    if passed == total:
        print("  Everything passes. Nice work. Compare with the worked solution in programming/solutions/ to see another way.")
    elif not_started == total:
        print("  Nothing written yet. Open the exercise file and start with the first TODO.")
    else:
        print("  'Process error' means you know the idea but slipped applying it: check your working.")
        print("  'Knowledge gap' means the idea itself needs another look: reread the topic's README.")
    return passed, failed, not_started


def main():
    args = sys.argv[1:]
    if "--solutions" in args:  # teachers and the automatic checks: test the worked solutions instead
        os.environ["SOLUTIONS"] = "1"
        args.remove("--solutions")

    exercises = find_exercises()

    if args:  # run from a terminal, e.g. python check.py stacks   or   python check.py --all
        chosen = exercises if "--all" in args else [e for e in exercises if e[0] in args]
        if not chosen:
            print("No exercise with that name. Choose from: " + ", ".join(n for n, _ in exercises))
            sys.exit(2)
        results = [run(n, f) for n, f in chosen]
        sys.exit(0 if all(fail == 0 and ns == 0 for _, fail, ns in results) else 1)

    while True:  # menu, for IDLE or double-clicking
        print("\nWhich exercise do you want to check?\n")
        for i, (name, _) in enumerate(exercises, 1):
            print(f"  {i}. {name}")
        choice = input("\nType a number and press Enter (or just press Enter to stop): ").strip()
        if not choice:
            break
        if not choice.isdigit() or not 1 <= int(choice) <= len(exercises):
            print("That isn't one of the numbers above. Try again.")
            continue
        run(*exercises[int(choice) - 1])
        print("\nFix something, save the exercise file, then check again.")


if __name__ == "__main__":
    main()
