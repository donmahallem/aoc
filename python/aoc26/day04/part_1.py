import sys
import typing

from .shared import parse_input


def Part1(input: typing.TextIO) -> int:
    data = parse_input(input)
    total = 0
    for row in data:
        for sequence_length in range(1, len(row) + 1):
            current_sequence = ["?"] * sequence_length
            invalid = False
            for i, color in enumerate(row):
                if color != "?":
                    position = i % sequence_length
                    if current_sequence[position] == "?":
                        current_sequence[position] = color
                    elif current_sequence[position] != color:
                        invalid = True
                        break
            if not invalid:
                total += sequence_length
                break
    return total


if __name__ == "__main__":
    print(Part1(sys.stdin))
