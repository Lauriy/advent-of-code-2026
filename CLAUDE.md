# CLAUDE.md

Advent of Code 2026 solutions: Python 3.15, uv, pytest, ruff (`select = ["ALL"]`).

## Layout (per day N)

- `src/day_N.py` - `read_input(filename)`, `solve_first(file_name)`, `solve_second(file_name)`
- `tests/test_day_N.py` - example test, then real-input test, per part
- `input/day_N.txt` - puzzle input; `input/day_N_example.txt` - example from the puzzle
  (`day_N_example_part2.txt` if part 2 has its own; add `_1`, `_2`, ... when there are
  several, and cover them with one parametrized test)

## Commands

```shell
uv run pytest                      # all days; prints the answers
uv run pytest tests/test_day_1.py  # one day
uv run ruff check --fix . && uv run ruff format .
uv run ty check                    # types; run before reporting, ruff does not check them
uv run complexipy src              # cognitive complexity; keep every function at 15 or below
```

When the PyCharm MCP tools are connected, also run `get_file_problems` on each file
you changed and clear what it reports: its inspections catch things ruff and ty accept
(mutable defaults, shadowed names, redundant regex escapes). Pass `errorsOnly false`;
the default reports errors only and hides warnings.

## Fetching puzzles

The session cookie is `AOC_SESSION` in the git-ignored `.env` (see `.env.example`).
The shell is Git Bash on Windows.

```shell
set -a; . ./.env; set +a
curl -sS -A "aoc-puzzle-fetch-cli" --cookie "session=$AOC_SESSION" \
  -o input/day_N.txt https://adventofcode.com/2026/day/N/input
curl -sS -A "aoc-puzzle-fetch-cli" --cookie "session=$AOC_SESSION" \
  https://adventofcode.com/2026/day/N   # puzzle text is in <article> elements
```

Examples are the `<pre><code>` blocks; strip inner tags such as `<em>` before saving.
Accepted answers appear on the page as `Your puzzle answer was <code>...</code>`.

## Workflow

1. Fetch the puzzle and input, solve part 1, make the example test pass.
2. Report the real-input answer and stop: the user submits answers themselves.
   Never submit to adventofcode.com.
3. Once the user confirms, re-fetch the page for part 2 (a second `<article>`) and repeat.
4. Add a real-input test only once the page shows its answer as accepted; no
   commented-out tests (ruff ERA001 rejects them).
5. Before committing day N, set `version` in `pyproject.toml` to `0.0.N` and run
   `uv lock` so `uv.lock` matches. Once the last day is solved, release the year
   as `1.0.0`.
6. Commit only when asked. One commit per day: `Solve day N`.

Before reporting a real-input answer, confirm it with an independent brute force
where one is feasible. When an answer depends on a ranking or cutoff, also check the
real input for ties. Run exploratory probes under `timeout`: search spaces here can
explode.
