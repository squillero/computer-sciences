# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

FILENAME = "20261201-day1_input2.txt"


def read_list(filename):
    try:
        with open(filename) as file:
            return list(map(int, file.read().split()))
    except OSError:
        return list()


def magic_helper(t):
    return t[1], t[0]


def main():
    counter = dict()
    for n in read_list(FILENAME):
        counter[n] = counter.get(n, 0) + 1
    pprint(counter)

    tmp = sorted(counter.items(), key=magic_helper, reverse=True)
    print(tmp[0][0] * tmp[1][0] * tmp[2][0])


if __name__ == "__main__":
    main()
