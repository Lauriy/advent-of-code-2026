from src.day_10 import solve_first
from src.day_10 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_10_example.txt") == 48384


def test_solve_first() -> None:
    result = solve_first("input/day_10.txt")
    print(f"Day 10 Part 1 answer: {result}")
    assert result == 37021630464


def test_solve_second_example() -> None:
    assert solve_second("input/day_10_example.txt") == 11424


def test_solve_second() -> None:
    result = solve_second("input/day_10.txt")
    print(f"Day 10 Part 2 answer: {result}")
    assert result == 677055600
