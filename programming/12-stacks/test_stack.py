import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, expect_error, PE, KG

m = load(__file__, "stack.py")
Stack, StackFullError, StackEmptyError = m.Stack, m.StackFullError, m.StackEmptyError


def test_1_new_stack_is_empty():
    s = Stack(3)
    assert s.is_empty() is True, KG + "a new stack has top = -1, so is_empty() should be True."
    assert s.is_full() is False, KG + "a new stack has space, so is_full() should be False."


def test_1_full_exactly_at_size():
    s = Stack(3)
    s.top = 1
    assert s.is_full() is False, PE + "with 2 of 3 places used the stack isn't full yet. Off by one? Full is top == size - 1."
    s.top = 2
    assert s.is_full() is True, PE + "with 3 of 3 places used the stack is full. Check your is_full condition: top == size - 1."
    assert s.is_empty() is False


def test_2_last_in_first_out():
    s = Stack(5)
    for x in (5, 8, 3):
        s.push(x)
    got = [s.pop(), s.pop(), s.pop()]
    assert got != [5, 8, 3], KG + "you returned items in the order they went in. That is a queue (FIFO). A stack is LIFO."
    assert got == [3, 8, 5], PE + f"pushing 5, 8, 3 should pop 3, 8, 5 but you got {got}. Check how top moves."
    assert s.is_empty(), PE + "after popping everything, top should be back to -1."


def test_2_uses_array_and_top_pointer():
    s = Stack(4)
    s.push(7)
    s.push(9)
    assert s.top == 1, KG + f"after two pushes top should be 1 (the index of the top item), not {s.top}."
    assert s.items[0] == 7 and s.items[1] == 9, KG + "items should be stored in the array from index 0 upwards."
    assert len(s.items) == 4, KG + "a static stack keeps its fixed-size array. Don't grow or shrink the list."


def test_2_peek_does_not_remove():
    s = Stack(3)
    s.push(1)
    s.push(2)
    assert s.peek() == 2, PE + "peek should return the item at items[top]."
    assert s.peek() == 2, KG + "peek must not remove the item. Only pop moves the top pointer down."
    assert s.pop() == 2


def test_2_overflow_and_underflow():
    s = Stack(2)
    s.push(1)
    s.push(2)
    with expect_error(StackFullError):
        s.push(3)
    assert s.pop() == 2, PE + "a failed push must not change the stack. Check fullness BEFORE moving top."
    s.pop()
    with expect_error(StackEmptyError):
        s.pop()
    with expect_error(StackEmptyError):
        s.peek()


def test_3_reverse_with_stack():
    assert m.reverse_with_stack("stack") == "kcats", PE + f"you gave {m.reverse_with_stack('stack')!r}."
    assert m.reverse_with_stack("") == ""


def test_3_brackets_balanced():
    for text in ["()", "([]{})", "a(b[c]d)e", "", "{[()()]}"]:
        assert m.brackets_balanced(text) is True, PE + f"{text!r} is balanced, you said it isn't."
    assert m.brackets_balanced("([)]") is False, KG + "'([)]' has the right number of each bracket but in the wrong ORDER. When you see ')', the most recent opening bracket (the top of the stack) must be '('."
    assert m.brackets_balanced("((") is False, PE + "'((' leaves brackets on the stack. At the end, the stack must be empty."
    assert m.brackets_balanced("())") is False, PE + "a closing bracket with nothing on the stack means unbalanced: check is_empty before popping."
