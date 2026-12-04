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


def squash(ranges):
    """Squash ranges and returns the new ranges"""
    new_ranges = set(ranges)  # I want a copy!
    some_changes = True
    while some_changes:
        some_changes = False
        for r1 in new_ranges:
            for r2 in new_ranges:
                if r1 == r2:
                    continue
                if r1[0] <= r2[0] <= r1[1] and r1[0] <= r2[1] <= r1[1]:
                    # <--------r1-------->
                    #    <-------r2---->
                    new_ranges.remove(r2)
                    some_changes = True
                    break
                elif r1[0] <= r2[0] <= r1[1]:
                    # <--r1-->
                    #    <-------r2---->
                    new_ranges.remove(r1)
                    new_ranges.remove(r2)
                    new_ranges.add((r1[0], r2[1]))
                    some_changes = True
                    break
                elif r1[0] <= r2[1] <= r1[1]:
                    #             <--r1-->
                    #    <-------r2---->
                    new_ranges.remove(r1)
                    new_ranges.remove(r2)
                    new_ranges.add((r2[0], r1[1]))
                    some_changes = True
                    break
            if some_changes:
                break
    return new_ranges


def main():
    """Entry point"""
    ranges, ids = read_problem(INPUT_FILE)

    tot_fresh = 0
    squashed = squash(ranges)
    print(f"{len(ranges):,} -> {len(squashed):,}")
    for r in squashed:
        tot_fresh += r[1] - r[0] + 1
    print(f"{tot_fresh:,}")


if __name__ == "__main__":
    main()
