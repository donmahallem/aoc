import sys
import typing

from .shared import act, parse_input


def Part2(input: typing.TextIO) -> int:
    data = parse_input(input)
    seen = {0}
    pending = [0]

    while pending:
        current = pending.pop()
        for action, values in data:
            result = act(current, action, values)

            if result <= 9999 and result not in seen:
                seen.add(result)
                pending.append(result)

    return sum(seen)


if __name__ == "__main__":
    print(Part2(sys.stdin))
