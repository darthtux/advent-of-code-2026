#!/usr/bin/env python3
"""Solve Day 5, Part 1: Find all numbers reachable with at most 3 button presses."""

import re
from collections import deque


def parse_buttons(input_line):
    """Parse the input line to extract button definitions."""
    buttons = []
    # Find all button patterns
    pattern = r"\[(.*?)\]"
    matches = re.findall(pattern, input_line)

    for match in matches:
        if match == "oct":
            buttons.append("oct")
        elif match == "bksp":
            buttons.append("bksp")
        elif match.startswith("*"):
            buttons.append(("*", int(match[1:])))
        elif match.startswith("/"):
            buttons.append(("/", int(match[1:])))
        elif "->" in match:
            parts = match.split("->")
            buttons.append(("r", int(parts[0]), int(parts[1])))
        else:
            # It's a simple digit
            buttons.append(("a", int(match)))

    return buttons


def apply_button(value, button):
    """Apply a button to the current value and return the new value."""
    if button == "bksp":
        s = str(value)
        if len(s) <= 1:
            return 0
        return int(s[:-1])

    elif button == "oct":
        return int(oct(value)[2:])

    elif isinstance(button, tuple):
        op, arg = button[0], button[1]

        if op == "a":  # append
            s = str(value)
            if value == 0:
                return arg
            return int(s + str(arg))

        elif op == "*":  # multiply
            return value * arg

        elif op == "/":  # divide
            return value // arg

        elif op == "r":  # replace
            s = str(value)
            return int(s.replace(str(arg), str(button[2])))

    return value


def find_reachable(buttons, max_presses=3):
    """Find all numbers reachable with at most max_presses button presses."""
    reachable = set()
    reachable.add(0)  # 0 is reachable with 0 presses

    # BFS: state is (value, presses_used)
    queue = deque([(0, 0)])
    visited = {(0, 0)}  # (value, presses) pairs we've seen

    while queue:
        value, presses = queue.popleft()

        if presses >= max_presses:
            continue

        for button in buttons:
            new_value = apply_button(value, button)
            new_state = (new_value, presses + 1)

            if new_state not in visited:
                visited.add(new_state)
                queue.append(new_state)
                reachable.add(new_value)

    return reachable


def main():
    # Read the input file
    with open("day-5/input.txt", "r") as f:
        input_line = f.read().strip()

    buttons = parse_buttons(input_line)
    print(f"Buttons: {buttons}")

    # Find all reachable numbers
    reachable = find_reachable(buttons, 3)

    # Sort and display some numbers for debugging
    sorted_reachable = sorted(reachable)
    print(f"Reachable numbers (first 30): {sorted_reachable[:30]}")

    # Sum them up
    total = sum(reachable)

    print(f"Total reachable numbers: {len(reachable)}")
    print(f"Result: {total}")


if __name__ == "__main__":
    main()
