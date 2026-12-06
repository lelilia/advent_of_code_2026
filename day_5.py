"""
Advent of code 2026
Day 5
"""

import math

INPUT = "input5"
# INPUT = "testinput5"


def part_1(buttons):
    buttons = buttons + ["*1"]
    timer_set = set()
    pressed_buttons = set()
    for button_1 in range(len(buttons)):
        for button_2 in range(len(buttons)):
            for button_3 in range(len(buttons)):
                pressed_buttons.add(
                    (buttons[button_1], buttons[button_2], buttons[button_3])
                )

    for pressed in pressed_buttons:
        timer_set.add(press_buttons(pressed))
    return sum(timer_set)


def press_buttons(buttons):
    timer = 0
    for button in buttons:
        timer = press_single_button(timer, button)
    return timer


def press_single_button(timer, button):
    if len(button) == 1:
        timer = timer * 10 + int(button)
    elif "*" in button:
        timer *= int(button[1:])
    elif "/" in button:
        timer = math.floor(timer / int(button[1:]))
    elif "->" in button:
        a = button[0]
        b = button[3]
        timer = int(str(timer).replace(a, b))
    elif button == "oct":
        timer = int(oct(timer)[2:])
    elif button == "bksp":
        timer = timer // 10
    return timer


def part_2(buttons):
    seen = {}
    q = [0]
    while q:
        timer = q.pop(0)
        seen[timer] = True
        for button in buttons:
            new_timer = press_single_button(timer, button)
            if new_timer < 10000 and new_timer not in seen:
                q.append(new_timer)
    return sum(seen.keys())


if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()

    buttons = data.replace("[", "").replace("]", "").split(" ")
    print(part_1(buttons))
    print(part_2(buttons))

assert press_buttons(["9"]) == 9
assert press_buttons(["9", "3"]) == 93
assert press_buttons(["1", "*2"]) == 2
assert press_buttons(["9", "*9", "/7"]) == 11
assert (res := press_buttons(["1", "1", "8", "/7"])) == (exp := 16), (
    f"Expected {exp}, got {res}"
)
assert press_buttons(["1", "2", "3", "oct"]) == 173
assert press_buttons(["2", "6", "bksp"]) == 2
assert press_buttons(["9", "oct", "bksp"]) == 1
assert press_buttons(["9", "/2", "/2"]) == 2
assert press_buttons(["9", "/2"]) == 4
assert press_buttons(["9", "oct", "/2"]) == 5
