import sys
import typing

from .shared import parse_input, resolve


def Part1(input: typing.TextIO) -> str:
    data = parse_input(input)
    return resolve(data)


if __name__ == "__main__":
    print(Part1(sys.stdin))
