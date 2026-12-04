# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

INPUT_FILE = "20261204-day2_input.txt"
BUILDING_BLOCK = "roygbv"


def read_program(file_name):
    try:
        with open(file_name) as file:
            return list(file.read().strip())
    except OSError as problem:
        print(f"Yeuch: {problem}")
        return list()


def main():
    program = read_program(INPUT_FILE)
    # program = list("obbvb")
    tape = BUILDING_BLOCK * 1000
    current_pos = 0
    while program:
        instruction = program.pop(0)
        current_pos = tape.index(instruction, current_pos + 1)
    print(current_pos)


if __name__ == "__main__":
    main()
