#!/usr/bin/env python3
"""Solve Day 2, Part 1: Calculate robot travel distance for a waypoint pattern."""

from collections import Counter


def simulate(program):
    pattern = "roygbv"
    position = 0
    total_distance = 0

    for instruction in program:
        search_start = position + 1
        color_index = pattern.index(instruction)

        found = False
        check_pos = search_start

        while not found:
            pattern_pos = check_pos % len(pattern)
            if pattern[pattern_pos] == instruction:
                distance = check_pos - position
                position = check_pos
                found = True
            check_pos += 1

            distance = check_pos - position
            position = check_pos
            found = True
            total_distance += distance

    return total_distance


def main():
    # Test with examples from the problem
    examples = [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]

    print("Testing examples:")
    for program, expected in examples:
        result = simulate(program)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{program}': {result} (expected {expected})")

    # Read the actual input
    with open("day-2/input.txt", "r") as f:
        program = f.read().strip()

    result = simulate(program)
    print(f"\nResult: {result}")


if __name__ == "__main__":
    main()
