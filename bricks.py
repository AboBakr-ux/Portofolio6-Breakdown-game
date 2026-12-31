from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue"]

class Bricks:
    def __init__(self):
        self.all_bricks = []
        self.create_wall()

    def create_wall(self):
        y_start = 220
        for color in COLORS:
            for x in range(-330, 340, 85):
                brick = Turtle("square")
                brick.shapesize(stretch_wid=1, stretch_len=4)
                brick.penup()
                brick.color(color)
                brick.goto(x, y_start)
                self.all_bricks.append(brick)
            y_start -= 30