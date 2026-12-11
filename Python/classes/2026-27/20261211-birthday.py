# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

from pprint import pprint
import csv

FILE_NAME = "20261211-example.csv"


def read_birthdays(filename):
    data = dict()
    try:
        with open(filename) as file:
            file.readline()
            for line in file:
                name, day, month = line.split(",")
                day = int(day)
                month = int(month)
                data[name] = (day, month)
    except OSError as problem:
        print("Yeuch: {problem}")
    return data


def read_birthdays_csv(filename):
    data = dict()
    try:
        with open(filename, newline="") as file:
            file.readline()
            reader = csv.reader(file)
            for name, day, month in reader:
                day = int(day)
                month = int(month)
                data[name] = (day, month)
    except OSError as problem:
        print("Yeuch: {problem}")
    return data


def read_birthdays_csv_dict(filename):
    data = dict()
    try:
        with open(filename, newline="") as file:
            reader = csv.DictReader(file)
            for line in reader:
                data[line["NAME"]] = (int(line["DAY"]), int(line["MONTH"]))
    except OSError as problem:
        print("Yeuch: {problem}")
    return data


def main():
    birthdays = read_birthdays_csv_dict(FILE_NAME)

    pprint(birthdays)


if __name__ == "__main__":
    main()
