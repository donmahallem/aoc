import sys
import typing

from .shared import parse_input, resolve


def Part2(input: typing.TextIO) -> str:
    data = parse_input(input)
    data.offset += 100000000000000
    return resolve(data)


if __name__ == "__main__":
    print(Part2(sys.stdin))
