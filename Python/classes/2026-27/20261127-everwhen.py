# Author: Giovanni Squillero <giovanni.squillero@polito.it>
# Copyright © 2026 Giovanni Squillero / Politecnico di Torino
# https://github.com/squillero/computer-sciences
# Free under certain conditions; see LICENSE for details.

import time
from pprint import pprint

FILENAME_TIMEZONE = "20261127-timezones.lst"
FILENAME_EVENTS = "20261127-events.lst"


def parse_t3_file(filename):
    content = list()
    try:
        with open(filename) as file:
            for line in file:
                t1, t2, t3 = line.split(maxsplit=2)
                content.append((t1, t2, t3.rstrip()[1:-1]))
    except OSError as problem:
        print(f"Yeuch: {problem}")
    return content


def read_events(filename):
    events = list()
    for line in parse_t3_file(filename):
        h, m = line[0].split(":")
        time = int(h) * 60 + int(m)
        events.append([time, line[1], line[2]])
    return events


def read_timezone(filename):
    timezones = dict()
    for line in parse_t3_file(filename):
        name = line[0][:-1]
        s = line[1][3:4]
        o = line[1][4:].split(":") + ["0"]
        offset = int(o[0]) * 60 + int(o[1])
        if s == "-":
            offset = -offset
        timezones[name] = offset
    return timezones


def main():
    timezones = read_timezone(FILENAME_TIMEZONE)
    events = read_events(FILENAME_EVENTS)

    for i in range(len(events)):
        events[i][0] += timezones[events[i][1]]
        events[i][1] = "UTC"

    with open("out.txt", "w") as file:
        for t, _, e in sorted(events):
            day = "today"
            if t > 24 * 60:
                day = "tomorrow"
                t -= 24 * 60
            elif t < 0:
                day = "yesterday"
                t += 24 * 60

            h = t // 60
            m = t % 60
            # print(f'{day} {h:02d}:{m:02d} "{e}"')
            file.write(f'{day} {h:02d}:{m:02d} "{e}"\n')


if __name__ == "__main__":
    main()
