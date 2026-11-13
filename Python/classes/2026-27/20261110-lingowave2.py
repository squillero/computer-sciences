# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

PATTERN_FILE_NAME = "20261110-pattern.txt"
WORDS_FILE_NAME = "20261110-words.txt"


def read_words(filename):
    """Reads `filename` and returns a list of words."""
    try:
        with open(filename) as file:
            return file.read().split()
    except OSError as problem:
        print(f"Yeuch: {problem}")
        return list()


def count_occurences(pattern, word):
    """Returns the number of occurences of `word` in `pattern`."""
    counter = 0
    for i in range(len(pattern)):
        if pattern[i:].startswith(word):  # alt: pattern[i : i + len(word)] == word
            counter += 1
    return counter


def magic_swapper(pair):
    return pair[1], pair[0]


def main():
    scores = dict()
    pattern = read_words(PATTERN_FILE_NAME).pop()
    for w in read_words(WORDS_FILE_NAME):
        s = count_occurences(pattern, w) * len(w)
        if s in scores.values():
            s = 0
        if s > 0:
            scores[w] = s

    for w, s in sorted(scores.items(), key=magic_swapper, reverse=True):
        print(f"{w}: {s}")


main()
