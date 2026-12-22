"""Advent of Code 2026, day 3."""

import math


def part1_v1(data):
    grid = [[char == "#" for char in line] for line in data.splitlines()]
    height = len(grid)
    width = len(grid[0])

    squares = 0
    for y in range(height):
        for x in range(width):
            if not grid[y][x]:
                continue
            for size in range(1, min(width - x, height - y)):
                if grid[y][x + size] and grid[y + size][x]:
                    if grid[y + size][x + size]:
                        squares += 1
    return squares


def part2_v1(data):
    grid = [[char == "#" for char in line] for line in data.splitlines()]
    height = len(grid)
    width = len(grid[0])
    trees = [(x, y) for y in range(height) for x in range(width) if grid[y][x]]

    def is_tree(x, y):
        return 0 <= x < width and 0 <= y < height and grid[y][x]

    found = set()
    squares = 0
    for i, (x1, y1) in enumerate(trees):
        for x2, y2 in trees[i + 1:]:
            distance = math.dist((x1, y1), (x2, y2))
            # (move_x, move_y) goes from each tree to the corner across from it.
            if x1 == x2:  # directly below: corners to the right
                move_x, move_y = distance, 0
            elif y1 == y2:  # directly right: corners down
                move_x, move_y = 0, distance
            else:
                slope = (y2 - y1) / (x2 - x1)
                perpendicular = -1 / slope
                move_x = distance / math.sqrt(1 + perpendicular**2)
                if x2 > x1:  # down and to the right: corners left-down
                    move_x = -move_x
                # otherwise down and to the left: corners right-down
                move_y = perpendicular * move_x
            move_x, move_y = round(move_x), round(move_y)

            x3, y3 = x1 + move_x, y1 + move_y
            x4, y4 = x2 + move_x, y2 + move_y
            if is_tree(x3, y3) and is_tree(x4, y4):
                corners = frozenset([(x1, y1), (x2, y2), (x3, y3), (x4, y4)])
                if corners not in found:
                    found.add(corners)
                    squares += 1
    return squares


def part2_v2(data):
    grid = [[char == "#" for char in line] for line in data.splitlines()]
    height = len(grid)
    width = len(grid[0])
    trees = [(x, y) for y in range(height) for x in range(width) if grid[y][x]]

    def is_tree(x, y):
        return 0 <= x < width and 0 <= y < height and grid[y][x]

    found = set()
    squares = 0
    for i, (x1, y1) in enumerate(trees):
        for x2, y2 in trees[i + 1:]:
            # Swap the moves between the two trees and flip one sign.
            move_x, move_y = -(y2 - y1), x2 - x1
            x3, y3 = x1 + move_x, y1 + move_y
            x4, y4 = x2 + move_x, y2 + move_y
            if is_tree(x3, y3) and is_tree(x4, y4):
                corners = frozenset([(x1, y1), (x2, y2), (x3, y3), (x4, y4)])
                if corners not in found:
                    found.add(corners)
                    squares += 1
    return squares
