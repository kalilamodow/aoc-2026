"""
december 5, part 1

This is a relatively simple one. I overcomplicated it a bit but it's nice.

Each button is transformed into a function which takes the current value and
returns the new value. Then, it generates each possible permutation of ops
with repetition of length 3, runs each perm, and sums the results.
"""

import itertools
import typing

type Op = typing.Callable[[int], int]


def generate_op(button: str) -> Op:
    if button == "bksp":
        return lambda cur: 0 if cur < 10 else cur // 10
    elif button == "oct":
        return lambda cur: int(oct(cur)[2:])
    elif "->" in button:
        (n1, n2) = button.split("->")
        return lambda cur: int(str(cur).replace(n1, n2))
    elif button[0] == "/":
        return lambda cur: cur // int(button[1:])
    elif button[0] == "*":
        return lambda cur: cur * int(button[1:])
    else:
        return lambda cur: cur * 10 + int(button)


def main():
    with open("input.txt", "r") as file:
        buttons = file.read().strip().split(" ")

    op_combinations = itertools.product(
        (generate_op(b[1:-1]) for b in buttons), repeat=3
    )

    numbers: set[int] = set()
    for comb in op_combinations:
        current = 0
        for op in comb:
            current = op(current)
        numbers.add(current)

    print(numbers)
    print(sum(numbers))


if __name__ == "__main__":
    main()
