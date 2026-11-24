# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

FILENAME = "20261117-day3_small.txt"
FILENAME = "20261117-day3_big.txt"


def read_banks(filename):
    try:
        with open(filename) as file:
            return file.read().split()
    except OSError as problem:
        print(f"Yeuch: {problem}")
        return list()


def get_joltage(battery_bank):
    joltages = list()
    for i1 in range(len(battery_bank) - 1):
        for i2 in range(i1 + 1, len(battery_bank)):
            joltages.append(int(battery_bank[i1] + battery_bank[i2]))
    return max(joltages)


def main():
    total = 0
    for bank in read_banks(FILENAME):
        joltage = get_joltage(bank)
        total += joltage
        print(f"{bank}: {joltage}")
    print(f"Total joltage: {total}")


if __name__ == "__main__":
    main()
