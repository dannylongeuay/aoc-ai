import pytest

from aoc import versions
from solutions.y2026 import day02 as day

EXAMPLE = """\
obbvb
"""
PART1 = 16
MORE_PART1 = [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]

EXAMPLE2 = """\
rybryb
"""
PART2 = 32
MORE_PART2 = [("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]


@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1(solve):
    if PART1 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\n")) == PART1


@pytest.mark.parametrize("program, expected", MORE_PART1)
@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1_more(solve, program, expected):
    assert solve(program) == expected


@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2(solve):
    if PART2 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE2.rstrip("\n")) == PART2


@pytest.mark.parametrize("program, expected", MORE_PART2)
@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2_more(solve, program, expected):
    assert solve(program) == expected
