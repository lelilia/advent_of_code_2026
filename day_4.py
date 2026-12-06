"""
Advent of code 2026
Day 4
"""

import math

INPUT = "input4"
# INPUT = "testinput4"


def get_min_number_of_instructions(barcode):
    for step in range(1, len(barcode) + 1):
        if check_step(barcode, step):
            return step


def check_step(barcode, step):
    rubber_stamp = list(barcode[:step])
    for reps in range(math.ceil(len(barcode) / step)):
        new_mask = barcode[reps * step : reps * step + step]
        # check if its the same as the rubber stamp
        for i in range(step):
            if i >= len(new_mask) or rubber_stamp[i] == new_mask[i]:
                continue
            elif rubber_stamp[i] == "?":
                rubber_stamp[i] = new_mask[i]
            elif new_mask[i] == "?":
                continue
            elif rubber_stamp[i] != new_mask[i]:
                return False
    return True


def part_1(data):
    min_distance = 0
    for barcode in data.split("\n"):
        min_distance += get_min_number_of_instructions(barcode)
    return min_distance


def part_2(data):
    barcode = data.replace("\n", "")
    return get_min_number_of_instructions(barcode)


if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()

    print(f"Part 1: {part_1(data)}")
    print(f"Part 2: {part_2(data)}")

assert (res := get_min_number_of_instructions("bo?r?g")) == (exp := 6), (
    f"Expected {exp}, got {res}"
)
assert get_min_number_of_instructions("rgbrgbrgbr") == 3
assert get_min_number_of_instructions("?rv") == 2
assert (res := get_min_number_of_instructions("o??v???y")) == (exp := 5), (
    f"Expected {exp}, got {res}"
)
assert get_min_number_of_instructions("??bg?v??") == 4
assert get_min_number_of_instructions("??b?????") == 1
assert get_min_number_of_instructions("???") == 1
