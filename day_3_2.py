"""
december 3, #2
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Vector:
    """A screen-space coordinate or an offset"""

    x: int
    y: int

    def __add__(self, rhs: Vector) -> Vector:
        return Vector(self.x + rhs.x, self.y + rhs.y)

    def __sub__(self, rhs: Vector) -> Vector:
        return Vector(self.x - rhs.x, self.y - rhs.y)

    def rotate_90(self) -> Vector:
        return Vector(-self.y, self.x)


with open("input.txt", "r") as f:
    tree_map_str = f.read().splitlines()

# First, we collect all the points into a list. Note that this is "screen
# coordinates" so (0, 0) is the top-left of the trees.

all_points: list[Vector] = []
for row_index, row in enumerate(tree_map_str):
    trees = [Vector(x, row_index) for x, p in enumerate(row) if p == "#"]
    all_points.extend(trees)

# All of these points are candidates to be the top-left of a square! We have to
# filter them out though. To find their partner (the top-right of a square),
# filter all the points for ones with x > top left x and y >= than top left y.
# If you think about it, this makes sense - a line out to the right or angled
# down from the top-left corner.

top_corner_pairs: list[tuple[Vector, Vector]] = []
for top_left in all_points:
    top_rights = [
        top_right
        for top_right in all_points
        if top_right.x > top_left.x and top_right.y >= top_left.y
    ]
    top_corner_pairs.extend((top_left, tr) for tr in top_rights)

# Now, we have candidates for the top side of a square! We can do a tiny bit of
# math to find what the bottom side needs to be to satisfy the condition of it
# being a square.

total_squares = 0
for top_left, top_right in top_corner_pairs:
    # To be a square, rotate the line from top-left to top-right by 90 degrees. This
    # will give you the line to the bottom-left. Then, the offset from the
    # bottom-left to bottom-right needs to be the same as top-left to top-right.
    tl_to_tr_offset = top_right - top_left
    tl_to_bl_offset = tl_to_tr_offset.rotate_90()
    bl_to_br_offset = tl_to_tr_offset

    # So, we calculate what the bottom line's points need to be for it to be a
    # square and then just check if those points exist. If they do, it's a square!

    calculated_bottom_left = top_left + tl_to_bl_offset
    if calculated_bottom_left not in all_points:
        continue

    calculated_bottom_right = calculated_bottom_left + bl_to_br_offset
    if calculated_bottom_right not in all_points:
        continue

    print([top_left, top_right, calculated_bottom_left, calculated_bottom_right])
    total_squares += 1

print(total_squares)
