"""Tests for stack.py. Each failure says what kind of mistake it looks like."""
import importlib.util, os, pathlib

# Tests your stack.py. Set SOLUTIONS=1 to test the worked solution instead.
_here = pathlib.Path(__file__).parent
_path = (_here.parents[1] / 'solutions' / 'stack.py') if os.environ.get('SOLUTIONS') else (_here / 'stack.py')
_spec = importlib.util.spec_from_file_location('stack_under_test', _path)
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
Stack, StackFullError, StackEmptyError = _mod.Stack, _mod.StackFullError, _mod.StackEmptyError

PE = "Process error: "   # you know the idea, but slipped applying it
KG = "Knowledge gap: "   # the idea itself needs another look


class expect_error:
    """Use as `with expect_error(SomeError, "message"):`. The code inside must raise SomeError."""
    def __init__(self, error, message=None):
        self.error = error
        self.message = message or (PE + f"this should raise {error.__name__}, but nothing was raised. "
                                   "Did you check for this case before doing anything else?")

    def __enter__(self):
        return self

    def __exit__(self, kind, value, tb):
        if kind is None:
            raise AssertionError(self.message)
        return issubclass(kind, self.error)  # True swallows the expected error; anything else carries on


def test_new_stack_is_empty():
    s = Stack(3)
    assert s.is_empty() is True, KG + "a new stack has top = -1, so is_empty() should be True."
    assert s.is_full() is False, KG + "a new stack has space, so is_full() should be False."


def test_last_in_first_out():
    s = Stack(5)
    for x in (5, 8, 3):
        s.push(x)
    got = [s.pop(), s.pop(), s.pop()]
    assert got != [5, 8, 3], KG + "you returned items in the order they went in. That is a queue (FIFO). A stack is LIFO."
    assert got == [3, 8, 5], PE + f"pushing 5, 8, 3 should pop 3, 8, 5 but you got {got}. Check how top moves."


def test_peek_does_not_remove():
    s = Stack(3)
    s.push(1)
    s.push(2)
    assert s.peek() == 2, PE + "peek should return the item at items[top]."
    assert s.peek() == 2, KG + "peek must not remove the item. Only pop moves the top pointer down."
    assert s.pop() == 2


def test_full_exactly_at_size():
    s = Stack(3)
    s.push("a")
    s.push("b")
    assert s.is_full() is False, PE + "with 2 of 3 places used the stack isn't full yet. Off by one? Full is top == size - 1."
    s.push("c")
    assert s.is_full() is True, PE + "with 3 of 3 places used the stack is full. Check your is_full condition: top == size - 1."


def test_push_onto_full_stack_raises():
    s = Stack(2)
    s.push(1)
    s.push(2)
    with expect_error(StackFullError):
        s.push(3)
    assert s.pop() == 2, PE + "a failed push must not change the stack. Check fullness BEFORE moving top."


def test_pop_from_empty_stack_raises():
    s = Stack(2)
    with expect_error(StackEmptyError):
        s.pop()
    with expect_error(StackEmptyError):
        s.peek()


def test_empty_again_after_popping_everything():
    s = Stack(2)
    s.push(1)
    s.pop()
    assert s.is_empty() is True, PE + "after popping the only item, top should be back to -1."


def test_uses_array_and_top_pointer():
    s = Stack(4)
    s.push(7)
    s.push(9)
    assert s.top == 1, KG + f"after two pushes top should be 1 (the index of the top item), not {s.top}."
    assert s.items[0] == 7 and s.items[1] == 9, KG + "items should be stored in the array from index 0 upwards."
    assert len(s.items) == 4, KG + "a static stack keeps its fixed-size array. Don't grow or shrink the list."
