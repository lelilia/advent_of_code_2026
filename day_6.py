"""
Advent of code 2026
Day 6
"""

import math

INPUT = "input6"
# INPUT = "testinput6"


class Light:
    def __init__(self, name):
        self.name = name
        self.connections = []
        self.seen = {}

    def __repr__(self):
        return f"<{self.name} - {self.connections}>"


class Grid:
    def __init__(self):
        self.lights = {}
        self.grid = {}

    def add_light(self, light, list_of_connections):
        if light in self.lights:
            curr = self.lights[light]
            curr.connections = curr.connections + (list_of_connections)
        else:
            curr = Light(light)
            curr.connections = list_of_connections
            self.lights[light] = curr
        for con in list_of_connections:
            if con in self.lights:
                self.lights[con].connections.append(light)
            else:
                new = Light(con)
                new.connections = [light]
                self.lights[con] = new

    def get_start(self):
        for light in self.lights.values():
            if len(light.connections) == 2:
                return light

    def build_grid(self):
        # get the length of the grid:
        grid_size = int(math.sqrt(len(self.lights)))
        result_pos = (grid_size // 2, grid_size // 2)

        start = self.get_start()
        self.seen = {}

        self.grid[(0, 0)] = start.name
        self.seen[start.name] = (0, 0)
        n1, n2 = start.connections
        self.grid[(1, 0)] = n1
        self.seen[n1] = (1, 0)
        self.grid[(0, 1)] = n2
        self.seen[n2] = (0, 1)
        done = set()
        done.add(start.name)

        for row in range(grid_size):
            for col in range(grid_size):
                if self.grid[(row, col)] in done:
                    continue
                curr = self.lights[self.grid[(row, col)]]
                # down
                if row + 1 < grid_size:
                    if col > 0:
                        if (row + 1, col) in self.grid:
                            continue
                        curr_open_connections = [
                            x for x in curr.connections if x not in self.seen
                        ]
                        left_light = self.lights[self.grid[(row + 1, col - 1)]]
                        left_open_connections = [
                            x for x in left_light.connections if x not in self.seen
                        ]
                        # find the overlap
                        new_light = [
                            x
                            for x in curr_open_connections
                            if x in left_open_connections
                        ]
                        new_light = new_light[0]
                        self.grid[(row + 1, col)] = new_light
                        self.seen[new_light] = (row + 1, col)
                    else:
                        new_light = [x for x in curr.connections if x not in self.seen][
                            0
                        ]
                        self.grid[(row + 1, col)] = new_light
                        self.seen[new_light] = (row + 1, col)
                # right
                if col + 1 < grid_size:
                    if (row, col + 1) in self.grid:
                        continue
                    curr_open_connections = [
                        x for x in curr.connections if x not in self.seen
                    ][0]
                    self.grid[row, col + 1] = curr_open_connections
                    self.seen[curr_open_connections] = (row, col + 1)
                done.add(curr.name)
        return self.grid[result_pos]


def part_1(grid):
    grid_size = int(math.sqrt(len(grid.lights)))
    result_pos = (grid_size // 2, grid_size // 2)
    return grid.grid[result_pos]


def part_2(grid):
    pos_1 = grid.seen[1]
    pos_2 = grid.seen[2]
    pos_x = grid.seen[2026]

    new_pos_1 = (47, 30)
    new_pos_2 = (29, 59)

    dx = int((pos_1[0] - pos_2[0]) / (new_pos_1[0] - new_pos_2[0]))
    dy = int((pos_1[1] - pos_2[1]) / (new_pos_1[1] - new_pos_2[1]))

    x = new_pos_1[0] - dx * (pos_1[0] - pos_x[0])
    y = new_pos_1[1] - dy * (pos_1[1] - pos_x[1])
    return f"{x},{y}"


if __name__ == "__main__":
    with open(INPUT, "r") as file:
        data = file.read()

    grid = Grid()
    for line in data.split("\n"):
        light, connections = line.split("-")
        light = int(light)
        connections = [int(x) for x in connections.split(",")]
        grid.add_light(light, connections)
    grid.build_grid()

    print(f"Part 1: {part_1(grid)}")
    print(f"Part 2: {part_2(grid)}")
