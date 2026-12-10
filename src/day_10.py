import heapq
from collections import deque
from math import prod
from pathlib import Path

WALL = "#"
ROBOT = "@"
SHELTER = "S"
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
UNREACHABLE = 10**9

type Cell = tuple[int, int]
type Component = tuple[list[list[int]], list[int], int, int]


def read_input(filename: str) -> list[list[str]]:
    raw = Path(filename).read_text().strip()
    return [block.splitlines() for block in raw.split("\n\n")]


def nearest_shelter_distance(grid: list[str], start: Cell) -> int:
    queue: deque[tuple[int, int, int]] = deque([(*start, 0)])
    visited: set[Cell] = {start}
    while queue:
        row, col, steps = queue.popleft()
        if grid[row][col] == SHELTER:
            return steps
        for d_row, d_col in DIRECTIONS:
            next_cell = (row + d_row, col + d_col)
            if next_cell not in visited and grid[next_cell[0]][next_cell[1]] != WALL:
                visited.add(next_cell)
                queue.append((*next_cell, steps + 1))

    msg = f"No shelter reachable from {start}"
    raise ValueError(msg)


def region_steps(grid: list[str]) -> int:
    robots = [
        (row, col)
        for row, line in enumerate(grid)
        for col, tile in enumerate(line)
        if tile == ROBOT
    ]
    return sum(nearest_shelter_distance(grid, robot) for robot in robots)


def collect_component(grid: list[str], start: Cell) -> tuple[list[Cell], Cell]:
    queue: deque[Cell] = deque([start])
    visited: set[Cell] = {start}
    shelter: Cell | None = None
    while queue:
        row, col = queue.popleft()
        if grid[row][col] == SHELTER:
            shelter = (row, col)
        for d_row, d_col in DIRECTIONS:
            next_cell = (row + d_row, col + d_col)
            if next_cell not in visited and grid[next_cell[0]][next_cell[1]] != WALL:
                visited.add(next_cell)
                queue.append(next_cell)

    if shelter is None:
        msg = f"No shelter in component of {start}"
        raise ValueError(msg)

    return sorted(visited), shelter


def distances_to(transitions: list[list[int]], target: int) -> list[int]:
    dist = [-1] * len(transitions[0])
    dist[target] = 0
    queue: deque[int] = deque([target])
    while queue:
        node = queue.popleft()
        for dir_trans in transitions:
            neighbor = dir_trans[node]
            if dist[neighbor] == -1:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)

    return dist


def build_component(grid: list[str], start: Cell) -> Component:
    cells, shelter = collect_component(grid, start)
    index_of = {cell: idx for idx, cell in enumerate(cells)}
    transitions = [
        [
            index_of.get((row + d_row, col + d_col), idx)
            for idx, (row, col) in enumerate(cells)
        ]
        for d_row, d_col in DIRECTIONS
    ]
    shelter_idx = index_of[shelter]
    distances = distances_to(transitions, shelter_idx)
    return transitions, distances, index_of[start], shelter_idx


def broadcast_steps(grid: list[str]) -> int:
    robots = [
        (row, col)
        for row, line in enumerate(grid)
        for col, tile in enumerate(line)
        if tile == ROBOT
    ]
    components = [build_component(grid, robot) for robot in robots]
    transitions = [comp[0] for comp in components]
    distances = [comp[1] for comp in components]
    start = tuple(comp[2] for comp in components)
    goal = tuple(comp[3] for comp in components)
    initial_h = max(dist[pos] for dist, pos in zip(distances, start, strict=True))
    heap: list[tuple[int, int, tuple[int, ...]]] = [(initial_h, 0, start)]
    best_g: dict[tuple[int, ...], int] = {start: 0}

    while heap:
        _, steps, state = heapq.heappop(heap)
        if state == goal:
            return steps
        if steps > best_g[state]:
            continue
        next_steps = steps + 1
        for direction in range(len(DIRECTIONS)):
            next_state = tuple(
                trans[direction][pos]
                for trans, pos in zip(transitions, state, strict=True)
            )
            if next_steps < best_g.get(next_state, UNREACHABLE):
                best_g[next_state] = next_steps
                estimate = max(
                    dist[pos] for dist, pos in zip(distances, next_state, strict=True)
                )
                heapq.heappush(heap, (next_steps + estimate, next_steps, next_state))

    msg = "No broadcast sequence found"
    raise ValueError(msg)


def solve_first(file_name: str) -> int:
    return prod(region_steps(region) for region in read_input(file_name))


def solve_second(file_name: str) -> int:
    return prod(broadcast_steps(region) for region in read_input(file_name))
