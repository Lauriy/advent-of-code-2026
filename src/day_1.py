from collections import Counter
from math import prod
from pathlib import Path

RELEVANT_ID_COUNT = 3


def read_input(filename: str) -> list[int]:
    with Path(filename).open() as f:
        return [int(line) for line in f if line.strip()]


def solve_first(file_name: str) -> int:
    container_ids = read_input(file_name)
    most_common = Counter(container_ids).most_common(RELEVANT_ID_COUNT)

    return prod(container_id for container_id, _ in most_common)


def solve_second(file_name: str) -> int:
    container_ids = read_input(file_name)
    least_common = Counter(container_ids).most_common()[-RELEVANT_ID_COUNT:]

    return prod(container_id for container_id, _ in least_common)
