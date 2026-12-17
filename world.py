HEADINGS = ["N", "E", "S", "W"]
MOVES = {"N": (-1, 0),"E": (0, 1),"S": (1, 0),"W": (0, -1)}
ARROWS = {"N": "^", "E": ">", "S": "v", "W": "<"}

class World:
    def __init__(self, filename):
        with open(filename) as f:
            lines = f.read().splitlines()

        if not lines:
            raise ValueError("map is empty")

        self.grid = []
        self.start = None
        self.goal = None
        self.items = set()

        self.robots = []

        row_length = len(lines[0])

        for r, line in enumerate(lines):
            if len(line) != row_length:
                raise ValueError("rows are not equal in length")
            

            grid_row = []

            for c, char in enumerate(line):
                grid_row.append(char)

                if char == "S":
                    if self.start is not None:
                        raise ValueError("map has multiple starts")
                    self.start = (r, c)

                elif char == "G":
                    if self.goal is not None:
                        raise ValueError("map has multiple goals")
                    self.goal = (r, c)

                elif char == "*":
                    self.items.add((r, c))

            self.grid.append(grid_row)

        if self.start is None or self.goal is None:
            raise ValueError("map should have a start and goal")



    def is_free(self, r, c):
        if r < 0 or r >= len(self.grid):
            return False
        if c < 0 or c >= len(self.grid[0]):
            return False

        #if self.grid[r][c] == "#":
        #    return False
        #return True
        return self.grid[r][c] != "#"

    def show(self, robots):
        for r in range(len(self.grid)):
            row_display = ""

            for c in range(len(self.grid[r])):
                robot_here = False

                for robot in robots:
                    if robot.row == r and robot.col == c:
                        row_display += robot.name[0].upper()
                        robot_here = True
                        break

                if not robot_here:
                    row_display += self.grid[r][c]

            print(row_display)

    def neighbors(self, r,c):

        neighbor_num = []
        
    
        for m in MOVES:
            row_change,col_change = MOVES[m]
            new_row = r + row_change
            new_col = c + col_change


            if self.is_free(new_row,new_row):
                pos = new_row,new_col
                neighbor_num.append(pos)

        return neighbor_num