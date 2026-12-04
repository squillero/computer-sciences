# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

INPUT_FILE = "20261127-day5_input2.txt"


def read_problem(filename):
    try:
        with open(filename) as file:
            part1, part2 = file.read().split("\n\n")
    except OSError as problem:
        exit(f"Yeuch: {problem}")

    ranges = set()
    for r in part1.split():
        a, b = r.split("-")
        ranges.add((int(a), int(b)))
    numbers = list(map(int, part2.split()))
    # alt: list comprehension numbers = [int(_) for _ in part2.split()]
    return ranges, numbers


def check_range(ranges, id):
    for r in ranges:
        if r[0] <= id <= r[1]:
            return True
    return False


def main():
    """Entry point"""
    ranges, ids = read_problem(INPUT_FILE)

    # with a flag!
    # for i in ids:
    #    fresh = False
    #    for r in ranges:
    #        if r[0] <= i <= r[1]:
    #            fresh = True
    #    if fresh:
    #        print(f"Ingredient ID {i} is fresh")
    #    else:
    #        print(f"Ingredient ID {i} is spoiled")

    fresh_ingredients = 0
    for i in ids:
        # real python: fresh = any(r[0] <= i <= r[1] for r in ranges)
        if check_range(ranges, i):
            # print(f"Ingredient ID {i} is fresh")
            fresh_ingredients += 1
        # else:
        #    print(f"Ingredient ID {i} is spoiled")
    print(fresh_ingredients)


if __name__ == "__main__":
    main()
