import typing
from collections import Counter


def parse_input(input: typing.TextIO) -> dict[int, int]:
    return Counter(input.read().split())
