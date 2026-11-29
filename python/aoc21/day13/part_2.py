import sys
import typing

from .shared import fold, parse_input


def stringify_coords(coords: list[complex]) -> str:
    max_x = int(max(coord.real for coord in coords))
    max_y = int(max(coord.imag for coord in coords))
    result = ""
    for y in range(max_y + 1):
        if y > 0:
            result += "\n"
        for x in range(max_x + 1):
            if complex(x, y) in coords:
                result += "#"
            else:
                result += "."
    return result


def Part2(input_data: typing.TextIO) -> str:
    coords, folds = parse_input(input_data)
    for f in folds:
        coords = fold(coords, f)
    return stringify_coords(coords)


if __name__ == "__main__":
    print(Part2(sys.stdin))
