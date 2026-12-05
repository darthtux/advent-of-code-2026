#!/usr/bin/env python3
"""Solve Day 2, Part 2: Rearrange instructions to maximize robot travel distance."""

from collections import Counter


def find_distances(position, pattern, remaining_counts):
    """Find the distance to the next occurrence of each color."""
    distances = {}
    for color in pattern:
        if remaining_counts.get(color, 0) > 0:
            search_start = position + 1
            check_pos = search_start
            while True:
                pattern_pos = check_pos % len(pattern)
                if pattern[pattern_pos] == color:
                    distances[color] = check_pos - position
                    break
                check_pos += 1
    return distances


def solve(program):
    pattern = "roygbv"

    # Count occurrences of each color in the program
    color_counts = Counter(program)
    remaining_counts = dict(color_counts)

    # Track the robot's position (index in the infinite pattern)
    position = 0
    total_distance = 0

    # Build the rearranged program by always picking the furthest option
    rearranged = []

    for _ in range(len(program)):
        # Find distances to each remaining color
        distances = find_distances(position, pattern, remaining_counts)

        if not distances:
            break

        # Pick the color with maximum distance
        best_color = max(distances.keys(), key=lambda c: distances[c])
        best_distance = distances[best_color]

        # Update state
        rearranged.append(best_color)
        position += best_distance
        total_distance += best_distance
        remaining_counts[best_color] -= 1

    return total_distance, "".join(rearranged)


def main():
    # Test with examples from the problem
    examples = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ]

    print("Testing examples:")
    for program, expected in examples:
        result, rearranged = solve(program)
        status = "✓" if result == expected else "✗"
        print(
            f"  {status} '{program}' -> '{rearranged}': {result} (expected {expected})"
        )

    # Read the actual input
    with open("day-2/input.txt", "r") as f:
        program = f.read().strip()

    result, rearranged = solve(program)
    print(f"\nInput length: {len(program)}")
    print(f"Rearranged: {rearranged[:50]}...")
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
