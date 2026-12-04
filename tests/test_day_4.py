from src.day_4 import solve_first
from src.day_4 import solve_second


def test_solve_first_example() -> None:
    assert solve_first("input/day_4_example.txt") == 16


def test_solve_first() -> None:
    result = solve_first("input/day_4.txt")
    print(f"Day 4 Part 1 answer: {result}")
    assert result == 7934


def test_solve_second_example() -> None:
    assert solve_second("input/day_4_example_part2.txt") == 16


def test_solve_second() -> None:
    result = solve_second("input/day_4.txt")
    print(f"Day 4 Part 2 answer: {result}")
    assert result == 1684
