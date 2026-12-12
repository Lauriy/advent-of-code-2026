from src.day_12 import solve_first


def test_solve_first_example() -> None:
    assert solve_first("input/day_12_example.txt") == 19472200


def test_solve_first() -> None:
    result = solve_first("input/day_12.txt")
    print(f"Day 12 Part 1 answer: {result}")
    assert result == 886941768387302
