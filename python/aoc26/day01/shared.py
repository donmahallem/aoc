import typing
from collections import Counter


def parse_input(input: typing.TextIO) -> Counter[str]:
    return Counter(input.read().split())
