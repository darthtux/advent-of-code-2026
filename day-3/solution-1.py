#!/usr/bin/env python3
"""Solve Day 3, Part 1: Count squares formed by trees in a grid."""

from collections import Counter


def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Find all tree positions
    trees = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                trees.append((r, c))

    # Count squares - use a set to avoid counting the same square multiple times
    squares = set()
    tree_set = set(trees)

    for i in range(len(trees)):
        r1, c1 = trees[i]
        for j in range(i + 1, len(trees)):
            r2, c2 = trees[j]

            dr = r2 - r1
            dc = c2 - c1

            # Case 1: Diagonal of a square (|dr| == |dc| and both non-zero)
            if abs(dr) == abs(dc) and dr != 0:
                if (r1, c2) in tree_set and (r2, c1) in tree_set:
                    corners = sorted([(r1, c1), (r1, c2), (r2, c1), (r2, c2)])
                    squares.add(tuple(corners))

            # Case 2: Horizontal side (dr == 0, dc != 0)
            elif dr == 0 and dc != 0:
                if (r1 + dc, c1) in tree_set and (r2 + dc, c2) in tree_set:
                    corners = sorted([(r1, c1), (r2, c2), (r1 + dc, c1), (r2 + dc, c2)])
                    squares.add(tuple(corners))
                if (r1 - dc, c1) in tree_set and (r2 - dc, c2) in tree_set:
                    corners = sorted([(r1, c1), (r2, c2), (r1 - dc, c1), (r2 - dc, c2)])
                    squares.add(tuple(corners))

            # Case 3: Vertical side (dc == 0, dr != 0)
            elif dc == 0 and dr != 0:
                if (r1, c1 - dr) in tree_set and (r2, c2 - dr) in tree_set:
                    corners = sorted([(r1, c1), (r2, c2), (r1, c1 - dr), (r2, c2 - dr)])
                    squares.add(tuple(corners))
                if (r1, c1 + dr) in tree_set and (r2, c2 + dr) in tree_set:
                    corners = sorted([(r1, c1), (r2, c2), (r1, c1 + dr), (r2, c2 + dr)])
                    squares.add(tuple(corners))

    return len(squares)


def main():
    # Read the input file
    with open("day-3/input.txt", "r") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    result = count_squares(grid)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
