import re
from pathlib import Path
lazy from collections.abc import Callable

MAX_PRESSES = 3
MAX_DISPLAYED = 9999
START_VALUE = 0

type Button = Callable[[int], int]


def parse_button(label: str) -> Button:
    if label == "oct":
        return lambda value: int(f"{value:o}")
    if label == "bksp":
        return lambda value: value // 10
    if label.startswith("*"):
        return lambda value: value * int(label[1:])
    if label.startswith("/"):
        return lambda value: value // int(label[1:])
    if "->" in label:
        old, new = label.split("->")
        return lambda value: int(str(value).replace(old, new))

    # Appending to a displayed 0 leaves a leading zero, which int() drops.
    return lambda value: int(f"{value}{label}")


def read_input(filename: str) -> list[Button]:
    labels = re.findall(r"\[(.*?)\]", Path(filename).read_text())

    return [parse_button(label) for label in labels]


def reachable_values(
    buttons: list[Button],
    max_presses: int | None = None,
    max_value: int | None = None,
) -> set[int]:
    reached = {START_VALUE}
    frontier = {START_VALUE}
    presses = 0

    # Only the displayed value matters, not how it was reached, so each round
    # presses every button on just the values that are new. Once a round finds
    # nothing new, no further presses can either.
    while frontier and presses != max_presses:
        frontier = {button(value) for value in frontier for button in buttons}
        # A press that would overflow the screen does nothing, which leaves a
        # value that is already known, so dropping the result is equivalent.
        if max_value is not None:
            frontier = {value for value in frontier if value <= max_value}
        frontier -= reached
        reached |= frontier
        presses += 1

    return reached


def solve_first(file_name: str) -> int:
    return sum(reachable_values(read_input(file_name), max_presses=MAX_PRESSES))


def solve_second(file_name: str) -> int:
    return sum(reachable_values(read_input(file_name), max_value=MAX_DISPLAYED))
