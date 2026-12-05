#!/usr/bin/env python3
"""Solve Day 3, Part 2: Count all squares (including rotated) formed by trees in a grid."""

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

            # For any two points, they can form a square if we can find the other two corners
            # Rotating vector (dr, dc) by 90 degrees gives (-dc, dr)
            # The other two corners would be:
            #   C = (r1 - dc, c1 + dr)
            #   D = (r2 - dc, c2 + dr)
            # Or rotated the other way:
            #   C = (r1 + dc, c1 - dr)
            #   D = (r2 + dc, c2 - dr)

            # Check first rotation (90 degrees counterclockwise)
            r3, c3 = r1 - dc, c1 + dr
            r4, c4 = r2 - dc, c2 + dr
            if (r3, c3) in tree_set and (r4, c4) in tree_set:
                corners = sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)])
                squares.add(tuple(corners))

            # Check second rotation (90 degrees clockwise)
            r3, c3 = r1 + dc, c1 - dr
            r4, c4 = r2 + dc, c2 - dr
            if (r3, c3) in tree_set and (r4, c4) in tree_set:
                corners = sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)])
                squares.add(tuple(corners))

    return len(squares)


def main():
    # Test with examples from the problem
    examples = [
        # One square
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        # One rotated square
        (".#...\n....#\n.....\n#....\n...#.", 1),
        # One rotated square
        ("..#..\n.....\n#...#\n.....\n..#..", 1),
        # One rotated square
        ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
        # 6 squares
        ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
        # 6 squares
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
        # 5 squares
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
        # 196 squares (7x7 full of trees)
        ("#######\n#######\n#######\n#######\n#######\n#######\n#######", 196),
    ]

    print("Testing examples:")
    for example, expected in examples:
        grid = [list(line) for line in example.split("\n")]
        result = count_squares(grid)
        status = "✓" if result == expected else "✗"
        print(f"  {status}: {result} squares (expected {expected})")

    # Read the input file
    with open("day-3/input.txt", "r") as f:
        grid = [list(line.strip()) for line in f if line.strip()]

    result = count_squares(grid)
    print(f"\nResult: {result}")


if __name__ == "__main__":
    main()
