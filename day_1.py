"""
Advent of code 2026
Day 1
"""

INPUT = "input1"

if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()

    count_dict = {}
    for line in data.split("\n"):
        print(line)
        id = int(line)
        if id in count_dict:
            count_dict[id] += 1
        else:
            count_dict[id] = 1

    print(sorted(count_dict.items(), key=lambda x: x[1]))
print(746 * 409 * 898)
print(168 * 759 * 789)
