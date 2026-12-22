# aoc-ai

[Advent of Code](https://adventofcode.com) with AI assistance, starting with 2026.

This is a learning project, so the AI doesn't solve the puzzles. I choose the
algorithm and describe the code, and [Claude Code](https://claude.com/claude-code)
types it. The ground rules:

- **My approach, written literally.** Claude implements what I describe, even if
  it's naive, and doesn't point out flaws unless I ask.
- **Hints only on request.** They come one small step at a time, never as a full
  solution.
- **Naive first.** Better approaches are added beside earlier versions, so they
  can be compared.

The full instructions Claude follows are in [CLAUDE.md](CLAUDE.md).

## Setup

Requires [Nix](https://nixos.org) with flakes enabled, and optionally
[direnv](https://direnv.net).

1. Run `direnv allow` to load the dev shell (Python and pytest) automatically, or
   `nix develop` to enter it manually.
2. Log in to adventofcode.com, copy the value of the `session` cookie from your
   browser's dev tools, and save it in a file named `.session` in the repo root.

## Usage

```sh
python aoc.py new 2026 1                # create files, fetch puzzle text and input
python aoc.py fetch 2026 1 --refresh    # re-fetch puzzle text once part 2 unlocks
python aoc.py run 2026 1                # run every version on the real input, with timings
pytest                                  # check every version against the examples
```

Downloads are cached, and answers are submitted by hand on the website.

## Layout

| Path | Contents |
|---|---|
| `solutions/y<year>/day<NN>.py` | Solutions, as `part1_v1`, `part1_v2`, `part2_v1` and so on |
| `tests/y<year>/test_day<NN>.py` | Example inputs and expected answers |
| `data/<year>/<NN>/` | Puzzle text and input (not committed) |
| `aoc.py` | Helper for creating, fetching and running puzzles |

Advent of Code asks people not to redistribute puzzle text or inputs, so `data/`
is gitignored, as is `.session`.
