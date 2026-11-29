import sys
import typing

from .shared import fold, parse_input


def Part1(input_data: typing.TextIO) -> int:
    coords, folds = parse_input(input_data)
    coords = fold(coords, folds[0])
    return len(set(coords))


if __name__ == "__main__":
    print(Part1(sys.stdin))
