#!/usr/bin/env python3
"""Solve Day 1, Part 2: find the three least common IDs and multiply them."""

from collections import Counter


def main():
    # Read the input file
    with open("day-1/input.txt", "r") as f:
        data = [int(line.strip()) for line in f if line.strip()]

    # Your solution here
    counts = Counter(data)
    least_common = sorted(counts.items(), key=lambda x: (x[1], x[0]))[:3]

    result = 1
    for item, _ in least_common:
        result *= item

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
