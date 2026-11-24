# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from string import punctuation

FILENAME = "20261113-strawberry.txt"


def read_file(filename):
    """Reads the file `filename` and returns a list of words."""

    try:
        with open(filename) as file:
            raw = file.read()
    except OSError as problem:
        print(f"Yeuch: {problem}")
        raw = ""

    # take 1
    # cooked = raw.upper()
    # for p in ",.:;'\"":
    #     cooked = cooked.replace(p, " ")

    cooked = ""
    for c in raw:
        if c.isalpha():
            cooked += c.upper()
        else:
            cooked += " "

    return cooked.split()


def is_same_len(a, b, c):
    return len(a) == len(b) and len(b) == len(c)


def is_all_same_len(words):
    """Returns if all words in the list has same length."""
    for w in words:
        if len(w) != len(words[0]):
            return False
    return True


def main():
    words = read_file(FILENAME)

    # take 1
    print()
    for i in range(len(words) - 2):
        if is_same_len(words[i], words[i + 1], words[i + 2]):
            print(f"{words[i]}, {words[i + 1]}, {words[i + 2]}")

    # take 2
    print()
    for a, b, c in zip(words, words[1:], words[2:]):
        if is_same_len(a, b, c):
            print(f"{a}, {b}, {c}")

    # take 3
    print()
    for w in zip(words, words[1:], words[2:]):
        if is_all_same_len(w):
            print(f"{w}")


if __name__ == "__main__":
    main()
