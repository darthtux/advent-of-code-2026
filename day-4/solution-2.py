#!/usr/bin/env python3
"""Solve Day 4, Part 2: Find minimum instructions for a single long barcode."""

from collections import Counter


def can_reproduce(pattern, barcode):
    """Check if pattern can reproduce the barcode (ignoring ? wildcards)."""
    plen = len(pattern)
    for i, c in enumerate(barcode):
        if c != "?" and pattern[i % plen] != c:
            return False
    return True


def find_min_instructions(barcode):
    """Find the minimum number of instructions to reproduce this barcode."""
    n = len(barcode)

    # For each possible period length, check if it works
    for length in range(1, n + 1):
        # Build the pattern for this length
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
            test_pattern = "".join(pattern)
            if can_reproduce(test_pattern, barcode):
                return length

    return n  # Fallback


def main():
    # Read the input file and join all lines into one barcode
    with open("day-4/input.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    # Remove newlines - join all lines
    barcode = "".join(lines)

    print(f"Barcode length: {len(barcode)}")

    result = find_min_instructions(barcode)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
