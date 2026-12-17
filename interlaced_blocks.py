"""Maximum chain of nondegenerate overlapping intervals in ordered event rows."""

from collections.abc import Iterable


def _row(source: Iterable[int]) -> tuple[int, ...]:
    row = tuple(source)
    if any(type(item) is not int for item in row):
        raise TypeError("event labels must be integers")
    if any(x >= y for x, y in zip(row, row[1:])):
        raise ValueError("each row must be strictly increasing")
    return row


def match(left: Iterable[int], right: Iterable[int]) -> tuple[tuple[int, int, int, int], ...]:
    """Return maximum-count index quadruples (left start, end, right start, end).

    A match must have strictly positive intersection length. No event is
    reused, and matches occur in increasing order in both rows.
    """
    a = _row(left)
    b = _row(right)
    i = j = 0
    blocks = []
    while i < len(a) and j < len(b):
        x, y = i, j
        edge = max(a[i], b[j])
        while i < len(a) and a[i] <= edge:
            i += 1
        while j < len(b) and b[j] <= edge:
            j += 1
        if i == len(a) or j == len(b):
            break
        blocks.append((x, i, y, j))
        i += 1
        j += 1
    return tuple(blocks)
