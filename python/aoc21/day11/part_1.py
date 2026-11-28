import sys
import typing

from .shared import flash, parse_input


def Part1(input_data: typing.TextIO) -> int:
    count = 0
    numbers, adjacency_map = parse_input(input_data)

    for _ in range(100):
        flashes = flash(numbers, adjacency_map)
        count += flashes

    return count


if __name__ == "__main__":
    print(Part1(sys.stdin))
