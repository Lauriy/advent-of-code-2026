from pathlib import Path

ITEM_NUMBER = 2026
# add, value, operator, limit. A line either adds value or computes value - acc,
# and runs only when the accumulator compares that way with the limit; with no
# condition, the operator and limit are both None.
type Instruction = tuple[bool, int, str | None, int | None]
# A run of allowed values, both ends included.
type Interval = tuple[int, int]


def parse(line: str) -> Instruction:
    body, _, condition = line.partition(" if acc ")
    operator = None
    limit = None
    if condition:
        operator, _, number = condition.partition(" ")
        limit = int(number)

    left, _, right = body.partition(" = ")
    if left != "acc":
        msg = f"Not an instruction: {line}"
        raise ValueError(msg)
    if right.startswith("acc + "):
        return True, int(right.removeprefix("acc + ")), operator, limit
    if right.endswith(" - acc"):
        return False, int(right.removesuffix(" - acc")), operator, limit

    msg = f"Not an instruction: {line}"
    raise ValueError(msg)


def read_input(filename: str) -> list[Instruction]:
    return [parse(line) for line in Path(filename).read_text().strip().splitlines()]


def instruction_runs(acc: int, operator: str | None, limit: int | None) -> bool:
    if operator is None or limit is None:
        return True

    return acc < limit if operator == "<" else acc > limit


def step(acc: int, instruction: Instruction) -> int:
    adds, value, operator, limit = instruction
    if not instruction_runs(acc, operator, limit):
        return acc

    return acc + value if adds else value - acc


def run(program: list[Instruction], start: int) -> int:
    # Run the lines once, top to bottom. A condition looks at the accumulator as
    # it happens to stand at that moment, so there is only ever one path.
    acc = start

    for instruction in program:
        acc = step(acc, instruction)

    return acc


def clip(
    intervals: list[Interval], low: int | None, high: int | None
) -> list[Interval]:
    clipped: list[Interval] = []

    # Keep only the part of each range that lies between low and high.
    for begin, end in intervals:
        inside = (
            begin if low is None else max(begin, low),
            end if high is None else min(end, high),
        )
        if inside[0] <= inside[1]:
            clipped.append(inside)

    return clipped


def merge(intervals: list[Interval]) -> list[Interval]:
    merged: list[Interval] = []

    # Join ranges that touch or overlap, so the list stays as short as possible.
    for begin, end in sorted(intervals):
        if merged and begin <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((begin, end))

    return merged


def shift(intervals: list[Interval], delta: int) -> list[Interval]:
    # Move every range along by delta.
    return [(begin + delta, end + delta) for begin, end in intervals]


def reflect(intervals: list[Interval], base: int) -> list[Interval]:
    # Flip every range around base, so each value x becomes base - x.
    return [(base - end, base - begin) for begin, end in reversed(intervals)]


def preimage(intervals: list[Interval], instruction: Instruction) -> list[Interval]:
    # Work out which values just before this line could end up as one of the
    # values we are watching for just after it. Try both stories: if the line
    # ran, undo its arithmetic; if it was skipped, the value came through
    # untouched. Then drop whatever the line's own condition rules out.
    adds, value, operator, limit = instruction
    if operator is None or limit is None:
        return shift(intervals, -value) if adds else reflect(intervals, value)

    if adds:
        if operator == "<":
            fired = clip(intervals, None, limit + value - 1)
            idle = clip(intervals, limit, None)
        else:
            fired = clip(intervals, limit + value + 1, None)
            idle = clip(intervals, None, limit)

        return merge(shift(fired, -value) + idle)

    if operator == "<":
        fired = clip(intervals, value - limit + 1, None)
        idle = clip(intervals, limit, None)
    else:
        fired = clip(intervals, None, value - limit - 1)
        idle = clip(intervals, None, limit)

    return merge(reflect(fired, value) + idle)


def solve_first(file_name: str) -> int:
    return run(read_input(file_name), ITEM_NUMBER)


def solve_second(file_name: str) -> int:
    # Start from the item number and walk the program backwards, keeping every
    # location ID that still reaches it. Those pile up into ranges rather than
    # single numbers, so the answer is how many integers the ranges hold between
    # them; no location ID is ever tried on its own.
    intervals: list[Interval] = [(ITEM_NUMBER, ITEM_NUMBER)]

    for instruction in reversed(read_input(file_name)):
        intervals = preimage(intervals, instruction)

    return sum(end - begin + 1 for begin, end in intervals)
