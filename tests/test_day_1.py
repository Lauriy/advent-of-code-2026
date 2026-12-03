from src.day_1 import solve_first
from src.day_1 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_1_example.txt") == 186276


def test_solve_first() -> None:
    result = solve_first("input/day_1.txt")
    print(f"Day 1 Part 1 answer: {result}")
    assert result == 289762200


def test_solve_second_example() -> None:
    assert solve_second("input/day_1_example.txt") == 193050


def test_solve_second() -> None:
    result = solve_second("input/day_1.txt")
    print(f"Day 1 Part 2 answer: {result}")
    assert result == 67156852
