"""Advent of Code 2026, day 1."""


def part1_v1(data):
    counts = {}
    for line in data.splitlines():
        id_ = int(line)
        counts[id_] = counts.get(id_, 0) + 1

    by_count = sorted(counts, key=lambda id_: counts[id_], reverse=True)
    first, second, third = by_count[:3]
    return first * second * third


def part2_v1(data):
    counts = {}
    for line in data.splitlines():
        id_ = int(line)
        counts[id_] = counts.get(id_, 0) + 1

    by_count = sorted(counts, key=lambda id_: counts[id_])
    first, second, third = by_count[:3]
    return first * second * third
