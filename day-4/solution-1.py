#!/usr/bin/env python3
"""Solve Day 4, Part 1: Find minimum instructions to reproduce each barcode."""

from collections import Counter


def can_reproduce(pattern, barcode):
    """Check if pattern can reproduce the barcode (ignoring ? wildcards)."""
    for i, c in enumerate(barcode):
        if c != "?" and pattern[i % len(pattern)] != c:
            return False
    return True


def find_min_instructions(barcode):
    """Find the minimum number of instructions to reproduce this barcode."""
    n = len(barcode)

    # Try all possible pattern lengths from 1 to n
    for length in range(1, n + 1):
        # Check if this length can work
        # We need to find a pattern of this length that matches the barcode

        # For each position in the pattern, collect all required characters
        pattern = []
        valid = True

        for pos in range(length):
            required_chars = set()
            # Check all positions in barcode that map to this pattern position
            for i in range(pos, n, length):
                c = barcode[i]
                if c != "?":
                    required_chars.add(c)

            # If multiple different chars required, this length doesn't work
            if len(required_chars) > 1:
                valid = False
                break
            elif len(required_chars) == 1:
                pattern.append(list(required_chars)[0])
            else:
                # No constraint, pick 'r' as default
                pattern.append("r")

        if valid:
            # Check if this pattern actually reproduces the barcode
            test_pattern = "".join(pattern)
            if can_reproduce(test_pattern, barcode):
                return length

    return n  # Fallback


def main():
    # Test with examples from the problem
    examples = [
        ("rgbrgbrgbr", 3),  # rgb repeated
        ("?rv", 2),  # vr produces vrv
        ("o??v???y", 5),  # ovyvo produces ovyvoovy
        ("??bg?v??", 4),  # bvbg produces bvbgbvbg
        ("??b?????", 1),  # b produces bbbbbbbb
        ("???", 1),  # any single char
    ]

    print("Testing examples:")
    total = 0
    for barcode, expected in examples:
        result = find_min_instructions(barcode)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{barcode}': {result} (expected {expected})")
        total += result

    print(f"\nTotal for examples: {total} (expected 16)")

    # Read the actual input
    with open("day-4/input.txt", "r") as f:
        barcodes = [line.strip() for line in f if line.strip()]

    total = 0
    for barcode in barcodes:
        result = find_min_instructions(barcode)
        total += result

    print(f"\nTotal instructions: {total}")


if __name__ == "__main__":
    main()
