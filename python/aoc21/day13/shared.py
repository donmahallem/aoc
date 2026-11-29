import typing


def convertKey(key: str) -> int:
    if key == "start":
        return 0
    elif key == "end":
        return 1

    result = 0
    for i in key:
        result <<= 9
        result |= ord(i) << 1
    result |= 1 if key.isupper() else 0
    return result


START = convertKey("start")
END = convertKey("end")


# Assumes square input data with equal width and height
def parse_input(
    input_data: typing.TextIO,
) -> tuple[list[complex], list[tuple[str, int]]]:
    coords: list[complex] = []
    folds: list[tuple[str, int]] = []
    inCoords = True
    for line in input_data:
        line = line.strip()
        if inCoords and line == "":
            inCoords = False
            continue
        if not line:
            continue
        if inCoords:
            parts = line.split(",")
            assert len(parts) == 2, f"Unexpected coordinate format: {line}"
            x, y = map(int, parts)
            coords.append(complex(x, y))
            continue
        else:
            match line[11]:
                case "x":
                    axis = "x"
                case "y":
                    axis = "y"
            value = int(line[13:])
            folds.append((axis, value))

    return coords, folds


def fold(coords: list[complex], fold_instruction: tuple[str, int]) -> list[complex]:
    axis, value = fold_instruction
    if axis == "x":
        return [complex(min(c.real, 2 * value - c.real), c.imag) for c in coords]
    elif axis == "y":
        return [complex(c.real, min(c.imag, 2 * value - c.imag)) for c in coords]
    return coords
