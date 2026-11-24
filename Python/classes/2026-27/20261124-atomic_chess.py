# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint

FILENAME = "20261124-ac_game.txt"
BOARD_SIZE = 8
LOOKUP_COLUMN = {"a": 0, "b": 3, "c": 6, "d": 9, "e": 12, "f": 15, "g": 18, "h": 21}


def read_board_and_moves(filename):
    board = list()
    with open(filename) as file:
        for _ in range(BOARD_SIZE):
            board.append(file.readline().rstrip())
        moves = file.read().split()
    return board, moves


def convert_coordinates(square):
    col = LOOKUP_COLUMN[square[0]]
    row = BOARD_SIZE - int(square[1])
    return row, col


def set_piece(board, position, piece):
    r, c = convert_coordinates(position)
    row = board[r]
    new_row = row[:c] + piece + row[c + 2 :]
    board[r] = new_row


def get_piece(board, position):
    r, c = convert_coordinates(position)
    row = board[r]
    return row[c : c + 2]


def move_piece(board, move):
    from_, to_ = move.split("-")
    piece = get_piece(board, from_)
    set_piece(board, from_, "  ")
    taken = get_piece(board, to_)
    set_piece(board, to_, piece)
    if taken != "  ":
        pass


def main():
    board, moves = read_board_and_moves(FILENAME)

    pprint(board)
    for m in moves:
        move_piece(board, m)
        print()
        pprint(board)


if __name__ == "__main__":
    main()
