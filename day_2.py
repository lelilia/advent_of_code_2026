"""
Advent of code 2026
Day 2
"""

INPUT = "input2"
INPUT = "testinput2"

if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()
    program = data
    data = "roygbv"
    index = 1
    for instruction in program:
        while data[index % 6] != instruction:
            index += 1
        index += 1

    print(f"Part 1: {index - 1}")

    counted_input = {}
    for instruction in program:
        if instruction in counted_input:
            counted_input[instruction] += 1
        else:
            counted_input[instruction] = 1
    print(counted_input)

    # from every step we will go to the identical letter as long as this is possible
    total_distance = (sum(counted_input.values()) - len(counted_input)) * 6

    possible_next_steps = list(counted_input.keys())

    index = 0
    fields = "roygbvroygbv"

    current_letter = "r"
    while len(possible_next_steps) > 0:
        for distance in range(6, 0, -1):
            if (
                new_letter := fields[fields.index(current_letter) + distance]
            ) in possible_next_steps:
                possible_next_steps.remove(new_letter)
                current_letter = new_letter
                total_distance += distance
                break

    print(f"Part 2: {total_distance}")
    # emptiing out a bucket before going to the next one that is furthest away
    # print(116 * 6 + 5 + 6 * 237 + 4 + 6 * 245 + 5 + 6 * 287 + 5 + 6 * 125)
    print(len(program) * 6 - 5)
    print(len(program) * 6 - len(set(program)) + 1)
