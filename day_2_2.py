"""
december 2, #2

Instead of reordering it with a bunch of checks and then recounting the length
with solution #1, we use a trick.

Thing is, if you're on a color, the most efficient next step is to just go to
the same color again (gives 6 steps). otherwise, go as far as possible.

So if you're on R, the best next step is to go to R again. Otherwise, go to V.

If you're on B, the best next step is to go to B again. Otherwise, go to V.

So the order goes R (since that's the starting point), then VBGYO (reverse of
the rest).
"""

from collections import Counter

with open("input.txt", "r") as file:
    steps = list(file.read().strip())

length = 0
counter = Counter(steps)

# red is a special case since nothing comes before it
length += 6 * counter.get("r", 0)

WAYS = "roygbv"
ORDER = list("vbgyo")
prev = "r"

for way in ORDER:
    n_of_way = counter.get(way)
    if n_of_way is None:
        continue

    # the first will be used to move on from the previous one.
    index_of_this = WAYS.index(way)
    index_of_prev = WAYS.index(prev)
    if index_of_this > index_of_prev:
        # eg. moving from red to blue
        first_move_by = index_of_this - index_of_prev
    else:
        # eg. moving from blue to yellow
        get_to_zero = len(WAYS) - index_of_prev
        first_move_by = get_to_zero + index_of_this

    length += first_move_by
    n_of_way -= 1  # consumed it
    length += 6 * n_of_way  # because repeating it will just move by 6

    prev = way

print(length)
