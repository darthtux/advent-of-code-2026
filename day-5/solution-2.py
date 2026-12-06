#!/usr/bin/env python3
"""Solve Day 5, Part 2: Find all numbers reachable with any number of button presses."""

import re
from collections import deque


def parse_buttons(input_line):
    """Parse the input line to extract button definitions."""
    buttons = []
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
            buttons.append(("a", int(match)))

    return buttons


def apply_button(value, button):
    """Apply a button to the current value and return the new value, or None if invalid."""
    if button == "bksp":
        s = str(value)
        if len(s) <= 1:
            return 0
        return int(s[:-1])

    elif button == "oct":
        new_value = int(oct(value)[2:])
        if len(str(new_value)) > 4:
            return None
        return new_value

    elif isinstance(button, tuple):
        op, arg = button[0], button[1]

        if op == "a":
            s = str(value)
            if value == 0:
                new_value = arg
            else:
                new_value = int(s + str(arg))
            if len(str(new_value)) > 4:
                return None
            return new_value

        elif op == "*":
            new_value = value * arg
            if len(str(new_value)) > 4:
                return None
            return new_value

        elif op == "/":
            new_value = value // arg
            if len(str(new_value)) > 4:
                return None
            return new_value

        elif op == "r":
            s = str(value)
            new_value = int(s.replace(str(arg), str(button[2])))
            if len(str(new_value)) > 4:
                return None
            return new_value

    return None


def find_reachable(buttons, max_iterations=500000):
    """Find all numbers reachable with any number of button presses."""
    reachable = {0}
    queue = deque([0])
    seen = {0}

    iterations = 0
    while queue and iterations < max_iterations:
        value = queue.popleft()
        iterations += 1

        if iterations % 50000 == 0:
            print(f"  Checked {iterations} states, found {len(reachable)} reachable...")

        for button in buttons:
            new_value = apply_button(value, button)

            if new_value is not None and new_value not in seen:
                seen.add(new_value)
                reachable.add(new_value)
                queue.append(new_value)

    print(f"  Total iterations: {iterations}")
    return reachable


def main():
    with open("day-5/input.txt", "r") as f:
        input_line = f.read().strip()

    buttons = parse_buttons(input_line)
    print(f"Buttons: {buttons}")

    reachable = find_reachable(buttons)

    print(f"Total reachable numbers: {len(reachable)}")
    print(f"Min: {min(reachable)}, Max: {max(reachable)}")

    total = sum(reachable)
    print(f"Result: {total}")


if __name__ == "__main__":
    main()
