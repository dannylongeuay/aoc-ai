"""Advent of Code helper.

    python aoc.py new 2026 1      create solution and test files, then fetch
    python aoc.py fetch 2026 1    download puzzle text and input (cached)
    python aoc.py fetch 2026 1 --refresh    re-download puzzle text (for part 2)
    python aoc.py run 2026 1      run every version of each part on the real input
"""

import argparse
import importlib
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SESSION_FILE = ROOT / ".session"
EST = timezone(timedelta(hours=-5))

SOLUTION_TEMPLATE = '"""Advent of Code {year}, day {day}."""\n'

TEST_TEMPLATE = '''import pytest

from aoc import versions
from solutions.y{year} import day{day:02} as day

EXAMPLE = """\\
"""
PART1 = None
PART2 = None


@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1(solve):
    if PART1 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\\n")) == PART1


@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2(solve):
    if PART2 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\\n")) == PART2
'''


def versions(module, part):
    """Functions named part<N>_*, in the order they were defined."""
    return [
        f for name, f in vars(module).items()
        if name.startswith(f"part{part}_") and callable(f)
    ]


class PuzzleText(HTMLParser):
    """Extract the puzzle description (<article> elements) as plain text."""

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.depth += 1
        elif self.depth and tag == "li":
            self.out.append("- ")
        elif self.depth and tag == "em":
            self.out.append("*")

    def handle_endtag(self, tag):
        if not self.depth:
            return
        if tag == "article":
            self.depth -= 1
        if tag == "em":
            self.out.append("*")
        elif tag in ("p", "h2", "pre", "ul", "article"):
            self.out.append("\n")

    def handle_data(self, data):
        if self.depth:
            self.out.append(data)


def html_to_text(html):
    parser = PuzzleText()
    parser.feed(html)
    return "".join(parser.out)


def data_dir(year, day):
    return ROOT / "data" / str(year) / f"{day:02}"


def download(path):
    if not SESSION_FILE.exists():
        sys.exit(f"Missing {SESSION_FILE}: put your adventofcode.com session cookie in it.")
    request = urllib.request.Request(
        f"https://adventofcode.com/{path}",
        headers={"User-Agent": "personal-aoc-fetch-script (caches all downloads)"},
    )
    # Unredirected, so the cookie is never sent to another host.
    request.add_unredirected_header("Cookie", f"session={SESSION_FILE.read_text().strip()}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode()
    except urllib.error.HTTPError as error:
        sys.exit(f"HTTP {error.code} for {path}: {error.read().decode(errors='replace').strip()}")
    except urllib.error.URLError as error:
        sys.exit(f"Could not reach adventofcode.com: {error.reason}")


def fetch(year, day, refresh=False):
    unlock = datetime(year, 12, day, tzinfo=EST)
    if datetime.now(EST) < unlock:
        sys.exit(f"{year} day {day} unlocks at {unlock.astimezone():%Y-%m-%d %H:%M %Z}.")

    folder = data_dir(year, day)
    folder.mkdir(parents=True, exist_ok=True)

    input_file = folder / "input.txt"
    if not input_file.exists():
        input_file.write_text(download(f"{year}/day/{day}/input"))
        print(f"Saved {input_file.relative_to(ROOT)}")

    puzzle_file = folder / "puzzle.txt"
    if refresh or not puzzle_file.exists():
        puzzle_file.write_text(html_to_text(download(f"{year}/day/{day}")))
        print(f"Saved {puzzle_file.relative_to(ROOT)}")


def new(year, day):
    files = {
        ROOT / "solutions" / f"y{year}" / f"day{day:02}.py": SOLUTION_TEMPLATE,
        ROOT / "tests" / f"y{year}" / f"test_day{day:02}.py": TEST_TEMPLATE,
    }
    for path, template in files.items():
        if path.exists():
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template.format(year=year, day=day))
        print(f"Created {path.relative_to(ROOT)}")
    fetch(year, day)


def run(year, day):
    input_file = data_dir(year, day) / "input.txt"
    if not input_file.exists():
        sys.exit(f"No input yet: python aoc.py fetch {year} {day}")
    data = input_file.read_text().rstrip("\n")
    module = importlib.import_module(f"solutions.y{year}.day{day:02}")
    for solve in versions(module, 1) + versions(module, 2):
        start = time.perf_counter()
        answer = solve(data)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{solve.__name__}: {answer}  ({elapsed:.2f} ms)")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("command", choices=["new", "fetch", "run"])
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="day")
    parser.add_argument("--refresh", action="store_true", help="re-download puzzle text")
    args = parser.parse_args()

    if args.command == "new":
        new(args.year, args.day)
    elif args.command == "fetch":
        fetch(args.year, args.day, args.refresh)
    else:
        run(args.year, args.day)


if __name__ == "__main__":
    main()
