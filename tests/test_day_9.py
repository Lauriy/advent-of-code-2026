import pytest

from src.day_9 import solve_first
from src.day_9 import solve_second


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_9_example_1.txt", 290521),
        ("input/day_9_example_2.txt", 50104),
        ("input/day_9_example_3.txt", 1853455),
    ],
)
def test_solve_first_example(file_name: str, expected: int) -> None:
    assert solve_first(file_name) == expected


def test_solve_first() -> None:
    result = solve_first("input/day_9.txt")
    print(f"Day 9 Part 1 answer: {result}")
    assert result == 7942478303


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_9_example_1.txt", 662985),
        ("input/day_9_example_3.txt", 2663193),
    ],
)
def test_solve_second_example(file_name: str, expected: int) -> None:
    assert solve_second(file_name) == expected


def test_solve_second() -> None:
    result = solve_second("input/day_9.txt")
    print(f"Day 9 Part 2 answer: {result}")
    assert result == 8743376654
