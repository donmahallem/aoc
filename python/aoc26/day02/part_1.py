import itertools
import sys
import typing

_OFFSET_TABLE = bytes.maketrans(b"roygbv", bytes([0, 1, 2, 3, 4, 5]))


def Part1(input: typing.TextIO) -> int:
    offsets = b"\x00" + input.read().strip().encode("ascii").translate(_OFFSET_TABLE)
    return sum([l >= r for l, r in itertools.pairwise(offsets)]) * 6 + offsets[-1]


if __name__ == "__main__":
    Part1(sys.stdin)
