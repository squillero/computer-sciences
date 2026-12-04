# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

INPUT_FILE = "20261204-day3_input.txt"


def read_map_alt(filename):
    with open(filename) as file:
        return tuple(map(str.strip, file.readlines()))


def read_map(filename):
    map_ = list()
    with open(filename) as file:
        for line in file:
            map_.append(tuple(line.strip()))
    return tuple(map_)


def count_squares(map, starting_pos, max_size):
    row, col = starting_pos
    num_squares = 0
    for s in range(1, max_size):
        if map[row][col + s] == "#" and map[row + s][col] == "#" and map[row + s][col + s] == "#":
            # print(f"Found square: {row}-{col} -> {row + s}-{col + s}")
            num_squares += 1
    return num_squares


def main():
    map = read_map(INPUT_FILE)
    map_height = len(map)
    map_width = len(map[0])

    ton_squares = 0
    for r in range(map_height):
        for c in range(map_width):
            if map[r][c] == "#" and map_height - r > 1 and map_width - c > 1:
                ton_squares += count_squares(map, (r, c), min(map_height - r, map_width - c))
    print(f"Part one: {ton_squares}")


if __name__ == "__main__":
    main()
