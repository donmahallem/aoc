from collections.abc import Callable
from dataclasses import dataclass
from typing import Final

SUPPORTED_YEARS: Final[tuple[int, ...]] = (21, 22, 23, 24, 25, 26)

SUPPORTED_DAYS: Final[tuple[int, ...]] = tuple(range(1, 26))

SUPPORTED_PARTS: Final[tuple[int, ...]] = (1, 2)


@dataclass(slots=True)
class CommonArgs:
    json: bool
    verbose: bool
    output: str | None


@dataclass(slots=True)
class Solver:
    year: int
    day: int
    part: int
    func: Callable | None = None  # None when only listing, populated when executing

    def __lt__(self, other: "Solver") -> bool:
        """Enable sorting: by year, then day, then part."""
        return (self.year, self.day, self.part) < (other.year, other.day, other.part)
