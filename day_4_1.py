"""
december 4, #1

I'm actually really proud of this one!

My first solution was to take the number of ?s in the barcode and generate
every permutation (itertools.product(list("roygbv"), repeat=2)). Then, patch
the barcode with each permutation and check the best repeat length. As you can
imagine, this was WILDLY inefficient. I used a process pool executor just to
solve it, and it took like a minute.

But, now I have a much prettier solution :)

Let's take the barcode ?rv. The solution tests each possible substring length,
meaning range(1, len(damaged_barcode)). By going in increasing order, the
first one to work is the correct solution!

To test a substring, it stores a list of characters of "requirements" for the
substring. It goes through each chunk of the substring's length of the barcode
and checks if the requirements fit. If the requirements for the substring work
for every repetition of the substring through the barcode, that means it's
valid!
"""

import itertools


def test_sub_length(sub_length: int, damaged_barcode: str):
    requirements: list[str | None] = [None] * sub_length
    req_chunks = itertools.batched(damaged_barcode, sub_length)
    for req_chunk in req_chunks:
        for i, letter in enumerate(req_chunk):
            if letter != "?":
                if requirements[i] is not None and requirements[i] != letter:
                    # this whole sub_length is impossible
                    return False

                requirements[i] = letter

    return True


def best_instruction_length(damaged_barcode: str):
    for sub_length in range(1, len(damaged_barcode)):
        works = test_sub_length(sub_length, damaged_barcode)
        if works:
            return sub_length
    return len(damaged_barcode)


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        barcodes = f.read().splitlines()

    print(sum(map(best_instruction_length, barcodes)))
