import typing
from dataclasses import dataclass


@dataclass(slots=True, eq=False, frozen=True)
class A:
    left: int
    right: int
    top: int
    bottom: int


offsets = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]


# Assumes square input data with equal width and height
def parse_input(input_data: typing.TextIO) -> tuple[list[int], dict[int, list[int]]]:
    numbers: list[int] = []
    expected_line_length = None
    adjacency_map: dict[int, list[int]] = {}
    height = 0
    for line in input_data:
        line = line.strip()
        if expected_line_length is None:
            expected_line_length = len(line)
        elif len(line) != expected_line_length:
            raise ValueError(
                f"Unexpected line length: {len(line)} (expected {expected_line_length})"
            )
        elif height >= expected_line_length:
            raise ValueError(
                f"Unexpected number of lines: {height + 1} (expected {expected_line_length})"
            )
        numbers.extend([int(char) for char in line])
        assert offsets and len(offsets) == 8
        for x in range(len(line)):
            index = height * expected_line_length + x
            neighbors = []
            for offset in offsets:
                target_x = x + offset[0]
                target_y = height + offset[1]

                if not (
                    0 <= target_x < expected_line_length
                    and 0 <= target_y < expected_line_length
                ):
                    continue
                neighbors.append(target_y * expected_line_length + target_x)
            adjacency_map[index] = neighbors

        height += 1

    return numbers, adjacency_map


def flash(octopus: list[int], adjacency_map) -> int:
    done = set()
    todo = []

    # bump energy levels and collect initial flashes
    for pos in range(len(octopus)):
        octopus[pos] += 1

        if octopus[pos] > 9:
            todo.append(pos)

    while todo:
        current = todo.pop()
        if current in done:
            continue
        done.add(current)

        for neighbor in adjacency_map[current]:
            octopus[neighbor] += 1
            if octopus[neighbor] > 9 and neighbor not in done:
                todo.append(neighbor)

    for pos in done:
        octopus[pos] = 0

    return len(done)
