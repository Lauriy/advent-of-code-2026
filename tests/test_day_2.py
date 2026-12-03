import pytest

from src.day_2 import solve_first
from src.day_2 import solve_second


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_2_example_1.txt", 16),
        ("input/day_2_example_2.txt", 11),
        ("input/day_2_example_3.txt", 30),
        ("input/day_2_example_4.txt", 35),
    ],
)
def test_solve_first_example(file_name: str, expected: int) -> None:
    assert solve_first(file_name) == expected


def test_solve_first() -> None:
    result = solve_first("input/day_2.txt")
    print(f"Day 2 Part 1 answer: {result}")
    assert result == 3697


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_2_example_part2_1.txt", 32),
        ("input/day_2_example_part2_2.txt", 33),
        ("input/day_2_example_part2_3.txt", 55),
        ("input/day_2_example_part2_4.txt", 103),
    ],
)
def test_solve_second_example(file_name: str, expected: int) -> None:
    assert solve_second(file_name) == expected


def test_solve_second() -> None:
    result = solve_second("input/day_2.txt")
    print(f"Day 2 Part 2 answer: {result}")
    assert result == 6109
