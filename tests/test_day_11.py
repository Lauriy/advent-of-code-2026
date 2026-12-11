from src.day_11 import solve_first
from src.day_11 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_11_example.txt") == 3545


def test_solve_first() -> None:
    result = solve_first("input/day_11.txt")
    print(f"Day 11 Part 1 answer: {result}")
    assert result == 551968297


def test_solve_second_example() -> None:
    assert solve_second("input/day_11_example.txt") == 40


def test_solve_second() -> None:
    result = solve_second("input/day_11.txt")
    print(f"Day 11 Part 2 answer: {result}")
    assert result == 153509377631616
