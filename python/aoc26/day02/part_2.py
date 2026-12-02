import sys
import typing


def Part2(input: typing.TextIO) -> int:
    line = input.read().strip()
    total = len(line) * 6
    # offsets for each potential "jump" from one color to the next
    # jump from r to v is 5 as there are 6 positions and v is the 6th
    if "o" in line:
        return total - 5
    if "y" in line:
        return total - 4
    if "g" in line:
        return total - 3
    if "b" in line:
        return total - 2
    if "v" in line:
        return total - 1
    return total


if __name__ == "__main__":
    Part2(sys.stdin)
