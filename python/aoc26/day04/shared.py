import typing


def parse_input(input: typing.TextIO) -> list[str]:
    return [a.strip() for a in input.read().splitlines()]
