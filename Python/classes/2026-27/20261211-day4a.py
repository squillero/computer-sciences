# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from itertools import permutations


def read_barcodes(filename):
    with open(filename) as file:
        return file.read().split()


def match(barcode_a, barcode_b):
    for a, b in zip(barcode_a, barcode_b):
        if a != b and a != "?" and b != "?":
            return False
    return True


def main():
    target = "??bg?v??"  # run al all barcodes
    len = 3  # make len increase from 1 ...
    for x in permutations("roygbv", len):
        solution = "".join(x) * 3  # find the best * size
        if match(target, solution):
            print(f"Found! {''.join(x)}")  # check


if __name__ == "__main__":
    main()
