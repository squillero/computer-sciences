# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

INPUT_FILENAME = "20261215-wobbletron.dat"
OUTPUT_FILENAME = "correct-reports.dat"


def read_sequences(filename):
    sequences = list()
    try:
        with open(filename) as file:
            for line in file:
                sequences.append(list(map(int, line.split())))
    except OSError:
        print("Yeuch!")
    return sequences


def check_sequence(seq):
    if seq != sorted(seq) and seq != sorted(seq, reverse=True):
        return False
    for a, b in zip(seq, seq[1:]):
        if not 1 <= abs(a - b) <= 3:
            return False
    return True


def main():
    sequences = read_sequences(INPUT_FILENAME)

    correct_sequences = list()
    for seq in sequences:
        if check_sequence(seq):
            correct_sequences.append(seq)

    print(
        f"Read {len(sequences)} reports, {len(correct_sequences) / len(sequences):.2%} are correct."
    )
    try:
        with open(OUTPUT_FILENAME, "w") as out:
            for seq in correct_sequences:
                for e in seq[:-1]:
                    out.write(f"{e} ")
                out.write(f"{seq[-1]}\n")
    except OSError:
        exit()


if __name__ == "__main__":
    main()
