import enum
import typing

PATTERN = r"(?P<dig>\[[0-9]\])|(?P<mul>\[\*[0-9]\])|(?P<div>\[\/[0-9]\])|(?P<shi>\[(?P<L>[0-9])\-\>(?P<R>[0-9])\])|(?P<oct>\[oct\])|(?P<bck>\[bksp\])"


class Action(enum.Enum):
    DIG = "dig"
    MUL = "mul"
    DIV = "div"
    SHI = "shi"
    OCT = "oct"
    BCK = "bck"


def parse_input(input: typing.TextIO) -> list[tuple[Action, list[int]]]:
    import re

    actions = []
    for m in re.finditer(PATTERN, input.readline()):
        if m.lastgroup is None:
            raise ValueError("Matched action has no name")
        actions.append(
            (Action(m.lastgroup), [int(n) for n in re.findall(r"\d+", m.group())])
        )
    return actions


def act(current: int, act: Action, values: list[int]) -> int:
    match act:
        case Action.DIG:
            return current * 10 + values[0]
        case Action.MUL:
            return current * values[0]
        case Action.DIV:
            return current // values[0]
        case Action.SHI:
            left, right = values
            return int(str(current).replace(str(left), str(right)))
        case Action.OCT:
            return int(oct(current)[2:])
        case Action.BCK:
            return current // 10
    raise ValueError(f"Unknown action: {act}")
