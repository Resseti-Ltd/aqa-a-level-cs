"""Tests for queues.py. Each failure says what kind of mistake it looks like."""
import importlib.util, os, pathlib

_here = pathlib.Path(__file__).parent
_path = (_here.parents[1] / 'solutions' / 'queues.py') if os.environ.get('SOLUTIONS') else (_here / 'queues.py')
_spec = importlib.util.spec_from_file_location('queues_under_test', _path)
q = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(q)

PE = "Process error: "
KG = "Knowledge gap: "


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


# ---------- linear queue
def test_linear_first_in_first_out():
    lq = q.LinearQueue(5)
    for x in "ABC":
        lq.enqueue(x)
    got = [lq.dequeue() for _ in range(3)]
    assert got != list("CBA"), KG + "items came out newest first. That is a stack (LIFO). A queue is FIFO."
    assert got == list("ABC"), PE + f"enqueueing A, B, C should dequeue A, B, C but you got {got}."


def test_linear_empty_and_full():
    lq = q.LinearQueue(2)
    assert lq.is_empty(), KG + "a new queue is empty: rear (-1) is behind front (0)."
    lq.enqueue(1)
    assert not lq.is_full(), PE + "1 of 2 places used is not full. Off by one? Full is rear == size - 1."
    lq.enqueue(2)
    assert lq.is_full(), PE + "2 of 2 places used should be full."
    with expect_error(q.QueueFullError):
        lq.enqueue(3)


def test_linear_space_is_not_reused():
    lq = q.LinearQueue(2)
    lq.enqueue(1); lq.enqueue(2); lq.dequeue()
    assert lq.is_full(), KG + "in a LINEAR queue, space freed at the front is not reused, so it is still full. That is why circular queues exist."


def test_linear_dequeue_empty_raises():
    with expect_error(q.QueueEmptyError):
        q.LinearQueue(3).dequeue()


# ---------- circular queue
def test_circular_wraps_round():
    cq = q.CircularQueue(3)
    for x in (1, 2, 3):
        cq.enqueue(x)
    assert cq.dequeue() == 1
    cq.enqueue(4)
    assert cq.rear == 0, PE + f"after filling index 2, rear should wrap to (2 + 1) MOD 3 = 0, not {cq.rear}."
    got = [cq.dequeue() for _ in range(3)]
    assert got == [2, 3, 4], PE + f"after wrapping, items should still leave in order 2, 3, 4. You got {got}. Check front also uses MOD."


def test_circular_reuses_space():
    cq = q.CircularQueue(2)
    cq.enqueue("a"); cq.enqueue("b"); cq.dequeue()
    assert not cq.is_full(), KG + "a circular queue reuses the space freed at the front, so it should not be full."
    cq.enqueue("c")
    assert cq.is_full()
    with expect_error(q.QueueFullError):
        cq.enqueue("d")


def test_circular_empty_after_draining():
    cq = q.CircularQueue(2)
    cq.enqueue(1); cq.dequeue()
    assert cq.is_empty(), PE + "after removing the only item, the queue should be empty again."
    with expect_error(q.QueueEmptyError):
        cq.dequeue()


# ---------- priority queue
def test_priority_order():
    pq = q.PriorityQueue(5)
    pq.enqueue("low", 3); pq.enqueue("urgent", 1); pq.enqueue("mid", 2)
    got = [pq.dequeue() for _ in range(3)]
    assert got != ["low", "urgent", "mid"], KG + "items left in arrival order. A priority queue sends the highest priority first."
    assert got != ["low", "mid", "urgent"], PE + "your order is reversed. Here a LOWER number means a HIGHER priority."
    assert got == ["urgent", "mid", "low"], PE + f"expected urgent, mid, low but got {got}."


def test_priority_ties_keep_arrival_order():
    pq = q.PriorityQueue(5)
    pq.enqueue("first", 2); pq.enqueue("second", 2); pq.enqueue("vip", 1)
    got = [pq.dequeue() for _ in range(3)]
    assert got[0] == "vip"
    assert got[1:] == ["first", "second"], PE + "items with equal priority should leave in the order they joined. Insert behind equal priorities, not in front."


def test_priority_full_and_empty():
    pq = q.PriorityQueue(1)
    assert pq.is_empty()
    pq.enqueue("x", 1)
    assert pq.is_full()
    with expect_error(q.QueueFullError):
        pq.enqueue("y", 1)
    pq.dequeue()
    with expect_error(q.QueueEmptyError):
        pq.dequeue()
