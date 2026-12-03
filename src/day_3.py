from itertools import combinations
from pathlib import Path

TREE = "#"


def read_input(filename: str) -> dict[int, list[int]]:
    trees_by_row: dict[int, list[int]] = {}
    with Path(filename).open() as f:
        for row, line in enumerate(f):
            columns = [column for column, tile in enumerate(line) if tile == TREE]
            if columns:
                trees_by_row[row] = columns

    return trees_by_row


def solve_first(file_name: str) -> int:
    trees_by_row = read_input(file_name)
    trees = {
        (row, column) for row, columns in trees_by_row.items() for column in columns
    }
    square_count = 0

    # Every square has exactly one top edge: two trees in the same row. Its width
    # fixes where the bottom corners must be, so only trees are ever visited and
    # empty ground costs nothing.
    for row, columns in trees_by_row.items():
        for left, right in combinations(columns, 2):
            bottom = row + right - left
            if (bottom, left) in trees and (bottom, right) in trees:
                square_count += 1

    return square_count


def solve_second(file_name: str) -> int:
    trees_by_row = read_input(file_name)
    trees = {
        (row, column) for row, columns in trees_by_row.items() for column in columns
    }
    square_count = 0

    # Walking around a square, each of its four sides points a quarter turn from
    # the last, so exactly one side points right and not up. Taking every such
    # pair of trees as that side and turning a quarter turn finds the other two
    # corners, counting each square once.
    for row, column in trees:
        for other_row, other_columns in trees_by_row.items():
            if other_row < row:
                continue
            down = other_row - row
            for other_column in other_columns:
                across = other_column - column
                if (
                    across > 0
                    and (row + across, column - down) in trees
                    and (other_row + across, other_column - down) in trees
                ):
                    square_count += 1

    return square_count
