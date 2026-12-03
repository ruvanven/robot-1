
from world import World
from robot import Robot


world = World("room1.txt")
r = Robot(world, "R")

while True:
    cmd = input("Command> ").strip()

    if cmd == "q":
        print("Quitting")
        break

    elif cmd == "status":
        print(r)

        print("Moves:", r.moves)
        print("Bumps:", r.bumps)
        print("Coverage:", r.coverage(), "%")
        print("Items collected:", r.collected)

    elif cmd == "undo":
        r.undo()

    elif cmd == "scan":
        r.scan()

    elif cmd.startswith("auto "):
        try:
            number = int(cmd.split()[1])
            r.auto(number)
        except ValueError:
            print("invalid num")

    elif cmd == "show":
        world.show([r])

    elif cmd == "load room1":
        world = World("room1.txt")
        r = Robot(world, "R")
        print("Loaded room1")

    elif cmd == "load room2":
        world = World("room2.txt")
        r = Robot(world, "R")
        print("Loaded room2")

    else:
        r.run(cmd)
