# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

INPUT_FILE = "20261204-day2_input.txt"
BUILDING_BLOCK = "roygbv"
BEST_ORDER = "rvbgyo"


def read_program(file_name):
    try:
        with open(file_name) as file:
            return file.read().strip()
    except OSError as problem:
        print(f"Yeuch: {problem}")
        return str()


def run_program(program):
    tape = BUILDING_BLOCK * 2
    current_pos = 0
    for instruction in program:
        index = tape.index(instruction, 1)
        current_pos += index
        tape = tape[index:]
        if len(tape) <= len(BUILDING_BLOCK):
            tape += BUILDING_BLOCK
    return current_pos


def magic(k):
    return BEST_ORDER.index(k)


def main():
    program = read_program(INPUT_FILE)
    print(f"Part one: {run_program(program)}")

    optimized_program = ""
    for instruction in BEST_ORDER:
        optimized_program += instruction * program.count(instruction)
    print(f"Part two: {run_program(optimized_program)}")

    # alt
    optimized_program = sorted(program, key=magic)
    print(f"Part two: {run_program(optimized_program)}")


if __name__ == "__main__":
    main()
