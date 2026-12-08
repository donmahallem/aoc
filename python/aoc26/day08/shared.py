import math
import typing
from dataclasses import dataclass


@dataclass(slots=True)
class InputData:
    seed: str
    offset: int
    length: int


def parse_input(input: typing.TextIO) -> InputData:
    seed = None
    offset = None
    length = None
    for line in input:
        if line.startswith("Seed:"):
            seed = line.split(":", 1)[1].strip()
        elif line.startswith("Password start:"):
            offset = int(line.split(":", 1)[1].strip())
        elif line.startswith("Password length:"):
            length = int(line.split(":", 1)[1].strip())
    if seed is None or offset is None or length is None:
        raise ValueError("Missing required input data")
    return InputData(seed=seed, offset=offset, length=length)


def resolve(data: InputData) -> str:
    resolved = ""
    for i in range(data.offset - 1, data.offset - 1 + data.length):
        resolved_index = resolve_index(i, len(data.seed))
        resolved += data.seed[resolved_index]
    return resolved


def gauss(base_len: int, offset: int, length: int) -> tuple[int, int]:
    a = math.ceil((-1 + math.sqrt(1 + 8 * (offset + length - base_len))) / 2)
    return a, (a * (a + 1)) // 2


# reverse index lookup
# reverse gauss to find original index
def resolve_index(index_at: int, seed_len: int) -> int:
    while index_at >= seed_len:
        offset = index_at - seed_len + 1
        k = math.floor(math.sqrt(8 * offset))
        while k * (k + 1) // 2 < offset:
            k += 1
        while (k - 1) * k // 2 >= offset:
            k -= 1

        dest_start = seed_len + (k - 1) * k // 2
        pos = index_at - dest_start
        index_at = (2 * k - 2) - pos
    return index_at
