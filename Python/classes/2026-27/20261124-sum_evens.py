# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.


def sum_evens(numbers):
    # return sum(e for e in numbers if e % 2 == 0)
    sum_ = 0
    for e in numbers:
        if e % 2 == 0:
            sum_ += e
    return sum_


def main():
    print(sum_evens([1, 2, 3, 4, 1, 5, 6]))
    print(sum_evens([1, 3, 5]))
    print(sum_evens([]))


if __name__ == "__main__":
    main()
