"""
december 4, #2

This just uses the solution from part 1 but combines input.txt. I'm pretty
sure the entire point is to gate inefficient solutions which don't work on an
input barcode of that size (like my original one haha).
"""

from day_4_1 import best_instruction_length

with open("input.txt", "r") as f:
    barcodes = f.read().splitlines()

big_barcode = "".join(barcodes)
print(best_instruction_length(big_barcode))
