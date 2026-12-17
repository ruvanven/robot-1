
from world import World
from robot import Robot, FastRobot, CarefulRobot

print("ROBOT RACE")
print("------------------------------------------")

for RobotType in (Robot, FastRobot, CarefulRobot):

    world = World("room1.txt")
    bot = RobotType(world, RobotType.__name__)

    bot.run("F5 L F1")

    print("Name:", bot.name)
    print("Position:", (bot.row, bot.col))
    print("Moves:", bot.moves)
    print("Bumps:", bot.bumps)
    print("Battery:", bot.battery)
    print("------------------------------------------")
