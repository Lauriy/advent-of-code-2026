from pathlib import Path
lazy from collections.abc import Iterable

COLORS = "roygbv"
START_COLOR = "r"


def read_input(filename: str) -> str:
    return Path(filename).read_text().strip()


def distance_to_next(current: str, target: str) -> int:
    # The same color is a full lap away, not zero.
    steps = (COLORS.index(target) - COLORS.index(current)) % len(COLORS)

    return steps or len(COLORS)


def total_distance(program: Iterable[str]) -> int:
    distance = 0
    current = START_COLOR

    for target in program:
        distance += distance_to_next(current, target)
        current = target

    return distance


def solve_first(file_name: str) -> int:
    return total_distance(read_input(file_name))


def solve_second(file_name: str) -> int:
    program = read_input(file_name)
    # Always taking the furthest move means repeating the current color until it
    # runs out, then stepping back to the nearest color behind it. From red that
    # is a fixed order, so the greedy rearrangement is just a sort.
    furthest_first = sorted(
        program, key=lambda color: distance_to_next(START_COLOR, color), reverse=True
    )

    return total_distance(furthest_first)
