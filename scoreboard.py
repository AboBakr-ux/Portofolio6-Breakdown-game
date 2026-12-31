from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.score = 0
        self.lives = 3
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-370, 260)
        self.write(f"Score: {self.score}", align="left", font=("Courier", 18, "bold"))
        self.goto(370, 260)
        self.write(f"Lives: {self.lives}", align="right", font=("Courier", 18, "bold"))

    def add_point(self):
        self.score += 10
        self.update_scoreboard()

    def lose_life(self):
        self.lives -= 1
        self.update_scoreboard()

    def game_over(self, won=False):
        self.goto(0, 0)
        message = "YOU WIN!" if won else "GAME OVER"
        self.write(message, align="center", font=("Courier", 32, "bold"))