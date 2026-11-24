# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from math import sqrt


def get_divisors(number):
    """Returns a list of divisors for `number`"""
    divisors = list()
    if number > 1:
        divisors.append(1)
    # Bora's code + Arianna's contribution
    for n in range(2, int(sqrt(number)) + 1):
        if number % n == 0:
            divisors.append(n)
            divisors.append(number // n)
    return divisors


def is_perfect(number):
    """Checks if `number` is a perfect number"""
    return sum(get_divisors(number)) == number


def main():
    for n in range(1, 10_000):
        if is_perfect(n):
            print(f"{n:,} is a perfect number")
            # print(f"{n:,} -> {get_divisors(n)}")


if __name__ == "__main__":
    main()
