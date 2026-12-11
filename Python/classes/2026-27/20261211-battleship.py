# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

MAP_BOAT = "#"
MAP_SEA = "-"
MAP_HIT = "*"
MAP_MISS = "o"
MAP1_FILENAME = "20261211-map1.dat"
MAP2_FILENAME = "20261211-map2.dat"
MOVES_FILENAME = "20261211-moves.txt"


def read_map(filename):
    map_ = list()
    try:
        with open(filename) as file:
            for line in file:
                map_.append(list(line.rstrip()))
    except OSError as problem:
        exit(f"Yeuch! {problem}")
    return map_


def read_moves(filename):
    try:
        with open(filename) as file:
            raw_moves = file.read().split()
    except OSError as problem:
        exit(f"Yeuch! {problem}")
    moves = list()
    for rm in raw_moves:
        r, c = rm.split(",")
        moves.append((ord(r) - ord("A"), int(c) - 1))
    return moves


def shoot(map_, shoot):
    r, c = shoot

    print(f"""{chr(r + ord("A"))},{c + 1}""")
    if map_[r][c] == MAP_BOAT:
        map_[r][c] = MAP_HIT
        print("hit!")
    elif map_[r][c] == MAP_SEA:
        map_[r][c] = MAP_MISS
        print("miss")


def print_map(map_, hides):
    for row in map_:
        for char in row:
            if char in hides:
                print(MAP_SEA, end="")
            else:
                print(char, end="")
        print()


def any_boat_left(map_):
    for row in map_:
        if MAP_BOAT in row:
            return True
    return False


def main():
    maps = (read_map(MAP1_FILENAME), read_map(MAP2_FILENAME))
    print_map(maps[0], {})
    print()
    print_map(maps[1], {})
    moves = read_moves(MOVES_FILENAME)
    pprint(moves)

    player = 0
    # for m in moves:
    #    shoot(maps[1 - player], m)
    #    if not any_boat_left(maps[1 - player]):
    #        print("All ships have been sunken!")
    #        break
    #    player = 1 - player

    game_active = True
    while game_active:
        m = moves.pop(0)
        if not moves:
            game_active = False
        print(f"Player {player}:")
        shoot(maps[1 - player], m)
        if not any_boat_left(maps[1 - player]):
            print("All ships have been sunken!")
            game_active = False
        player = 1 - player
        print()

    print_map(maps[0], {MAP_BOAT})
    print()
    print_map(maps[1], {MAP_BOAT})


if __name__ == "__main__":
    main()
