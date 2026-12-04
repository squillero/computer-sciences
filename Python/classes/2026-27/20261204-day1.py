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
    # Counting: Option 1
    counter = dict()
    for n in read_list(FILENAME):
        counter[n] = counter.get(n, 0) + 1

    # Counting: Option 2
    counter = dict()
    for n in read_list(FILENAME):
        if n not in counter:
            counter[n] = 0
        counter[n] += 1

    # Counting: Option 3
    counter = dict()
    for n in read_list(FILENAME):
        if n in counter:
            counter[n] += 1
        else:
            counter[n] = 1

    # Counting: Option 4
    counter = dict()
    for n in read_list(FILENAME):
        try:
            counter[n] += 1
        except KeyError:
            counter[n] = 1

    # DONE
    pprint(counter)

    # Sorting: Option 1
    tmp = sorted(counter.items(), key=magic_helper)
    print(tmp[-1][0] * tmp[-2][0] * tmp[-3][0])
    print(tmp[0][0] * tmp[1][0] * tmp[2][0])

    # Sorting: Option 2
    def yes(k):
        return counter[k]

    tmp = sorted(counter, key=yes)
    print(tmp[-1] * tmp[-2] * tmp[-3])
    print(tmp[0] * tmp[1] * tmp[2])

    # Sorting: Option 3
    tmp = sorted(counter, key=lambda k: counter[k])
    print(tmp[-1] * tmp[-2] * tmp[-3])
    print(tmp[0] * tmp[1] * tmp[2])


if __name__ == "__main__":
    main()
