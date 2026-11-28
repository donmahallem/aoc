import typing
from collections import defaultdict

def convertKey(key: str) -> int:
    if key == 'start':
        return 0
    elif key == 'end':
        return 1

    result = 0
    for i in key:
        result <<=9
        result |= ord(i)<<1
    result |= 1 if key.isupper() else 0
    return result
START = convertKey("start")
END = convertKey("end")

# Assumes square input data with equal width and height
def parse_input(input_data: typing.TextIO) -> tuple[ dict[int, list[int]]]:
    connections : dict[int, list[int]] = defaultdict(list)
    for line in input_data:
        line = line.strip()
        if not line:
            continue
        parsed = [convertKey(item.strip()) for item in line.split('-')]
        assert len(parsed) == 2, f"Unexpected line format: {line}"
        left, right = parsed

        connections[left].append(right)
        connections[right].append(left)
    return connections

        