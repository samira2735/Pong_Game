from turtle import Turtle, Screen
import time


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

UP = 20
DOWN = -20


class Paddle(Turtle):

    def __init__(self, position):
        super().__init__()

        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.goto(position)

    def move_up(self):
        new_y = self.ycor() + UP

        if new_y < 250:
            self.goto(self.xcor(), new_y)

    def move_down(self):
        new_y = self.ycor() + DOWN

        if new_y > -250:
            self.goto(self.xcor(), new_y)


class Ball(Turtle):

    def __init__(self):
        super().__init__()

        self.shape("circle")
        self.color("white")
        self.penup()

        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move

        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def reset_ball(self):
        self.goto(0, 0)
        self.move_speed = 0.1
        self.x_move *= -1


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()

        self.left_score = 0
        self.right_score = 0

        self.color("white")
        self.penup()
        self.hideturtle()

        self.show_score()

    def show_score(self):
        self.clear()

        self.goto(-100, 220)
        self.write(
            self.left_score,
            align="center",
            font=("Arial", 40, "normal")
        )

        self.goto(100, 220)
        self.write(
            self.right_score,
            align="center",
            font=("Arial", 40, "normal")
        )

    def left_point(self):
        self.left_score += 1
        self.show_score()

    def right_point(self):
        self.right_score += 1
        self.show_score()


def draw_middle_line():
    line = Turtle()
    line.color("white")
    line.penup()
    line.hideturtle()
    line.goto(0, 300)
    line.setheading(270)

    for _ in range(15):
        line.pendown()
        line.forward(20)
        line.penup()
        line.forward(20)


screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.bgcolor("black")
screen.title("My Pong Game")
screen.tracer(0)

left_paddle = Paddle((-350, 0))
right_paddle = Paddle((350, 0))

ball = Ball()
scoreboard = Scoreboard()

draw_middle_line()

screen.listen()

screen.onkey(left_paddle.move_up, "w")
screen.onkey(left_paddle.move_down, "s")

screen.onkey(right_paddle.move_up, "Up")
screen.onkey(right_paddle.move_down, "Down")

game_is_running = True

while game_is_running:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Ball touches the top or bottom wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Ball touches the right paddle
    if (
        ball.xcor() > 320
        and ball.distance(right_paddle) < 60
        and ball.x_move > 0
    ):
        ball.bounce_x()

    # Ball touches the left paddle
    if (
        ball.xcor() < -320
        and ball.distance(left_paddle) < 60
        and ball.x_move < 0
    ):
        ball.bounce_x()

    # Ball passes the right side
    if ball.xcor() > 390:
        scoreboard.left_point()
        ball.reset_ball()

    # Ball passes the left side
    if ball.xcor() < -390:
        scoreboard.right_point()
        ball.reset_ball()

screen.exitonclick()