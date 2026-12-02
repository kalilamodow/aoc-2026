"""
december 1, #2

Since Counter doesn't have least_common, get the last 3 of most_common
"""

from collections import Counter

with open("input.txt", "r") as file:
    ids = [int(x) for x in file]

counter = Counter(ids)
least_common = counter.most_common()[-3:]
least_common = [x[0] for x in least_common]

mul = least_common[0] * least_common[1] * least_common[2]
print(mul)
