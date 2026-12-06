"""
Advent of code 2026
Day 3
"""

INPUT = "input3"
# INPUT = "testinput3"


def part_1(forrest):

    count_of_squares = 0
    for x in range(len(forrest)):
        for y in range(len(forrest[0])):
            if forrest[x][y] == "#":
                # find the next #
                for dx in range(1, len(forrest) - x):
                    if forrest[x + dx][y] == "#":
                        # check if the other ones are also #
                        if y + dx >= len(forrest[0]):
                            continue
                        elif (
                            forrest[x][y + dx] == "#" and forrest[x + dx][y + dx] == "#"
                        ):
                            count_of_squares += 1
    return count_of_squares


def part_2(forrest):
    count_of_squares = 0
    for x in range(len(forrest)):
        for y in range(len(forrest[0])):
            if forrest[x][y] == "#":
                # find the next #
                for dx in range(1, len(forrest) - x):
                    for dy in range(len(forrest[1]) - y):
                        if (
                            not 0 <= x + dx < len(forrest)
                            or not 0 <= x + dx + dy < len(forrest)
                            or not 0 <= x + dy < len(forrest)
                            or not 0 <= y + dy < len(forrest[0])
                            or not 0 <= y + dy - dx < len(forrest[0])
                            or not 0 <= y - dx < len(forrest[0])
                        ):
                            continue
                        if (
                            forrest[x + dx][y + dy] == "#"
                            and forrest[x + dx + dy][y + dy - dx] == "#"
                            and forrest[x + dy][y - dx] == "#"
                        ):
                            count_of_squares += 1

    return count_of_squares


if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()

    forrest = [[x for x in char] for char in data.split("\n")]

    print(f"Part 1: {part_1(forrest)}")
    print(f"Part 2: {part_2(forrest)}")
