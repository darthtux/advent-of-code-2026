#!/usr/bin/env python3
"""Solve Day 1, Part 1: find the three most common IDs and multiply them."""

from collections import Counter


def main():
    # Read the input file
    with open("day-1/input.txt", "r") as f:
        data = [int(line.strip()) for line in f if line.strip()]

    # Your solution here
    counts = Counter(data)
    most_common = counts.most_common(3)

    result = 1
    for item, _ in most_common:
        result *= item

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
