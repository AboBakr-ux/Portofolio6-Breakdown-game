from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 6
        self.y_move = 6
        self.move_delay = 16
        self.reset_position()

    def move(self):
        self.goto(self.xcor() + self.x_move, self.ycor() + self.y_move)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

    def speed_up(self, factor=0.97):
        self.move_delay = max(6, self.move_delay * factor)

    def reset_position(self):
        self.goto(0, -200)
        self.x_move = 6
        self.y_move = 6
        self.move_delay = 16