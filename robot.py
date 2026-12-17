
from world import HEADINGS,MOVES,ARROWS
#constant



def parse(text):
    parsed_text = []

    new_text = text.upper().split()

    for t in new_text:
        letter = t[0]
        num = t[1:]

        if letter not in ["F", "R", "L"]:
            print("Skipping bad command:", t)
            continue

        if num == "":
            num = "1"

        if not num.isdigit():
            print("Skipping bad command:", t)
            continue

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
        self.move_cost = 5
        self.turn_cost = 1
        self.bumps = 0
        self.moves = 0

        start = (self.row, self.col)

        self.path = [start]
        self.visited = {start}
        self.collected = []

        self.sensor = DistanceSensor(self)

    def turn_right(self):
        index = HEADINGS.index(self.heading)
        if index == 3:
            self.heading = HEADINGS[0]
        else:
            self.heading = HEADINGS[index+1]

    def turn_left(self):
        index = HEADINGS.index(self.heading)
        if index == 0:
            self.heading = HEADINGS[3]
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

                if first_cmd == "F":
                    cost = self.move_cost
                else:
                    cost = self.turn_cost

                if self.battery < cost:
                    self.battery = 0
                    print("Battery dead")
                    break

                self.battery -= cost

                if first_cmd == "F":
                    self.move_forward()

                elif first_cmd == "R":
                    self.turn_right()

                elif first_cmd == "L":
                    self.turn_left()

            if self.battery <= 0:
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
                if self.battery < self.move_cost:
                    self.battery = 0
                    print("Battery dead!")
                    break

                self.battery -= self.move_cost
                self.move_forward()

            else:
                if self.battery < self.turn_cost:
                    self.battery = 0
                    print("Battery dead!")
                    break

                self.battery -= self.turn_cost
                self.turn_right()

        print("-----------------------")
        print(self)
        print("Moves:", self.moves)
        print("Bumps:", self.bumps)
        print("-----------------------")

    def path_to_commands(self, path):
        commands = []

        directions = {
            (-1, 0): "N",
            (0, 1): "E",
            (1, 0): "S",
            (0, -1): "W"
        }

        heading = self.heading

        for i in range(len(path) - 1):
            r1, c1 = path[i]
            r2, c2 = path[i + 1]

            change = (r2 - r1, c2 - c1)
            direction = directions[change]

            current = HEADINGS.index(heading)
            target = HEADINGS.index(direction)

            turns = (target - current) % 4

            if turns == 3:
                commands.append("L")
            else:
                for x in range(turns):
                    commands.append("R")

            commands.append("F")
            heading = direction

        return commands

    def follow_path(self, path):
        self.run(self.path_to_commands(path))


class FastRobot(Robot):
    def __init__(self, world, name):
        super().__init__(world, name)
        self.move_cost = 8

    def move_forward(self):
        first_move = super().move_forward()

        if first_move == False:
            return False

        second_move = super().move_forward()

        return True


class CarefulRobot(Robot):
    def move_forward(self):
        if self.sensor.read() == 0:
            print(self.name, "sees a wall, staying put")
            return False

        return super().move_forward()


