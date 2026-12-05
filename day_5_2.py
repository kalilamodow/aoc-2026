"""
december 5, part 2

This one took WAY more thinking than part 1. But I got it eventually. It uses
the same Callable interface thing as part 1, you can check out the explanation
from there if you want it.

Basically, it keeps a set of numbers, initialized at {0}. And then in a loop,
it runs every op on every number and if the new number's length is <=4 then it
adds it to the set.

Once the new set has no additional numbers in it, it means we're at a dead
end! And can break and finally sum everything up.
"""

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
        ops = [generate_op(b[1:-1]) for b in file.read().strip().split(" ")]

    numbers = {0}
    while True:
        new_numbers = numbers.copy()
        for existing_number in numbers:
            for op in ops:
                new_number = op(existing_number)
                if new_number <= 9999:
                    new_numbers.add(new_number)

        if numbers == new_numbers:
            break
        numbers = new_numbers

    print(sum(numbers))


if __name__ == "__main__":
    main()
