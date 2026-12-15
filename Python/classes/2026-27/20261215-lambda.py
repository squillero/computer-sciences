# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.


def foo(number):
    print(f"Hello! I'm function foo: {number}")


def main():
    foo(42)
    bar = foo
    bar(21)

    gargle = {"A": 23, "B": 10, "C": 18, "D": 5}

    print(sorted(gargle, key=lambda k: gargle[k]))

    x = lambda a, b, c: a + b + c
    print(x(1, 2, 3))

    inc10 = crazy(10)
    inc100 = crazy(100)
    print(inc10(1), inc100(1))
    # GIL

def crazy(value):
    def f(x):
        return value + x

    return f


if __name__ == "__main__":
    main()
