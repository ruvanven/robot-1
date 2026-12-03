
import world

HEADINGS = ["N", "E", "S", "W"]
MOVES = {"N": (-1, 0),"E": (0, 1),"S": (1, 0),"W": (0, -1)}
ARROWS = {"N": "^", "E": ">", "S": "v", "W": "<"}


def parse(text):
    parsed_text = []

    new_text = text.split()

    for t in new_text:
        letter = t[0]
        num = t[1:]

        if num == "":
            num = "1"

        parsed_text.append((letter, int(num)))

    return parsed_text


class DistanceSensor:
    def __init__(self, robot):
        self.robot = robot

    def read(self):
        row_change, col_change = MOVES[self.robot.heading]

        row = self.robot.row
        col = self.robot.col

        distance = 0

        while True:
            row += row_change
            col += col_change

            if not self.robot.world.is_free(row, col):
                break

            distance += 1

        return distance


class Robot:
    def __init__(self, world, name):
        self.name = name
        self.world = world

        self.row = world.start[0]
        self.col = world.start[1]

        self.heading = "E"
        self.battery = 100
        self.bumps = 0
        self.moves = 0

        start = (self.row, self.col)

        self.path = [start]
        self.visited = {start}
        self.collected = []

        self.sensor = DistanceSensor(self)

    def turn_right(self):
        index = HEADINGS.index(self.heading)
        if index == 4:
            self.heading = HEADINGS[0]
        else:
            self.heading = HEADINGS[index+1]

    def turn_left(self):
        index = HEADINGS.index(self.heading)
        if index == 0:
            self.heading = HEADINGS[4]
        else:
            self.heading = HEADINGS[index-1]


    def move_forward(self):
        row_change, col_change = MOVES[self.heading]

        new_row = self.row + row_change
        new_col = self.col + col_change

        pos = (new_row, new_col)

        if not self.world.is_free(new_row, new_col):
            print("Bump!")
            self.bumps += 1
            return False

        self.row = new_row
        self.col = new_col

        self.path.append(pos)
        self.visited.add(pos)
        self.moves += 1

        if pos in self.world.items:
            self.world.items.remove(pos)
            self.collected.append(pos)
            self.world.grid[new_row][new_col] = "."
            print("Collected item at", pos)

        return True
    
    def coverage(self):
        free_cells = 0

        for row in self.world.grid:
            for cell in row:
                if cell != "#":
                    free_cells += 1

        return (len(self.visited) / free_cells) * 100

    def __str__(self):
        return (
            f"Robot {self.name} at ({self.row}, {self.col}) "
            f"facing {self.heading}, {self.battery}% battery"
        )

    def run(self, commands):
        command = parse(commands)

        for cmd in command:
            first_cmd = cmd[0]
            second_cmd = cmd[1]

            for c in range(second_cmd):
                
                if self.battery <= 0:
                    print("Battery dead")
                    break

                if first_cmd == "F":
                    if self.battery < 5:
                        self.battery = 0
                        print("Battery dead")
                        break

                    self.battery -= 5
                    self.move_forward()

                elif first_cmd == "R":
                    if self.battery < 1:
                        self.battery = 0
                        print("Battery dead")
                        break

                    self.battery -= 1
                    self.turn_right()

                elif first_cmd == "L":
                    if self.battery < 1:
                        self.battery = 0
                        print("Battery dead")
                        break

                    self.battery -= 1
                    self.turn_left()

                else:
                    print("unknown letter")
                    break

            print("-----------------------")
            print(self)
            print("Moves:", self.moves)
            print("Bumps:", self.bumps)
            print("-----------------------")

    
    def undo(self):
        if len(self.path) <= 1:
            print("Nothing to undo")
            return

        old_position = self.path.pop()

        self.row, self.col = self.path[-1]

        self.visited = set(self.path)

        print("undo sucessful")

    def scan(self):
        distance = self.sensor.read()
        print(self.name, "sees", distance, "cells ahead.")

    
    def auto(self, n):
        for i in range(n):
            if self.battery <= 0:
                print("Battery dead!")
                break

            distance = self.sensor.read()

            if distance > 0:
                self.run("F")
            else:
                self.run("R")
