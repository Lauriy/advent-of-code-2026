import re
from fractions import Fraction
from pathlib import Path

SHOVEL = "SHOVEL"
BARREL = "X"

type Point = tuple[Fraction, Fraction]
# A location, what it is measured from, and the offset to add.
type Instruction = tuple[str, tuple[str, ...], tuple[int, int]]
# A location written as a point plus multiples of locations not yet pinned down.
type Expression = tuple[dict[str, Fraction], Point]

FIXED = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
OFFSET = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def read_input(filename: str) -> list[Instruction]:
    instructions: list[Instruction] = []
    with Path(filename).open() as f:
        for line in f:
            if match := FIXED.fullmatch(line.strip()):
                name, x, y = match.groups()
                instructions.append((name, (), (int(x), int(y))))
            elif match := OFFSET.fullmatch(line.strip()):
                name, x, y, other = match.groups()
                instructions.append((name, (other,), (int(x), int(y))))
            elif match := BETWEEN.fullmatch(line.strip()):
                name, first, second = match.groups()
                instructions.append((name, (first, second), (0, 0)))

    return instructions


def substitute(
    expression: Expression, name: str, replacement: Expression
) -> Expression:
    multiples, (x, y) = expression
    multiples = dict(multiples)
    factor = multiples.pop(name)
    replacement_multiples, (replacement_x, replacement_y) = replacement
    for other, multiple in replacement_multiples.items():
        multiples[other] = multiples.get(other, Fraction(0)) + factor * multiple
    multiples = {other: multiple for other, multiple in multiples.items() if multiple}

    return multiples, (x + factor * replacement_x, y + factor * replacement_y)


def locate_all(instructions: list[Instruction]) -> dict[str, Point]:
    # Every instruction is an equation: the location, minus the average of what
    # it is measured from, equals the offset. Following instructions one at a
    # time only works when some chain leads back to fixed positions; solving
    # them together also finds locations pinned down by several instructions
    # at once. This is Gaussian elimination, with x and y carried side by side.
    solved: dict[str, Expression] = {}

    for name, sources, (x, y) in instructions:
        # Written as: zero equals this expression.
        equation: Expression = ({name: Fraction(1)}, (Fraction(-x), Fraction(-y)))
        for source in sources:
            multiples = equation[0]
            multiples[source] = multiples.get(source, Fraction(0)) - Fraction(
                1, len(sources)
            )
        for known in [known for known in equation[0] if known in solved]:
            equation = substitute(equation, known, solved[known])
        multiples, (rest_x, rest_y) = equation
        multiples = {
            other: multiple for other, multiple in multiples.items() if multiple
        }
        if not multiples:
            # The instruction says nothing new.
            continue

        # Solve the equation for one of its locations, then use that everywhere.
        pivot, factor = multiples.popitem()
        expression: Expression = (
            {other: -multiple / factor for other, multiple in multiples.items()},
            (-rest_x / factor, -rest_y / factor),
        )
        for other, other_expression in solved.items():
            if pivot in other_expression[0]:
                solved[other] = substitute(other_expression, pivot, expression)
        solved[pivot] = expression

    return {name: point for name, (multiples, point) in solved.items() if not multiples}


def coordinates_of(file_name: str, location: str) -> str:
    x, y = locate_all(read_input(file_name))[location]

    return f"{x},{y}"


def solve_first(file_name: str) -> str:
    return coordinates_of(file_name, SHOVEL)


def solve_second(file_name: str) -> str:
    return coordinates_of(file_name, BARREL)
