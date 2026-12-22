"""Advent of Code 2026, day 2."""

PATTERN = "roygbv"

# DISTANCES[current][target] is the distance from one waypoint to the next target.
DISTANCES = {
    current: {
        PATTERN[(i + distance) % len(PATTERN)]: distance
        for distance in range(1, len(PATTERN) + 1)
    }
    for i, current in enumerate(PATTERN)
}


def part1_v1(data):
    current = "r"
    total = 0
    for target in data:
        total += DISTANCES[current][target]
        current = target
    return total


def part2_v1(data):
    return part1_v1(sorted(data, key="rvbgyo".index))
