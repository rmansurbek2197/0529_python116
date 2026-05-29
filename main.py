class Robot:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move_up(self):
        self.y += 1

    def move_down(self):
        self.y -= 1

    def move_left(self):
        self.x -= 1

    def move_right(self):
        self.x += 1

    def get_position(self):
        return self.x, self.y


class RobotSimulator:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.robots = []

    def add_robot(self, robot):
        self.robots.append(robot)

    def simulate(self, steps):
        for _ in range(steps):
            for robot in self.robots:
                direction = input("Enter direction (up/down/left/right): ")
                if direction == "up":
                    robot.move_up()
                elif direction == "down":
                    robot.move_down()
                elif direction == "left":
                    robot.move_left()
                elif direction == "right":
                    robot.move_right()
                else:
                    print("Invalid direction")
                print(f"Robot position: {robot.get_position()}")


def main():
    simulator = RobotSimulator(10, 10)
    robot1 = Robot(0, 0)
    robot2 = Robot(5, 5)
    simulator.add_robot(robot1)
    simulator.add_robot(robot2)
    simulator.simulate(10)


if __name__ == "__main__":
    main()