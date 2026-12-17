# interlaced-blocks

Pair two strictly increasing streams of integer timestamps into as many
overlapping intervals as possible. Python 3.10+, no dependencies. MIT.

>>> from interlaced_blocks import match
>>> match([0, 1, 5, 7, 12], [2, 3, 6, 9])
((0, 2, 0, 1), (3, 4, 2, 3))
>>> match([0, 2], [2, 3])
()

Every returned quadruple gives start and end **indices** in the left
stream, then start and end indices in the right stream. Endpoints must
come from the respective input. The overlap must have positive length:
a common endpoint is not enough. Both index pairs advance strictly from
one block to the next; skips are allowed. Inputs must be finite. Duplicate
or descending timestamps are rejected. Signed integers are welcome.

The first available starts in each stream minimize the later start.
The first ends strictly beyond it therefore finish no later in either
stream than any feasible first block. Replacing the first block of an
optimum by this choice preserves the entire suffix. Induction proves
optimality and simultaneous earliest completion of every feasible prefix.
This optimizes count, not total overlap duration. Linear time and storage
in the number of timestamps, counting integer comparisons at unit cost.

Run `python -m unittest` and `python -m doctest README.md`. Tests include
exhaustive comparison with an independent interval-enumerating oracle on
all 4,096 pairs of subsets of a six-point grid and 350 seeded examples.
