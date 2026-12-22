import pytest

from aoc import versions
from solutions.y2026 import day03 as day

EXAMPLE = """\
#...#
.....
.....
.....
#...#
"""
PART1 = 1
MORE_PART1 = [
    ("""\
.#..#
.....
.....
.#..#
.....""", 1),
    ("""\
.....
.....
.##..
.##..
.....""", 1),
    ("""\
#.###
.##.#
##.##
.#.#.
.##.#""", 1),
    ("""\
#..#
.##.
.##.
#..#""", 2),
    ("""\
#...#
.....
..#.#
.....
#.#.#""", 2),
    ("""\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2),
    ("""\
.##..
.##.#
.....
#.##.
..##.""", 2),
    ("""\
#.#.#
.....
#.#.#
.....
#.#.#""", 5),
    ("""\
#####
#####
#####
#####
#####""", 30),
]

EXAMPLE2 = """\
#...#
.....
.....
.....
#...#
"""
PART2 = 1
MORE_PART2 = [
    ("""\
.#...
....#
.....
#....
...#.""", 1),
    ("""\
..#..
.....
#...#
.....
..#..""", 1),
    ("""\
....#..
.......
#......
.......
......#
.......
..#....""", 1),
    ("""\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", 6),
    ("""\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", 6),
    ("""\
#.###
.##.#
##.##
.#.#.
.##.#""", 5),
    ("""\
#######
#######
#######
#######
#######
#######
#######""", 196),
]


@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1(solve):
    if PART1 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE.rstrip("\n")) == PART1


@pytest.mark.parametrize("grid, expected", MORE_PART1)
@pytest.mark.parametrize("solve", versions(day, 1))
def test_part1_more(solve, grid, expected):
    assert solve(grid) == expected


@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2(solve):
    if PART2 is None:
        pytest.skip("no expected answer yet")
    assert solve(EXAMPLE2.rstrip("\n")) == PART2


@pytest.mark.parametrize("grid, expected", MORE_PART2)
@pytest.mark.parametrize("solve", versions(day, 2))
def test_part2_more(solve, grid, expected):
    assert solve(grid) == expected
