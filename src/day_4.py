from pathlib import Path

ILLEGIBLE = "?"


def read_input(filename: str) -> list[str]:
    with Path(filename).open() as f:
        return [line.strip() for line in f if line.strip()]


def conflicting_distances(barcode: str) -> set[int]:
    # One bitmask per color: bit i is set when position i shows that color.
    masks: dict[str, int] = {}
    for position, color in enumerate(barcode):
        if color != ILLEGIBLE:
            masks[color] = masks.get(color, 0) | 1 << position
    legible = sum(masks.values())

    # Shifting a color's mask by a distance lines every position up with the one
    # that far ahead of it; any overlap with the other colors is a clash.
    return {
        distance
        for distance in range(1, len(barcode))
        if any(mask >> distance & (legible ^ mask) for mask in masks.values())
    }


def fewest_instructions(barcode: str) -> int:
    conflicts = conflicting_distances(barcode)

    # Positions share an instruction when their distance is a multiple of the
    # program length, so a length works when none of its multiples is a clash.
    # A full-length program always works, so this always finds an answer.
    return next(
        length
        for length in range(1, len(barcode) + 1)
        if conflicts.isdisjoint(range(length, len(barcode), length))
    )


def solve_first(file_name: str) -> int:
    return sum(fewest_instructions(barcode) for barcode in read_input(file_name))


def solve_second(file_name: str) -> int:
    return fewest_instructions("".join(read_input(file_name)))
