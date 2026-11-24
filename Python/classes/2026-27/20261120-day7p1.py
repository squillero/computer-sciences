# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint
from copy import deepcopy

MAP_FILENAME = "20261120-day7_small.dat"


def read_map(filename):
    map_ = list()
    with open(filename) as file:
        for line in file:
            map_.append(list(line.rstrip()))
    return map_


def print_map(map_):
    for line in map_:
        print("".join(line))


def update_line(current, above):
    splits = 0
    for i in range(len(current)):
        if current[i] == "." and above[i] == "S":
            current[i] = "|"
        if current[i] == "." and above[i] == "|":
            current[i] = "|"
        if current[i] == "^" and above[i] == "|":
            splits += 1
            current[i - 1] = "|"
            current[i + 1] = "|"
    return splits


def update_line_counter(current, above, counter_curr, counter_above):
    for i in range(len(current)):
        if current[i] == "." and above[i] == "S":
            current[i] = "|"
            counter_curr[i] += 1
        if current[i] == "." and above[i] == "|":
            current[i] = "|"
            counter_curr[i] += counter_above[i]
        if current[i] == "^" and above[i] == "|":
            current[i - 1] = "|"
            counter_curr[i - 1] += counter_above[i]
            current[i + 1] = "|"
            counter_curr[i + 1] += counter_above[i]


def main():
    original_map = read_map(MAP_FILENAME)

    map_ = deepcopy(original_map)
    tot_splits = 0
    for l in range(1, len(map_)):
        tot_splits += update_line(map_[l], map_[l - 1])
    print(tot_splits)

    map_ = deepcopy(original_map)
    counter = list()
    for r in range(len(map_)):
        counter.append([0] * len(map_[r]))
    for l in range(1, len(map_)):
        update_line_counter(map_[l], map_[l - 1], counter[l], counter[l - 1])

    pprint(counter)
    print(sum(counter[-1]))


if __name__ == "__main__":
    main()
