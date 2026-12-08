from math import isqrt
from pathlib import Path

START_SHIFT = 100_000_000_000_000


def read_input(filename: str) -> tuple[str, int, int]:
    seed, start, length = (
        line.split(": ")[1] for line in Path(filename).read_text().splitlines()
    )

    return seed, int(start), int(length)


def letter_at(seed: str, index: int) -> str:
    # Steps 1 to N add 1 + 2 + ... + N letters, so the step that wrote a given
    # letter follows from the triangular numbers, and that letter is a copy of
    # an earlier one. Following the copies back always ends inside the seed,
    # without ever building the string.
    while index >= len(seed):
        added_before = index - len(seed)
        step = (1 + isqrt(8 * added_before + 1)) // 2
        offset = added_before - step * (step - 1) // 2
        # Step N copies the N letters from the Nth onwards, last one first.
        index = 2 * (step - 1) - offset

    return seed[index]


def read_password(file_name: str, start_shift: int = 0) -> str:
    seed, start, length = read_input(file_name)
    first = start + start_shift - 1

    return "".join(letter_at(seed, first + offset) for offset in range(length))


def solve_first(file_name: str) -> str:
    return read_password(file_name)


def solve_second(file_name: str) -> str:
    return read_password(file_name, START_SHIFT)
