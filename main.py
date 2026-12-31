from turtle import Screen
from paddle import Paddle
from ball import Ball
from bricks import Bricks
from scoreboard import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Breakout")
screen.tracer(0)

paddle = Paddle((0, -250))
ball = Ball()
bricks = Bricks()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(paddle.start_left, "Left")
screen.onkeyrelease(paddle.stop_left, "Left")
screen.onkeypress(paddle.start_right, "Right")
screen.onkeyrelease(paddle.stop_right, "Right")

game_is_on = True

def game_loop():
    global game_is_on
    if not game_is_on:
        return

    paddle.update_position()
    ball.move()

    if ball.xcor() > 380 or ball.xcor() < -380:
        ball.bounce_x()
        ball.speed_up(0.985)

    if ball.ycor() > 280:
        ball.bounce_y()
        ball.speed_up(0.985)

    if ball.distance(paddle) < 58 and ball.ycor() < -228 and ball.y_move < 0:
        ball.bounce_y()
        ball.speed_up(0.97)
    for brick in bricks.all_bricks:
        if abs(ball.xcor() - brick.xcor()) < 48 and abs(ball.ycor() - brick.ycor()) < 20:
            brick.hideturtle()
            bricks.all_bricks.remove(brick)
            ball.bounce_y()
            ball.speed_up(0.985)
            scoreboard.add_point()
            break

    if ball.ycor() < -280:
        scoreboard.lose_life()
        if scoreboard.lives == 0:
            scoreboard.game_over(won=False)
            game_is_on = False
            screen.update()
            return
        ball.reset_position()

    if not bricks.all_bricks:
        scoreboard.game_over(won=True)
        game_is_on = False
        screen.update()
        return

    screen.update()
    screen.ontimer(game_loop, int(ball.move_delay))

game_loop()
screen.exitonclick()