import sys
import typing

from .shared import parse_input


def Part1(input: typing.TextIO) -> int:
    data = parse_input(input)
    assert len(data) >= 3, "Input must contain at least three numbers"
    sorted_keys = sorted(data, key=data.__getitem__, reverse=True)
    return int(sorted_keys[0]) * int(sorted_keys[1]) * int(sorted_keys[2])


if __name__ == "__main__":
    Part1(sys.stdin)
