from src.day_7 import solve_first
from src.day_7 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_7_example.txt") == "10185,13797"


def test_solve_first() -> None:
    result = solve_first("input/day_7.txt")
    print(f"Day 7 Part 1 answer: {result}")
    assert result == "13456,19556"


def test_solve_second() -> None:
    result = solve_second("input/day_7.txt")
    print(f"Day 7 Part 2 answer: {result}")
    assert result == "19067,13181"
