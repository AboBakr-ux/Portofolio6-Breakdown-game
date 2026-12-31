from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.penup()
        self.goto(position)
        self.moving_left = False
        self.moving_right = False

    def start_left(self):
        self.moving_left = True

    def stop_left(self):
        self.moving_left = False

    def start_right(self):
        self.moving_right = True

    def stop_right(self):
        self.moving_right = False

    def update_position(self):
        if self.moving_left and self.xcor() > -340:
            self.setx(self.xcor() - 12)
        if self.moving_right and self.xcor() < 340:
            self.setx(self.xcor() + 12)