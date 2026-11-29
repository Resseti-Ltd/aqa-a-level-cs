"""Worked solution for topic 10: Searching: linear and binary search  (AQA 7517 spec 4.3.4)

Try the exercise in programming/10-searching/searching.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def linear_search(items, target):
    """Check each item in turn from the start. Return the index of the first match, or -1 if the
    target isn't there. Works on ANY list, sorted or not."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def find_all(items, target):
    """Return a list of EVERY index where target appears. find_all([3, 1, 3], 3) gives [0, 2]."""
    found = []
    for i in range(len(items)):
        if items[i] == target:
            found.append(i)
    return found


# ★★ CORE ───────────────────────────────────────────────

def binary_search(items, target):
    """items is SORTED. Look at the middle item. If it's the target, done. If the target is
    smaller, throw away the top half, otherwise the bottom half. Repeat. Return the index, or -1."""
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1


def binary_search_steps(items, target):
    """Do the same binary search, but return HOW MANY middle items you looked at before finding
    the target or giving up."""
    low = 0
    high = len(items) - 1
    steps = 0
    while low <= high:
        mid = (low + high) // 2
        steps = steps + 1
        if items[mid] == target:
            return steps
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return steps


# ★★★ EXAM STRETCH ──────────────────────────────────────

def binary_search_recursive(items, target, low=0, high=None):
    """Binary search written RECURSIVELY. The first call leaves out low and high, so set high to
    len(items) - 1 when it is None. Base case: low > high means not found (-1)."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    elif target < items[mid]:
        return binary_search_recursive(items, target, low, mid - 1)
    else:
        return binary_search_recursive(items, target, mid + 1, high)


def first_position(items, target):
    """items is sorted and may contain repeats. Use a binary search to return the index of the
    FIRST copy of target (or -1). When you find a match, remember it and keep searching LEFT."""
    low = 0
    high = len(items) - 1
    answer = -1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            answer = mid
            high = mid - 1
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return answer
