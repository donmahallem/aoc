import sys
import typing

from .shared import END, START, parse_input


def Part2(input_data: typing.TextIO) -> int:
    numbers = parse_input(input_data)
    end_count = 0
    # Each stack entry is [node, next_neighbor_index]
    stack = [[START, 0]]
    current_path = [START]

    visited_small_cave_twice = False
    while stack:
        node, idx = stack[-1]
        if node == END:
            end_count += 1
            stack.pop()
            current_path.pop()
            continue

        neighbors = numbers[node]
        advanced = False
        while idx < len(neighbors):
            neighbor = neighbors[idx]
            idx += 1
            if (neighbor & 1) == 1 or neighbor not in current_path:
                stack[-1][1] = idx
                stack.append([neighbor, 0])
                current_path.append(neighbor)
                advanced = True
                break
            elif neighbor != START and not visited_small_cave_twice:
                stack[-1][1] = idx
                stack.append([neighbor, 0])
                current_path.append(neighbor)
                visited_small_cave_twice = True
                advanced = True
                break

        if not advanced:
            if current_path[-1] & 1 == 0 and current_path.count(current_path[-1]) == 2:
                visited_small_cave_twice = False
            stack.pop()
            current_path.pop()

    return end_count


if __name__ == "__main__":
    print(Part2(sys.stdin))
