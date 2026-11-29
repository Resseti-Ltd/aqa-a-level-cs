"""Worked solution for topic 11: Sorting: bubble sort and merge sort  (AQA 7517 spec 4.3.5)

Try the exercise in programming/11-sorting/sorting.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

# ★ WARM-UP ─────────────────────────────────────────────

def is_sorted(items):
    """Return True if every item is less than or equal to the one after it."""
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True


def swap(items, i, j):
    """Swap the items at positions i and j IN the list (change it, return nothing).
    You need a temporary variable to hold one of them."""
    temp = items[i]
    items[i] = items[j]
    items[j] = temp


def bubble_pass(items):
    """Do ONE pass of bubble sort on a copy of the list and return the copy: compare each pair of
    neighbours from left to right, and swap them if they're in the wrong order."""
    result = list(items)
    for i in range(len(result) - 1):
        if result[i] > result[i + 1]:
            swap(result, i, i + 1)
    return result


# ★★ CORE ───────────────────────────────────────────────

def bubble_sort(items):
    """Return a new sorted list using bubble sort (don't use sorted() or .sort()).
    Keep doing passes until a pass makes no swaps: then it's sorted and you can stop early."""
    result = list(items)
    n = len(result)
    swapped = True
    while swapped:
        swapped = False
        for i in range(n - 1):
            if result[i] > result[i + 1]:
                swap(result, i, i + 1)
                swapped = True
        n = n - 1    # the biggest item has bubbled to the end, so the next pass can stop one sooner
    return result


def merge(left, right):
    """left and right are each already sorted. Return ONE sorted list containing everything from
    both. Repeatedly take the smaller of the two front items."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return result


# ★★★ EXAM STRETCH ──────────────────────────────────────

def merge_sort(items):
    """Return a new sorted list using merge sort: a list of 0 or 1 items is already sorted (base
    case). Otherwise split it in half, merge_sort each half, then merge the two sorted halves."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    return merge(merge_sort(items[:mid]), merge_sort(items[mid:]))


def rank_students(records):
    """records is a list of (name, score) pairs. Return them ordered by score, HIGHEST first.
    Students with equal scores stay in their original order. Use your own sorting code, not sorted()."""
    result = list(records)
    n = len(result)
    swapped = True
    while swapped:
        swapped = False
        for i in range(n - 1):
            if result[i][1] < result[i + 1][1]:   # strictly less: equal scores never swap, so they keep their order
                swap(result, i, i + 1)
                swapped = True
        n = n - 1
    return result
