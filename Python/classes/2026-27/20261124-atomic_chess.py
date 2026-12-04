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
    try:
        with open(filename) as file:
            for _ in range(BOARD_SIZE):
                board.append(file.readline().rstrip())
            moves = file.read().split()
    except OSError:
        exit("Yeuch!")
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
        for s in get_neighbors(to_):
            # all valid alternatives...
            # if get_piece(board, s) != "p+" and get_piece(board, s) != "p-":
            # if get_piece(board, s)[0] != "p":
            if get_piece(board, s) not in {"p+", "p-"}:
                set_piece(board, s, "  ")


def is_on_the_board(board, piece):
    for row in board:
        if piece in row:
            return True
    return False


def get_neighbors(square):
    """Returns all neighbors square"""
    neighbors = set()
    col = square[0]
    row = int(square[1])

    for c in range(ord(col) - 1, ord(col) + 1 + 1):
        for r in range(row - 1, row + 1 + 1):
            if ord("a") <= c <= ord("h") and 1 <= r <= 8:
                neighbors.add(f"{chr(c)}{r}")
    # neighbors.remove(square)
    return neighbors


def main():
    board, moves = read_board_and_moves(FILENAME)

    pprint(board)
    # It works, but it is weird
    # for m in moves:
    #     move_piece(board, m)
    #     print()
    #     pprint(board)
    #     if not is_on_the_board(board, "K+") or not is_on_the_board(board, "K-"):
    #         print("Game over")
    #         break
    # else:
    #     print("Game ends with no winner")
    completed = False
    while not completed:
        m = moves.pop(0)
        move_piece(board, m)
        print()
        pprint(board)
        completed = (
            not moves or not is_on_the_board(board, "K+") or not is_on_the_board(board, "K-")
        )
    if not is_on_the_board(board, "K+") or not is_on_the_board(board, "K-"):
        print("King exploded!")
    else:
        print("Game ends with no winner")


if __name__ == "__main__":
    main()
