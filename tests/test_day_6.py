from src.day_6 import solve_first
from src.day_6 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_6_example.txt") == 6


def test_solve_first() -> None:
    result = solve_first("input/day_6.txt")
    print(f"Day 6 Part 1 answer: {result}")
    assert result == 1461


def test_solve_second_example() -> None:
    anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    result = solve_second("input/day_6_example.txt", anchors=anchors, target=7)
    assert result == "12,22"


def test_solve_second() -> None:
    result = solve_second("input/day_6.txt")
    print(f"Day 6 Part 2 answer: {result}")
    assert result == "34,39"
