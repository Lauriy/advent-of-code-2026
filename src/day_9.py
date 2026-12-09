from collections import deque
from pathlib import Path

OBSTRUCTION = "#"
COLUMN_FACTOR = 1000
CONNECTIONS = 2
SHORTEST_LOOP = 4

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)

type Cell = tuple[int, int]
# The border between two neighbouring tiles, smaller tile first.
type Edge = tuple[Cell, Cell]

SHAPES: dict[str, frozenset[Cell]] = {
    "|": frozenset({UP, DOWN}),
    "-": frozenset({LEFT, RIGHT}),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({UP, LEFT}),
}
SHAPE_OF = {directions: shape for shape, directions in SHAPES.items()}
PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def read_input(filename: str) -> dict[Cell, str]:
    return {
        (row, column): tile
        for row, line in enumerate(Path(filename).read_text().splitlines())
        for column, tile in enumerate(line)
    }


def edges_of(cell: Cell) -> dict[Edge, Cell]:
    row, column = cell
    edges: dict[Edge, Cell] = {}
    for direction in DIRECTIONS:
        neighbour = (row + direction[0], column + direction[1])
        edges[min(cell, neighbour), max(cell, neighbour)] = direction

    return edges


def known_borders(board: dict[Cell, str]) -> dict[Edge, bool]:
    crossed: dict[Edge, bool] = {}
    for cell, tile in board.items():
        for edge, direction in edges_of(cell).items():
            neighbour = (cell[0] + direction[0], cell[1] + direction[1])
            if OBSTRUCTION in {tile, board.get(neighbour, OBSTRUCTION)}:
                crossed[edge] = False
            elif tile in SHAPES:
                crossed[edge] = direction in SHAPES[tile]

    return crossed


class Mainboard:
    # Think about the borders between tiles rather than the tiles: a trace
    # either crosses a border or it does not, and both tiles must agree. Every
    # trace crosses exactly two of its four borders, so once two are known to
    # be crossed the others are not, and once two are known not to be crossed
    # the others are. Each new fact may settle the tile on the other side.
    #
    # When the traces must form a single loop there is one more rule: a border
    # that would join the two ends of one piece of trace is not crossed, since
    # that would close a loop that misses the rest of the board. Each piece
    # remembers its far end and its length at both of its ends, so spotting
    # such a border takes no searching.
    def __init__(self, board: dict[Cell, str], *, single_loop: bool) -> None:
        self.single_loop = single_loop
        self.traces = {cell for cell, tile in board.items() if tile != OBSTRUCTION}
        self.crossed: dict[Edge, bool] = {}
        self.far_end = {cell: cell for cell in self.traces}
        self.length = dict.fromkeys(self.traces, 1)
        self.to_check: deque[Cell] = deque()
        for edge, value in known_borders(board).items():
            self.settle(edge, value=value)
        self.deduce()

    def settle(self, edge: Edge, *, value: bool) -> None:
        self.crossed[edge] = value
        self.to_check.extend(self.traces.intersection(edge))
        if value and self.single_loop:
            self.join(*edge)

    def join(self, first: Cell, second: Cell) -> None:
        first_end, second_end = self.far_end[first], self.far_end[second]
        length = self.length[first] + self.length[second]
        for end, other in ((first_end, second_end), (second_end, first_end)):
            self.far_end[end] = other
            self.length[end] = length
        closing = (min(first_end, second_end), max(first_end, second_end))
        if (
            SHORTEST_LOOP <= length < len(self.traces)
            and closing in edges_of(first_end)
            and closing not in self.crossed
        ):
            self.settle(closing, value=False)

    def deduce(self) -> None:
        while self.to_check:
            edges = edges_of(self.to_check.popleft())
            known = [self.crossed[edge] for edge in edges if edge in self.crossed]
            if known.count(True) == CONNECTIONS:
                rest_crossed = False
            elif known.count(False) == len(edges) - CONNECTIONS:
                rest_crossed = True
            else:
                continue
            for edge in edges:
                if edge not in self.crossed:
                    self.settle(edge, value=rest_crossed)

    def print_time(self) -> int:
        total = 0
        for row, column in self.traces:
            edges = edges_of((row, column))
            if all(edge in self.crossed for edge in edges):
                shape = SHAPE_OF[
                    frozenset(
                        direction
                        for edge, direction in edges.items()
                        if self.crossed[edge]
                    )
                ]
                total += PRINT_TIMES[shape] * (1 + row + COLUMN_FACTOR * column)

        return total


def solve_first(file_name: str) -> int:
    return Mainboard(read_input(file_name), single_loop=False).print_time()


def solve_second(file_name: str) -> int:
    return Mainboard(read_input(file_name), single_loop=True).print_time()
