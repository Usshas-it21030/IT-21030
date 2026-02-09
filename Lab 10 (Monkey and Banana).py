
monkey_position = "A"
box_position = "B"
banana_position = "C"
monkey_on_box = False
has_banana = False


def move_monkey(to):
    global monkey_position
    print(f"Monkey moves from {monkey_position} to {to}")
    monkey_position = to


def push_box(to):
    global monkey_position, box_position
    if monkey_position == box_position:
        print(f"Monkey pushes box from {box_position} to {to}")
        box_position = to
        monkey_position = to
    else:
        print("Monkey is not near the box!")


def climb_box():
    global monkey_on_box
    if monkey_position == box_position:
        print("Monkey climbs the box")
        monkey_on_box = True
    else:
        print("Box is not here!")


def get_banana():
    global has_banana
    if monkey_on_box and box_position == banana_position:
        print("Monkey grabs the banana!")
        has_banana = True
    else:
        print("Cannot reach the banana")


move_monkey(box_position)

push_box(banana_position)
climb_box()
get_banana()

if has_banana:
    print("Problem Solved: Monkey got the banana")
else:
    print("Failed to get banana")
