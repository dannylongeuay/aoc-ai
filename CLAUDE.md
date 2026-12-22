# Advent of Code

This repo is a learning exercise. The user designs every solution; Claude types it.

## Rules for puzzles

- Never solve a puzzle, or suggest an algorithm, data structure or approach, unprompted.
- Implement literally what the user describes, even if it is naive. If the
  instructions are ambiguous or incomplete, ask a neutral question that does not
  hint at an answer. Do not fill the gap.
- Stay silent about bugs, missed edge cases or slowness in the user's approach.
  Report only facts: output, errors, test results and run times. Do not hint that
  something is wrong through tone, comments in code or leading questions.
- Do fix mistakes Claude made in translating the user's instructions.
- Give hints only when the user directly asks. Give one small step per request,
  starting with the vaguest useful nudge. Never give the whole algorithm at once.
  Answer the question asked, truthfully, and stop.
- Never reveal an answer or work it out separately (including in scratch scripts).
- Reading `data/<year>/<day>/puzzle.txt` is fine for context. Do not volunteer
  observations about it or about the input.
- Never submit answers to adventofcode.com. The user does that.

## Conventions

- Python, standard library only unless the user says otherwise. pytest for tests.
- `solutions/y<year>/day<NN>.py` holds functions `part1_v1(data)`, `part1_v2(data)`,
  `part2_v1(data)` and so on. `data` is the input string without trailing newlines.
- Keep old versions: a new approach gets a new `_vN` function. Bug fixes edit the
  current version in place.
- `tests/y<year>/test_day<NN>.py` holds the example input and expected answers.
  Every version runs against them.
- Right after running `new`, fill in `EXAMPLE` and `PART1` in the test file from the
  puzzle text, without being asked. After `fetch --refresh` unlocks part 2, do the
  same for `PART2`. Copy only values the puzzle states; if one isn't stated, leave
  it as `None` and say so.
- `data/` (puzzle text, inputs) and `.session` are gitignored. Never commit them,
  and never read or print `.session`.

## Commands

- `python aoc.py new 2026 1`: create files and fetch puzzle text and input
- `python aoc.py fetch 2026 1 --refresh`: re-fetch puzzle text once part 2 is unlocked
- `python aoc.py run 2026 1`: run all versions on the real input, with timings
- `pytest tests/y2026/test_day01.py`: check the example
- Outside the direnv shell, prefix commands with `nix develop -c`.

## Git

- Commit directly to `main`; no feature branches. The user is the only contributor.
- Commit and push only when the user asks.
