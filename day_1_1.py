"""
december 1, #1
"""

from collections import Counter

with open("input.txt", "r") as file:
    ids = [int(x) for x in file]

counter = Counter(ids)
most_common = counter.most_common(3)
most_common = [x[0] for x in most_common]

mul = most_common[0] * most_common[1] * most_common[2]
print(mul)
