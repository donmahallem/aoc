import sys
import typing

from .shared import flash, parse_input


def Part2(input_data: typing.TextIO) -> int:
    numbers, adjacency_map = parse_input(input_data)
    expected_flashes = len(numbers)

    for i in range(1, 10000):
        flashes = flash(numbers, adjacency_map)
        if flashes == expected_flashes:
            return i
    raise ValueError("No step found where all octopuses flash simultaneously")


if __name__ == "__main__":
    print(Part2(sys.stdin))
