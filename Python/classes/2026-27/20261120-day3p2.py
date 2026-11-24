# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

FILENAME = "20261117-day3_big.txt"
SIZE = 12


def read_banks(filename):
    try:
        with open(filename) as file:
            return file.read().split()
    except OSError as problem:
        print(f"Yeuch! {problem}")
        return list()


def get_max_in_range(bank, from_, to):
    return max(bank[from_:to])


def get_joltage(bank, num_batteries):
    joltage = ""
    start = 0
    end = len(bank) - num_batteries + 1
    for _ in range(num_batteries):
        b = get_max_in_range(bank, start, end)
        joltage += b
        # start += bank[start:end].index(b) + 1
        start = bank.index(b, start, end) + 1
        end += 1
    return int(joltage)


def main():
    tot_joltage = 0
    for bank in read_banks(FILENAME):
        tot_joltage += get_joltage(bank, SIZE)
    print(tot_joltage)


if __name__ == "__main__":
    main()
