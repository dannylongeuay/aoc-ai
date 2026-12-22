import pytest

from aoc import versions
from solutions.y2026 import day01 as day

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
PART1 = 186276
PART2 = 193050


@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1(solve):
    if PART1 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\n")) == PART1


@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2(solve):
    if PART2 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\n")) == PART2
