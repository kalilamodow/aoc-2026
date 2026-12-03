"""
december 2, #1

This is a relatively simple solution. We maintain the index within ROYGBV and
then do a bit of math to get the distance to the next index. Looping through
the list takes extra logic (eg. going from G to Y) since it can't go backward.
"""

with open("input.txt", "r") as file:
    steps = file.read().strip()

WAYS: list[str] = list("roygbv")

length = 0
index = 0

for step in steps:
    new_index = WAYS.index(step)
    if new_index <= index:
        # skip ahead to 0
        length += len(WAYS) - index
        index = 0

    length += new_index - index
    index = new_index
    print(f"travelled to {step}. index: {index} length: {length}")

print(length)
