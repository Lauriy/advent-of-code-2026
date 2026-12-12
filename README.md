# AoC 2026

All twelve days solved. `uv run pytest` prints every accepted answer.

# Setup
```shell
uv venv
uv sync --dev
source .venv/bin/activate  # . .\.venv\Scripts\activate on Windows
```

# Puzzle input

Copy `.env.example` to `.env` and set `AOC_SESSION` to your adventofcode.com `session` cookie.

# Tests (get answers)

```shell
uv run pytest
```

# Linting
```shell
uv run ruff check --fix .
uv run ruff format .
uv run ty check
uv run complexipy src
```

# Previous years

- https://github.com/Lauriy/advent-of-code-2018
- https://github.com/Lauriy/advent-of-code-2020
- https://github.com/Lauriy/advent-of-code-2021
- https://github.com/Lauriy/advent-of-code-2022
- https://github.com/Lauriy/advent-of-code-2024
- https://github.com/Lauriy/advent-of-code-2025
