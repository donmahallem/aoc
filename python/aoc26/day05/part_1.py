import itertools
import sys
import typing

from .shared import act, parse_input


def Part1(input: typing.TextIO) -> int:
    data = parse_input(input)
    total = {0}
    for row in itertools.product(data, repeat=3):
        current = 0
        for action, values in row:
            current = act(current, action, values)
        total.add(current)
    return sum(total)


if __name__ == "__main__":
    print(Part1(sys.stdin))
