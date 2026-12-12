import heapq
from collections import deque
from pathlib import Path
lazy from collections.abc import Iterator

WALL = "#"
UNREACHABLE = 10**18
EXPANSIONS = 8
DOOR_COUNT = 4
TOP, RIGHT, BOTTOM, LEFT = range(DOOR_COUNT)
DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))
type Cell = tuple[int, int]
type Graph = list[list[tuple[int, int]]]
# A room comes as its recursive template (a grid of room names) and its mundane
# drawing (a grid of walls and floors).
type Room = tuple[list[str], list[str]]
# Distance from one door of a block to another, keyed by the two doors in
# TOP/RIGHT/BOTTOM/LEFT order.
type Doors = dict[tuple[int, int], int]


def read_block(lines: list[str], index: int) -> tuple[list[str], int]:
    while index < len(lines) and not lines[index].strip():
        index += 1
    block: list[str] = []
    while index < len(lines) and lines[index].strip():
        block.append(lines[index].strip())
        index += 1

    return block, index


def read_input(filename: str) -> dict[str, Room]:
    rooms: dict[str, Room] = {}
    lines = Path(filename).read_text().splitlines()
    index = 0

    while index < len(lines):
        line = lines[index]
        if not line.startswith('Room "'):
            index += 1
            continue
        name = line.split('"')[1]
        template, index = read_block(lines, index + 1)
        mundane, index = read_block(lines, index)
        rooms[name] = (template, mundane)

    return rooms


def door_cells(size: int) -> list[Cell]:
    # Every drawing has its four doorways in the middle of a side, so blocks of
    # any size meet exactly at their doors.
    middle = size // 2
    last = size - 1

    return [(0, middle), (middle, last), (last, middle), (middle, 0)]


def open_neighbours(grid: list[str], cell: Cell) -> Iterator[Cell]:
    row, col = cell
    height, width = len(grid), len(grid[0])

    for d_row, d_col in DIRECTIONS:
        next_row, next_col = row + d_row, col + d_col
        inside = 0 <= next_row < height and 0 <= next_col < width
        if inside and grid[next_row][next_col] != WALL:
            yield next_row, next_col


def flood(grid: list[str], starts: list[Cell]) -> dict[Cell, int]:
    distance = dict.fromkeys(starts, 0)
    queue: deque[Cell] = deque(starts)

    while queue:
        cell = queue.popleft()
        for neighbour in open_neighbours(grid, cell):
            if neighbour not in distance:
                distance[neighbour] = distance[cell] + 1
                queue.append(neighbour)

    return distance


def mundane_doors(drawing: list[str]) -> Doors:
    doors = door_cells(len(drawing))
    matrix: Doors = {}

    for start, cell in enumerate(doors):
        distance = flood(drawing, [cell])
        for target, other in enumerate(doors):
            matrix[start, target] = distance.get(other, UNREACHABLE)

    return matrix


def node(size: int, row: int, col: int, door: int) -> int:
    return ((row * size) + col) * DOOR_COUNT + door


def link(graph: Graph, first: int, second: int, weight: int) -> None:
    graph[first].append((second, weight))
    graph[second].append((first, weight))


def link_doors(graph: Graph, base: int, matrix: Doors) -> None:
    for (first, second), cost in matrix.items():
        if first != second and cost < UNREACHABLE:
            link(graph, base + first, base + second, cost)


def link_neighbour_cells(graph: Graph, size: int, cell: Cell, base: int) -> None:
    row, col = cell
    if col + 1 < size:
        link(graph, base + RIGHT, base + DOOR_COUNT + LEFT, 1)
    if row + 1 < size:
        link(graph, base + BOTTOM, base + (size * DOOR_COUNT) + TOP, 1)


def build_graph(template: list[str], doors: dict[str, Doors]) -> Graph:
    # One node per door of every cell. Inside a cell the doors are joined by the
    # previous level's distances; between cells the two facing doors are one step
    # apart.
    size = len(template)
    graph: Graph = [[] for _ in range(size * size * DOOR_COUNT)]

    for row in range(size):
        for col in range(size):
            base = node(size, row, col, 0)
            link_doors(graph, base, doors[template[row][col]])
            link_neighbour_cells(graph, size, (row, col), base)

    return graph


def distances(graph: Graph, seeds: list[tuple[int, int]]) -> list[int]:
    best = [UNREACHABLE] * len(graph)
    heap: list[tuple[int, int]] = []

    for start, cost in seeds:
        if cost < best[start]:
            best[start] = cost
            heapq.heappush(heap, (cost, start))

    while heap:
        cost, here = heapq.heappop(heap)
        if cost > best[here]:
            continue
        for there, weight in graph[here]:
            if cost + weight < best[there]:
                best[there] = cost + weight
                heapq.heappush(heap, (cost + weight, there))

    return best


def edge_distance(costs: list[int], targets: list[tuple[int, int]]) -> int:
    best = UNREACHABLE

    for here, cost in targets:
        if costs[here] < UNREACHABLE and cost < UNREACHABLE:
            best = min(best, costs[here] + cost)

    return best


def edge_seeds(
    template: list[str], column: int, edge: dict[str, list[int]]
) -> list[tuple[int, int]]:
    size = len(template)

    return [
        (node(size, row, column, door), edge[template[row][column]][door])
        for row in range(size)
        for door in range(DOOR_COUNT)
    ]


def door_matrix(runs: list[list[int]], corners: list[int]) -> Doors:
    matrix: Doors = {}

    for first, run in enumerate(runs):
        for second, corner in enumerate(corners):
            matrix[first, second] = run[corner]

    return matrix


def expand(
    template: list[str],
    doors: dict[str, Doors],
    left_edge: dict[str, list[int]],
    right_edge: dict[str, list[int]],
) -> tuple[Doors, list[int], list[int]]:
    # One expansion deeper: the block is the template with every name replaced by
    # the previous level's block, so its four doors are doors of the middle cells.
    size = len(template)
    last = size - 1
    middle = size // 2
    graph = build_graph(template, doors)
    corners = [
        node(size, 0, middle, TOP),
        node(size, middle, last, RIGHT),
        node(size, last, middle, BOTTOM),
        node(size, middle, 0, LEFT),
    ]
    runs = [distances(graph, [(corner, 0)]) for corner in corners]
    entries = edge_seeds(template, 0, left_edge)
    exits = edge_seeds(template, last, right_edge)

    return (
        door_matrix(runs, corners),
        [edge_distance(run, entries) for run in runs],
        [edge_distance(run, exits) for run in runs],
    )


def whole_map_distance(
    template: list[str],
    doors: dict[str, Doors],
    left_edge: dict[str, list[int]],
    right_edge: dict[str, list[int]],
) -> int:
    # The finished map's left column is the left edges of the cells down the
    # template's left side, and its right column the right edges down the right
    # side, so the walk is a shortest path across the template between them.
    size = len(template)
    graph = build_graph(template, doors)
    seeds = edge_seeds(template, 0, left_edge)
    exits = edge_seeds(template, size - 1, right_edge)

    return edge_distance(distances(graph, seeds), exits)


def solve_first(file_name: str) -> int:
    rooms = read_input(file_name)
    doors = {name: mundane_doors(mundane) for name, (_, mundane) in rooms.items()}
    left_edge = {
        name: [doors[name][LEFT, door] for door in range(DOOR_COUNT)] for name in rooms
    }
    right_edge = {
        name: [doors[name][door, RIGHT] for door in range(DOOR_COUNT)] for name in rooms
    }

    for _ in range(EXPANSIONS):
        grown: dict[str, Doors] = {}
        grown_left: dict[str, list[int]] = {}
        grown_right: dict[str, list[int]] = {}
        for name, (template, _) in rooms.items():
            matrix, left, right = expand(template, doors, left_edge, right_edge)
            grown[name] = matrix
            grown_left[name] = left
            grown_right[name] = right
        doors, left_edge, right_edge = grown, grown_left, grown_right

    return whole_map_distance(rooms["T"][0], doors, left_edge, right_edge)
