"""
december 3, #1

Basically, it looks for corner pairs in each row, then gets the width of the
square from the distance between those. Since squares have the same height as
width, it can just go that many rows down to see if theres a matching pair of
corners down there. If there is, that's a square!
"""

import itertools

with open("input.txt", "r") as f:
    tree_map_str = f.read().splitlines()

row_corners: list[list[tuple[int, int]]] = []
for line in tree_map_str:
    corner_indices = [i for i, x in enumerate(line) if x == "#"]
    combinations = itertools.combinations(corner_indices, 2)
    row_corners.append(list(combinations))

square_count = 0

for row_index, corner_pairs in enumerate(row_corners):
    for corners in corner_pairs:
        square_side_length = corners[1] - corners[0]
        bottom_row_index = row_index + square_side_length
        if bottom_row_index > len(row_corners) - 1:
            continue

        has_matching_corners = corners in row_corners[bottom_row_index]
        if has_matching_corners:
            print(
                f"found matching pair of {corners} at rows {row_index} and {bottom_row_index}"
            )
            square_count += 1

print(square_count)
