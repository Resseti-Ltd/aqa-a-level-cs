"""Shared helpers for the test files. You don't need to open or change this file."""
import importlib.util
import os
import pathlib

PE = "Process error: "   # you know the idea, but slipped when applying it
KG = "Knowledge gap: "   # the idea itself needs another look

PROGRAMMING = pathlib.Path(__file__).resolve().parent


def load(test_file, exercise_name):
    """Load the exercise file next to a test file (or the worked solution if SOLUTIONS=1)."""
    here = pathlib.Path(test_file).resolve().parent
    if os.environ.get("SOLUTIONS"):
        path = PROGRAMMING / "solutions" / exercise_name
    else:
        path = here / exercise_name
    spec = importlib.util.spec_from_file_location(path.stem + "_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class expect_error:
    """Use as `with expect_error(SomeError):`. The code inside must raise SomeError."""

    def __init__(self, error, message=None):
        self.error = error
        names = error.__name__ if isinstance(error, type) else " or ".join(e.__name__ for e in error)
        self.message = message or (PE + f"this should raise {names}, but nothing was raised. "
                                   "Did you check for this case before doing anything else?")

    def __enter__(self):
        return self

    def __exit__(self, kind, value, tb):
        if kind is None:
            raise AssertionError(self.message)
        if kind is NotImplementedError:
            return False  # not written yet: let the checker say so
        return issubclass(kind, self.error)
