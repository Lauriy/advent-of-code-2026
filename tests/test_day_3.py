import pytest

from src.day_3 import solve_first
from src.day_3 import solve_second


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_3_example_1.txt", 1),
        ("input/day_3_example_2.txt", 1),
        ("input/day_3_example_3.txt", 1),
        ("input/day_3_example_4.txt", 1),
        ("input/day_3_example_5.txt", 2),
        ("input/day_3_example_6.txt", 2),
        ("input/day_3_example_7.txt", 2),
        ("input/day_3_example_8.txt", 2),
        ("input/day_3_example_9.txt", 5),
        ("input/day_3_example_10.txt", 30),
    ],
)
def test_solve_first_example(file_name: str, expected: int) -> None:
    assert solve_first(file_name) == expected


def test_solve_first() -> None:
    result = solve_first("input/day_3.txt")
    print(f"Day 3 Part 1 answer: {result}")
    assert result == 390


@pytest.mark.parametrize(
    ("file_name", "expected"),
    [
        ("input/day_3_example_part2_1.txt", 1),
        ("input/day_3_example_part2_2.txt", 1),
        ("input/day_3_example_part2_3.txt", 1),
        ("input/day_3_example_part2_4.txt", 1),
        ("input/day_3_example_part2_5.txt", 6),
        ("input/day_3_example_part2_6.txt", 6),
        ("input/day_3_example_part2_7.txt", 5),
        ("input/day_3_example_part2_8.txt", 196),
    ],
)
def test_solve_second_example(file_name: str, expected: int) -> None:
    assert solve_second(file_name) == expected


def test_solve_second() -> None:
    result = solve_second("input/day_3.txt")
    print(f"Day 3 Part 2 answer: {result}")
    assert result == 2408
