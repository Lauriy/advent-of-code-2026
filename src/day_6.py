from collections import defaultdict
from collections import deque
from itertools import product
from pathlib import Path
from types import MappingProxyType
lazy from collections.abc import Mapping

CORNER_WIRE_COUNT = 2
TARGET_LIGHT = 2026

type Point = tuple[int, int]
type Orientation = tuple[bool, int, int]

ANCHORS: Mapping[int, Point] = MappingProxyType({1: (47, 30), 2: (29, 59), 3: (56, 35)})


def read_input(filename: str) -> dict[int, set[int]]:
    wires: dict[int, set[int]] = defaultdict(set)
    with Path(filename).open() as f:
        for line in f:
            if not line.strip():
                continue
            light, others = line.strip().split("-")
            for other in others.split(","):
                wires[int(light)].add(int(other))
                wires[int(other)].add(int(light))

    return wires


def distances_from(wires: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for other in wires[light]:
            if other not in distances:
                distances[other] = distances[light] + 1
                queue.append(other)

    return distances


def find_corners(wires: dict[int, set[int]]) -> list[int]:
    # Only the four corners of a grid have exactly two wires.
    return [
        light for light, others in wires.items() if len(others) == CORNER_WIRE_COUNT
    ]


def solve_first(file_name: str) -> int:
    wires = read_input(file_name)
    # The middle is the one light that is equally far from all four corners.
    corner_distances = [distances_from(wires, corner) for corner in find_corners(wires)]

    return next(
        light
        for light in wires
        if len({distances[light] for distances in corner_distances}) == 1
    )


def untangle(wires: dict[int, set[int]]) -> dict[int, Point]:
    # Take two corners on the same side of the grid. A light's distance from one
    # is row + column, and from the other row + (side - column), so the two
    # distances together pin down its row and column.
    first = find_corners(wires)[0]
    from_first = distances_from(wires, first)
    side = max(from_first.values()) // 2
    second = next(
        corner for corner in find_corners(wires) if from_first[corner] == side
    )
    from_second = distances_from(wires, second)

    return {
        light: (
            (from_first[light] + from_second[light] - side) // 2,
            (from_first[light] - from_second[light] + side) // 2,
        )
        for light in wires
    }


def lay_down(
    position: Point, pinned_position: Point, pin: Point, orientation: Orientation
) -> Point:
    # Where a grid position lands once the grid is turned to the given
    # orientation and slid so that pinned_position sits on pin.
    swap, row_sign, column_sign = orientation
    down = (position[0] - pinned_position[0]) * row_sign
    across = (position[1] - pinned_position[1]) * column_sign
    if swap:
        down, across = across, down

    return pin[0] + down, pin[1] + across


def solve_second(
    file_name: str, anchors: Mapping[int, Point] = ANCHORS, target: int = TARGET_LIGHT
) -> str:
    grid = untangle(read_input(file_name))
    pinned_light = min(anchors)
    pinned_position = grid[pinned_light]
    pin = anchors[pinned_light]

    # A grid can be laid down eight ways: either axis can run along x, and each
    # axis can point either way. Only one puts every anchor where it belongs.
    orientation = next(
        candidate
        for candidate in product((False, True), (1, -1), (1, -1))
        if all(
            lay_down(grid[light], pinned_position, pin, candidate) == point
            for light, point in anchors.items()
        )
    )
    x, y = lay_down(grid[target], pinned_position, pin, orientation)

    return f"{x},{y}"
